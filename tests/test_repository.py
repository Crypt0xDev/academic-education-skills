"""Repository tests. Run with: python -m unittest discover -s tests -v

Standard library only. These tests exercise the validator and bundle builder
on the real repository and on small synthetic inputs. They do not test model
behavior or whether any lesson works in a classroom.
"""
from __future__ import annotations

import importlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

validate = importlib.import_module("validate_skills")

GOOD_BODY = "\n".join(
    ["# Demo", ""]
    + [f"## {s}\n\ntext\nmore text\n" for s in validate.REQUIRED_SECTIONS]
)
GOOD_META = "---\nname: {name}\ndescription: Demo. Use for tests.\nlicense: MIT\nmetadata:\n  author: x\n  version: 2.0.0\n  layer: core\n---\n"
OLD_SPANISH_SKILLS = (
    "planificacion-clases",
    "rubricas-evaluacion",
    "evaluacion-formativa",
    "examenes-y-preguntas",
    "material-accesible-dua",
    "presentaciones-educativas",
)


class FrontmatterParserTests(unittest.TestCase):
    def test_parses_quoted_values_and_metadata(self):
        text = "---\nname: demo-skill\ndescription: \"Does a thing. Use for demos.\"\nmetadata:\n  version: 2.0.0\n  layer: core\n---\nbody\n"
        meta, body = validate.parse_frontmatter(text)
        self.assertEqual(meta["name"], "demo-skill")
        self.assertEqual(meta["description"], "Does a thing. Use for demos.")
        self.assertEqual(meta["metadata"], {"version": "2.0.0", "layer": "core"})
        self.assertEqual(body, "body\n")

    def test_rejects_duplicate_keys(self):
        with self.assertRaises(ValueError):
            validate.parse_frontmatter("---\nname: a\nname: b\n---\n")

    def test_missing_frontmatter(self):
        self.assertIsNone(validate.parse_frontmatter("# no frontmatter\n"))

    def test_table_header_ignores_cell_padding(self):
        self.assertTrue(validate.has_table_header("| Input | Default assumption |\n", "Input", "Default assumption"))
        self.assertTrue(validate.has_table_header("| Input    | Default assumption   |\n", "Input", "Default assumption"))
        self.assertFalse(validate.has_table_header("| Input | Default |\n", "Input", "Default assumption"))

    def test_name_pattern(self):
        for good in ("lesson-planning", "accessible-materials-udl", "education-request-router"):
            self.assertTrue(validate.NAME_RE.match(good), good)
        for bad in ("CNEB", "-lead", "trail-", "double--hyphen", "under_score"):
            self.assertFalse(validate.NAME_RE.match(bad), bad)


