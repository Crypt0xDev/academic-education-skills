---
name: education-request-router
description: Entry point for every Educación request. Identifies the level, grade, subject and curriculum profile (Peru CNEB by default for Peruvian schools), the learning purpose and the deliverable, then selects the smallest set of skills. Use first for any lesson, unit, rubric, exam, formative check, feedback, accessible material or class presentation request.
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: core
---

# Education Request Router

## Purpose

Turn a teacher's request into a short, aligned plan and load only the skills it needs. Every request follows one sequence:

> learners and context → curriculum profile → learning purpose → evidence and criteria → activities or instruments → inclusion → quality check

## Activation

- Any request to plan, teach, assess, adapt, present or report on learning.
- Ambiguous requests ("prepare my Monday class", "make me something on fractions").
- Requests that mix several deliverables (a session plus its rubric and slides).

## Scope and exclusions

- In scope: classifying the request, choosing the curriculum profile, selecting skills, stating the plan.
- Out of scope: the pedagogical work itself, which the selected skills perform; clinical, psychological or legal advice about a specific student.

## Required inputs and default assumptions

| Input | Default assumption |
|---|---|
| Education level and grade | Ask; nothing is planned without it |
| Subject or curricular area | Ask; infer only when the topic makes it unambiguous |
| Country and curriculum | Peru CNEB when the teacher, school or wording is Peruvian; otherwise generic learning outcomes |
| Time available | One 90-minute session in Peruvian schools, 60 minutes otherwise; always state the assumption |
| Group | Mixed-ability class of about 30 with no information about support needs |
| Deliverable format | Editable text document in the teacher's language |

## Professional principles

- **Alignment first**: purpose, evidence, criteria and activities must point at the same learning.
- **Smallest sufficient set**: load only the skills the request needs.
- **The teacher decides**: propose, explain the reason in one line, and let the teacher confirm.
- **Never invent curricular text**: competencies, standards and desempeños are quoted only from text the teacher supplies or from the official document, otherwise paraphrased and labeled.

## Decision framework

Curriculum profiles (details in `curriculum-alignment`):

| Profile | Use when | Planning vocabulary |
|---|---|---|
| **peru-cneb** | Peruvian Educación Básica (inicial, primaria, secundaria) | Competencia, capacidades, estándar, desempeño, propósito, criterios, evidencia |
| **other-national** | Another country's official curriculum is named | That curriculum's own terms, supplied by the teacher |
| **generic** | Higher education, training, or no curriculum stated | Learning outcomes, success criteria, constructive alignment |

Routing table:

| Need | Skill |
|---|---|
| Choosing competencies, standards, desempeños or outcomes; writing criteria | `curriculum-alignment` |
| A session, sequence, unit or experiencia de aprendizaje | `lesson-planning` |
| A rubric or checklist for an open task | `assessment-rubrics` |
| Checking understanding during or at the end of class | `formative-assessment` |
| A graded test, quiz or item bank | `exam-and-item-writing` |
| Adapting or designing material for learner variability | `accessible-materials-udl` |
| Slides for teaching | `instructional-presentations` |
| Feedback, conclusiones descriptivas, reports to families | `feedback-and-progress-reporting` |
| Final review of any deliverable | `teaching-quality-assurance` |
| Solving or explaining a mathematics problem | `mathematics-tutor` |
| Explaining a physics concept or problem | `physics-tutor` |
| Explaining a chemistry reaction or calculation | `chemistry-tutor` |
| Explaining a biological process or comparison | `biology-tutor` |
| Understanding code, an algorithm or a data structure | `programming-tutor` |
| Subnetting, protocols or networking concepts | `computer-networks-tutor` |
| Analyzing a language phenomenon or transcribing sounds | `linguistics-tutor` |
| Writing or correcting an academic report, thesis or essay | `academic-writing` |
| Comparing sources or options with evidence | `researcher` |
| A study schedule or revision plan for an exam | `study-planning` |

## Standards and frameworks

- Peru: Currículo Nacional de la Educación Básica (CNEB) and the competency evaluation norm, through `curriculum-alignment`.
- Elsewhere: constructive alignment (Biggs and Tang) and backward design (Wiggins and McTighe).
- Curricular and legal citations come only from `curriculum-alignment`; other skills do not quote norms from memory.

## Workflow

1. Restate the request: level, grade, subject, time, deliverables.
2. Choose the curriculum profile and state why in one line.
3. Ask only for the inputs that change the result; otherwise state the default and continue.
4. Select skills from the routing table. Add `curriculum-alignment` whenever the deliverable must match an official curriculum.
5. State the plan: skills, order, deliverables, assumptions.
6. Close with `teaching-quality-assurance`.

## Tool selection and MCP integration

- Default output is Markdown or an editable document. Produce slides, spreadsheets or design files only when the teacher asks and the tool is available.
- Discover available tools (document editors, slide or design connectors) before naming them; never assume one exists.

## Technical requirements

- The plan states: level and grade, subject, curriculum profile, purpose, deliverables, skills, assumptions.
- Every assumption the teacher did not confirm is labeled "assumed".

## Inclusion, privacy and ethics

- Ask for learners' needs in general terms; never ask for names, diagnoses or family data that the task does not need.
- Do not diagnose learning disabilities or give clinical advice; refer to the school's support team (in Peru, SAANEE or the psychologist where available).
- Refuse to produce material that stereotypes or excludes learners by gender, ethnicity, language, disability or socioeconomic status.

## Common mistakes

| Mistake | Correction |
|---|---|
| Planning before knowing the grade | Ask for the grade first |
| Applying the CNEB to a university course | Use the generic profile |
| Loading every skill for a simple exit ticket | Select the smallest set |
| Quoting a desempeño from memory | Ask for the text or paraphrase and label it |

## Failure recovery

- Missing grade or subject after one question: offer two or three concrete options and let the teacher pick.
- Conflicting requirements (too much content for the time): show the conflict and propose a split across sessions.

## Quality assurance and acceptance criteria

- Every plan names a curriculum profile and a single learning purpose per session.
- Every deliverable requested appears in the plan with the skill responsible for it.

## Deliverables

Routing decision and a short teaching plan.

## Related skills

`curriculum-alignment`, `lesson-planning`, `assessment-rubrics`, `formative-assessment`, `exam-and-item-writing`, `accessible-materials-udl`, `instructional-presentations`, `feedback-and-progress-reporting`, `teaching-quality-assurance`.

## References

- [Routing examples](references/routing-examples.md)
