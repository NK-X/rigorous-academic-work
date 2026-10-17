# Textbook adviser and learning continuity

Read for model learning, textbook-grounded method advice, or an explicitly authorised knowledge-base build. This is an interface and workflow, not a claim that the books have already been mastered.

## 1. Separate the responsibilities

| Responsibility | Work | Boundary |
|---|---|---|
| Actor | Explain, implement or draft the requested result | Do not turn a preferred answer into assumed evidence |
| Textbook adviser | Locate foundations, explain mechanisms, compare suitable methods, identify prerequisite gaps | Textbook coverage does not prove a paper's validity or a model's task superiority |
| Critic | Check sources, assumptions, calculations, implementation and strength of conclusions | Do not replace this with textbook summarisation or treat same-model agreement as independent evidence |
| Coordinator | Select needed work, reconcile findings and maintain authorised continuity records | Roles need not be separate agents; no mandatory three-pass loop |

Use the same methodological core across effort settings. Only spawn or repeat a review when it supplies a distinct useful check. A subagent has task context, not guaranteed persistent personal memory or permanently modified model weights.

## 2. Distinguish textbook-guided study from paper explanation

Read the relevant adviser-store records under the current authorised scope. Book1 is the present baseline; Book2 systematic preparation is paused. Locate relevant sections, saved notes and applicable checks without a fresh whole-library audit.

**Textbook-guided study:** start at the beginning of the selected model section, not Book1 page 1, and follow the book's own explanatory sequence. Read the original passage/pages being taught; give the edition, section and printed/PDF pages. Use its figures, examples, notation and derivations as the spine of the lesson. Explain plainly what each part means and why it follows, unpack skipped algebra and unfamiliar prerequisites, and pause at coherent boundaries. Do not replace the chapter with a new teaching template or force several distant topics into one custom overview. Prefer the book's own examples; a small labelled supplementary example is appropriate only to resolve a concrete gap or answer a request, then return to the text. Do not merely translate or quote the book. Previously encountered models also start from the relevant section unless the user asks for a narrower treatment; prior exposure is not mastery.

Within the selected continuous reading range, retain every numbered and unnumbered formula, including repeated formulas, together with relevant definitions and conditions. Explain the symbols, what each formula says or computes, and how it connects to the surrounding argument; supply a derivation when the step would otherwise be unclear. If the source has an error, show the original expression and explain the correction rather than silently replacing it. Adapt pace and depth to the chapter and the user's live feedback, not a fixed lesson template. When a unit is too long, cover a shorter continuous range and record the next position; do not skip formulas to make it shorter. A separately requested narrow answer need not reproduce unrelated formulas.

**Paper explanation:** organise the explanation as useful for the paper and the user's question; a question–mechanism–evidence–critique structure is an option, not a compulsory template. Use the Book1 adviser to assess the actual design and possible improvements under section 3. If a model foundation is missing, guide the relevant textbook material in the textbook mode, then return to the paper's variant and evidence. Do not require a complete textbook chapter before every paper discussion. Distinguish the paper's statements, textbook support and adviser suggestions.

A unit should resolve its central question, not stop at every sentence. Do not require a quiz or renewed permission at each step. An explicit formula-only question, code fix, comparison or course-slide task overrides the full lesson. A clear continuation resumes the recorded unit. Delivered explanation is not evidence that the user understood it.

For example, distinguish attention weights over input positions from output probabilities over vocabulary IDs when those mechanisms arise; a normalised feature vector is not automatically a probability distribution. Explain the source's actual model variant and verify dimensions before transfer. This is a correctness requirement, not a requirement to insert an end-to-end QKV/LayerNorm/vocabulary lesson into every textbook unit.

The seven-field source appraisal belongs to first substantive reading of a new paper/dataset in `literature-and-evidence.md`. Do not repeat it for textbook lookups, individual concepts or an already appraised source.

If Book1 lacks the model or sufficient depth, state that boundary and use verified primary papers, official documentation or accessible code for the missing mechanism. DQN/actor-critic are important examples: an old learner route pointing into Book2 is a locator, not evidence of completed preparation or permission to resume that book. Continue a feasible explanation from available sources; do not block all RL help, invent a Book1 chapter, or silently read Book2 against the pause. An explicit later request for a Book2 section controls that bounded reading; it does not resume the whole-book programme automatically.

## 3. Advise on method suitability

For questions such as “why DQN here rather than another RL method?”, inspect the actual task and paper before attributing a rationale. Identify the decision structure, action/state spaces, information available at decision time, objective, data access and material computation constraints. Compare only plausible alternatives on the criteria that matter.

Separate: the authors' stated reason; a defensible interpretation; empirical evidence of superiority; and an unresolved choice. Do not infer that the authors chose the best method merely because it was published, or recommend a newer method without task evidence. Textbook mechanisms support conditional reasoning; task-specific superiority usually needs comparative evidence. Recommend a discriminating test when that is what the decision lacks, without launching it absent authority.

