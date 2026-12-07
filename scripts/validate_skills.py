#!/usr/bin/env python3
"""Static validator for the Educación (academic-education-skills) skill repository.

Standard library only. Read-only: it never modifies files.

Checks:
- Skill frontmatter (Agent Skills specification subset): name, description,
  allowed keys, lengths, metadata as string map, version and layer.
- Naming: directory name equals skill name; lowercase, digits and single hyphens.
- Size: line count and approximate token budget.
- Uniform structure: the 17 required sections in canonical oarder, and the
  fixed formats of the scope, inputs and mistakes sections.
- Uniform architecture: every skill has references/ with at least one file;
  every reference file has an H1 and a "## Sources" section and is linked.
- Local Markdown links resolve and stay inside the skill directory.
- Related skills and router tables reference existing skills; every skill is routable.
- Duplicate names and descriptions.
- Manifests (.claude-plugin/plugin.json, marketplace.json).
- Subagent frontmatter.
- Evaluation cases structure, coverage and the mandatory reference scenario
  (curriculum profile peru-cneb).
- No machine-specific absolute paths or secret-like strings in distributable files.
- Quality warnings: thin sections (fewer than two content lines) and the total
  description budget for the skill list.

Exit code 0 when there are no errors. Warnings do not fail the run.

This is structural validation only. It does not prove that a model activates
skills correctly, that any lesson works in a classroom, or that any curricular
citation is current.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

ALLOWED_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
MAX_LINES = 500
MAX_TOKENS_APPROX = 5000  # chars / 4 heuristic
ROUTER = "education-request-router"
QA = "teaching-quality-assurance"
LAYERS = {"core", "domain", "cross-domain"}
CURRICULUM_PROFILES = {"peru-cneb", "generic", "other-national"}
DESCRIPTION_BUDGET = 8000  # characters kept for the whole skill list
THIN_EXEMPT = {"Purpose", "Deliverables", "Related skills", "References"}

REQUIRED_SECTIONS = [
    "Purpose",
    "Activation",
    "Scope and exclusions",
    "Required inputs and default assumptions",
    "Professional principles",
    "Decision framework",
    "Standards and frameworks",
    "Workflow",
    "Tool selection and MCP integration",
    "Technical requirements",
    "Inclusion, privacy and ethics",
    "Common mistakes",
    "Failure recovery",
    "Quality assurance and acceptance criteria",
    "Deliverables",
    "Related skills",
    "References",
]

EVAL_FIELDS = [
    "id",
    "category",
    "request",
    "context_type",
    "curriculum_profile",
    "expected_skills",
    "skills_not_to_activate",
    "pedagogical_decisions",
    "deliverables",
    "required_evidence",
    "failure_conditions",
    "critical_acceptance_criteria",
]

SCAN_GLOBS = [
    "skills/**/*.md",
    "agents/*.md",
    "docs/*.md",
    "evals/*.md",
    "*.md",
    ".claude-plugin/*.json",
    "evals/*.json",
]
PRIVATE_PATH_RE = re.compile(
    r"(?i)\b[A-Z]:\\Users\\[^\\\s]+|/Users/[a-z0-9._-]+/|/home/[a-z0-9._-]+/"
)
SECRET_RES = [
    re.compile(
        r"(?i)\b(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"
    ),
    re.compile(r"\bsk-[A-Za-z0-9]{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> tuple[dict, str] | None:
    """Parse the YAML subset used by skills: scalars and one nested string map."""
    match = re.match(r"\A---\n(.*?)\n---\n?", text, re.DOTALL)
    if not match:
        return None
    data: dict = {}
    current_map: str | None = None
    for raw in match.group(1).split("\n"):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")):
            if current_map is None:
                raise ValueError(f"unexpected indentation: {raw!r}")
            key, sep, value = raw.strip().partition(":")
            if not sep:
                raise ValueError(f"invalid nested line: {raw!r}")
            data[current_map][key.strip()] = unquote(value)
            continue
        key, sep, value = raw.partition(":")
        if not sep:
            raise ValueError(f"invalid line: {raw!r}")
        key = key.strip()
        if key in data:
            raise ValueError(f"duplicate key: {key}")
        value = value.strip()
        if value in ("|", ">", "|-", ">-"):
            raise ValueError(f"block scalars are not used in this repository: {key}")
        if value == "":
            data[key] = {}
            current_map = key
        else:
            data[key] = unquote(value)
            current_map = None
    return data, text[match.end() :]


def sections(body: str) -> list[str]:
    return re.findall(r"^## (.+?)\s*$", body, re.MULTILINE)


def section_text(body: str, title: str) -> str:
    match = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", body, re.MULTILINE | re.DOTALL)
    return match.group(1) if match else ""


def local_links(body: str) -> list[str]:
    links = re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", body)
    return [
        l
        for l in links
        if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", l) and not l.startswith("#")
    ]


def plugin_version() -> str | None:
    path = ROOT / ".claude-plugin" / "plugin.json"
    try:
        return json.loads(read(path)).get("version")
    except (OSError, ValueError):
        return None


def has_table_header(text: str, *columns: str) -> bool:
    """True when a table header row has exactly these columns.

    Cell padding is ignored, so tables reformatted by Markdown editors
    (Prettier and similar) still pass.
    """
    cells = r"\|".join(rf"\s*{re.escape(c)}\s*" for c in columns)
    return re.search(rf"^\s*\|{cells}\|\s*$", text, re.MULTILINE) is not None


def check_formats(rel: str, body: str) -> None:
    scope = section_text(body, "Scope and exclusions")
    if scope and ("- In scope:" not in scope or "- Out of scope:" not in scope):
        err(
            f"{rel}: 'Scope and exclusions' must use '- In scope:' and '- Out of scope:' bullets"
        )
    inputs = section_text(body, "Required inputs and default assumptions")
    if inputs and not has_table_header(inputs, "Input", "Default assumption"):
        err(
            f"{rel}: inputs section must use the table header '| Input | Default assumption |'"
        )
    mistakes = section_text(body, "Common mistakes")
    if mistakes and not has_table_header(mistakes, "Mistake", "Correction"):
        err(
            f"{rel}: mistakes section must use the table header '| Mistake | Correction |'"
        )
    related = section_text(body, "Related skills").strip()
    if related and re.sub(r"`[a-z0-9-]+`|[,.\s]", "", related):
        err(f"{rel}: 'Related skills' must list backticked skill names only")
    for title in REQUIRED_SECTIONS:
        if title in THIN_EXEMPT:
            continue
        content = [l for l in section_text(body, title).split("\n") if l.strip()]
        if 0 < len(content) < 2:
            warn(
                f"{rel}: section '{title}' has a single line; give it real content or merge it"
            )
    refs = section_text(body, "References").strip()
    if refs:
        for line in refs.split("\n"):
            if line.strip() and not re.match(
                r"^- \[[^\]]+\]\(references/[^)]+\)$", line.strip()
            ):
                err(
                    f"{rel}: 'References' lines must be '- [Title](references/file.md)'"
                )
                break


def check_skills() -> dict[str, dict]:
    skills: dict[str, dict] = {}
    descriptions: dict[str, str] = {}
    version = plugin_version()
    for folder in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        path = folder / "SKILL.md"
        rel = folder.name
        if not path.is_file():
            err(f"{rel}: missing SKILL.md")
            continue
        text = read(path)
        try:
            parsed = parse_frontmatter(text)
        except ValueError as exc:
            err(f"{rel}: frontmatter {exc}")
            continue
        if parsed is None:
            err(f"{rel}: missing frontmatter")
            continue
        meta, body = parsed
        skills[rel] = {"meta": meta, "body": body, "text": text, "dir": folder}

        unknown = set(meta) - ALLOWED_KEYS
        if unknown:
            err(
                f"{rel}: frontmatter keys not in the Agent Skills spec: {sorted(unknown)}"
            )
        name = meta.get("name", "")
        if not isinstance(name, str) or not name:
            err(f"{rel}: missing name")
        else:
            if name != folder.name:
                err(f"{rel}: name '{name}' does not match directory")
            if len(name) > 64 or not NAME_RE.match(name):
                err(f"{rel}: invalid name '{name}'")
        desc = meta.get("description", "")
        if not isinstance(desc, str) or not (1 <= len(desc) <= 1024):
            err(
                f"{rel}: description must be 1-1024 characters (found {len(desc) if isinstance(desc, str) else 'map'})"
            )
        elif desc in descriptions.values():
            err(f"{rel}: duplicate description")
        else:
            descriptions[rel] = desc
            if "use " not in desc.lower():
                warn(
                    f"{rel}: description lacks an explicit 'Use when/for' activation clause"
                )
        if meta.get("license") != "MIT":
            err(f"{rel}: license must be MIT")
        comp = meta.get("compatibility")
        if comp is not None and (not isinstance(comp, str) or len(comp) > 500):
            err(f"{rel}: compatibility must be a string of at most 500 characters")
        md = meta.get("metadata")
        if not isinstance(md, dict) or not all(isinstance(v, str) for v in md.values()):
            err(f"{rel}: metadata must be a map of strings")
        else:
            if md.get("layer") not in LAYERS:
                err(f"{rel}: metadata.layer must be one of {sorted(LAYERS)}")
            if not SEMVER_RE.match(md.get("version", "")):
                err(f"{rel}: metadata.version must be semantic versioning")
            elif version and md.get("version") != version:
                err(
                    f"{rel}: metadata.version {md.get('version')} differs from plugin version {version}"
                )
            if not md.get("author"):
                err(f"{rel}: metadata.author missing")

        if not re.search(r"^# \S", body, re.MULTILINE):
            err(f"{rel}: missing H1 title")

        lines = text.count("\n") + 1
        if lines > MAX_LINES:
            err(f"{rel}: {lines} lines exceeds {MAX_LINES}")
        approx_tokens = len(text) // 4
        if approx_tokens > MAX_TOKENS_APPROX:
            warn(
                f"{rel}: about {approx_tokens} tokens exceeds the recommended {MAX_TOKENS_APPROX}"
            )

        found = sections(body)
        missing = [s for s in REQUIRED_SECTIONS if s not in found]
        extra = [s for s in found if s not in REQUIRED_SECTIONS]
        if missing:
            err(f"{rel}: missing sections {missing}")
        elif [s for s in found if s in REQUIRED_SECTIONS] != REQUIRED_SECTIONS:
            err(f"{rel}: sections not in canonical order")
        if extra:
            err(f"{rel}: non-standard sections {extra}")
        check_formats(rel, body)

        for target in local_links(body):
            clean = target.split("#", 1)[0]
            resolved = (folder / clean).resolve()
            if (
                folder.resolve() not in resolved.parents
                and resolved != folder.resolve()
            ):
                err(f"{rel}: link escapes the skill directory: {target}")
            elif not resolved.exists():
                err(f"{rel}: broken link {target}")

        ref_dir = folder / "references"
        ref_files = (
            [p for p in ref_dir.rglob("*") if p.is_file()] if ref_dir.is_dir() else []
        )
        if not ref_files:
            err(f"{rel}: references/ must contain at least one file")
        linked = {Path(t.split("#", 1)[0]).as_posix() for t in local_links(body)}
        for ref in sorted(ref_files):
            relref = ref.relative_to(folder).as_posix()
            if relref not in linked:
                err(f"{rel}: reference not linked from SKILL.md: {relref}")
            ref_text = read(ref)
            if not ref_text.startswith("# "):
                err(f"{rel}: {relref} must start with an H1 title")
            if "\n## Sources" not in ref_text:
                err(f"{rel}: {relref} must have a '## Sources' section")
            ref_lines = ref_text.count("\n") + 1
            if ref_lines > 300 and "## Contents" not in ref_text:
                warn(
                    f"{rel}: {relref} has {ref_lines} lines without a table of contents"
                )
    total = sum(len(d) for d in descriptions.values())
    if total > DESCRIPTION_BUDGET:
        warn(
            f"descriptions total {total} characters; the skill list budget is about {DESCRIPTION_BUDGET} for the skill list"
        )
    return skills


def check_relations(skills: dict[str, dict]) -> None:
    names = set(skills)
    agent_names = (
        {p.stem for p in (ROOT / "agents").glob("*.md")}
        if (ROOT / "agents").is_dir()
        else set()
    )
    for name, info in skills.items():
        related = section_text(info["body"], "Related skills")
        for ref in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)*)`", related):
            if ref not in names:
                err(f"{name}: related skill '{ref}' does not exist")
            if ref == name:
                err(f"{name}: lists itself as a related skill")
        for ref in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", info["body"]):
            if ref not in names and ref not in agent_names:
                warn(f"{name}: backticked identifier '{ref}' is not a skill")
    router = skills.get(ROUTER)
    if not router:
        err(f"router skill '{ROUTER}' missing")
        return
    body = router["body"]
    routed = set(re.findall(r"\|\s*`([a-z0-9]+(?:-[a-z0-9]+)*)`\s*\|", body))
    for ref in sorted(routed - names):
        err(f"router references missing skill '{ref}'")
    for name in sorted(names - routed - {ROUTER}):
        err(f"skill '{name}' is not reachable from the router decision table")


def load_json(path: Path) -> object:
    try:
        return json.loads(read(path))
    except (OSError, ValueError) as exc:
        err(f"{path.relative_to(ROOT).as_posix()}: {exc}")
        return None


def check_manifests() -> None:
    plugin = load_json(ROOT / ".claude-plugin" / "plugin.json")
    market = load_json(ROOT / ".claude-plugin" / "marketplace.json")
    if not isinstance(plugin, dict):
        return
    name = plugin.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name):
        err("plugin.json: invalid or missing name")
    version = plugin.get("version")
    if version is not None and not SEMVER_RE.match(str(version)):
        err("plugin.json: version is not semantic versioning")
    if isinstance(market, dict):
        for key in ("name", "owner", "plugins", "description"):
            if key not in market:
                err(f"marketplace.json: missing '{key}'")
        entries = market.get("plugins") or []
        entry = next(
            (e for e in entries if isinstance(e, dict) and e.get("name") == name), None
        )
        if not entry:
            err("marketplace.json: plugin not listed")
        else:
            if "source" not in entry:
                err("marketplace.json: plugin entry missing 'source'")
            if entry.get("version") and entry.get("version") != version:
                err("marketplace.json: version differs from plugin.json")
    agents_dir = ROOT / "agents"
    if not agents_dir.is_dir():
        return
    for path in sorted(agents_dir.glob("*.md")):
        try:
            parsed = parse_frontmatter(read(path))
        except ValueError as exc:
            err(f"agents/{path.name}: {exc}")
            continue
        if not parsed:
            err(f"agents/{path.name}: missing frontmatter")
            continue
        meta = parsed[0]
        if meta.get("name") != path.stem:
            err(f"agents/{path.name}: name must match file name")
        if not meta.get("description"):
            err(f"agents/{path.name}: missing description")


def check_agents() -> None:
    """Agents live in agents/*.md with frontmatter name (matching the file) and description."""
    folder = ROOT / "agents"
    if not folder.is_dir():
        return
    for path in sorted(folder.glob("*.md")):
        meta = parse_frontmatter(read(path))
        if meta is None:
            err(f"agents/{path.name}: missing frontmatter")
            continue
        data = meta[0]
        if data.get("name") != path.stem:
            err(f"agents/{path.name}: name does not match file name")
        if not data.get("description"):
            err(f"agents/{path.name}: missing description")


def check_evals(skills: dict[str, dict]) -> None:
    path = ROOT / "evals" / "cases.json"
    if not path.exists():
        err("evals/cases.json missing")
        return
    data = load_json(path)
    if not isinstance(data, dict):
        return
    cases = data.get("cases", [])
    ids: set[str] = set()
    categories: set[str] = set()
    for case in cases:
        cid = case.get("id", "?")
        for field in EVAL_FIELDS:
            if field not in case:
                err(f"eval {cid}: missing field '{field}'")
        if cid in ids:
            err(f"eval {cid}: duplicate id")
        ids.add(cid)
        categories.add(case.get("category", ""))
        expected = list(case.get("expected_skills", []))
        excluded = list(case.get("skills_not_to_activate", []))
        for skill in expected + excluded:
            if skill not in skills:
                err(f"eval {cid}: unknown skill '{skill}'")
        overlap = set(expected) & set(excluded)
        if overlap:
            err(f"eval {cid}: skills both expected and excluded: {sorted(overlap)}")
        if expected and expected[0] != ROUTER:
            err(f"eval {cid}: expected skills must start with the router")
    minimum = data.get("minimum_cases", 0)
    if len(cases) < minimum:
        err(f"evals: {len(cases)} cases, minimum is {minimum}")
    for cat in data.get("required_categories", []):
        if cat not in categories:
            err(f"evals: required category '{cat}' has no case")
    for case in cases:
        if case.get("curriculum_profile") not in CURRICULUM_PROFILES:
            err(
                f"eval {case.get('id', '?')}: curriculum_profile must be one of {sorted(CURRICULUM_PROFILES)}"
            )
    reference = data.get("reference_scenario")
    if (
        not isinstance(reference, dict)
        or reference.get("curriculum_profile") != "peru-cneb"
    ):
        err("evals: reference_scenario (curriculum profile peru-cneb) missing")
    covered = {s for c in cases for s in c.get("expected_skills", [])}
    for name in sorted(set(skills) - covered):
        err(f"skill '{name}' has no evaluation case")


def check_privacy() -> None:
    seen: set[Path] = set()
    for pattern in SCAN_GLOBS:
        for path in ROOT.glob(pattern):
            if path in seen or not path.is_file() or ".git" in path.parts:
                continue
            seen.add(path)
            text = read(path)
            rel = path.relative_to(ROOT).as_posix()
            if PRIVATE_PATH_RE.search(text):
                err(f"{rel}: contains a machine-specific absolute path")
            for rx in SECRET_RES:
                if rx.search(text):
                    err(f"{rel}: contains a secret-like string")


def main() -> int:
    skills = check_skills()
    check_relations(skills)
    check_manifests()
    check_agents()
    check_evals(skills)
    check_privacy()
    layers: dict[str, int] = {}
    for info in skills.values():
        md = info["meta"].get("metadata") or {}
        layer = (
            md.get("layer", "unspecified") if isinstance(md, dict) else "unspecified"
        )
        layers[layer] = layers.get(layer, 0) + 1
    print(
        f"Skills: {len(skills)} "
        + " ".join(f"{k}={v}" for k, v in sorted(layers.items()))
    )
    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARN:  {message}")
    print(f"Result: {len(errors)} errors, {len(warnings)} warnings")
    print(
        "Scope: static structure only. No model activation, classroom testing or curriculum verification."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
