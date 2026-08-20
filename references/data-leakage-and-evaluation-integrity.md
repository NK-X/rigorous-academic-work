# Data leakage and evaluation integrity

## Contents

1. Three-level audit
2. Split and pipeline integrity
3. Feature and proxy legitimacy
4. Evaluation-distribution validity
5. Hyperparameter and analyst leakage
6. Required evidence and unresolved states

## 1. Three-level audit

Audit three distinct claims:

1. **L1: clean separation.** Information from held-out outcomes or records did not influence fitting, preprocessing, selection or tuning.
2. **L2: legitimate predictors or proxies.** Features and labels represent information that would be available and legitimate for the intended use.
3. **L3: evaluation distribution.** The test sample and dependency structure support the stated target population, time period, site, task or deployment claim.

Passing L1 does not establish L2 or L3. Automated code checks can often test parts of L1; L2 and L3 usually require domain and deployment knowledge.

## 2. Split and pipeline integrity

Split at the highest unit that can share information. Depending on the study this may be person, patient, household, site, document source, time series, device, simulation scenario or task, not row.

Check:

- exact and near duplicates across splits;
- repeated entities, sessions or windows across splits;
- preprocessing fitted before splitting;
- imputation, scaling, feature selection, dimensionality reduction or target encoding fitted on all data;
- augmentation or synthetic examples derived across the split boundary;
- label-derived fields, filenames, timestamps or metadata;
- test-set use during debugging, early stopping, model choice or threshold selection;
- cached artefacts generated from the complete dataset;
- cross-validation folds that overlap through groups, time or preprocessing.

Fit all learned transforms within each training fold or training split. Preserve test data for the final prespecified evaluation. If an external test set is unavailable, report the stronger dependence on the chosen resampling design.

## 3. Feature and proxy legitimacy

For each important feature or proxy, record:

- when and how it is measured;
- whether it would exist at decision time;
- whether it encodes the target, post-outcome information or downstream intervention;
- whether access would be legal, ethical and realistic;
- which construct it is meant to represent;
- plausible mechanisms by which it could fail.

A high-performing proxy can be scientifically invalid even with perfect train/test separation. Reward, label or benchmark optimisation may exploit a proxy without improving the intended construct. Treat construct validity as scientifically unresolved until evidence supports the mapping.

## 4. Evaluation-distribution validity

Match the split to the intended claim:

- temporal claim: train before test; avoid future-derived features;
- cross-site or cross-device claim: hold out sites or devices;
- new-subject claim: group by subject;
- new-task claim: hold out tasks, not episodes from familiar tasks;
- deployment under drift: evaluate representative drift or state the limitation;
- simulation-to-real claim: simulation-only test performance is insufficient.

Random splitting is not automatically neutral. It may estimate interpolation within the observed mixture when the intended claim concerns future, external or grouped data.

Report sampling frame, inclusion/exclusion, class prevalence, missingness and major shifts between development and evaluation data. Do not call a test set representative without evidence about the target population.

## 5. Hyperparameter and analyst leakage

Repeatedly inspecting formal evaluation outcomes creates adaptive overfitting even when code never trains directly on the test set. Keep a decision log for:

- metric and subgroup changes;
- hyperparameter and architecture choices;
- checkpoint or seed selection;
- exclusion and cleaning changes;
- stopping decisions;
- visual transformations and narrative emphasis.

Use validation data or a nested procedure for tuning. If the formal test set influenced development, relabel it as validation and obtain a new test set where feasible. Otherwise disclose the deviation and reduce the claim.

In benchmark research, tuning budget is part of the comparison. Equal defaults do not guarantee fairness, and unequal search effort may explain a performance difference.

## 6. Required evidence and unresolved states

For every predictive or proxy-based claim, preserve a model-information record with:

- split unit and algorithm;
- pipeline fit boundaries;
- duplicate and overlap checks;
- feature availability and legitimacy argument;
- target-distribution argument;
- tuning and analyst-interaction log;
- code/data locations and hashes;
- limitations and unresolved domain questions.

Do not certify evaluation integrity from self-report alone. A checklist can expose missing evidence but cannot prove that the listed statements are true. Return `scientifically unresolved` when the needed domain, code, data or deployment evidence is unavailable.

Kapoor and Narayanan (2023) is the primary evidence anchor for the L1-L3 taxonomy and its limitations. NeurIPS reporting guidance supports disclosure of splits, hyperparameter selection and statistical information, but checklist completion remains a reporting control rather than construct validation.
