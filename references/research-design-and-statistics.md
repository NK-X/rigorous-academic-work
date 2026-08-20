# Research design, statistics, computational experiments, and benchmarks

## Contents

1. Circular scientific method
2. Claim-design alignment
3. Experimental design
4. Statistical analysis
5. Machine learning and reinforcement learning
6. Algorithms and systems benchmarks
7. Interpretation and stopping rules

## 1. Circular scientific method

Treat research as an iterative cycle:

`observation or problem -> research question -> theory -> falsifiable hypothesis -> operationalisation -> design -> data -> analysis -> interpretation -> revised question or theory`

At every transition, ask what assumption was introduced and what observation could show the current explanation to be wrong.

Write the primary research question before choosing metrics. Define:

- target population, environment, or system;
- intervention, exposure, algorithm, or parameter;
- comparator or counterfactual;
- outcome or estimand;
- timeframe and evaluation unit;
- scope of the intended conclusion.

Distinguish exploratory, confirmatory, descriptive, predictive, mechanistic, and causal aims. Do not use confirmatory language for an exploratory analysis without clear qualification.

## 2. Claim-design alignment

Use the weakest claim that the design can identify.

| Intended claim | Minimum design features |
|---|---|
| description | representative measurement and transparent uncertainty |
| association | suitable comparison, confounder analysis, and temporal clarity |
| prediction | leakage-free validation on unseen data and calibration or error analysis |
| causal effect | defensible intervention or identification strategy, controls, and assumptions |
| mechanism | discriminating predictions and measures that separate alternatives |
| equivalence or non-inferiority | prespecified margin and suitable interval-based analysis |
| absence of meaningful effect | precision sufficient to exclude a meaningful range |

Define constructs before proxies. Explain why each operational measure represents the construct and where it may fail. Keep external or diagnostic metrics disaggregated when collapsing them into a scalar would hide trade-offs.

## 3. Experimental design

Specify:

- independent, dependent, controlled, nuisance, and derived variables;
- treatment and control conditions;
- experimental unit and unit of analysis;
- randomisation, counterbalancing, blocking, and masking where applicable;
- inclusion, exclusion, failure, missing-data, and outlier rules before inspection where feasible;
- repeats, technical replicates, biological or independent replicates, and their distinct roles;
- sample-size or run-count rationale;
- instrument calibration, range, resolution, accuracy, and environmental conditions;
- pilot tests and manipulation checks;
- primary outcome and secondary or exploratory outcomes;
- planned robustness and sensitivity analyses;
- stopping rule and resource constraints.

Avoid pseudoreplication. Do not treat repeated readings from one experimental unit as independent units. Avoid changing several factors when the stated aim is to isolate one factor unless a factorial design and interaction analysis are planned.

Use negative and positive controls when they test different failure modes. Prefer a baseline that represents current practice, not a deliberately weak comparator.

## 4. Statistical analysis

Choose analysis from the hypothesis, design, measurement scale, dependency structure, and error process.

Before inference:

1. visualise raw or appropriately summarised data;
2. check data quality, missingness, exclusions, and unit consistency;
3. examine dependence, distribution, variance, linearity, and model assumptions relevant to the selected method;
4. decide whether transformations, robust methods, hierarchical models, non-parametric methods, or resampling are more appropriate;
5. preserve a record of all deviations from the planned analysis.

Report:

- sample size at every stage and the experimental unit;
- descriptive statistics suited to the distribution;
- effect size in original units where possible;
- uncertainty interval with its method and confidence or credibility level;
- exact p-value when relevant, not `p = 0.000`;
- test statistic, degrees of freedom, assumptions, and multiple-comparison treatment;
- practical significance and decision relevance;
- sensitivity to reasonable modelling, exclusion, and missing-data choices.

Do not infer that a non-significant result shows no effect. Do not treat p-values as the probability that the null hypothesis is true. Do not choose tests by normality testing alone. For small samples, emphasise design, raw data, effect ranges, and uncertainty rather than ritual testing.

For equivalence or non-inferiority, prespecify a scientifically meaningful margin and use an interval- or model-based procedure that can support that decision. In a Bayesian analysis, justify priors and any region of practical equivalence and report sensitivity to reasonable alternatives. Bayesian output is not assumption-free, and a posterior probability does not repair an invalid sampling unit or construct.

