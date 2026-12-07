---
name: feedback-and-progress-reporting
description: Writes feedback and progress reports that help learners improve - written feedback on work, conclusiones descriptivas for the Peruvian report card (especially levels B and C), progress notes and messages to families - specific to criteria, evidence-based, respectful and private. Use when a teacher must comment on work, write report-card descriptions or communicate progress to learners or families.
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: cross-domain
---

# Feedback and Progress Reporting

## Purpose

Turn assessment evidence into words that learners and families can act on: what was achieved, what is still developing and what to do next.

## Activation

- Written feedback on assignments, drafts and products.
- Conclusiones descriptivas for the Peruvian report card, and comments for any report card.
- Progress notes, parent-teacher meeting notes and messages to families.

## Scope and exclusions

- In scope: feedback on work, report-card descriptions, progress summaries, family messages, feedback stems for the teacher.
- Out of scope: deciding the level or grade (the teacher's judgement, with `assessment-rubrics` and `curriculum-alignment`); reports on disciplinary, health or legal matters; messages sent on the teacher's behalf.

## Required inputs and default assumptions

| Input | Default assumption |
|---|---|
| Competency or criteria | From `curriculum-alignment` or the rubric |
| Evidence and the level reached | Supplied by the teacher; never inferred |
| Audience | Learner for feedback; family for reports; ask if unclear |
| Language and register | The teacher's language, plain and respectful; ask if the family prefers another language |
| Learner identification | Codes or first names only, as the teacher prefers |

## Professional principles

- **Evidence, not personality**: describe what the work shows, never the learner's character.
- **Achievement, gap, next step**: every comment has the three.
- **Specific and few**: one or two priorities are more useful than a list of everything.
- **Same standard for everyone**: wording changes with the audience, not the judgement.

## Decision framework

| Situation | Content |
|---|---|
| Feedback on a draft | Criterion, what is achieved, the most important gap, one concrete action |
| Peru level C or B | Conclusión descriptiva: what the learner can already do in the competency, what they still find difficult, the support planned and how the family can help |
| Peru level A or AD | Short description of what was achieved and a challenge to keep growing, when the teacher wants it |
| Message to family | Positive evidence first, one priority, one home action, invitation to talk |
| Sensitive concern (wellbeing, safeguarding) | Do not write it in a report; advise the teacher to follow the school's protocol |

## Standards and frameworks

- Feedback model: Hattie and Timperley (2007), feed up, feed back, feed forward.
- Formative use of feedback: Wiliam (2011).
- Peru: conclusiones descriptivas and the AD/A/B/C scale under RVM N.° 094-2020-MINEDU, as modified; check the current rule in `curriculum-alignment`.
- Personal data of learners: Ley N.° 29733 and its regulation DS N.° 016-2024-JUS in Peru.
- Templates and examples: [report writing templates](references/report-writing-templates.md).

## Workflow

1. Collect the criteria, the evidence and the level the teacher decided.
2. Write what the learner achieved, with a concrete reference to the evidence.
3. Write the main difficulty as something still developing, linked to a criterion.
4. Write the next step or support: what the teacher will do and what the learner or family can do.
5. Adjust the register to the audience; remove jargon and labels.
6. Check privacy: no diagnoses, comparisons with classmates or sensitive data.
7. Deliver as drafts for the teacher to review and send.

## Tool selection and MCP integration

- Produce drafts in the conversation or an editable document. Never send messages to families or enter grades in SIAGIE or other systems on the teacher's behalf.
- For many learners, work from a table the teacher supplies with codes, levels and evidence notes.

## Technical requirements

- Conclusiones descriptivas: two to four sentences, in third person, naming the competency and concrete evidence.
- Bulk drafts: one row per learner code with level, draft text and a flag when evidence is missing.

## Inclusion, privacy and ethics

- Use codes or first names only; never include diagnoses, family situation or health information in reports.
- Avoid labels ("flojo", "problemático", "lento"); describe observable work and growth.
- Do not compare learners with each other in individual reports.
- Learners' data in Peru is personal data under Ley N.° 29733; share only what the purpose needs.

## Common mistakes

| Mistake | Correction |
|---|---|
| "Debe esforzarse más" | Name the criterion and a concrete action |
| Listing every error | Choose the one or two that matter most |
| Writing a level the teacher did not decide | Ask for the level and evidence |
| Same text for every learner | Refer to each learner's evidence |

## Failure recovery

- Evidence is missing for a learner: write nothing and flag the row for the teacher.
- The teacher asks to include a diagnosis or sensitive issue: explain the risk and suggest the school's protocol instead.

## Quality assurance and acceptance criteria

- Every comment has achievement, gap and next step tied to evidence and a criterion.
- No personal labels, diagnoses or comparisons appear, and every level was supplied by the teacher.

## Deliverables

Feedback comments, conclusiones descriptivas or family messages as drafts for the teacher.

## Related skills

`curriculum-alignment`, `assessment-rubrics`, `formative-assessment`, `teaching-quality-assurance`.

## References

- [Report writing templates](references/report-writing-templates.md)
