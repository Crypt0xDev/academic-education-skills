# Changelog

## 2.0.0 — 2026-12-07

Breaking: skill names changed to English to match the rest of the family.

| Old name (1.0.0) | New name (2.0.0) |
|---|---|
| `planificacion-clases` | `lesson-planning` |
| `rubricas-evaluacion` | `assessment-rubrics` |
| `evaluacion-formativa` | `formative-assessment` |
| `examenes-y-preguntas` | `exam-and-item-writing` |
| `material-accesible-dua` | `accessible-materials-udl` |
| `presentaciones-educativas` | `instructional-presentations` |

Added
- Core skills: `education-request-router`, `curriculum-alignment` (Peru CNEB profile), `teaching-quality-assurance`.
- Cross-domain skill: `feedback-and-progress-reporting` (feedback, conclusiones descriptivas, family messages).
- 17-section structure, frontmatter with license and metadata, and a `references/` folder per skill with templates, worked examples and sources.
- Validator, bundle builder, tests, 22 evaluation cases, reviewer subagent, Codex manifest and project documentation.

Fixed
- Removed the reference to `indesign-maquetacion`, a skill from another plugin.
- Rubric levels: the quality gate no longer demands four levels when three are allowed; levels follow the scale in use.
- Formative decision rule: thresholds no longer overlap.
- Replaced the unsourced "6 lines × 6 words" and fixed exposition-time rules with sourced principles (Mayer, Alley, Rosenshine); remaining rules of thumb are labeled as heuristics.

## 1.0.0

- Initial six skills in Spanish.
