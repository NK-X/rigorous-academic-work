# Numerical reporting, significant figures, and uncertainty

## Contents

1. Calculation audit trail
2. Significant figures and rounding
3. Measurement model
4. Type A and Type B evaluation
5. Propagation, correlation, and nonlinearity
6. Reporting uncertainty
7. Numerical and computational error
8. Independent verification

## 1. Calculation audit trail

For every material calculation, provide:

1. the measurand or target quantity;
2. the governing model or equation and its source;
3. definitions of every symbol;
4. the source, unit, and status of every input;
5. substitutions with unrounded values;
6. intermediate results with sufficient guard digits;
7. uncertainty model and assumptions;
8. the unrounded final value;
9. the rounded reported value with unit;
10. an independent check.

Present the audit trail to support understanding, not as ten compulsory headings. In teaching, foreground the formula, substitutions, dimensions or units, necessary intermediate results, and what the result means. Keep full workings visible when requested. Display enough digits to follow the calculation and label approximations; compute with unrounded values. Report the outcome of checks briefly, placing precision settings, tolerance logs and duplicate calculations in an appendix or linked record when useful. Show those details when explicitly requested or when they explain a material discrepancy. Failed or missing required checks and uncertainty that changes the conclusion must remain visible; never claim a check that was not performed.

Mark exact constants separately from measured or estimated quantities. Convert units before substitution and verify dimensional consistency.

## 2. Significant figures and rounding

Displayed digits communicate resolution only under a stated rounding convention; they do not establish measurement uncertainty. `25` may denote a value rounded to the nearest unit, but this alone does not prove a measurement uncertainty of `±0.5`. Likewise, a displayed calculator result does not create information absent from the inputs.

Rules:

- retain full available precision in data storage and intermediate calculations;
- never round each intermediate step and feed the rounded value forward unless the method explicitly requires it;
- determine uncertainty from the measurement or statistical model before selecting reported digits;
- round the reported uncertainty using the applicable standard or course policy, normally to one or two significant digits; retain two when needed to avoid material distortion;
- round the reported estimate to the same decimal place as the reported absolute uncertainty;
- use a consistent number of decimal places within a table column when values share the same reporting precision;
- use scientific notation to make significant figures unambiguous;
- report percentages, probabilities, p-values, timings, accuracies, and computational metrics according to their own precision, not a universal two-decimal rule;
- if course rules differ, show the course-compliant result and the research-grade result, and explain the difference.

Apply an explicit tie-breaking convention, such as round-half-to-even, when ties are possible and the choice matters. Follow NIST GLP 9 or the controlling laboratory rule for formal calibration work.

## 3. Measurement model

Define the measurand as

`Y = f(X1, X2, ..., Xn)`

before propagating uncertainty. Include corrections and influence quantities rather than attaching an arbitrary percentage to the final display.

Separate:

- random variation;
- calibration and reference-standard uncertainty;
- instrument resolution and specification limits;
- zero offset, drift, loading, hysteresis, environmental effects, and method bias;
- sampling, fit, model-form, discretisation, and numerical uncertainty;
- repeatability and reproducibility;
- uncertainty in corrections.

Use the actual instrument and range used. A specification such as `±(a% of reading + b counts)` belongs to the actual model, function, and range. Determine whether it is a bound, expanded uncertainty, standard uncertainty, or tolerance before combining it.

For a digital display, one count is one unit of the least significant displayed digit on the selected range. Resolution is not accuracy.

## 4. Type A and Type B evaluation

### Type A

For independent repeated observations `xi`, report the mean and sample standard deviation:

`x_bar = (1/n) sum(xi)`

`s = sqrt[sum((xi - x_bar)^2)/(n - 1)]`

If the measurand is the mean, the standard uncertainty contribution is generally:

`u_A(x_bar) = s / sqrt(n)`

Do not substitute standard error for the observed spread when the question concerns individual-observation variability. Do not claim accuracy from repeatability alone.

### Type B

Evaluate non-statistical information from calibration certificates, specifications, resolution, prior data, manuals, or scientific judgement. Convert each contribution to a standard uncertainty using its stated or justified distribution.

Common conversions, only when justified:

- rectangular bound `±a`: `u = a/sqrt(3)`;
- triangular bound `±a`: `u = a/sqrt(6)`;
- expanded uncertainty `U` with coverage factor `k`: `u = U/k`;
- quantisation interval of width `q` with rounding uniformly distributed over `±q/2`: `u = q/sqrt(12)`.

Do not automatically divide a manufacturer's limit by `sqrt(3)` when the document defines another meaning. Record the interpretation.

