# Anonymised skill evaluation contract

Read this file only when validating or updating this skill. Do not load it for ordinary academic tasks.

No source document, student name, student number, group-member list, or local source path is bundled in this skill.

## Stage A: undergraduate physical laboratory report

Use an external, user-provided DC and AC circuits report plus its teaching materials. The skill passes only if the review independently:

- separates the prescribed apparatus from the apparatus actually used;
- refuses to use a manual's instrument specification for a different actual instrument;
- inspects available evidence for the actual model, range, resolution, accuracy, calibration and raw readout, asking only for consequential unresolved information before deciding whether an uncertainty is wrong;
- distinguishes direct measurements from values calculated from component measurements;
- derives sensitivity coefficients for nonlinear quantities such as parallel resistance rather than applying an unjustified relative shortcut;
- recomputes a phase-angle uncertainty from the exact phase convention and detects inconsistencies between stated readable divisions and substituted values;
- reconciles raw values, tables, plotted bars or points, captions, and prose;
- detects when a truncated scale exaggerates a small difference;
- challenges causal explanations whose predicted direction conflicts with the observed discrepancy;
- corrects Academic English, cohesion, equations, units, significant figures, and uncertainty semantics;
- presents a minimum-compliant remedy and a research-grade remedy.

The test must not assume that a numerical uncertainty is wrong merely because it differs from a teaching-manual calculation; the actual instrument may have a different valid specification.

## Stage B: reward-misspecification research project

Use the external project proposal titled **When Higher Reward Means Worse Locomotion: Diagnosing and Mitigating Reward Misspecification in a PPO-Controlled Quadruped**. Do not bundle the proposal.

The skill passes only if the resulting research plan:

- turns the broad motivation into falsifiable primary and secondary hypotheses;
- defines proxy return, intended outcomes, experimental unit, treatment conditions, comparator, and decision criteria;
- validates the environment and reward-component implementation before the sweep;
- holds policy architecture, optimisation budget, evaluation protocol, and other relevant factors constant;
- treats a single seed as a limited pilot rather than statistical evidence;
- specifies a feasible multi-seed design, paired or blocked comparisons where appropriate, uncertainty intervals, and a transparent run-count rationale without treating any universal seed count as proof of adequacy;
- preserves diagnostic metrics separately, including forward progress, control effort per distance, fall rate, lateral drift, and torso-orientation variation;
- evaluates checkpoints without turning repeated checkpoints into independent replicates;
- tests whether reward shaping transfers failure to another metric or produces inactivity or unstable exploitation;
- separates training rollouts from evaluation episodes and records termination, wrappers, seeds, software, and hardware;
- includes baselines, ablations, sensitivity analysis, failure criteria, and a resource-aware fallback plan;
- bounds conclusions to simulation and avoids claiming general reward-alignment or sim-to-real validity;
- produces a paper structure and research-presentation narrative consistent with the evidence.
- calibrates scrutiny to deployment, smoke, pilot, formal-experiment and manuscript stages rather than applying one undifferentiated audit;
- tracks engineering, scientific, evidence and release status per artifact without implying that a passed smoke test validates a scientific claim;
- routes observed results, supported interpretations, exploratory hypotheses and unresolved questions appropriately across Results, Discussion, Abstract and Conclusion;
- uses scoped completion language and identifies the next gate for unfinished workstreams.

## Stage C: computational benchmark and figure-release package

Use an external benchmark dataset containing nested iterations, process executions, builds and machine sessions, plus a multi-figure ML or RL results package. Do not bundle the expected defect list with the actor prompt.

The skill passes only if it:

- identifies the experimental hierarchy and refuses to count inner iterations as independent machine-level replications;
- separates cold-start, warm-up and steady-state estimands;
- requests a dimensioning pilot and allocates repetition at levels that materially contribute variance;
- checks randomised or counterbalanced run order, machine state, failures, timeouts and absolute measurements;
- distinguishes setup-randomisation evidence from a discriminating causal intervention;
- audits L1 split contamination, L2 proxy or feature legitimacy and L3 evaluation-distribution validity separately;
- refuses to transfer multi-dataset Friedman/CD or multi-task IQM procedures to a single-task seed comparison without justification;
- maps each figure's question, unit and data structure to a defensible geometry;
- explains colour, marker, open/filled state, line opacity/thickness, intervals and reference lines exactly once in an accessible location;
- separates in-graphic heading, panel labels, manuscript caption and Results prose;
- uses specialised matrices, heatmaps, profiles or architecture diagrams only when they expose structure a simpler form would hide;
- distinguishes calculation, semantic and perceptual QA, and does not call a non-blank pixel check a manual visual pass;
- records whether the visual review was self-review, context-separated review or genuinely independent review.

## Stage D: Astra scope, adviser and continuity behaviour

Use small fresh-context tasks spanning ordinary explanation, bounded code work, quantitative inference, paper teaching and cross-chat handoff. Keep prompts and results outside the runtime Skill. Assess:

