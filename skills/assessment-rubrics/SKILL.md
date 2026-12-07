---
name: assessment-rubrics
description: Designs analytic and holistic rubrics and checklists with criteria derived from the curriculum, observable level descriptors (AD/A/B/C in Peru or the teacher's scale), weights, a calibration test between raters and learner-friendly versions. Use to assess projects, essays, presentations, practical work or any product that needs judgement against criteria.
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: domain
---

# Assessment Rubrics

## Purpose

Give teachers and learners a shared, observable description of quality, so that judgements are consistent and feedback is specific.

## Activation

- Assessing open tasks: projects, essays, oral presentations, experiments, portfolios, products.
- Making grading comparable across teachers or groups.
- Turning an existing vague rubric into an observable one.

## Scope and exclusions

- In scope: rubric type, criteria, levels, descriptors, weights, calibration, learner version, checklists.
- Out of scope: items with one correct answer (`exam-and-item-writing`), quick in-class checks (`formative-assessment`), deriving criteria from the curriculum (`curriculum-alignment` supplies them).

## Required inputs and default assumptions

| Input | Default assumption |
|---|---|
| Task and product | Ask; required |
| Criteria | From `curriculum-alignment`; otherwise derived from the task purpose and confirmed by the teacher |
| Scale | AD, A, B, C in Peruvian Educación Básica; otherwise four levels or the institution's scale |
| Use | Formative and summative |
| Samples of learner work | None; ask for one strong and one weak sample, which improve descriptors a lot |

## Professional principles

- **Describe the work, not the learner**: descriptors say what is visible in the product.
- **Write the expected level first** (A or "proficient"), then the others relative to it.
- **Lower levels describe partial progress**, not only absence.
- **A rubric is shared before the task**, so learners can use it to improve.

## Decision framework

| Decision | Rule |
|---|---|
| Analytic or holistic | Analytic for feedback and complex tasks; holistic for quick global judgements |
| Rubric or checklist | Checklist when each criterion is present or absent; rubric when quality varies |
| Number of criteria | Three to six, one aspect each, no overlap |
| Number of levels | The scale in use: four in Peru (AD, A, B, C); three to five elsewhere |
| Descriptors | Change in quality between levels (depth, accuracy, independence), not only error counts |
| Weights | Only when criteria differ in importance; weights add up to the declared total |
| Grading in Peru | The level of the competency is a professional judgement over several evidences, not an automatic average of rubric points |

## Standards and frameworks

- Rubric design: Brookhart (2013).
- Reliability and use of rubrics: Jonsson and Svingby (2007).
- Peru: levels and their meaning from `curriculum-alignment` (RVM N.° 094-2020-MINEDU, as modified).
- Guide and example: [rubric writing guide](references/rubric-writing-guide.md).

## Workflow

1. Take criteria from `curriculum-alignment` or the task purpose; remove overlaps.
2. Write the expected-level descriptor for each criterion with concrete, observable features.
3. Write the other levels: above (more depth, transfer, independence), below (partial, with support), initial (minimal progress).
4. Decide weights, if any, and the conversion to the grade the school uses.
5. Calibrate: two people score two real or sample products independently, compare, and rewrite descriptors where they disagree.
6. Write the learner version in plain language, first person if useful ("Explico mi respuesta con un ejemplo").
7. Add a short note on how to give feedback per criterion.

## Tool selection and MCP integration

- Deliver as a table in an editable document or spreadsheet. Use a spreadsheet tool only if the teacher asks and it is available.
- Do not upload learner work to external services to calibrate; work with what the teacher pastes.

## Technical requirements

- Table: criteria in rows, levels in columns, descriptor in each cell, weight per criterion if used.
- Every cell is filled; descriptors at the same level have parallel structure across criteria.

## Inclusion, privacy and ethics

- Criteria assess the learning purpose, not handwriting, spelling or oral fluency, unless those are the purpose.
- Offer alternative evidence formats when the purpose allows it (`accessible-materials-udl`).
- Samples of learner work used for calibration are anonymized.

## Common mistakes

| Mistake | Correction |
|---|---|
| "Good writing", "adequate", "excellent work" | Describe what is visible in the product |
| Levels that only count errors | Describe the quality of reasoning or the product |
| One criterion that mixes two aspects | Split it in two |
| Rubric handed out after grading | Share it before the task |

## Failure recovery

- Raters disagree on a criterion: rewrite its descriptors with concrete indicators and calibrate again.
- Most learners land in one level: check whether descriptors discriminate, and whether the task allowed the expected level.

## Quality assurance and acceptance criteria

- Every criterion traces to the purpose; every cell has an observable descriptor.
- Calibration was done or is explicitly listed as pending for the teacher.

## Deliverables

Rubric or checklist, learner version, feedback note and calibration record.

## Related skills

`curriculum-alignment`, `formative-assessment`, `feedback-and-progress-reporting`, `accessible-materials-udl`, `teaching-quality-assurance`.

## References

- [Rubric writing guide](references/rubric-writing-guide.md)
