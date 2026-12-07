---
name: lesson-planning
description: Plans lessons, sequences and units backward from a learning purpose - sesión de aprendizaje (inicio, desarrollo, cierre), experiencias de aprendizaje, explicit modelling, guided and independent practice, timing, grouping, exit evidence and adaptations. Use when a teacher asks to plan a class, a sequence of sessions or a unit for a specific group.
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: domain
---

# Lesson Planning

## Purpose

Produce sessions and units that a teacher can run as written, where every activity moves learners toward one purpose and ends in evidence the teacher can judge.

## Activation

- Planning a single session, a sequence of sessions, a unit or an experiencia de aprendizaje.
- Reworking a lesson that did not work, or preparing a substitute lesson.
- Turning a topic or textbook chapter into teachable sessions.

## Scope and exclusions

- In scope: purpose, sequence, timing, grouping, materials, exit evidence, teacher notes, adaptations.
- Out of scope: choosing competencies and criteria (`curriculum-alignment`), building the rubric or test (`assessment-rubrics`, `exam-and-item-writing`), slides (`instructional-presentations`).

## Required inputs and default assumptions

| Input | Default assumption |
|---|---|
| Level, grade and subject | Ask; required |
| Number and length of sessions | One session of 90 minutes in Peru, 60 otherwise |
| Purpose and criteria | From `curriculum-alignment`; if missing, propose one observable purpose and ask to confirm |
| Resources | Board, printed worksheets, no projector or devices |
| Group | About 30 learners, mixed prior knowledge, no information about support needs |

## Professional principles

- **Backward design**: purpose and evidence first, activities last.
- **Explicit before independent**: model, then guided practice, then independent practice (gradual release).
- **Activate prior knowledge** before new content, and check understanding often instead of at the end only.
- **Time is a constraint, not a wish**: minutes per moment must add up to the session length.

## Decision framework

| Decision | Rule of thumb | Basis |
|---|---|---|
| Purposes per session | One; two only if closely linked | Focus and evidence |
| Session moments | Inicio, desarrollo, cierre; desarrollo takes most of the time | Common practice in MINEDU guidance; proportions are a heuristic |
| Teacher talk | Present in short segments, each followed by a check or practice | Rosenshine: small steps, frequent checks |
| Grouping | Individual to gather evidence, pairs to practise, teams for open problems | Purpose of the activity |
| Practice | Enough guided practice that most learners succeed before working alone | Rosenshine: high success rate |
| Exit evidence | Every session ends with evidence linked to the criteria | Formative assessment |

## Standards and frameworks

- Backward design: Wiggins and McTighe, *Understanding by Design*.
- Principles of instruction: Rosenshine (2012).
- Peru: sesión de aprendizaje structure and vocabulary from `curriculum-alignment` and its CNEB profile.
- Template and worked example: [session template](references/session-template.md).

## Workflow

1. Take the purpose, criteria and evidence from `curriculum-alignment`, or propose them.
2. Design the exit evidence: the task that shows whether the purpose was met.
3. Inicio: a problem, question or situación significativa that creates the need to learn; activate prior knowledge; share the purpose and criteria.
4. Desarrollo: modelling with thinking aloud, guided practice with checks, independent practice.
5. Cierre: learners summarize, apply the exit task and reflect on what they learned (metacognition).
6. Adaptations: for each moment, one support and one extension (`accessible-materials-udl`).
7. Add minutes per moment and confirm the total equals the session length.
8. Write teacher notes: what to watch, likely errors and what to do if most learners do not reach the purpose.

## Tool selection and MCP integration

- Deliver as an editable document by default. Use a document or slide connector only if the teacher asks and it is available.
- If the teacher shares a school template, fill it instead of imposing this one.

## Technical requirements

- Header: level, grade, area, title, date, duration, competency, purpose, criteria, evidence, instrument.
- Sequence table: moment, minutes, activity (teacher and learners), grouping, materials, check for understanding.
- The minutes column sums exactly to the duration.

## Inclusion, privacy and ethics

- Plan supports for the group without naming individual learners or their diagnoses in the document.
- Use contexts, names and examples that reflect the learners' communities and avoid stereotypes.
- Materials should be low-cost and available; do not assume devices or connectivity.

## Common mistakes

| Mistake | Correction |
|---|---|
| Purpose with "conocer" or "entender" | Use an observable verb tied to the criteria |
| Too much content for one session | Split across sessions or prioritize |
| No time left for the cierre | Reserve the cierre minutes before planning the desarrollo |
| Exit task that measures something else | Design it from the criteria, together with the purpose |

## Failure recovery

- The exit evidence shows most learners did not reach the purpose: plan a reteach with a different example and more guided practice.
- Time runs short in class: the teacher notes say which activity to cut, never the exit evidence.

## Quality assurance and acceptance criteria

- Purpose, criteria, evidence and activities are aligned and the minutes add up.
- There is modelling, guided practice and independent practice, and at least one concrete adaptation.

## Deliverables

Session or unit plan with sequence table, exit evidence and teacher notes.

## Related skills

`curriculum-alignment`, `formative-assessment`, `assessment-rubrics`, `accessible-materials-udl`, `instructional-presentations`, `teaching-quality-assurance`.

## References

- [Session template](references/session-template.md)
