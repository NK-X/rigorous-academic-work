# Anonymised skill evaluation contract

Read this file only when validating or updating this skill. Do not load it for ordinary academic tasks.

No source document, student name, student number, group-member list, or local source path is bundled in this skill.

## Stage A: undergraduate physical laboratory report

Use an external, user-provided DC and AC circuits report plus its teaching materials. The skill passes only if the review independently:

- separates the prescribed apparatus from the apparatus actually used;
- refuses to use a manual's instrument specification for a different actual instrument;
- asks for recoverable model, range, resolution, accuracy, calibration, and raw-readout evidence before deciding whether an uncertainty is wrong;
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

## Verification process

1. Run an actor pass using the skill and raw external materials.
2. Run a method-critic pass without supplying the expected diagnoses above as a prompt.
3. Independently recompute key numerical results or simulations.
4. Compare the output with this contract.
5. Run mutation tests that insert one known defect at a time and negative tests that detect over-auditing of a bounded deployment or smoke task.
6. Revise the skill rather than merely patching the test answer.
7. Repeat all applicable stages after a material workflow change and retain criterion-level before/after scores outside the runtime skill.

Structural or static contract checks establish only that a safeguard is represented. Behavioural validation requires fresh task execution with raw artifacts and without leaking the expected diagnosis, intended fix or scoring key to the actor.