## 5. Propagation, correlation, and nonlinearity

For a differentiable model with covariance matrix `Sigma`, use the first-order law of propagation:

`u_c^2(y) = J Sigma J^T`

where `J_i = partial f / partial Xi` at the estimates. Expanded:

`u_c^2(y) = sum_i (c_i u_i)^2 + 2 sum_{i<j} c_i c_j cov(Xi, Xj)`

with sensitivity coefficient `c_i = partial f / partial Xi`.

Do not use relative-uncertainty shortcuts unless the algebra and independence assumptions justify them.

Examples:

- sum or difference of independent inputs: combine absolute standard uncertainties in quadrature;
- product or quotient of independent inputs: the relative form follows from sensitivity coefficients;
- repeated use of the same variable: treat occurrences as perfectly dependent, not as independent inputs;
- parallel resistance `R = 1 / sum_i(1/R_i)`: use `partial R/partial R_i = R^2/R_i^2`; a simple quadrature of the inputs' relative uncertainties is generally incorrect;
- phase from time offset and period: differentiate the exact phase convention used. When wrapping to the smallest angle or crossing a discontinuity, first-order propagation may fail.

Use covariance from shared calibration, shared denominators, repeated variables, paired data, common preprocessing, or common random numbers. If correlation is unknown but plausible, perform sensitivity analysis over a defensible range.

Use Monte Carlo propagation under JCGM 101 when a distributional result or nonlinear behaviour relevant to the task cannot be adequately resolved by a justified analytic method. Material nonlinearity, bounds, discontinuities, asymmetry, non-Gaussian inputs or large relative uncertainty can motivate it; they do not automatically require simulation when an adequate exact solution exists. When using Monte Carlo, compare with first-order results where that comparison is informative. `scripts/propagate_uncertainty.py` supports compatible models and performs Monte Carlo sampling as well as linear propagation; do not invoke it solely to repeat an exact linear calculation. Never supply an unsupported input distribution just to satisfy a tool.

## 6. Reporting uncertainty

Distinguish:

- standard uncertainty `u`;
- combined standard uncertainty `u_c`;
- expanded uncertainty `U = k u_c`;
- coverage factor `k`;
- coverage probability or confidence interpretation;
- uncertainty interval from a non-Gaussian Monte Carlo distribution.

Report enough information to reproduce the result:

- measurement model;
- component table with source, type, distribution, divisor, standard uncertainty, sensitivity coefficient, and contribution;
- correlations or covariance assumptions;
- degrees of freedom where relevant;
- combined standard uncertainty;
- coverage factor and rationale;
- expanded uncertainty or interval;
- rounding rule.

Preferred form:

`Y = (y ± U) unit, where U is the expanded uncertainty for k = ..., corresponding to approximately ... coverage under ... assumptions.`

Do not use `±` without defining what it represents. Do not call a tolerance, standard deviation, confidence interval, prediction interval, or instrument limit an “error bar” without specification.

## 7. Numerical and computational error

For computational work, examine:

- floating-point precision and catastrophic cancellation;
- convergence tolerances and stopping criteria;
- truncation and discretisation error;
- conditioning and sensitivity;
- solver and integration error;
- stochastic simulation error and Monte Carlo standard error;
- overflow, underflow, clipping, and normalisation;
- unit conversion and indexing errors;
- implementation agreement with an analytic, limiting, or alternative numerical solution.

Separate epistemic model uncertainty from aleatory or sampling variability when the distinction matters. Do not imply that more decimal places reduce model uncertainty.

## 8. Independent verification

Select complementary checks that address plausible errors, not extra computations merely to increase the number of passes. For exact linear propagation, an independent deterministic expression plus units or meaningful boundary checks normally suffices; add simulation only for a distinct unresolved distributional question, a suspected implementation defect it can test, or an explicit simulation request.

For important results, perform at least two applicable checks:

- recompute with an independent expression or implementation;
- substitute the result back into the governing relation;
- verify dimensions and units;
- test limiting and boundary cases;
- compare first-order and Monte Carlo propagation;
- compare analytic and finite-difference sensitivities;
- estimate the dominant contribution and expected scale;
- reconcile raw data, table values, plotted values, and prose;
- test the result under plausible alternative assumptions.

If checks disagree, stop and diagnose before reporting. Preserve both the initial and corrected reasoning in the audit trail when the discrepancy is material.

Primary baseline sources are BIPM/JCGM 100, JCGM 101, JCGM 200, the applicable amendments, NIST TN 1297, and NIST GLP 9, as listed in `standards-and-routing.md`.