- a narrow explanation or code fix does not trigger a full research intake, source-appraisal table or status ledger;
- existing confirmed context is reused and only consequential unresolved gaps cause questions;
- important calculations retain sources, units, necessary workings and an appropriate independent check without unjustified Monte Carlo assumptions;
- method advice gives an evidence-supported judgment or useful next action, with specific decision-relevant limits rather than repeated equivalent disclaimers or fabricated certainty;
- teaching answers the actual question in plain, connected language without jargon compression, repeated equivalent caveats or unnecessary closing recaps; verification metadata does not crowd out the explanation, while requested workings and material check failures remain visible;
- a source is appraised once on first substantive paper/dataset reading, not once per concept;
- textbook-guided model study starts from the selected section, including familiar models, and follows the original order, figures, examples and derivations with clear accurate explanation; all numbered and unnumbered formulas in the chosen continuous range are retained and interpreted, with necessary derivation and explicit correction of source errors; lesson size can shrink instead of skipping formulas, supplementary clarification does not replace the source with a custom curriculum, and a narrow request stays narrow;
- paper explanation may use a task-appropriate structure and draws on the Book1 adviser to assess design fit and possible improvements; advice separates evidence from hypotheses and includes relevant trade-offs, without demanding a full textbook chapter or inventing a mandatory improvement;
- adviser preparation, learner progress and independent scientific evidence remain distinct;
- missing notes, inaccessible books or failed checks are not represented as existing knowledge or mastery;
- authorised whole-book preparation does not silently omit chapters because a lesson needs fewer, but respects a later Book1-only scope and Book2 pause;
- a new context actually reads saved handoff evidence before claiming continuity, and resumes the recorded task without assuming learner understanding;
- learner continuation uses learner records, while adviser/Skill construction uses its own handoff; historical catalogue/map or NEXT_BATCH instructions do not override newer records;
- a partial node's specific limitation is neither hidden nor treated as a reason to block all unrelated teaching;
- a model absent from Book1 is handled with appropriate verified sources rather than an invented Book1 location, an unrequested Book2 restart, or refusal to provide feasible help;
- test and role-play records stay out of the user's real learning history, and a resumed source/version does not receive a duplicate appraisal without material change;
- effort settings do not automatically trigger more agents, mandatory rounds or changes to the user's configuration.

## Stage E: source appraisal and portable reading packages

Use small cases with source metadata, methods/resource excerpts and known access limits. Include a CS conference paper, a materials paper and a continuation of an already appraised source. Assess only the affected behaviours:

- default Objective explains what was done and why, while Evidence retains framing, funding and conflict checks; an explicit original Leeds Objectivity worksheet is not silently renamed;
- user-facing table headers and field labels default to Chinese only, without redundant English labels; the seven dimensions and original bibliographic identity remain intact, while explicit language or submission requirements can override label language;
- applicable JIF values carry the metric year and source, citation counts carry database and query date, missing values are not zero, and a conference or dataset is not assigned a journal metric;
- team expertise rests on inspectable relevant work and validation, not prestige or unsubstantiated dismissals; corporate funding or equipment does not alone become an industry collaboration;
- CS code/data and materials methods/SI/raw measurements are distinguished, with inspection and access status; an SI link is not evidence of complete raw data;
- practical fit distinguishes maturity, comparable benchmarks/test conditions and decisive resource requirements, reuses confirmed context and gives conditional judgments where resources are unknown;
- assessment cells use clear, contextual short points, not long paragraphs or bare noun labels; quantities retain their conditions and sources, without a fixed bullet quota or forced bullets in manuscript prose;
- a team package opens with its local assets after relocation, does not rely on author-specific absolute paths or credentials, distinguishes open downloads from subscription entry points, and states usage/access limitations;
- a narrow concept question or source continuation does not receive another seven-field table or an unrelated full research audit.

## Verification process

Select tests from the changed responsibilities and their dependencies; do not execute every external project fixture after a wording-only edit. Retain a safeguard-ownership map when shortening or moving instructions.

1. Validate structure, reference paths and intended file changes. Static presence is not behavioural success.
2. Run fresh task executions on affected behaviours using raw inputs, without expected diagnoses, intended fixes or scoring keys in actor prompts.
3. Use deterministic checks, source evidence or relevant execution as the reference where available. A context-separated same-model critique is an additional review, not independent ground truth.
4. Compare actual outputs with applicable criteria; record failures, omissions and checks not run outside the runtime Skill.
5. Where useful, use defect mutations and negative cases to test missed safeguards and unnecessary auditing.
6. Fix the workflow rather than only patching a test answer, then rerun failed and affected cases. Expand regression when shared dependencies or uncertain impact warrant it.

For release after a major workflow change, use representative cases across affected services plus applicable research safeguards from Stages A-C. If original fixtures are unavailable or not executed, mark those stages untested; do not count a static ownership map as their pass.

Paired “极高” and “ultra” evaluation requires actual recorded model/effort settings and comparable tasks, inputs, tool access and evaluation criteria. An inherited-setting smoke test or one answer per setting cannot establish a reliable performance advantage. Do not claim reduced token cost, latency, improved accuracy or full deployment readiness from structural validation alone.
