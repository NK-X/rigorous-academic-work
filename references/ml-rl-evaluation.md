# Machine-learning and reinforcement-learning evaluation

## Contents

1. Start from the estimand
2. Separate units and randomness
3. Design run counts
4. Select summaries and intervals
5. Evaluate reinforcement learning
6. Compare reward definitions
7. Prevent selection and reporting bias
8. Minimum auditable record
9. Evidence anchors and transfer limits

## 1. Start from the estimand

Do not begin by choosing a popular metric or significance test. Write the target quantity and population first.

Examples:

- expected final-policy performance across independently trained policies under a stated seed-generating process;
- probability that condition A outperforms B for a new training seed;
- distribution of failures across evaluation episodes for one trained policy;
- average performance across a specified suite of independent tasks;
- time-integrated online return over a fixed interaction budget;
- final checkpoint performance after a prespecified training budget.

State whether the claim is about one implementation, one task, a task distribution, one hardware/software stack or a wider algorithm family. A result from Ant-v5 alone does not establish continuous-control generality. A fixed set of seeds estimates performance conditional on that design; it does not make the algorithm deterministic or guarantee performance on new seeds.

## 2. Separate units and randomness

Map the hierarchy before analysis:

`task or environment -> condition -> independent training run -> checkpoint -> evaluation episode -> timestep`

The independent training run is usually the replication unit for claims about training stochasticity. Checkpoints are repeated measurements from the same evolving policy. Evaluation episodes are nested observations from one trained policy. Timesteps are serially dependent. Do not inflate `n` by treating a lower level as independent.

Record distinct randomness sources where applicable:

- data split and sampling;
- preprocessing or augmentation;
- parameter initialisation and minibatch order;
- environment initial state and transition stochasticity;
- exploration noise;
- hyperparameter search;
- implementation and library behaviour;
- hardware or parallel scheduling nondeterminism.

Use the same seed identifiers across conditions only when this is a meaningful block and the paired mechanism is preserved. Report the paired design. Pairing may reduce variance but does not eliminate run-to-run variability or prove generalisation to other seeds.

## 3. Design run counts

There is no universal adequate seed count. Determine the count from:

1. the independent unit and pairing or hierarchy;
2. pilot-estimated variability and skewness;
3. the smallest decision-relevant difference;
4. desired interval precision or decision error;
5. the prevalence and severity of rare failures;
6. compute and storage cost;
7. the planned statistic and its attainable resolution.

Use a staged design:

- **Smoke:** one very short deterministic or seeded run can establish API and logging functionality only.
- **Pilot:** a small number of representative runs estimates runtime, variance sources and obvious failure modes. It does not establish robustness.
- **Dimensioning:** simulate or resample from pilot distributions to examine interval width, decision stability and failure-detection probability across candidate run counts.
- **Formal:** freeze count, seeds or seed-generation procedure, exclusions, horizon, checkpoints and stopping rule before inspecting the formal outcome.

For a rare failure with per-run probability `p`, the probability of observing at least one failure in `n` independent runs is `1 - (1 - p)^n`. Use this only as a transparent planning calculation, not as proof that the assumed `p` is correct.

With very small `n`, show every independent run and paired effect. Exact randomisation or sign-flip tests may have coarse resolution; bootstrap intervals may have poor coverage. Do not conceal these limits behind a large number of resamples.

## 4. Select summaries and intervals

Choose the summary from the estimand and distribution, not from which method produces the smallest uncertainty.

| Structure and question | Useful summaries | Required cautions |
|---|---|---|
| one task, independent training runs | all run values; mean or median; paired effects; interval if justified | three to five runs rarely support stable tail or interval claims |
| multiple independent benchmark tasks | per-task distributions; performance profile; suite aggregate such as mean, median or IQM | define task weighting and normalisation; preserve per-task results |
| rare catastrophic failures | failure probability, severity and all-run/tail display | IQM or trimmed summaries can remove the event of interest |
| learning dynamics | all seed curves plus a clearly defined cross-run summary | checkpoints are not independent; smoothing and alignment must be disclosed |
| paired conditions | within-pair differences and leave-one-pair-out sensitivity | pairing must be genuine; exact tests may be coarse at small `n` |

Distinguish:

- **confidence interval:** uncertainty about a population parameter such as a mean;
- **prediction or tolerance interval:** variability expected for future individual runs or a stated population fraction;
- **standard deviation:** observed spread of the sampled runs;
- **standard error:** estimated uncertainty of the sample mean, not run variability.

Do not call a shaded band a confidence interval unless its construction and sampling unit are stated. Report the resampling level, number of resamples, interval method and assumptions. When a benchmark comprises multiple tasks, stratified resampling may preserve task structure. Do not treat reward conditions from one environment as independent tasks merely to unlock suite-level methods.

