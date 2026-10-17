# Standards, evidence status, and task routing

## Contents

1. Standards precedence
2. Actual-versus-prescribed protocol
3. Evidence and source hierarchy
4. Epistemic labelling
5. Conflict reporting
6. Maintained authority anchors

## 1. Standards precedence

Evaluate every task on two separate axes:

- **Assessment compliance:** whether the work follows the brief, rubric, module guidance, word limit, format, and permitted-assistance rules.
- **Scientific validity:** whether the design, data, analysis, and inference support the conclusion.

Do not collapse the axes. A submission can be compliant but scientifically weak, or scientifically defensible but non-compliant.

Apply the following order:

1. Hard legal, ethical, safety, privacy, consent, licence, and platform constraints.
2. Explicit task brief, rubric, required format, and target venue rules.
3. Actual observations, apparatus, procedures, data, software, and contemporaneous records for factual reporting.
4. Method-specific international standards, official specifications, and authoritative reporting guidelines.
5. Direct primary evidence and original methods papers.
6. High-quality systematic reviews, meta-analyses, and established methodological research.
7. Cambridge and Leeds research-practice guidance and relevant high-quality Computer Science papers.
8. Other leading venues, institutions, and textbooks.
9. Preprints and secondary summaries, clearly marked and used only when appropriate.

Treat the brief as a floor. Apply stronger standards when compatible with hard constraints. Never let a university name, famous author, venue, or citation count substitute for methodological appraisal.

## 2. Actual-versus-prescribed protocol

When the manual, planned method, or assignment requirement differs from what occurred, create a deviation record before calculating or writing conclusions.

| Field | Required record |
|---|---|
| Prescribed | Manual or brief requirement, with exact location |
| Actual | Instrument, model, range, resolution, accuracy class, procedure, software, version, data, or environment actually used |
| Evidence | Photograph, lab note, file metadata, log, manual, calibration record, instructor instruction, or witness record |
| Reason | Equipment substitution, availability, fault, safety, instructor direction, mistake, or unknown |
| Scientific impact | Equivalence, changed measurement model, bias, uncertainty, confounding, or loss of validity |
| Assessment impact | Fully compliant, acceptable documented variation, probable penalty risk, or direct breach |
| Remedy | Recalculate, repeat, sensitivity analysis, clarify methods, request instructor decision, or limit the claim |

Classify the deviation:

- **A - equivalent or better:** document it and use the actual specification.
- **B - non-equivalent but scientifically usable:** adapt the model and quantify impact.
- **C - validity or compliance threat:** report before proceeding and propose repetition or redesign.
- **D - provenance irrecoverable:** do not fabricate; label the affected quantity as not reliably quantifiable and restrict the conclusion.

Rules:

- Reality controls factual claims; the brief controls assessment obligations.
- Never use specifications for the prescribed instrument when another instrument produced the measurement.
- For a digital instrument, record model, function, range, resolution, accuracy formula, environmental conditions, and calibration status where relevant.
- If a required actual detail is missing, first inspect the supplied photographs, manuals, logs or raw screenshots where accessible. Ask only for the unresolved detail needed for the current calculation or claim; do not require a complete instrument history for a general explanation or ask for evidence already provided.
- If recovery fails, use a justified conservative scenario range only when it is scientifically defensible and explicitly labelled; otherwise do not assign a numerical uncertainty.
- Distinguish a directly measured combination from a value calculated from component measurements. Their uncertainty models are different.
- Report both the course-compliant treatment and the research-grade treatment when the course requires a simplification.

## 3. Evidence and source hierarchy

Use institutional prestige and author reputation only as discovery priors. Appraise the actual work using:

- fit between question and design;
- data and sampling quality;
- construct validity and operationalisation;
- controls, comparators, and confounding;
- statistical and numerical validity;
- transparency and reproducibility;
- consistency with independent evidence;
- venue quality and review status;
- recency where methods or policies change;
- limitations, retractions, corrections, and conflicts of interest.

For Cambridge and Leeds exemplars, prefer papers that are directly relevant to the task and methodologically transparent. Do not set a universal citation-count threshold. Record why the paper is representative.

## 4. Epistemic labelling

Use these labels in analysis notes and reviews:

- `[FACT]`: directly supported; cite the source or observation.
- `[INFERENCE]`: derived; show the derivation and competing explanations.
- `[ASSUMPTION]`: not observed; explain necessity and test sensitivity.
- `[UNSUPPORTED]`: current evidence cannot justify the claim.

Remove labels from polished prose only after the logical status remains unambiguous. Retain them in audit appendices when they help verification.

## 5. Conflict reporting

When requirements conflict, report:

1. the two rules and their exact sources;
2. which is controlling and why;
3. the scientific consequence of following the controlling rule;
4. a compliant output;
5. an optional research-grade alternative, clearly separated.

Do not silently override a course rule. Do not silently weaken the method merely because the rubric omits a requirement.

## 6. Maintained authority anchors

These anchors were checked on 9 August 2026. Re-check live policies and standards when a task depends on their current wording.

- University of Cambridge, **Good Research Practice**: https://www.cam.ac.uk/research/integrity/resources/good-research-practice
- University of Cambridge Open Research, **Data reproducibility**: https://www.openresearch.cam.ac.uk/data/reproducibility
- University of Cambridge, **Research Data Management Policy Framework**: https://www.openresearch.cam.ac.uk/cambridge/policies-frameworks/rdm-policy-framework
- University of Leeds, **Research data management policy**: https://library.leeds.ac.uk/info/14062/research-data-management/68/research-data-management-policy/
- University of Leeds, **Research Ethics at Leeds**: https://secretariat.leeds.ac.uk/research-ethics/
- University of Leeds, **Academic Integrity and Assistance Policy**: https://secretariat.leeds.ac.uk/home/academic-regulations-and-taught-student-policies-and-procedures/academic-integrity-and-assistance-policy/
- BIPM/JCGM publications, including JCGM 100, JCGM 101, JCGM 200, and the 2026 nonlinearity amendment: https://www.bipm.org/en/committees/jc/jcgm/publications
- NIST Technical Note 1297: https://www.nist.gov/pml/nist-technical-note-1297
- NISTIR 6969, including GLP 9: https://nvlpubs.nist.gov/nistpubs/ir/2019/NIST.IR.6969-2019.pdf
- NeurIPS Paper Checklist: https://neurips.cc/public/guides/PaperChecklist
- AAAI reproducibility checklist: https://aaai.org/conference/aaai/aaai-26/reproducibility-checklist/

Use these as baselines, not as a closed bibliography. Search for the most applicable current standard or primary method source for each new domain.
