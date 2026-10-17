# Tool and plugin routing

Read this file only when a task may benefit from a specialist plugin, connector, or artifact workflow. The academic skill owns the research method, evidential standard, and final judgement. External capabilities execute bounded operations; they do not replace methodological review.

## Core rules

- Use the least additional capability that can complete and verify the task.
- Do not require any plugin for the core academic workflow. If a useful capability is unavailable, continue with a defensible fallback where possible and state the resulting limitation.
- Do not install, enable, authenticate, or write through a plugin or connector without the authority required by the current task. When installation is needed, identify the exact capability and benefit before asking the user.
- Treat plugin output as an intermediate artefact, not self-validating evidence. Check its inputs, definitions, calculations, provenance, limitations, and correspondence with the underlying source.
- Preserve source locations, data provenance, parameters, software versions, and generated artefacts when they affect reproducibility.
- Avoid invoking several overlapping capabilities merely for breadth. Add an independent route only when it reduces a material error risk or supplies a distinct operation.

## Route by task

| Task need | Preferred capability when available | Required academic control |
|---|---|---|
| structured-data quality, analysis, reproducible notebooks, metric validation, or quantitative figures | Data Analytics workflows | define the estimand and units first; verify data quality, assumptions, calculations, uncertainty, and claim scope |
| spreadsheet creation, editing, formula inspection, or workbook validation | spreadsheet workflow | retain source data, audit formulas and units, and distinguish displayed rounding from stored precision |
| Word document production or revision | document workflow | preserve evidence and citation integrity; render and inspect the final pages before release |
| PDF extraction, creation, or layout inspection | PDF workflow | distinguish extracted text from visual evidence; inspect relevant rendered pages and report access limitations |
| research presentation creation or revision | presentation workflow | preserve the evidence chain, audience fit, readable graphics, accurate citations, and slide-level visual inspection |
| quantitative chart design or interactive exploration | visualisation workflow | apply the three co-equal figure gates: data fidelity, semantic completeness, and perceptual clarity |
| repository, pull request, issue, or version-history work | GitHub workflow | identify the exact revision, preserve provenance, and do not confuse repository availability with reproducibility |
| authorised vulnerability review of research code or infrastructure | Codex Security workflow | use only for owned or authorised code; distinguish candidate, validated, and remediated findings; do not treat a security scan as scientific validation |
| interactive inspection of a web interface or authenticated page | browser workflow | capture the exact page state and date; prefer primary sources and machine-readable retrieval where available |
| files held in an external service such as Google Drive, Notion, Box, or SharePoint | the matching connector | use only when the source actually resides there; preserve permissions, provenance, version, and exact source location |

## Coordination workflow

1. Identify the requested operation and its relevant constraints and checks before selecting a capability. Do not collect a full research brief for a routine lookup or small code task.
2. Select a specialist workflow only for a concrete operation it performs better or more reliably.
3. Give the specialist the smallest sufficient scope and the original artefacts needed for the operation.
4. Integrate the output and its inspectable verification evidence into the task's relevant checks. Independently check material calculations, mappings, citations, and visual or file-level release gates as needed; reuse applicable completed checks under `claim-evidence-and-workflow-status.md`, rather than restarting a full actor-critic loop after every specialist result. A plugin success message alone does not establish correctness.
5. Report which capability was used, what it established, what it could not establish, and any unresolved limitation when this matters to the conclusion or reproducibility.

## Invocation and continuity

- Do not ask the user to repeat a Skill or plugin name on every message in one continuous task.
- Re-evaluate routing when the task changes stage, source, repository, deliverable type, risk level, or requested operation.
- Treat each scan, external write, publication, or new data-source access as a bounded operation. A prior invocation does not authorise a new operation.
- In a new task, use implicit matching when the request is clear; an explicit Skill invocation requests the intended workflow but does not guarantee discovery, access or correct execution. Confirm availability and read the relevant instructions; disclose a material access failure instead of claiming the workflow ran.