## 5. Evaluate reinforcement learning

Specify whether evaluation concerns online learning or final-policy optimisation. For final-policy evaluation:

- load a prespecified checkpoint;
- hold policy parameters fixed;
- separate evaluation episodes from training rollouts;
- state deterministic or stochastic action selection;
- state initial-state sampling and environment seeds;
- run the complete prespecified horizon unless termination rules apply;
- distinguish termination from time-limit truncation;
- aggregate episodes within policy before comparing independently trained policies.

Report at least:

- optimisation return and signed reward components;
- external task-progress or success metrics;
- safety and failure counts or rates;
- efficiency or resource-use diagnostics with physically honest names;
- episode length and termination categories;
- checkpoints or learning curves when dynamics are part of the question;
- videos or trajectories as qualitative diagnostics, not replacements for quantitative evaluation.

Prespecify whether the target is early learning, final-budget performance, best validated checkpoint or stable late performance. Selecting the best observed checkpoint on the same formal evaluation data creates selection bias. Episode cutoffs can alter both mean and variance; do not use an aggressive cutoff merely to reduce compute.

## 6. Compare reward definitions

Returns from different reward functions are not automatically commensurable. For reward-misspecification studies, keep four layers separate:

1. **training objective:** the reward actually supplied to the optimiser;
2. **reward decomposition:** signed contributions under that condition;
3. **common rescore:** a fixed numerical rescoring of realised trajectories under one disclosed formula;
4. **external diagnostics:** separately defined outcomes not used by the optimiser.

A common rescore enables a consistent numerical comparison but is not automatically `true performance`, an aligned reward or validated utility. External diagnostics may still be incomplete proxies. State which metrics were unavailable and do not reconstruct step-level constructs from insufficient aggregate logs.

Evidence consistent with proxy divergence is not by itself proof of intentional reward hacking. Use language such as `proxy-diagnostic divergence under the tested conditions` unless the behavioural mechanism and intended construct have been separately validated.

For shaping conditions, inspect whether apparent improvement is displaced into another outcome: inactivity, shorter episodes, boundary exploitation, instability, lateral drift, action saturation or changed termination. A shaping rule that changes the optimal policy cannot claim policy-invariance merely because it is called shaping.

## 7. Prevent selection and reporting bias

Before formal runs, freeze:

- primary and diagnostic metrics;
- checkpoint set and horizon;
- seed list or generation procedure;
- tuning budget and selection criterion;
- exclusions, reruns and failure handling;
- condition matrix and comparator meaning;
- statistical summaries and uncertainty method;
- stopping rule.

Retain failed, timed-out and divergent runs. Never replace a failed formal seed without applying a predeclared rule to all conditions. Do not report only top runs or only environments where the preferred method wins. Tuning a new method more intensively than baselines invalidates a simple algorithmic comparison unless tuning budget is itself part of the estimand.

Run at least one bounded adversarial check at pilot, formal-analysis and manuscript stages:

- what observed result would contradict the preferred explanation;
- whether one run, metric, task or post-hoc choice drives the conclusion;
- what alternative explanation is also consistent with the data.

Do not impose this full review on a deployment smoke test.

## 8. Minimum auditable record

Preserve:

- environment/task and wrapper versions;
- complete reward and termination definitions;
- architecture, optimiser and hyperparameters;
- training and evaluation seeds;
- training budget, checkpoints and wall-clock runtime;
- hardware, software, thread and device settings;
- raw episode rows and policy-level summaries;
- config and code commit hashes;
- model checkpoints needed for verification;
- exclusion, failure and deviation registers;
- scripts from raw records to tables and figures.

Artifact functionality, result reproduction and scientific validity are separate states. A testable package can faithfully reproduce an invalid construct; a valid analysis can still lack independent reproduction.

## 9. Evidence anchors and transfer limits

- Henderson et al. (2018) documents sensitivity to seeds, environments, hyperparameters, codebases and metric choices in continuous-control policy-gradient experiments. Its use of five trials is not a universal adequacy threshold.
- Agarwal et al. (2021) supports stratified bootstrap intervals, performance profiles and robust aggregates for multi-task deep-RL benchmarks. Those suite-level methods need separate justification for a single environment.
- Patterson et al. (2024) distinguishes run distributions from uncertainty about means, warns that few runs can miss rare failures, and ties horizon and cutoffs to the question. Its examples inform design rather than fixing one run count.
- Bouthillier et al. (2021) supports explicit accounting for multiple variance sources. Their proposed probability threshold is empirical, not universal.

Use the source register retained with skill-development evidence for exact hashes, locations and review scope.