Use power analysis or precision-based planning when a target effect or decision threshold can be justified. Do not invent an effect size solely to produce a convenient sample size; use prior evidence, a smallest effect size of interest, simulation, or a clearly labelled range.

Do not present a universal minimum sample size or seed count as proof of adequacy. A small operational floor may be used for a pilot or resource-limited assignment, but label it as such. Determine the defensible count from the experimental unit, paired or hierarchical design, expected variability, decision margin, desired interval precision, failure rate, compute budget, and pilot evidence. With very small samples, show every independent replicate and use intervals, resampling, or tests only with an explicit warning that their resolution and stability are limited.

## 5. Machine learning and reinforcement learning

Record data or environment versions, preprocessing, observation and action spaces, reward or loss definitions, model architecture, optimiser, hyperparameters, random seeds, budgets, hardware, software versions, and evaluation code.

Require, where applicable:

- strict train/validation/test isolation and preprocessing fitted only on training data;
- a documented hyperparameter search space, search method, budget, and selection criterion;
- meaningful baselines and ablations;
- equal or explicitly normalised compute, data, and tuning budgets;
- multiple independent seeds, run counts, and distributions or interval estimates;
- no selection of the best seed as the reported representative result;
- evaluation on held-out data, tasks, perturbations, or environments when generalisation is claimed;
- metric definitions, units, direction, aggregation, and motivation;
- subgroup, failure-mode, calibration, and error analysis;
- learning curves and checkpoint analysis when optimisation dynamics matter;
- reproducible code from raw inputs to final tables and figures.

For reinforcement learning:

- separate training return from task success and external diagnostic metrics;
- decompose reward components instead of reporting total return alone;
- report episode termination, truncation, normalisation, wrappers, evaluation policy, and stochasticity;
- use evaluation episodes independent of training rollouts;
- examine sensitivity to seeds, environment randomness, horizon, and implementation details;
- check whether longer training increases proxy performance while degrading intended outcomes;
- treat energy, control cost, stability, safety, and progress as distinct quantities unless a justified decision model combines them;
- test reward shaping for displacement of failure into another metric, inactivity, boundary exploitation, or unstable behaviour;
- distinguish potential-based shaping guarantees from empirical behaviour when shaping departs from the theoretical conditions.

A single seed can support debugging or an explicitly limited case study, but it cannot establish statistical robustness. Label it accordingly and prioritise additional seeds before elaborate secondary analyses.

For paired multi-seed studies, retain the same seed identifiers across conditions when this creates a meaningful block, but do not assume pairing eliminates optimiser variability. Aggregate evaluation episodes within each trained policy before generalising across training runs. With only five paired seeds, emphasise raw paired effects and leave-one-seed-out sensitivity; a bootstrap interval may be unstable and an exact two-sided sign-flip test has very coarse attainable p-values.

Current general checklist anchors include the NeurIPS Paper Checklist and the AAAI reproducibility checklist listed in `standards-and-routing.md`.

## 6. Algorithms and systems benchmarks

Define the workload, input distribution, scale, warm-up, repetitions, timeout, failure handling, concurrency, hardware state, software versions, compiler flags, and measurement method.

Use:

- representative inputs and adversarial or boundary cases;
- warm-up and steady-state separation where compilation, caching, or thermal effects occur;
- independent repetitions and randomised benchmark order where order effects are plausible;
- wall-clock and CPU time only with clear definitions;
- memory, energy, throughput, latency percentiles, and accuracy as separate metrics when relevant;
- confidence intervals or bootstrap intervals suited to skewed timing data;
- identical correctness criteria and resource constraints across methods;
- profiling only when measurement overhead is understood.

Do not report only the fastest run. Report failures, timeouts, and resource exhaustion. Avoid percentage speed-ups without the underlying absolute measurements.

## 7. Interpretation and stopping rules

Before concluding, ask:

- Which hypothesis was actually tested?
- Which result would have contradicted the preferred explanation?
- Are results driven by one run, subgroup, outlier, metric, or analysis choice?
- Are alternative explanations consistent with the same data?
- Does the uncertainty interval include practically different conclusions?
- Does the conclusion generalise beyond the measured setting?
- Did the intervention improve one metric by sacrificing another?
- Did any post-hoc choice become presented as if prespecified?

State negative, mixed, and inconclusive results directly. Stop when the evidence answers the bounded question, not when every possible analysis has been attempted.
