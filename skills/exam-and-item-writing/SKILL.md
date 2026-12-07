---
name: exam-and-item-writing
description: Builds valid, balanced tests and item banks - table of specifications by objective and cognitive level, item-writing rules for multiple choice and constructed response, plausible distractors, timing, scoring, answer key with rationale, accommodations and review before use. Use for summative tests, quizzes, mock exams and reusable item banks.
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: domain
---

# Exam and Item Writing

## Purpose

Produce tests whose scores mean what the teacher thinks they mean: coverage matches what was taught, items measure the intended skill, and nothing irrelevant decides the result.

## Activation

- Midterm or final exams, graded quizzes, mock exams and item banks.
- Reviewing an existing test for clarity, coverage or bias.

## Scope and exclusions

- In scope: table of specifications, item types, item writing, distractors, timing, scoring, key, accommodations, review.
- Out of scope: quick in-class checks (`formative-assessment`); open products judged with criteria (`assessment-rubrics`); large-scale standardized testing programs.

## Required inputs and default assumptions

| Input | Default assumption |
|---|---|
| Objectives or criteria covered | From `curriculum-alignment` or the teacher's unit; required |
| Level and time available | Ask; required |
| Number and types of items | Proposed from the time available and the objectives |
| Accommodations | Extra time and a readable format available on request |
| Use | Classroom summative; not a high-stakes certification |

## Professional principles

- **Blueprint before items**: the table of specifications decides how many items each objective gets.
- **One construct per item**: reading load, tricks and trivia must not decide the answer.
- **Plausible distractors**: wrong options come from real errors, not from absurd choices.
- **Test the test**: someone solves it timed before learners do.

## Decision framework

| Decision | Rule |
|---|---|
| Coverage | Table of specifications: objectives in rows, cognitive levels in columns, items per cell proportional to teaching time and importance |
| Cognitive level | Revised Bloom: remember, understand, apply, analyze, evaluate, create; match the level of the objective |
| Item type | Selected response for broad coverage of knowledge and application; constructed response for reasoning, analysis and production |
| Options per multiple-choice item | Three plausible options are usually enough; add a fourth only if it is plausible |
| Timing | Estimate per item type and validate by solving the test timed; the estimates below are starting points |
| Scoring | Declared per item and per section before the test; partial credit rules written for constructed response |

Starting timing estimates (validate them): about one minute per selected-response item, five to ten minutes per short constructed response, twenty or more per extended response.

## Standards and frameworks

- Multiple-choice item-writing guidelines: Haladyna, Downing and Rodriguez (2002); three-option evidence: Rodriguez (2005).
- Validity and fairness: *Standards for Educational and Psychological Testing* (AERA, APA, NCME, 2014).
- Cognitive levels: Anderson and Krathwohl (2001).
- Rules and example: [item writing guidelines](references/item-writing-guidelines.md).

## Workflow

1. Build the table of specifications from the objectives and the time available.
2. Write one item per cell need, with a clear stem that can be answered without reading the options.
3. Write distractors from known errors; keep options parallel in length and grammar.
4. Vary the position of the correct answer; avoid "all of the above" and "none of the above".
5. Write the key with a one-line rationale per item and partial-credit rules.
6. Review: an independent reader or a cold read after a day; check bias, reading load and clues between items.
7. Solve the test timed; adjust length if the time does not fit.
8. Prepare the accommodated version if needed (format, extra time, read-aloud where the construct allows it).

## Tool selection and MCP integration

- Deliver the test, key and blueprint as editable documents. Use a form or quiz tool only if the teacher asks and it is available.
- Never put the answer key in the same file that learners receive.

## Technical requirements

- Test header: subject, grade, time, total score, instructions.
- Each item shows its score; the key lists answer, rationale and objective per item; the blueprint totals match the test.

## Inclusion, privacy and ethics

- Contexts and names reflect learners' diversity without stereotypes; avoid cultural knowledge that is not the construct.
- Accommodations change access, not the construct being measured.
- Item banks with answers are kept away from learners; reuse rotates items.

## Common mistakes

| Mistake | Correction |
|---|---|
| Items on trivial details | Write to the level of the objective |
| Correct answer is always the longest | Balance option length and position |
| Negative stems ("¿Cuál NO…?") without emphasis | Avoid them or highlight the negation |
| Test too long for the time | Solve it timed and cut items |

## Failure recovery

- An item turns out ambiguous after the test: give credit for defensible answers and fix the item in the bank.
- Most learners fail an objective: treat it as a teaching signal and plan a reteach before regrading anything.

## Quality assurance and acceptance criteria

- Blueprint coverage matches the declared weights, and every item maps to an objective and level.
- The key was checked by a second reading and the test was solved timed.

## Deliverables

Test, answer key with rationale, table of specifications and accommodated version if requested.

## Related skills

`curriculum-alignment`, `formative-assessment`, `assessment-rubrics`, `accessible-materials-udl`, `teaching-quality-assurance`.

## References

- [Item writing guidelines](references/item-writing-guidelines.md)
