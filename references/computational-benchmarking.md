# Computational and systems benchmarking

## Contents

1. Define the benchmark claim
2. Map the measurement hierarchy
3. Run a dimensioning pilot
4. Control order, warm-up and system state
5. Analyse and report performance
6. Detect measurement bias
7. Reproducible benchmark package
8. Evidence anchors and transfer limits

## 1. Define the benchmark claim

Name the system, workload population, input scale, hardware/software configuration, resource limit and performance outcome. Distinguish:

- performance on this machine and configuration;
- performance across repeated process executions;
- performance across compilations or builds;
- performance across machines or cloud placements;
- performance across a workload distribution;
- algorithmic complexity independent of one implementation.

Do not infer a broad algorithm claim from one implementation and one machine without an argument linking them.

Define correctness before speed. Apply identical correctness checks, timeouts, resource limits and failure handling to all methods. Retain failures and timeouts as outcomes.

## 2. Map the measurement hierarchy

Possible levels include:

`machine or placement -> day/session -> build or compilation -> process execution -> warmed iteration -> internal operation`

Identify where each source of variation enters. Repeating a low-level observation thousands of times does not replace independent observations at a higher variable level. Report the independent unit used for the claim.

Potential nuisance factors include:

- CPU model, core affinity, simultaneous multithreading and frequency scaling;
- thermal state and power policy;
- operating system, kernel, drivers and background load;
- compiler, flags, link order and binary layout;
- runtime, garbage collection, just-in-time compilation and caches;
- filesystem and network cache state;
- NUMA placement, accelerator selection and parallel scheduling;
- environment variables and library versions;
- workload order and data locality.

Do not list every possible factor indiscriminately. Select those plausible for the measured system and record the rest as scope limits.

## 3. Run a dimensioning pilot

Before the formal benchmark:

1. use run-sequence plots to inspect warm-up and drift;
2. examine lag plots or autocorrelation where serial dependence is plausible;
3. measure variance at candidate hierarchy levels;
4. estimate cost per observation at each level;
5. allocate repetitions to levels that materially contribute variation;
6. simulate expected interval width or decision stability;
7. freeze the formal allocation and stopping rule.

Pilot output is a design input, not a final performance claim. If the pilot reveals unstable thermal behaviour, compilation effects or bimodality, repair the protocol or model that structure rather than averaging it away.

## 4. Control order, warm-up and system state

- Randomise or counterbalance method and workload order when order effects are plausible.
- Use paired or blocked comparisons only when observations share a meaningful setup state.
- Define warm-up from measured stabilisation behaviour, not a habitual fixed count.
- Record whether cold-start or steady-state performance is the target; both may be relevant.
- Avoid concurrent work unless concurrency is part of the tested workload.
- Record and, where feasible, fix thread counts, affinity, power plan and device selection.
- Predeclare how interrupted, failed, timed-out or resource-exhausted runs are handled.

If a setup factor is known to perturb results but cannot be fixed, vary and randomise it. One setup with many repetitions can estimate precision conditional on that setup while remaining systematically biased.

## 5. Analyse and report performance

Report absolute measurements before ratios or percentage speed-ups. State the denominator for every ratio. For latency, inspect skew and tails; means alone may be insufficient. Report throughput and latency separately when queueing creates a trade-off.

Derive rate aggregation from total work and total cost when those quantities are available. A harmonic or geometric mean is not automatically correct: document whether workloads receive equal weight, which denominator has operational meaning and what population the summary represents. For parallel timing, state synchronisation and whether the reported cross-process value is a maximum, mean, median or another quantity.

Use an interval method suited to the hierarchy and distribution. Resample at the independent level, not individual inner iterations. A confidence interval estimates uncertainty in a population summary under a sampling model; it does not contain all future execution times.

Report:

- number of machines, builds, processes and measured iterations;
- warm-up policy and evidence;
- ordering, randomisation or blocking;
- central estimate, effect in original units and interval;
- failures, timeouts and excluded observations;
- workload coverage and important boundary cases;
- memory, energy, accuracy or quality separately when relevant;
- measurement overhead and timer resolution.

Do not report only the minimum or fastest run. Do not call a benchmark representative because it is large; diversity relative to the target workload matters more than count alone.

## 6. Detect measurement bias

Use two complementary strategies:

1. **Setup variation and randomisation:** sample plausible nuisance settings and compare the resulting performance distributions.
2. **Discriminating intervention:** change the proposed causal factor while holding competing explanations as stable as possible, then check the predicted change.

An intervention increases confidence in a mechanism but does not guarantee it. If the conclusion changes across reasonable setups, report setup sensitivity instead of selecting the favourable result.

Ask:

- could binary, memory or data layout explain the difference;
- did method order track thermal or cache state;
- does one workload or machine drive the aggregate;
- would the claim survive a different runtime or compiler;
- did profiling or instrumentation alter the measured behaviour.

## 7. Reproducible benchmark package

Preserve:

- raw measurements with hierarchy identifiers and timestamps;
- machine and software inventory;
- build commands, compiler flags and environment variables;
- workload/input hashes and generation procedures;
- benchmark runner and correctness checker;
- randomised order and seed record;
- analysis and figure scripts;
- failed-run and deviation logs;
- expected runtime, storage and tolerance for re-execution.

Label artifact states precisely: available, functional, reusable, results reproduced or results replicated. A locally passing runner is engineering evidence, not independent result validation.

## 8. Evidence anchors and transfer limits

- Kalibera and Jones (2013) motivates hierarchical variation, dimensioning runs and confidence intervals for managed-runtime benchmarking. The hierarchy must be reidentified for each system.
- Mytkowicz et al. (2009) demonstrates unpredictable measurement bias from apparently innocuous setup factors and proposes setup randomisation and causal interventions. Its exact compiler/runtime factors are examples, not a universal checklist.
- Hoefler and Belli (2015) supports reporting absolute baselines, benchmark omissions, nondeterminism, setup factors and parallel timing aggregation. Its concise rules about means and confidence-interval comparison still require estimand- and assumption-specific review.
- ACM artifact badges separate artifact availability and evaluation from independently validated results.
- ACM SIGSOFT Empirical Standards support method-specific expectations, acceptable deviations, antipatterns and invalid criticisms rather than one checklist for every computing study.

Use the source register retained with skill-development evidence for exact hashes, mirror disclosures and review scope.
