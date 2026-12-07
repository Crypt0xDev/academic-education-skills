# Architecture decisions

## ADR-001 — Align Educación with the family framework

- Date: 2026-12-07. Authorized by the maintainer.
- Decision: use the same packaging as Estudio Creativo, Estudio Ingeniería and Estudio Seguridad: standard sections, frontmatter with license and metadata, `references/` per skill, validator, tests, evaluation cases, Codex manifest and generated ChatGPT bundle.
- Reason: version 1.0.0 had no validation, references or router, and could not be checked.

## ADR-002 — English skill names; Spanish official terms

- Date: 2026-12-07. Authorized by the maintainer ("Inglés, como la familia").
- Decision: skills and their names are in English. Official Peruvian terms (competencia, desempeño, AD/A/B/C, conclusión descriptiva) stay in Spanish. The plugin name `educacion` does not change.
- Consequence: breaking change, version 2.0.0. Anyone who invoked the old names must use the new ones (see CHANGELOG).

## ADR-003 — Peru CNEB as default profile, with generic and other-national profiles

- Decision: `curriculum-alignment` owns all curricular and legal citations. The Peru profile is the default for Peruvian Educación Básica; other contexts use learning outcomes or the teacher's curriculum text.
- Reason: the main audience is Peruvian teachers, but the skills must not force the CNEB on university courses or other countries.

## ADR-004 — Never quote official text from memory

- Decision: competencies, standards, desempeños and norm provisions are quoted only when supplied by the teacher or verified; otherwise paraphrased and labeled.
- Reason: invented curricular text is the most damaging error for a teacher who submits plans to a director or UGEL.

## ADR-005 — 17 sections, with "Inclusion, privacy and ethics"

- Decision: same section list as Estudio Seguridad, replacing "Authorization and ethics" with "Inclusion, privacy and ethics".
- Reason: the main risks in teaching deliverables are exclusion, labeling and exposed learner data.

## ADR-006 — Quality warnings in the validator

- Decision: the validator warns on single-line sections (except Purpose, Deliverables, Related skills and References) and when descriptions exceed 8,000 characters in total. The repository test requires zero warnings.
- Reason: the family review found filler sections in Estudio Ingeniería and description totals above the Codex skill-list budget.
