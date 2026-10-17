# Literature retrieval, extraction, appraisal, and synthesis

## Contents

1. Frame the search
2. Retrieve and verify
   - One preliminary seven-field appraisal per new paper or dataset
3. Extract an evidence record
4. Appraise quality and relevance
5. Synthesise critically
6. Report access limitations
7. Cambridge-Leeds calibration set
8. Paper explanation and textbook-guided foundations

## 1. Frame the search

Translate the task into concepts, synonyms, exclusions, date limits, disciplines, and desired evidence types. Identify whether the question concerns mechanism, effectiveness, prediction, measurement, implementation, ethics, or theory.

Search in this order when available:

1. task-provided sources and connected institutional resources;
2. official standards, specifications, registries, and primary datasets;
3. scholarly databases and publisher pages;
4. institutional repositories and author manuscripts;
5. general web search for discovery only.

Search Cambridge and Leeds Computer Science outputs relevant to the method, then compare them with international primary evidence and leading venues. Do not force an institutional exemplar into an unrelated topic.

Record search date, database or site, query, filters, and selection reason for substantial reviews.

For systematic or otherwise reproducible searches, also record eligibility criteria and later changes, date, language and document-type limits, the deduplication method, and a per-record include, exclude or background disposition with reason.

## 2. Retrieve and verify

Use a preliminary pass to choose reading depth. Full text is preferred for substantive interpretation, but a shortlisting or teaching-screening pass is not a full methodological audit. Verify basic identity, version and access first; complete the following checks to the extent required before a source materially supports a research decision or formal citation:

- verify title, all authors, year, venue, volume or proceedings, pages or article number, DOI, version, and correction or retraction status;
- distinguish preprint, accepted manuscript, version of record, technical report, and thesis;
- match claims to the version actually read;
- follow citations back to the original source rather than citing a secondary paraphrase;
- use DOI or stable repository identifiers where available;
- cross-check important or surprising claims with independent evidence.

Do not use citation count as proof of quality. Consider field size, publication age, database coverage, negative citations, and whether later work supports or narrows the claim.

### Preliminary appraisal on first substantive reading of a paper or dataset

Follow the user's supplied Leeds-course worksheet dimensions once when beginning substantive reading of a new paper or dataset. Briefly inspect its identity, abstract or documentation, purpose and the accessible task-relevant evidence and limitations. For a dataset, use the original dataset record, version and documentation rather than inventing a paper-style peer-review status. State the access level and material actually inspected; label metadata-only assessments accordingly.

Show one compact table covering all seven fields. A two-column field/assessment layout is usually easier to read than seven wide columns. Include inspectable links or source locations for material assessments; use "not established from the inspected material" instead of inventing a reassuring rating.

| Field | What to establish in the preliminary pass |
|---|---|
| Original source / Full source reference | Verified title, authors, year, venue or host, version, and original DOI/URL; distinguish publisher record from the accessible manuscript. If no original link can be verified, say so. |
| Genre | Research paper, review, tutorial, opinion, documentation or other form; publication and peer-review status where verified. Match the evaluation to the genre. |
| Authority | Author expertise and relevant work, and the source's accountable publisher or institution, as verified. Reputation is context, not proof of correctness. |
| Objectivity | Purpose and intended audience; distinguish observations, interpretations and advocacy. Note visible funding, commercial interests or selective framing, without treating an undisclosed conflict as absent or a disclosed interest as proof of bias. |
| Timeliness | Publication/update/version date and whether the specific mechanism or finding remains useful. Old foundational work is not automatically obsolete, and a recent date does not establish reliability. |
| Evidence | What supports the claims: proof, data, experiment, comparison, references or opinion; visible strengths and limitations. Code/data access can aid verification but is not proof of validity. A skim cannot establish soundness or reproducibility. |
| Relevance | The user's question this can help answer, useful sections, necessary prerequisites and limits of transfer. Distinguish usefulness for learning from suitability as evidence for a research claim. |

Finish with a brief decision: deep-read, read selected sections, use as background, deprioritise, or insufficient information. Explain the decisive reason, what can be learnt and what remains unverified. Do not manufacture an aggregate score or dismiss a source as "junk" based only on prestige, age, genre or abstract quality. Negative results, tutorials and imperfect studies may still have clear learning or critical-analysis value.

When the article is useful and accessible, continue to relevant full-text reading and the first coherent teaching unit in the same task, without requiring renewed permission. If not, explain the concrete limitation and recommend a better reading route within the request. An explicit request to understand a weak paper still warrants a bounded explanation with caveats. Do not reconstruct an inaccessible paper's details from the abstract; separate general background from paper-specific claims.

This table is a provisional reading decision, not an endorsement. Reuse an existing appraisal for the same source/version across its subtopics and later explanations; do not repeat it for individual concepts or on every continuation. Report only consequential changes when deeper reading, a new version or a different use changes the assessment. Do not invent a prior appraisal, or impose the table on routine concept teaching, course slides, small code questions, textbook background lookups or every supporting citation. Preserve a source's appraisal in an existing reading record when useful for continuity; a separate document per question is not required.

## 3. Extract an evidence record

