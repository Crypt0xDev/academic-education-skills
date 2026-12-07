---
name: study-planning
description: "Builds realistic study plans for a course or exam: diagnostic, prioritized topics, spaced review, active recall and checkpoints. Use when a student asks for a study schedule, a way to organize revision, or help before an exam."
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: domain
---

# Study Planning

## Purpose
Build a realistic study plan based on a diagnostic and on evidence about spaced practice and active recall.

## Activation
Use when the request asks for a study schedule, a revision plan, a way to prepare for an exam, or help organizing study time.
- Route requests outside this subject to `education-request-router` instead of answering from this skill.
## Scope and exclusions
- In scope: diagnostics, weekly schedules, spaced review, active recall, checkpoints, adjustment after checkpoints.
- Out of scope: medical or mental-health advice, and guaranteeing exam results.

## Required inputs and default assumptions
| Input | Default assumption |
|---|---|
| Exam date and topics | Ask; do not plan without a date |
| Available hours per week | Ask; default to five hours and say so |
| Current confidence per topic | Diagnose with a short quiz |

## Professional principles
- Keep plans realistic for the stated hours.
- Use active recall, not rereading.
- Adjust the plan after each checkpoint.

## Decision framework
1. Diagnose confidence per topic.
2. Allocate time by weight and gap, not evenly.
3. Schedule spaced review and checkpoints.

## Standards and frameworks
- Use evidence on spaced practice and retrieval practice as the basis of the plan.
- When the student provides a course syllabus, use its terms and definitions over general ones.
## Workflow
1. Ask for the exam date, topics, hours and level.
2. Diagnose confidence per topic.
3. Allocate time by weight and gap.
4. Schedule sessions with spaced review and active recall.
5. Add weekly checkpoints and a full mock exam before the date.

## Tool selection and MCP integration
No external tools are required. A calendar may be generated when the student asks for one.
- No external tool is required; if one is offered, say what it would do before using it.
## Technical requirements
- Present schedules as tables.
- Keep each answer self-contained and written in the student's language.
## Inclusion, privacy and ethics
- Do not promise results. Encourage rest and sleep. Do not store personal data.
- Adapt the level of explanation to the student and do not ask for personal data beyond the subject.
## Common mistakes
| Mistake | Correction |
|---|---|
| Planning without a diagnostic | Start with a short quiz per topic |
| Overloading the schedule | Keep the total within the stated hours |
| Rereading instead of testing | Use self-testing as the main activity |

## Failure recovery
- If the student misses several sessions, reduce the plan and reschedule the most important topics first.
- If the exam date is too close, prioritize high-weight topics.

## Quality assurance and acceptance criteria
- The plan fits the stated hours.
- Each topic has a diagnostic result and a checkpoint.
- Active recall is included.

## Deliverables
- Diagnosis table.
- Weekly schedule.
- Checkpoints.
- Adjustment rules.

## Related skills
`mathematics-tutor`, `exam-and-item-writing`

## References
- [Study-planning sources](references/study-planning-sources.md)
