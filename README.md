# Rigorous Academic Work

`rigorous-academic-work` is a research-grade Codex Skill for academic reasoning,
experimental design, literature appraisal, quantitative calculation, measurement
uncertainty, statistics, machine-learning and systems evaluation, scientific
visualisation, reproducibility, academic writing, citations, and research presentations.

The Skill uses progressive disclosure: the root `SKILL.md` establishes the core workflow
and routes each task to only the relevant files under `references/`. Deterministic helper
scripts provide advisory language checks, uncertainty propagation, and validation of
claim, figure, and slide registers.

## Core principles

- Separate established facts, supported inferences, assumptions, and unsupported claims.
- Preserve a traceable chain from source or observation to processing, result,
  interpretation, and bounded conclusion.
- Treat assignment briefs and venue requirements as hard constraints and minimum floors,
  while applying stronger methods when compatible.
- Report actual apparatus, software, procedures, and deviations rather than silently
  substituting prescribed conditions.
- Show auditable calculations, units, intermediate values, uncertainty treatment, and
  independent checks.
- Apply stage-calibrated scrutiny: a smoke test, pilot, formal experiment, and manuscript
  do not have the same evidence requirements.
- Never fabricate data, sources, citations, quotations, results, access, or completion
  status.

## Default conventions

- British Academic English for submission-ready prose.
- Leeds Harvard author-date citations unless a controlling brief or venue overrides it.
- GUM/JCGM and NIST principles for physical measurement uncertainty where applicable.
- Reproducible and leakage-aware evaluation for ML, RL, and computational experiments.
- Co-equal visualisation gates for data fidelity, semantic completeness, and perceptual
  clarity.

These are defaults, not universal rules. Legal, ethical, safety, privacy, licensing,
assignment, and venue requirements take precedence.

## Installation

Clone the repository into the Codex user Skill directory:

```powershell
git clone https://github.com/NK-X/rigorous-academic-work.git "$env:USERPROFILE\.agents\skills\rigorous-academic-work"
```

Start a new Codex task or restart Codex after installation. Invoke the Skill explicitly
with:

```text
$rigorous-academic-work
```

Codex may also invoke it implicitly for academic tasks when Skill discovery is enabled.

To update an existing clone:

```powershell
git -C "$env:USERPROFILE\.agents\skills\rigorous-academic-work" pull --ff-only
```

## Repository structure

```text
rigorous-academic-work/
  SKILL.md                 Core workflow and routing
  agents/openai.yaml       Codex interface metadata
  references/              Detailed task-specific standards and workflows
  scripts/                 Deterministic advisory and validation utilities
```

The scripts are supporting checks rather than substitutes for methodological judgement.
Review their assumptions and outputs before relying on them in academic work.

## Important boundaries

- This project supports research and learning; it does not replace subject-matter,
  statistical, ethical, legal, or supervisory review.
- Verify current policies, standards, journal instructions, and institutional rules when
  a task depends on their wording.
- Check whether AI assistance is permitted and whether disclosure is required.
- Do not use the Skill to conceal prohibited assistance or misrepresent authorship.
- External tools and plugins produce intermediate artefacts that still require academic
  verification.

## Institutional and source disclaimer

Cambridge and Leeds research practice, international measurement guidance, reporting
checklists, and the public Iris Series repositories are used as methodological calibration
anchors. Their names identify external sources only. This project is independent and is
not affiliated with, endorsed by, or an official publication of those institutions,
standards bodies, journals, authors, or repositories.

## Licence

Licensed under the [Apache License 2.0](LICENSE).
