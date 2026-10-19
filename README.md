# Rigorous Academic Work

`rigorous-academic-work` supports Computer Science learning, coding and research,
especially AI and machine learning. It also covers academic writing, literature
appraisal, quantitative analysis, uncertainty, scientific figures, and evidence-based
searches for researchers and postgraduate opportunities.

This Astra-adapted edition favours direct explanations and checks that can change the
answer. It does not impose a full research audit on a small explanation or code fix,
choose a model or reasoning-effort setting, or claim measured superiority over other
configurations. The invocation name remains `$rigorous-academic-work`.

The Skill uses progressive disclosure: the root `SKILL.md` establishes the core guidance
and routes each task to only the relevant files under `references/`. Deterministic helper
scripts provide advisory language checks, uncertainty propagation, and validation of
claim, figure, and slide registers.

## Learning and continuity

- Explain in clear Chinese by default, retaining necessary technical terms and reasoning.
  Prefer short, meaningful bullets for parallel assessments, especially inside tables;
  reserve paragraphs for connected reasoning rather than repeating long text blocks.
- For textbook study, follow the original section, figures and examples. Retain every
  formula in the selected continuous range, explain its meaning, and derive steps when
  needed. Shorten a lesson by selecting fewer pages, not by skipping formulas.
- For a new paper or dataset, provide one preliminary source-appraisal table covering
  the original source, Genre, Authority, Objective, Timeliness, Evidence and Relevance.
  Objective states what the work does and why; objectivity checks remain under Evidence.
  Display field labels in Chinese only by default: 原文来源、文献类型、学术背景与影响力、
  研究目的与工作、时效性、证据与局限、与当前任务的相关性. Preserve original source titles;
  an explicit language request or required submission template can override label language.
  Explicit assignments using the original Leeds Objectivity field retain that distinction.
  Include traceable venue/team information, relevant reproduction resources and practical
  fit at a depth appropriate to the task. Team reading packages must be portable.
  Do not repeat the table for each concept or continuation.
- In paper discussion, a textbook adviser can assess method suitability and possible
  improvements. Actor, adviser and critic are responsibilities, not three mandatory agents.
- Use authorised external records for continuity; an explanation delivered by an assistant
  is not evidence that the learner has understood it.

The maintainer's current local baseline is Murphy's *Probabilistic Machine Learning:
An Introduction* (Book1); Book2 preparation is paused. Books, source extracts, preparation
notes, learning history and evaluation fixtures are **not included in this repository**.
The optional local entrypoint is `D:/AcademicLibrary/adviser/START_HERE.md`; an explicitly
provided store can override it. Other users need their own authorised sources and records.
Without that store, the Skill must disclose the missing continuity and use available
sources; installation does not supply a pre-trained textbook expert or a personal memory.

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

For a D-drive installation on Windows, clone the repository on D and create one user-level
directory junction. These commands are for a new installation; do not overwrite an existing
Skill folder or junction without checking its target and preserving needed work:

```powershell
git clone https://github.com/NK-X/rigorous-academic-work.git D:\CodexSkills\rigorous-academic-work
New-Item -ItemType Directory -Path "$env:USERPROFILE\.agents\skills" -Force
New-Item -ItemType Junction -Path "$env:USERPROFILE\.agents\skills\rigorous-academic-work" -Target D:\CodexSkills\rigorous-academic-work
```

Codex detects Skill changes automatically; if the update does not appear, restart Codex.
An existing conversation may still contain earlier instructions. Invoke the Skill explicitly
with:

```text
$rigorous-academic-work
```

Codex may also invoke it implicitly for matching tasks; automatic matching is not a promise
that every message loads the Skill. See the [official Skill documentation](https://learn.chatgpt.com/docs/build-skills).

To update an existing clone:

```powershell
git -C D:\CodexSkills\rigorous-academic-work pull --ff-only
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

The former public edition remains recoverable in Git history at commit
`4662c2c32e0c000dbdacf5766d66b7ad4138ee40`. Updating this repository preserves that history;
it does not require a force push. Keep local backups outside active Skill discovery roots
to avoid competing versions with the same name.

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
