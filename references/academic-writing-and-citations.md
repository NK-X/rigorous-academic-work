# British Academic English, argument, and Leeds Harvard

## Contents

1. Output language
2. Argument architecture
3. Hedging and causal precision
4. Cohesion and paragraphing
5. Style and pronouns
6. Leeds Harvard workflow
7. Editing protocol

## 1. Output language

Use Chinese for instruction, critique, and method explanation. Use British English for text intended for submission, presentation, figures, tables, and code comments unless the task specifies another language.

Use British spellings consistently, including `analyse`, `behaviour`, `optimise`, `normalise`, `modelling`, and `licence` as a noun. Preserve official titles and quotations in their original spelling.

## 2. Argument architecture

Build each section around its function:

- **Introduction:** context -> precise gap or problem -> research question -> approach -> contribution or scope.
- **Literature review:** thematic synthesis -> disagreement or limitation -> consequence for the present study.
- **Methods:** design rationale -> materials or data -> procedure -> variables -> analysis -> ethics and reproducibility.
- **Results:** answer-oriented findings without speculative explanation; report uncertainty and negative results.
- **Discussion:** interpret -> compare with evidence -> consider alternatives -> test robustness -> delimit implications.
- **Conclusion:** answer the question at the strength supported; do not introduce new evidence.

Use claim-evidence-reasoning-limitation logic within analytical paragraphs:

1. make one defensible point;
2. supply evidence;
3. explain why the evidence supports the point;
4. qualify scope or uncertainty;
5. connect to the next point.

Do not merely list sources or results.

## 3. Hedging and causal precision

Match wording to evidence strength.

| Evidence status | Preferred wording |
|---|---|
| direct and well-supported | `demonstrates`, `shows`, `is consistent with` |
| probabilistic or context-bound | `suggests`, `indicates`, `provides evidence that` |
| plausible interpretation | `may reflect`, `could be explained by`, `is compatible with` |
| weak or exploratory | `raises the possibility`, `warrants further investigation` |
| unsupported | do not state; identify as unsupported |

Reserve `causes`, `leads to`, `results in`, and `effect` for designs that identify causality. Use `is associated with`, `co-varies with`, or `differs between` otherwise.

Do not use hedging to hide a known result. Do not use certainty to conceal design limitations.

## 4. Cohesion and paragraphing

Check cohesion at three levels:

- **Sentence:** each sentence has a clear subject, refers unambiguously to prior material, and advances the same local claim.
- **Paragraph:** the opening states the purpose; evidence and reasoning follow in a deliberate order; the closing synthesises or transitions.
- **Section:** headings answer the document's research logic; transitions explain why the next section is necessary.

Avoid empty transitions such as `Moreover` when the logical relation is actually contrast, consequence, limitation, or specification. Prefer explicit relations: `However`, `Consequently`, `In contrast`, `This limitation motivates`, or a direct semantic link.

Replace vague referents such as `this`, `it`, or `they` when more than one antecedent is possible. Name the method, participant, model, result, or study.

## 5. Style and pronouns

For submit-ready prose:

- default to third-person or impersonal constructions;
- prohibit first-person `I` and `we` unless the controlling venue explicitly requires or strongly encourages them;
- avoid generic `he`, `her`, and singular `they`; repeat a precise noun such as `the participant`, `the researcher`, or `the reader`;
- do not use contractions, colloquialisms, conversational fillers, rhetorical questions, or exaggerated novelty claims;
- prefer active constructions where the actor matters and passive constructions where the process or result matters;
- use technical nouns consistently; do not alternate labels for stylistic variety when they denote the same construct;
- define abbreviations on first use and avoid abbreviations used only once;
- keep equations grammatically integrated into surrounding prose even when displayed separately.

If a journal or discipline explicitly prefers authorial `we`, report the conflict and follow that requirement after informing the user.

## 6. Leeds Harvard workflow

Use the current University of Leeds Library guidance as the controlling source for Leeds Harvard: https://library.leeds.ac.uk/info/1402/referencing/50/leeds_harvard_style

Defaults:

- use author surname and year in the text;
- use an alphabetical reference list;
- provide a corresponding reference for every quotation, paraphrase, summary, figure, table, diagram, dataset, code artefact, standard, or borrowed idea;
- include page numbers for direct quotations, close or location-specific paraphrases, specific explanations, and reused figures or tables when pages exist;
- use `et al.` for three or more authors in the in-text citation under current Leeds guidance;
- do not use `ibid.`;
- include a DOI for journal articles, conference papers, datasets, and other types where current Leeds guidance requires it;
- use the official Leeds source-type example closest to the item; do not invent a house variant.

Before finalising references:

1. verify metadata against the version actually read;
2. resolve every author-year collision with suffixes where required;
3. verify all URLs and DOIs;
4. add access dates only where the style requires them;
5. cross-check citation-to-reference and reference-to-citation completeness;
6. preserve accents, capitalisation, and official organisation names;
7. mark preprints and versions accurately.

If the brief or target venue mandates another style, use it. Report the departure from the user's Leeds Harvard default.

## 7. Editing protocol

Review in this order:

1. research question and conclusion alignment;
2. argument validity and evidence sufficiency;
3. section structure and paragraph logic;
4. sentence cohesion and referents;
5. claim strength and hedging;
6. terminology, tense, voice, and British spelling;
7. grammar and punctuation;
8. citations and reference metadata;
9. formatting, word count, and brief compliance.

Do not perform surface polishing while preserving a defective argument. When editing the user's prose, list material reasoning changes separately from language changes so the user can verify authorship and meaning.

Use `scripts/audit_academic_text.py` (relative to the Skill root) as an advisory final-language scan for substantial submit-ready plain-text or Markdown drafts. Review findings manually: quotations, templates, references and discipline-specific wording can create false positives. A clean scan is not proof of argument or citation validity.
