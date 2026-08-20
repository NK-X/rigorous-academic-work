# Research presentations

## Contents

1. Narrative
2. Slide construction
3. Evidence and citations
4. Short academic presentations
5. Delivery and questions
6. Verification

## 1. Narrative

Design the presentation around one research claim, not the manuscript's section order.

Use a defensible sequence:

`problem -> gap -> research question or hypothesis -> design -> decisive evidence -> interpretation -> limitations -> conclusion and next test`

State early what the audience should understand or decide. Allocate time according to evidential importance rather than giving every method and result equal space.

For a project proposal, emphasise significance, falsifiable hypothesis, operationalisation, controls, feasibility, risks, analysis plan, and the result pattern that would support or contradict the hypothesis.

For completed research, distinguish observed results from interpretation and future work. Do not present anticipated outcomes as collected evidence.

## 2. Slide construction

- Give each slide one message expressed as an assertion-style title when appropriate.
- Use diagrams, equations, tables, or plots only when they materially advance that message.
- Make text and graphics legible from the back of the room at the actual display size.
- Prefer progressive conceptual disclosure over dense paragraphs or decorative animation.
- Keep axes, units, uncertainty, `n`, legends, and conditions visible.
- Preserve consistent layout, typography, colour roles, and alignment.
- Use the visual standards in `visualisation-and-tables.md`.
- Put detailed derivations, sensitivity analyses, and secondary results in backup slides.

Do not paste screenshots of manuscript tables when a slide-specific figure can communicate the result more clearly.

Use a slide register for substantial decks. Each slide records: intended audience, one message, visible evidence, source or `project-generated` status, visual encodings, speaking time, and unresolved limitation. A title, reference or divider slide may have zero allocated speaking time; do not force the one-slide-per-minute heuristic onto non-speaking slides.

## 3. Evidence and citations

Use brief source labels on the slide and a full reference list or notes according to the brief. Cite borrowed figures, datasets, definitions, and claims. Do not invent or shrink citations until they are unreadable.

When space is limited, retain enough author, year, and persistent identifier information to trace the source, then provide the complete Leeds Harvard entry in the reference slides or handout unless another style controls.

## 4. Short academic presentations

For a three-to-seven-minute proposal or Workshop presentation:

1. reserve one message per spoken slide and approximately 45-65 seconds per message;
2. use a title page and reference page outside the spoken-slide count when the brief permits;
3. keep visible prose to short labels, phrases and questions; move the explanation into speaker notes;
4. introduce technical terms through a concrete system diagram before abbreviations or equations;
5. distinguish `expected pattern` from `observed result` in both wording and visual treatment;
6. end with two or three questions that require genuine supervisory judgement rather than facts already recoverable from the proposal;
7. rehearse at the user's intended slower pace and retain a shorter recovery script.

For first-year audiences, simplify the language rather than the scientific boundary. Define the agent, environment, reward and diagnostic in ordinary words, but do not call a proxy reward `true performance`, imply that simulation proves real-world safety, or present an anticipated curve as collected evidence.

Apply the venue checklist before generic design advice. A common undergraduate Workshop gate is: no long paragraphs, no long sentences, four or five visible points at most, minimum 18-point body text, one light background, restrained colour, traceable image citations and a final reference slide.

## 5. Delivery and questions

Prepare:

- a timed script or speaker notes using British English;
- transitions that explain the logic between slides;
- a concise verbal definition of each specialised term;
- a clear statement of limitations and what remains unknown;
- anticipated methodological, statistical, ethical, and feasibility questions;
- backup calculations and alternative analyses.

Do not read slides verbatim. Do not answer beyond the evidence. When uncertain, separate what is known, inferred, assumed, and not yet established.

## 6. Verification

Before delivery:

1. render every slide and inspect for clipping, overlap, contrast, and unreadable labels;
2. verify every value against the analysis source;
3. check that animations and media work in the delivery environment;
4. rehearse within the time limit, including transitions;
5. test a shorter recovery version for time loss;
6. confirm citation, disclosure, and authorship requirements;
7. confirm that the conclusion answers the opening research question.

Also run `scripts/validate_slide_register.py` when a slide register is available. Its pass checks structural completeness only; it cannot establish audience comprehension, factual correctness or visual quality.

Poster design is outside this skill's current default scope unless the user explicitly requests it.
