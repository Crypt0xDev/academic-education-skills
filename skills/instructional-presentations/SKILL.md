---
name: instructional-presentations
description: Designs slides that teach - one idea per slide, assertion headlines backed by visual evidence, multimedia principles (coherence, signaling, segmenting, no redundant on-screen text), embedded questions, speaker notes with timing and accessibility. Use when a teacher needs slides for a class, a talk or review material.
license: MIT
metadata:
  author: Crypt0xDev
  version: 1.0.0
  layer: domain
---

# Instructional Presentations

## Purpose

Produce slides that support learning during a lesson instead of replacing the teacher's explanation, and that remain useful for review.

## Activation

- Slides for a lesson, seminar, workshop or teacher training session.
- Redesigning crowded, text-heavy slides.
- Review decks that learners will read on their own.

## Scope and exclusions

- In scope: storyline, slide design, visuals, interaction points, speaker notes, accessibility, live versus self-study versions.
- Out of scope: planning the lesson (`lesson-planning`), long reading documents (a text document is better than slides), graphic brand identity.

## Required inputs and default assumptions

| Input | Default assumption |
|---|---|
| Purpose, level and duration | From the lesson plan; ask if missing |
| Content or script | Built with the teacher from the lesson plan |
| Use | Projected live in a classroom with average lighting |
| Tool | Outline and slide text as Markdown; a slide file only if requested and available |

## Professional principles

- **The teacher explains, the slide shows**: narration carries the words, the slide carries the visual.
- **One idea per slide**, stated as a full-sentence headline (assertion-evidence).
- **Remove what does not teach**: decoration, unrelated images and duplicated text add load.
- **Build in thinking**: questions and tasks interrupt passive viewing.

## Decision framework

| Decision | Rule | Basis |
|---|---|---|
| Headline | A sentence that states the conclusion ("El agua se evapora más rápido con calor") | Assertion-evidence design (Alley) |
| Body | Visual evidence for the headline: diagram, photo, graph, worked example | Multimedia principle (Mayer) |
| On-screen text in live use | Keywords and labels only; do not project the paragraph you are saying | Redundancy and coherence principles |
| Signaling | Arrows, highlights and build-ups to direct attention | Signaling principle |
| Pacing | Break complex content into steps across slides | Segmenting principle |
| Interaction | A question, task or discussion every few minutes of exposition | Active learning; formative checks |
| Self-study version | Fuller text in the notes or a handout, not on the live slides | Different use, different design |

## Standards and frameworks

- Multimedia learning principles: Mayer, *Multimedia Learning* (3rd ed., 2021).
- Assertion-evidence slides: Alley, *The Craft of Scientific Presentations* (2nd ed., 2013).
- Accessibility: WCAG 2.2 contrast and structure through `accessible-materials-udl`.
- Principles, storyline template and checklist: [multimedia principles](references/multimedia-principles.md).

## Workflow

1. Write the storyline as a list of conclusions, in teaching order.
2. One slide per conclusion with an assertion headline.
3. Choose the visual evidence for each; remove decorative images.
4. Insert interaction points from the lesson plan (questions, practice, hinge questions).
5. Write speaker notes: what to say, what to ask, estimated minutes.
6. Check accessibility: real slide titles, contrast, alternative text, captions for embedded video.
7. Rehearse aloud at real speed; cut slides until the timing fits the lesson.

## Tool selection and MCP integration

- Default output is a slide-by-slide outline. Create a slide file (PowerPoint, Google Slides, Canva or Gamma) only if the teacher asks and the tool is available; discover it first.
- Keep the teacher's school template if they supply one.

## Technical requirements

- Each slide: title (assertion), visual description or content, alternative text, speaker notes, minutes.
- Total minutes in the notes fit the time assigned in the lesson plan.

## Inclusion, privacy and ethics

- No learner photos or names on slides without consent; use licensed or own images and cite sources.
- Examples and images represent learners' diversity without stereotypes.
- Slides for review are shared in an accessible format, not only as images.

## Common mistakes

| Mistake | Correction |
|---|---|
| Reading the slides aloud | Keep words for narration; show the visual |
| Topic-only titles ("Evaporación") | Write the conclusion as the headline |
| Too many slides for the time | Rehearse and cut; time comes from the lesson plan |
| Decorative images | Remove them or replace them with evidence |

## Failure recovery

- The teacher needs a self-study deck from live slides: move explanations into notes or a handout instead of filling the slides.
- No projector available: turn the deck into a printed one-page visual summary.

## Quality assurance and acceptance criteria

- Every slide has one idea with an assertion headline and visual evidence or a task.
- Notes cover the lesson time, and the accessibility checks pass.

## Deliverables

Slide outline or file, speaker notes with timing, and an accessibility check.

## Related skills

`lesson-planning`, `accessible-materials-udl`, `formative-assessment`, `teaching-quality-assurance`.

## References

- [Multimedia principles](references/multimedia-principles.md)