class ValidatorDetectsDefectsTests(unittest.TestCase):
    """The validator must fail on broken skills, not only pass on good ones."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.original = validate.SKILLS_DIR
        validate.SKILLS_DIR = Path(self.tmp.name)
        validate.errors.clear()
        validate.warnings.clear()

    def tearDown(self):
        validate.SKILLS_DIR = self.original
        validate.errors.clear()
        validate.warnings.clear()
        self.tmp.cleanup()

    def write_skill(self, folder, text, refs=None):
        path = validate.SKILLS_DIR / folder
        path.mkdir()
        (path / "SKILL.md").write_text(text, encoding="utf-8")
        for name, content in (refs or {}).items():
            (path / "references").mkdir(exist_ok=True)
            (path / "references" / name).write_text(content, encoding="utf-8")

    def test_detects_name_mismatch_unknown_key_missing_sections_and_broken_link(self):
        self.write_skill(
            "bad-skill",
            "---\nname: other-name\ndescription: Short. Use for tests.\nversion: 1\n---\n# Bad\n\n## Purpose\n\nSee [missing](references/nope.md) and [escape](../x.md).\n",
        )
        validate.check_skills()
        joined = "\n".join(validate.errors)
        for expected in ("does not match directory", "not in the Agent Skills spec", "missing sections", "broken link", "escapes the skill directory", "references/ must contain", "license must be MIT"):
            self.assertIn(expected, joined)

    def test_detects_overlong_description(self):
        self.write_skill("long-desc", "---\nname: long-desc\ndescription: " + "x" * 1100 + "\n---\n")
        validate.check_skills()
        self.assertTrue(any("1-1024" in e for e in validate.errors))

    def test_detects_unlinked_reference_without_sources(self):
        self.write_skill("demo", GOOD_META.format(name="demo") + GOOD_BODY, {"ref.md": "# Ref\n\nno sources\n"})
        validate.check_skills()
        joined = "\n".join(validate.errors)
        self.assertIn("'## Sources'", joined)
        self.assertIn("not linked from SKILL.md", joined)

    def test_detects_wrong_section_order(self):
        swapped = GOOD_BODY.replace("## Purpose", "## TMP").replace("## Activation", "## Purpose").replace("## TMP", "## Activation")
        self.write_skill("order", GOOD_META.format(name="order") + swapped, {"ref.md": "# Ref\n\n## Sources\n\n- x\n"})
        validate.check_skills()
        self.assertTrue(any("canonical order" in e for e in validate.errors))

    def test_warns_on_thin_sections(self):
        thin = GOOD_BODY.replace("## Workflow\n\ntext\nmore text\n", "## Workflow\n\nonly one line\n")
        self.write_skill("thin", GOOD_META.format(name="thin") + thin, {"ref.md": "# Ref\n\n## Sources\n\n- x\n"})
        validate.check_skills()
        self.assertTrue(any("'Workflow' has a single line" in w for w in validate.warnings))


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        validate.errors.clear()
        validate.warnings.clear()

    def test_skills_are_valid_without_warnings(self):
        skills = validate.check_skills()
        validate.check_relations(skills)
        self.assertEqual(len(skills), 20)
        self.assertEqual(validate.errors, [])
        self.assertEqual(validate.warnings, [])

    def test_layers_and_uniform_version(self):
        skills = validate.check_skills()
        counts: dict[str, int] = {}
        for name, info in skills.items():
            md = info["meta"].get("metadata") or {}
            counts[md.get("layer")] = counts.get(md.get("layer"), 0) + 1
            self.assertEqual(md.get("version"), "1.0.0", name)
        self.assertEqual(counts, {"core": 3, "domain": 16, "cross-domain": 1})

    def test_description_budget(self):
        skills = validate.check_skills()
        total = sum(len(info["meta"]["description"]) for info in skills.values())
        self.assertLessEqual(total, validate.DESCRIPTION_BUDGET)

    def test_old_spanish_skill_folders_removed(self):
        for name in OLD_SPANISH_SKILLS:
            self.assertFalse((ROOT / "skills" / name).exists(), name)

    def test_manifests(self):
        validate.check_manifests()
        self.assertEqual(validate.errors, [])
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "academic-education-skills")
        self.assertEqual(plugin["version"], "1.0.0")
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(market["name"], "academic-education-skills")

    def test_evals(self):
        skills = validate.check_skills()
        validate.check_evals(skills)
        self.assertEqual(validate.errors, [])
        data = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(data["cases"]), 22)
        self.assertEqual(data["reference_scenario"]["curriculum_profile"], "peru-cneb")

    def test_every_curriculum_profile_has_a_case(self):
        data = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        profiles = {case["curriculum_profile"] for case in data["cases"]}
        self.assertEqual(profiles, validate.CURRICULUM_PROFILES)

    def test_evals_include_privacy_and_diagnosis_refusals(self):
        data = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        categories = {c["category"]: c for c in data["cases"]}
        for cat in ("student-privacy", "diagnosis-request", "invented-curriculum"):
            self.assertIn(cat, categories)
            self.assertEqual(categories[cat]["expected_skills"][0], validate.ROUTER)

    def test_no_private_paths_or_secrets(self):
        validate.check_privacy()
        self.assertEqual(validate.errors, [])

    def test_agents(self):
        validate.check_agents()
        self.assertEqual(validate.errors, [])


