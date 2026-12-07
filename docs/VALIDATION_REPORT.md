# Validation report

Date: 2026-12-07. Version 2.0.0.

## Static checks run

| Check | Result |
|---|---|
| `python scripts/validate_skills.py` | 10 skills (core 3, domain 6, cross-domain 1); 0 errors, 0 warnings |
| `python -m unittest discover -s tests` | 22 tests, OK |
| `python scripts/build_chatgpt_bundle.py --check` | Bundle up to date |
| Total description length | About 3,600 characters (budget 8,000) |
| `the assistant plugin validate .` | Validation passed |

## Not performed

- Behavioral evaluations with a model (ISS-001).
- Classroom use of any lesson, rubric or test.
- Review of desempeño paraphrases against the programas curriculares (ISS-004).

These results show structure and consistency only. They do not show that the skills activate correctly or that the materials work with learners.