For deep research, formal evidence synthesis, citation or reproduction decisions, record the relevant fields below for sources that materially affect the result. Keep these notes in the detailed companion when useful; do not demand a complete dossier before the preliminary teaching screen or duplicate the whole record in chat.

| Field | Required content |
|---|---|
| Identity | Full verified bibliographic record and DOI or stable URL |
| Access | Full text, accepted manuscript, abstract only, or inaccessible |
| Research question | What the source asks |
| Design and sample | Method, setting, sample or dataset, comparison, duration |
| Variables and metrics | Operational definitions and measurement methods |
| Analysis | Statistical, computational, theoretical, or qualitative method |
| Main result | Effect size or central result with uncertainty where reported |
| Author conclusion | What the authors explicitly claim |
| Exact location | Page plus section, paragraph, figure, table, equation, appendix, or timestamp |
| Limitations | Author-stated and independently identified limitations |
| Current-task use | Which present claim or design choice it can support |
| Current-task non-use | What it cannot establish |
| Appraisal | Relevance, credibility, reproducibility, and transferability |

Use short paraphrases. Preserve direct quotations only when wording itself matters and keep them within copyright limits.

## 4. Appraise quality and relevance

Ask:

- Does the design identify the stated claim?
- Are the population, dataset, environment, and intervention sufficiently similar to the current task?
- Are outcomes direct, validated, or merely convenient proxies?
- Were controls, randomisation, masking, repeated runs, and exclusions suitable?
- Are assumptions checked and uncertainty reported?
- Is the analysis robust to reasonable alternatives?
- Are code, data, materials, and environment details available?
- Could selective reporting, p-hacking, leakage, benchmark overfitting, sponsorship, or conflicts explain the result?
- Does later evidence reproduce, contradict, or delimit the finding?

Separate methodological quality from relevance. A strong paper can be irrelevant; a directly relevant paper can still be weak.

## 5. Synthesise critically

Organise synthesis by question, mechanism, method, or disagreement rather than one paragraph per paper.

For each synthesis claim:

1. state the claim with calibrated confidence;
2. cite the strongest direct evidence;
3. identify convergence or disagreement;
4. explain plausible reasons for differences;
5. state transfer limits and remaining uncertainty;
6. connect the evidence to the current design or decision.

Use a claim-evidence matrix when several sources support overlapping claims. Avoid citation dumping. Do not write that research “proves” a broad claim when it only reports a context-bound result.

Bound any claimed evidence gap to the documented search scope; failure to retrieve evidence is not proof that no evidence exists. When the review informs a decision, identify the smallest feasible study, analysis or evidence-gathering step that could reduce the decision-relevant uncertainty.

## 6. Report access limitations

If the full text is unavailable:

- state that the conclusion is based on an abstract, metadata record, or secondary description;
- do not claim access to methods, limitations, or numerical details that were not visible;
- provide the stable source and explain what additional access would resolve;
- reduce confidence and avoid using the source as sole support for an important claim.

If a public PDF is an author manuscript, do not assume that pagination, copy-editing, or figures exactly match a printed edition. Anchor the accessible version and identify it.

## 7. Cambridge-Leeds calibration set

For a substantial new research topic, construct a small task-specific calibration set rather than relying on one permanent cross-disciplinary canon.

Discovery anchors:

- Cambridge Department of Computer Science and Technology research themes: https://www.cst.cam.ac.uk/research
- Cambridge institutional repository and DOI records: https://www.repository.cam.ac.uk/
- Leeds School of Computer Science research and innovation: https://eps.leeds.ac.uk/computing-research-innovation
- Leeds School of Computer Science publications search, selecting the relevant research group: https://eps.leeds.ac.uk/publications/

Select two to five Cambridge or Leeds peer-reviewed exemplars only when they are relevant. Verify the author's departmental affiliation at the time of publication and the version read. Score each candidate on:

- direct method and topic relevance;
- venue and peer-review status;
- transparency of research question, design, data, uncertainty, and limitations;
- reproducibility or artefact availability;
- later support, correction, or criticism;
- influence normalised for field and age rather than a fixed citation threshold;
- usefulness as a writing, figure, or reporting exemplar.

Use institution or author reputation to discover candidates, never to exempt a paper from critical appraisal. Compare each institutional exemplar with the controlling international standard and at least one independent primary source where the claim is important.

Record what each exemplar contributes to the current task: research framing, design, analysis, visualisation, writing, or reproducibility. Do not cite it merely to display a Cambridge or Leeds affiliation.

## 8. Paper explanation and textbook-guided foundations

For substantive paper explanation, organise the material around the user's question and the paper's mechanism and evidence. Use `textbook-adviser-and-memory.md` for Book1-grounded assessment of design suitability and possible improvements. If foundations need teaching, switch to guided reading of the relevant textbook section in its own order, using its figures, examples and derivations, then return to the paper. Do not impose a complete textbook lesson on every paper question or replace textbook study with an independently designed course. An explicit narrow question stays narrow. Do not repeat the source appraisal for those textbook explanations.

Whole-book adviser preparation follows the currently authorised book scope, not a historical plan to read both books. The adviser reference owns the current Book1 baseline, Book2 pause, fallback for uncovered models, and distinction between coverage, actual verification and learner progress.