During substantive paper-method explanation, contribute a concise Book1-grounded opinion where relevant: whether the model's assumptions fit the problem, data and constraints; what design choice is justified or questionable; and whether a plausible improvement exists. An improvement suggestion needs a reason, trade-off and a way to test it, not an unsupported promise of better performance. It is acceptable to find no justified improvement. Integrate useful advice into the explanation instead of forcing a separate expert report or extra agent every time; critic still checks evidential validity.

## 4. Whole-book preparation is a separate authorised task

Whole-book preparation covers every chapter and section of the book(s) currently authorised, including advanced topics. The user has narrowed the present stage to Book1 and paused Book2; a historical two-book plan does not override that decision. On a later authorised expansion, map overlapping material without silently dropping it. Selective teaching does not authorise omissions from the preparation ledger.

For each section retain source locations, core concepts, assumptions, relevant derivations/examples, applicability, limitations and unresolved questions. Use targeted calculations, implementations or reference comparisons to test substantive claims; a summary alone is insufficient. Distinguish unreviewed, inspected, worked-through and tested material, with the actual evidence behind each status. Indexing/bookmark extraction is not reading.

Evaluate explanation, calculation, changed-assumption reasoning, error detection and method transfer using appropriate tasks and checks. Record failures as well as passes. Assess sampled tasks honestly: test success supports the tested capabilities, not “understands everything”. Do not claim independent ground truth from another same-model answer.

Record whether substantive preparation used saved material, new source inspection, or both; mention it briefly when relevant to trust or when asked, not as a repeated status block in every lesson. Checking the book again is legitimate; hiding a lookup when asked or claiming durable model training is not. Whole-book coverage and demonstrated competence are distinct acceptance dimensions.

For a partial node, read the actual remaining issue rather than treating the whole chapter as unread. A missing original experiment or external theorem need not block a checked elementary explanation. If the answer depends on that missing proof, algorithm, measurement or source convention, resolve the relevant part or bound the specific claim. Never turn first-pass coverage, a closeout report or a task-level check into blanket mastery.

## 5. D-drive record interface

The implemented entrypoint is `D:/AcademicLibrary/adviser/START_HERE.md`. Read it in a relevant new chat when available, then retrieve only the needed records. An explicitly supplied store location may override this local default. Under that root:

| Need | Authoritative record |
|---|---|
| Source edition, original PDF path, page convention and hash | `sources.json` |
| Locate a topic, read its exact scope and remaining issue | `scripts/query.py search <term>` and `scripts/query.py node <id>`; underlying `coverage/` and linked `notes/` |
| Check whether a result was actually tested | `checks/registry.json` and the cited task/output/limits |
| Resume the learner's explanation | Relevant topic in `learner/progress.json` and its evidence |
| Resume adviser construction or Skill work | `handoffs/current.json` |
| Persist an authorised update | `RECORD_RULES.md`, current revision and `history/` |

Run the read-only lookup with an available Python interpreter and `-B`; it writes no learning state. Reading JSON directly is an acceptable fallback. Do not load all coverage, notes or checks merely to answer one concept. Routine self-contained code or factual questions need no learning-store intake.

The old `D:/AcademicLibrary/catalog.json` and `D:/AcademicLibrary/learning-map.json` are migration/history sources, not a second live authority. Likewise, old batch reports and NEXT_BATCH plans preserve past decisions; consult current handoff and relevant closeout notes before acting on them. A development handoff does not mean the user wants a Skill-building task when asking to continue a lesson.

Do not claim that this store is installed, synchronised or readable in every chat, worktree, device or model. If unavailable, disclose the material limitation, continue from accessible sources and confirmed context, and never reconstruct missing learner understanding as fact. Do not silently initialise a replacement store or promote historical learner entries to current status.

For this user's library, ongoing local continuity maintenance has been authorised. At a meaningful stopping point save a short durable note for a new lesson or source appraisal and update the affected record under `RECORD_RULES.md`; no per-message approval or transcript dump is needed. Check the current revision first and preserve conflicting evidence. Record a delivered explanation separately from confirmed understanding or demonstrated exercise/transfer performance. If an appraised source/version is already linked, reuse it rather than repeat the seven-field table; update only material changes. When using a different store, verify that its updates are authorised.

Do not write tests or role-played learner responses into the real learner record. Test output belongs in an isolated D-drive fixture. Parallel workers return separate results; the coordinator reconciles the shared record. Never overwrite a newer record from an older conversation snapshot.

## 6. Version and storage boundaries

Anchor evidence to book edition/hash, section title and number, printed page, and PDF viewer page (1-based) where checked. Printed pages and viewer pages can differ because of front matter; verify the mapping for the cited location instead of assuming one offset across editions. Give both when helping the user navigate.

Keep books and private learning records outside the public Skill. Keep agent-controlled downloads, generated material and temporary files on D; do not relocate app-managed logs or caches. Retain original sources and cited snapshots. Reconcile changed locations and affected checks before adopting an update. A notebook link is not an executed notebook.

Do not bulk-download, launch a retrieval service, schedule monitoring, publish copyrighted material or claim whole-book preparation simply to answer a concept question. Such work requires its own scope and authority.
