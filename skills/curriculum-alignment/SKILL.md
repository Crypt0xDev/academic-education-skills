---
name: curriculum-alignment
description: Aligns teaching and assessment to an official curriculum or to learning outcomes. Peru CNEB profile by default for Peruvian schools - competencias, capacidades, estándares, desempeños, enfoques transversales, propósito, criterios de evaluación, evidencias and the AD/A/B/C scale. Use whenever a plan, rubric, exam or report must match a curriculum, or when writing assessment criteria.
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: core
---

# Curriculum Alignment

## Purpose

Make every learning purpose, criterion, piece of evidence and activity trace back to the curriculum the teacher must follow, without inventing official text.

## Activation

- Choosing competencies, capacities, standards, desempeños or learning outcomes for a session, unit or assessment.
- Writing propósito de aprendizaje, criterios de evaluación or success criteria.
- Checking whether an existing plan or instrument is aligned.
- Any question about the CNEB, its evaluation scale or planning documents.

## Scope and exclusions

- In scope: curriculum profile, purpose, criteria, evidence, alignment matrix, Peru CNEB vocabulary and evaluation scale.
- Out of scope: the session sequence (`lesson-planning`), the instrument itself (`assessment-rubrics`, `exam-and-item-writing`), institutional documents such as the PEI or PCI.

## Required inputs and default assumptions

| Input | Default assumption |
|---|---|
| Country and curriculum | Peru CNEB for Peruvian Educación Básica; generic outcomes otherwise |
| Level, ciclo and grade | Ask; the ciclo is derived from the grade |
| Area and competency | Ask; propose the most likely competency for the topic and ask to confirm |
| Official text of the standard and desempeños | Ask the teacher to paste it; otherwise paraphrase and label "paraphrase, verify in the CNEB or the programa curricular" |
| Situación significativa | Propose one close to the learners' context and mark it as a proposal |

## Professional principles

- **Quote, don't recall**: official text is quoted only when supplied or checked; anything else is labeled as a paraphrase.
- **Criteria come from the standard and the desempeños**, adjusted to the task; they are not generic adjectives.
- **One purpose, one evidence**: each session states what learners will learn and what product or action will show it.
- **Competencies are developed across time**: a single session works part of a competency; the unit or experience covers it.

## Decision framework

Alignment chain (every link must hold):

| Link | Question | Fails when |
|---|---|---|
| Competency → standard | Is this the standard for the learners' ciclo? | The ciclo is wrong for the grade |
| Standard → desempeño | Is the desempeño for this grade? | A higher grade's desempeño is used |
| Desempeño → criteria | Can each criterion be observed in the evidence? | Criteria are vague ("does it well") |
| Criteria → evidence | Does the evidence let you judge every criterion? | Evidence is a worksheet that cannot show reasoning |
| Evidence → instrument | Does the instrument record the criteria? | The rubric measures other things |

CNEB ciclos in Educación Básica Regular:

| Ciclo | Level and grades |
|---|---|
| I | Inicial, 0 to 2 years |
| II | Inicial, 3 to 5 years |
| III | Primaria 1.º and 2.º |
| IV | Primaria 3.º and 4.º |
| V | Primaria 5.º and 6.º |
| VI | Secundaria 1.º and 2.º |
| VII | Secundaria 3.º, 4.º and 5.º |

## Standards and frameworks

- Peru: CNEB approved by RM N.° 281-2016-MINEDU. A curricular update process is under way (commission created by RM N.° 393-2026-MINEDU, until 31 December 2027); check the current status before stating that the 2016 curriculum still applies in full.
- Peru evaluation: RVM N.° 094-2020-MINEDU, modified by RVM N.° 048-2024-MINEDU. Levels AD (logro destacado), A (logro esperado), B (en proceso), C (en inicio).
- Generic: constructive alignment (Biggs and Tang); backward design (Wiggins and McTighe); revised Bloom taxonomy for verbs (Anderson and Krathwohl).
- Details and verification status: [Peru CNEB profile](references/peru-cneb-profile.md).

## Workflow

1. Confirm the profile, level, ciclo, grade and area.
2. Select the competency and, if the teacher wants, the capacities involved.
3. Locate the standard for the ciclo and the desempeños for the grade (quoted if supplied, otherwise paraphrased and labeled).
4. Write the propósito: what learners will learn, in learner-facing language.
5. Derive two to four criteria from the desempeños, each observable in the evidence.
6. Define the evidence (product or action) and the instrument that will record the criteria.
7. Add the relevant enfoque transversal with one concrete observable attitude or action.
8. Deliver the alignment matrix and hand over to the skill that builds the session or instrument.

## Tool selection and MCP integration

- Never browse or download curricular documents without the teacher's request; if a web tool is available and the teacher asks, prefer minedu.gob.pe and gob.pe sources.
- When the teacher supplies a PDF or text of the programa curricular, quote from it and cite the page.

## Technical requirements

- Alignment matrix columns: competency, capacities, standard (ciclo), desempeño (grade), criteria, evidence, instrument.
- Each criterion starts with an observable verb and names the content or condition ("Explica con un ejemplo…", "Representa con material concreto…").

## Inclusion, privacy and ethics

- Adapt the situación significativa to the learners' cultural and linguistic context (enfoque intercultural); avoid examples that exclude rural, Indigenous or low-income learners.
- Lowering the expected desempeño for a learner is a decision for the teacher and the support team, documented in the learner's plan; never make it silently.

## Common mistakes

| Mistake | Correction |
|---|---|
| Copying the competency name as the session purpose | Write what learners will do and learn in this session |
| Criteria such as "trabaja ordenadamente" | Derive criteria from the desempeño and make them observable |
| Using a desempeño from another grade | Check the grade before using it |
| Citing a numeric equivalence of AD/A/B/C from memory | Check the current evaluation norm first |

## Failure recovery

- The teacher cannot supply the official text: paraphrase, label it, and list exactly what to verify.
- The curriculum status is uncertain (update in progress): say so and plan with the version the school currently uses.

## Quality assurance and acceptance criteria

- Every criterion traces to a desempeño or outcome, and every one can be judged from the evidence.
- No official text appears as a quotation unless it was supplied or verified.

## Deliverables

Alignment matrix with propósito, criteria, evidence and instrument.

## Related skills

`education-request-router`, `lesson-planning`, `assessment-rubrics`, `exam-and-item-writing`, `feedback-and-progress-reporting`, `teaching-quality-assurance`.

## References

- [Peru CNEB profile](references/peru-cneb-profile.md)
