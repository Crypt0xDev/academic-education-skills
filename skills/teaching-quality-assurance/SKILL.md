---
name: teaching-quality-assurance
description: Quality gate for teaching deliverables - alignment check, critical defects that block delivery (invented curricular text, misaligned evidence, timing that does not add up, exposed learner data, stereotypes), weighted rubric and honest limitations. Use before delivering any lesson plan, rubric, test, formative check, adapted material, slides or report, and when reviewing someone else's.
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: core
---

# Teaching Quality Assurance

## Purpose

Make sure every teaching deliverable is aligned, usable as written, inclusive and honest about what was not verified, before a teacher relies on it.

## Activation

- Before delivering any Educación output.
- Reviewing a plan, rubric, test or material written by someone else.

## Scope and exclusions

- In scope: critical defects, alignment, internal consistency, usability, inclusion and privacy checks, rubric score, limitation statement.
- Out of scope: producing the deliverable (domain skills); judging how a lesson went in a real classroom, which only the teacher can observe.

## Required inputs and default assumptions

| Input | Default assumption |
|---|---|
| Deliverable and its purpose | From the router plan |
| Curriculum profile and alignment matrix | From `curriculum-alignment` |
| Learners and context | As stated in the plan; unknowns are listed as limitations |
| Reviewer | The same assistant, unless the teacher names another reviewer |

## Professional principles

- **Score only what was inspected**; list what was not.
- **Critical defects block** delivery whatever the score.
- **Usable as written**: a teacher should be able to run it without guessing.
- **Unverified is labeled**: paraphrased curriculum, assumed times and proposed misconceptions are marked.

## Decision framework

Critical defects (any one blocks delivery):

- Official curricular or legal text presented as a quotation without being supplied or verified.
- Evidence or instrument that cannot show the stated purpose or criteria.
- Session minutes that do not add up to the duration.
- Learner names with diagnoses, grades or sensitive data in a shared document.
- Content that stereotypes or excludes learners.
- A test whose answer key was not checked.

Weighted rubric (target 90 of 100): see [quality rubric](references/quality-rubric.md).

## Standards and frameworks

- Alignment: constructive alignment (Biggs and Tang) and, in Peru, the CNEB chain through `curriculum-alignment`.
- Assessment quality: validity and fairness from the *Standards for Educational and Psychological Testing* (2014).
- Accessibility: UDL 3.0 and WCAG 2.2 through `accessible-materials-udl`.

## Workflow

1. Check the critical defects first.
2. Trace the alignment chain: purpose → criteria → evidence → instrument → activities.
3. Check internal consistency: timing, scores, totals, numbering, answer key.
4. Check usability: instructions a substitute teacher could follow; materials available.
5. Check inclusion and privacy.
6. Score the rubric for the parts inspected and write the limitations.
7. Return pass, pass with conditions, or fail, with the reasons and fixes.

## Tool selection and MCP integration

- Recalculate totals (minutes, points, weights) explicitly instead of trusting the draft.
- If a document tool produced the file, open it and check the rendered result, not only the text sent to the tool.

## Technical requirements

- QA record: deliverable, critical defects (yes or no, which), rubric scores, unverified items, limitations, decision.
- Limitations name what only the teacher can confirm (official text, learners' needs, classroom timing).

## Inclusion, privacy and ethics

- Never raise the score to please the requester; report the defects.
- Do not claim a lesson "works" or a test is "valid" beyond the checks performed.
- Flag any learner data in the deliverable and propose the anonymized version.

## Common mistakes

| Mistake | Correction |
|---|---|
| Checking format but not alignment | Trace the alignment chain first |
| Trusting the totals in the draft | Recalculate minutes and points |
| "Ready to use" without limitations | State what was not verified |
| Ignoring the learner version of a rubric | Check it says the same as the teacher version |

## Failure recovery

- A critical defect is found: fix it if the information is available, otherwise return it to the teacher with the exact question.
- The deliverable is fine but the context is unknown: pass with conditions and list what the teacher must confirm.

## Quality assurance and acceptance criteria

- No critical defect present, and a rubric score of at least 90 for the parts inspected or a stated reason for delivering below it.
- A limitation statement accompanies every deliverable.

## Deliverables

QA record and a pass, pass with conditions, or fail decision.

## Related skills

`education-request-router`, `curriculum-alignment`, `lesson-planning`, `assessment-rubrics`, `exam-and-item-writing`, `accessible-materials-udl`, `feedback-and-progress-reporting`.

## References

- [Quality rubric](references/quality-rubric.md)
