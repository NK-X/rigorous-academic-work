# Matrix and explanatory visuals

## 1. Scope

Use this reference for matrices, heatmaps, projections, transformations, eigendecomposition, SVD, neural-network diagrams, system architecture and other explanatory technical figures. Do not add these forms merely to increase visual variety.

## 2. Entry test

Before drawing, answer:

1. What analytical or teaching question requires this form?
2. What simpler point, line, table or flow diagram was considered?
3. Which structure would that simpler form hide?
4. Are the source data or mathematical objects available, or would geometry be invented?

If the answer to question 3 is empty, use the simpler form. If the answer to question 4 is `invented`, stop.

## 3. Matrix grammar

State whether the matrix is:

- a table of measured or derived values;
- a binary relation or adjacency structure;
- a covariance, correlation or distance matrix;
- a linear operator mapping one space to another;
- a factor, component or residual in a decomposition.

Label dimensions and units. Use shared limits only for genuinely comparable matrices. For symmetric matrices, consider displaying one triangle when duplication adds no value. Reordering rows or columns is an analysis step: state the ordering rule and do not imply confirmatory clusters from post-hoc visual grouping.

An annotated heatmap requires a labelled colour bar unless every cell is directly and legibly decoded and colour is purely redundant. Use a diverging map only around a scientifically meaningful reference such as zero, a comparator or a frozen target. Do not standardise unrelated metrics solely to make a colourful matrix; retain a companion table in original units and state the transformation.

## 4. Transformations and projections

For a linear transformation, show input and output spaces with comparable axes and basis labels. Distinguish rotation, reflection, shear and scale when the distinction matters.

For a projection or embedding:

- identify the original and reduced dimensions;
- state centring, scaling and distance assumptions;
- show reconstruction or residual information when interpretability depends on retained structure;
- disclose that apparent separation can depend on projection choice;
- never treat a two-dimensional embedding as proof of clusters without independent support.

## 5. Eigen and singular-value explanations

For eigendecomposition, state whether the matrix is symmetric, how it was constructed, and what the eigenvectors and eigenvalues mean in the current problem. For covariance-based displays, report centring and units.

For SVD or low-rank approximation, show as appropriate:

1. the original object;
2. singular values or cumulative retained magnitude;
3. one or more reconstructions;
4. the residual on a defensible scale;
5. the decision rule for rank selection.

The pedagogical `rotate -> scale -> rotate` sequence explains geometry; it does not justify truncation. A smooth low-rank image can still remove rare but decision-relevant events.

## 6. Architecture and neural-network diagrams

Use architecture diagrams to answer a structural question: what information enters, where it is transformed, which outputs are produced, and where learning signals flow. Include only dimensions, layers and interfaces that matter to the argument. A generic sequence of coloured boxes is not evidence and should not appear merely because the study uses a neural network.

For reinforcement learning, distinguish:

- the environment transition loop;
- the policy/value network computation;
- the reward supplied for optimisation;
- diagnostic measurements withheld from optimisation;
- training-time and evaluation-time information.

This separation is especially important in proxy-reward studies because merging reward and diagnostic arrows visually can misstate the construct.

## 7. Visual and semantic QA

Verify:

- every matrix dimension, entry and transformation against source data or equations;
- colour limits, centre, missing-value encoding and ordering rule;
- legends, colour bars, units and notation;
- equal aspect where geometry requires it;
- readability of dense cell labels at final size;
- original, reconstruction and residual consistency for decompositions;
- absence of invented connections or implied causal direction in diagrams;
- accessibility in colour, greyscale and projection.

The Visualize-ML Book 4 repository at commit `a8050eab6fd561e7c0fbffa1d9fa4db90cb63ba7` is an implementation and teaching anchor. Its page styling, saturated palettes and occasional missing semantic keys are not publication rules.
