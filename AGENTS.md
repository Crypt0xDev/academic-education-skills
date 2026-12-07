# AGENTS.md

Instructions for AI agents that work **with** this repository or **on** it.

## Using the skills

1. Start every teaching request with `skills/education-request-router/SKILL.md`.
2. Choose the curriculum profile: `peru-cneb` for Peruvian Educación Básica, `other-national` when another official curriculum is named, `generic` otherwise.
3. Load only the skills the router selects.
4. Never quote official curricular or legal text unless the teacher supplied it or it was verified; label paraphrases.
5. Run `teaching-quality-assurance` before delivery. Score only what you inspected. Critical defects block delivery.
6. Reply in the user's language. The skills are written in English; official Peruvian terms stay in Spanish.

## Working on this repository

- Canonical knowledge lives in `skills/*/SKILL.md` and `skills/*/references/`.
- Every skill must:
  - use only the frontmatter keys of the Agent Skills specification;
  - have a `name` that matches its directory;
  - use `license: MIT` and `metadata` with `author`, `version` (equal to the plugin version) and `layer` (core, domain or cross-domain);
  - contain the 17 standard sections, in order, with the fixed formats checked by `scripts/validate_skills.py`, and no single-line sections except Purpose, Deliverables, Related skills and References;
  - have a `references/` folder with at least one file. Each reference file starts with an H1, ends with `## Sources`, and is linked from `SKILL.md`;
  - be reachable from the router table and covered by `evals/cases.json`.
- Keep the total length of all descriptions under 8,000 characters.
- Record sources and their verification status in `docs/REFERENCE_REGISTRY.md`.
- Before you finish, run:

  ```powershell
  python scripts/validate_skills.py
  ```

  ```powershell
  python -m unittest discover -s tests
  ```

- Do not commit, push, publish, install dependencies or rename the plugin without the maintainer's authorization.
- Do not modify other plugins (Creative Studio, Engineering Studio, Security Studio).
