# Claim evidence, review intensity, and workflow status

## Contents

1. Purpose
2. Stage-calibrated review intensity
3. Multidimensional work status
4. Claim-evidence ledger
5. Section-aware claim routing
6. Context-separated criticism
7. Completion and release gates

## 1. Purpose

Use this reference when a task spans more than one research stage, when several artifacts progress in parallel, when drafting a report or manuscript, when adjudicating claims, or when deciding whether work is complete. The aim is to apply enough scrutiny for the current decision without confusing engineering feasibility with scientific validity.

## 2. Stage-calibrated review intensity

Select the lowest level that safely supports the current decision. Escalate when the user moves to a stronger claim or when a severe issue invalidates the current stage.

| Level | Typical task | Mandatory focus | Usually defer |
|---|---|---|---|
| `L0 Orientation` | locate files, understand a brief, inspect an environment | source identity, scope, permissions, obvious blockers | full statistical or construct-validity audit |
| `L1 Deployment and smoke` | install dependencies, API smoke test, minimal training/render test | import/runtime correctness, deterministic checks, logging availability, resource feasibility | final seed count, full inferential plan, manuscript claims |
| `L2 Feasibility and pilot` | timed pilot, coefficient screening, instrumentation validation | measurement validity, runtime/storage estimate, major failure modes, pilot-only status, candidate decision rules | confirmatory conclusions and publication-ready inference |
| `L3 Formal protocol and experiment` | protocol freeze, formal runs, exclusions, planned analysis | estimand, experimental unit, controls, confounding, randomisation, seeds, stopping, missingness, reproducibility | rhetorical polishing that does not affect interpretation |
| `L4 Analysis and manuscript` | final analysis, report, paper, presentation | complete claim-evidence mapping, uncertainty, robustness, alternatives, citations, figure/table semantics, conclusion boundaries | none that could alter a submitted claim |

Ask only questions that can materially change the current-stage decision. Use available artifacts before asking. A smoke test passes when the bounded engineering contract passes; explicitly state that scientific validity remains unresolved rather than auditing every future detail.

## 3. Multidimensional work status

Do not assign one status to an entire changing project. Record a state vector for each named artifact or workstream:

```text
artifact
  stage: orientation | deployment | feasibility | pilot | formal | analysis | manuscript | release
  engineering: not_tested | failing | smoke_validated | reproducible
  scientific: not_applicable | unresolved | pilot_supported | protocol_frozen | formally_evaluated
  evidence: missing | partial | traceable | independently_verified
  release: draft | internal_review | revision_required | release_ready
  blockers: [identified unresolved items]
  next_gate: concrete required check or decision
```

States may move backwards when new evidence exposes a defect. Parallel workstreams may legitimately have different states. Examples:

- a local environment can be `smoke_validated` while the coefficient design is `scientifically: unresolved`;
- a retrospective figure package can be `release_ready` while prospective metrics remain `not_tested`;
- a manuscript can be `revision_required` even when its analysis code is reproducible.

Never infer scientific status from engineering status or publication polish.

## 4. Claim-evidence ledger

For every material claim, preserve at least:

```text
claim_id
exact_claim
claim_type
scope
source_or_observation
source_location_and_version
source_identity_or_hash
processing_or_calculation
result_or_effect_in_original_units
uncertainty_and_replication_unit
epistemic_status
plausible_alternative_or_falsifier
allowed_manuscript_sections
unresolved_issue
```

Use claim types such as observed result, derived result, literature fact, methodological fact, supported interpretation, causal claim, mechanism claim, exploratory hypothesis and recommendation. Record a file hash, commit, DOI, immutable version or other appropriate source identity in `source_identity_or_hash`; do not substitute a mutable filename alone. A source identity proves provenance, not the truth or construct validity of the claim. Name the processing script, notebook, query or manual calculation when one produced the result.

## 5. Section-aware claim routing

| Evidential status | Results | Discussion | Abstract or Conclusion |
|---|---|---|---|
| directly observed or reproducibly derived | report with method, unit and uncertainty | interpret within scope | summarise when central and traceable |
| supported inference | distinguish from observation | discuss with alternatives and limitations | include only when central, bounded and not stronger than the evidence |
| exploratory hypothesis or speculation | do not present as a result | permit when explicitly labelled and motivated | normally exclude |
| unresolved or unmeasured | report unavailability when material | include as limitation or open question | mention only when essential to prevent misunderstanding |
| contradicted by evidence | report the conflict | analyse possible reasons | exclude as a supported conclusion |
| unsupported or untraceable assertion | exclude as fact | do not disguise as interpretation; state the evidence gap instead | exclude |

Moving a statement to the Discussion does not lower its evidential obligations. Discussion permits interpretation and hypotheses, not fabricated facts or unsupported certainty.

## 6. Context-separated criticism

One skill can coordinate distinct roles; a second skill is not required.

1. The actor produces the artifact and records assumptions.
2. The method critic receives the raw inputs, controlling requirements and actor output, but not the expected defect list, intended fix or actor self-defence unless adjudication specifically requires them.
3. The verification critic recomputes checkable results and source mappings independently.
4. The revision gate records accepted, modified, rejected and unresolved findings.
5. A human decision gate remains for value-laden constructs, scientific priorities, ethics, permissions and choices not identifiable from evidence.

When independent agents are unavailable, simulate separation with a fresh pass that first reconstructs the problem from source artifacts. State that same-model criticism has correlated-error risk.

## 7. Completion and release gates

Use explicit scoped status language:

- `Engineering-validated`: named engineering checks pass; no scientific claim implied.
- `Pilot-supported`: pilot evidence supports a bounded design decision; not formal evidence.
- `Protocol-freeze-ready`: all material predeclared design blockers are closed and unresolved choices are explicit.
- `Formally evaluated`: planned runs and analysis are complete under the frozen protocol, including recorded deviations.
- `Release-ready`: a named artifact passes numerical, semantic, visual, provenance and formatting checks.
- `Scientifically unresolved`: evidence does not yet support the target scientific decision.

For a binary or paginated deliverable, `Release-ready` additionally requires successful opening in the target format, page- or slide-level rendering and visual inspection at the intended size, no unresolved draft artefacts or delivery defects, compliance with filename, layout, metadata, accessibility and submission constraints, and the presence of all promised package contents.

Before assigning a status, state:

1. the named artifact and scope;
2. the checks actually performed;
3. the evidence location;
4. unresolved blockers or residual risks;
5. the next gate, if the larger project continues.

Do not report a whole project as complete merely because one artifact is release-ready. Do not withhold a valid scoped engineering result merely because downstream research questions remain open.
