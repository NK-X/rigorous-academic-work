# Scientific visualisation, tables, and captions

## Contents

1. Three co-equal gates
2. Anchored visual baseline
3. Chart selection and geometry
4. Book-derived visual grammar
5. Scales, uncertainty, and statistical meaning
6. Style and accessibility
7. Tables and captions
8. Production and verification
9. Evidence anchors and anti-copy boundaries

## 1. Three co-equal gates

A final figure must pass all three gates:

1. **Data and geometric fidelity:** plotted values, transformations, scales, and geometry are accurate and non-misleading.
2. **Semantic completeness:** variables, units, sample sizes, uncertainty, estimands, aggregation, and statistical meaning are clear.
3. **Perceptual clarity and aesthetic coherence:** the intended comparison is immediate, uncluttered, balanced, and visually legible.

Failure of any gate requires revision. A correct but unreadable figure is not acceptable; a beautiful but misleading figure is not acceptable.

## 2. Anchored visual baseline

Use the public Iris Series repository as an aesthetic and implementation reference:

- Repository: https://github.com/Visualize-ML/Book2_Beauty-of-Data-Visualization
- Anchored branch and commit: `main` at `9cbf4da7a68acca6698ba64e737cf08f4c10e74e`
- Anchor checked: 9 August 2026

For matrix and linear-algebra explanations, also use:

- Repository: https://github.com/Visualize-ML/Book4_Power-of-Matrix
- Anchored branch and commit: `main` at `a8050eab6fd561e7c0fbffa1d9fa4db90cb63ba7`
- Anchor checked: 12 August 2026

Inspect the relevant chapter code before recreating a specialised geometry. Use the accessible repository version; do not claim that it exactly matches every printed edition. Borrow principles and code patterns lawfully, not unexplained decoration.

Emphasise:

- geometric clarity and visual balance;
- restrained, intentional colour;
- consistent typography, alignment, spacing, and panel proportions;
- direct display of mathematical or data structure;
- removal of non-informative visual noise.

Scientific semantics and accessibility remain mandatory even when the source example omits them.

## 3. Chart selection and geometry

Choose the chart from the analytical question:

| Question | Preferred starting point |
|---|---|
| distribution | dot, strip, swarm, histogram, density, ECDF, box or violin plus raw data |
| comparison of estimates | point-and-interval plot; paired plot for paired data |
| change over ordered time or dose | line or point-and-line with intervals and independent-run traces where useful |
| relationship | scatter with justified fit and interval |
| composition | direct labels, carefully chosen stacked displays, or small multiples |
| matrix | heatmap with meaningful ordering and scale |
| high-dimensional structure | small multiples, projections with disclosed limitations, or coordinated views |

Use this broader geometry inventory as a decision vocabulary, not a quota for visual variety:

| Analytical structure | Candidate geometry | What it can reveal | Frequent misuse |
|---|---|---|---|
| small unpaired samples | jittered dot/strip plus robust summary | spread, clusters, outliers and sample size | replacing points with a mean bar |
| small paired samples | paired dot or slope plot | direction and heterogeneity of within-pair effects | hiding the pairing or treating both sides as independent |
| estimates across groups | forest or point-and-interval plot | effect magnitude and uncertainty on a common scale | unexplained intervals or incompatible scales |
| ordered checkpoints or dose | points and lines with independent-run traces | dynamics, reversals and instability | treating checkpoints as independent or using a line for unordered categories |
| benchmark threshold behaviour | performance profile or ECDF | fraction of tasks/runs exceeding each threshold | pooling unlike units or hiding task weights |
| distributions at moderate/large `n` | ECDF, histogram, density, violin plus summary | shape, tails and quantiles | density with tiny samples or arbitrary bandwidth |
| two-variable association | scatter, hexbin or binned summary | form, heteroscedasticity and clusters | causal narration or fit extrapolation |
| condition by metric matrix | annotated heatmap | structured multivariate pattern | diverging colours without a meaningful centre; incomparable units |
| method by method comparison | signed-difference matrix | direction and magnitude of pairwise contrasts | uncorrected significance matrix or duplicated symmetric information |
| correlation structure | ordered correlation matrix | dependence pattern | small `n`, pooled-condition artefacts or causal interpretation |
| component balance | signed dot plot or diverging bars | positive and negative contributions | stacked totals that conceal cancellation |
| composition | stacked bars or mosaic where totals are meaningful | part-to-whole structure | comparing thin internal segments across many bars |
| rank across many independent tasks | rank plot or conditional critical-difference diagram | broad ordering across task units | applying multi-dataset rank inference to seeds from one task, or ignoring pool-dependent post-hoc behaviour |
| spatial or trajectory data | path map with common coordinates and obstacles | actual movement and spatial failure modes | reconstructing paths from endpoint summaries |
| model or system structure | architecture, flow or dependency diagram | components, direction and interfaces | decorative network geometry in a Results section |
| attrition or data flow | flow diagram or compact count table | where observations are lost or transformed | using a decorative Sankey for a simple linear pipeline |

Before selecting a specialised geometry, write one sentence completing: `This form is preferable to a simpler point/line/table because it exposes ____ that the simpler form would hide.` If the blank cannot be completed with a data property or decision, use the simpler form.

Inspect raw or suitably granular data before choosing the final summary. Identical means, standard deviations, correlations and even boxplot summaries can conceal radically different distributional or nonlinear structure. Visual diagnostics complement statistical modelling and assumption checks; they do not replace them.

Prefer point-and-interval plots over bars for continuous estimates. Use bars for quantities where length from a meaningful zero is the intended encoding. Show raw observations when sample size and density permit.

Do not use 3D perspective for 2D comparisons. Use three-dimensional plots only when depth encodes a necessary variable and occlusion is controlled.

Use facets for repeated comparisons rather than overcrowded overlays. Keep aspect ratios consistent with the geometry; use equal aspect for spatial or geometric relationships when required.

Use specialised forms only when the analytical structure warrants them:

- use a heatmap for a genuinely matrix-valued question with meaningful row/column ordering and a defensible common scale;
- use a diverging heatmap for signed deviations from a declared reference, not for unrelated metrics with different units;
- use a network or architecture diagram to explain system structure, information flow or model components, not as decorative variety in a Results section;
- avoid a correlation matrix when the number of independent units is too small for stable interpretation or when pooled conditions induce a misleading association;
- do not fabricate trajectory, spatial or temporal geometry when the source data retained only episode summaries.

## 4. Book-derived visual grammar

Treat the Iris Series as a library of reasoning patterns, not a house style to imitate. Record learning depth honestly:

- `indexed`: file identity and metadata recorded;
- `text_extracted`: searchable text available but not substantively reviewed;
- `deep_read`: relevant argument and examples reviewed with source locations;
- `code_inspected`: implementation choices and defaults checked;
- `independently_reproduced`: the method was rebuilt using different data and verified;
- `task_transferred`: the method was applied to a real decision and its limitations recorded.

Never describe corpus indexing or keyword extraction as deep reading. A method enters the Skill only after at least `deep_read` plus either `code_inspected` or `independently_reproduced`.

Transfer Book 2 patterns as follows:

| Book 2 pattern | Use | Scientific override |
|---|---|---|
| layout and small multiples | comparable panels, stable dimensions, shared scales and deliberate whitespace | verify final-size legibility and do not count panels as independent observations |
| point and line encodings | distributions, relationships and ordered checkpoint paths | show independent units; distinguish faint run-level paths from dark summaries; decode colour, marker and line weight |
| colour-space and map examples | reason explicitly about hue, lightness and data topology | replace rainbow/jet and red-green conflicts with perceptually uniform, colour-vision-safe maps |
| heatmaps | reveal genuine row-column structure | require ordering rationale, common scale, colour bar and a meaningful centre for divergence |
| contours, vectors and networks | explain fields, direction or actual topology | prohibit decorative complexity where a point, line or simple flow suffices |

Transfer Book 4 patterns as follows; read `matrix-and-explanatory-visuals.md` for the full decision rules:

- state whether a matrix is a table of values or a linear operator;
- expose dimensions and block structure before dense arithmetic;
- for transformations, show comparable input and output coordinate systems;
- for projection, show the retained representation and reconstruction residual;
- for eigendecomposition, identify centring, units, symmetry and eigenvalue meaning;
- for SVD or low-rank approximation, show original, reconstruction, residual and retained magnitude;
- treat raw, centred and standardised data as different scientific objects rather than styling variants.

The books' instructional layouts may omit legends or colour bars and may use saturated colour maps. Such omissions are not publication precedents. Structural clarity may be borrowed; semantic completeness and accessibility may not be waived.

## 5. Scales, uncertainty, and statistical meaning

- Label axes with variable names and units.
- State transformations such as log scales and explain their interpretation.
- Use a zero baseline for bars unless a compelling domain reason is documented.
- For lines and points, choose limits that show the data without exaggerating differences; disclose and justify consequential truncation.
- Do not connect categorical conditions with a line unless order and interpolation are meaningful.
- Define every interval: SD, SE, confidence interval, credible interval, prediction interval, range, quantile, or measurement uncertainty.
- State `n`, the unit of replication, and whether intervals represent within-run, between-run, or model uncertainty.
- For repeated ML or simulation runs, show the distribution across independent seeds or runs; do not plot only the best run.
- For learning curves, define smoothing and retain access to unsmoothed data.
- For multiple metrics, preserve units and direction; avoid a radar chart or composite score that hides trade-offs unless the decision model is justified.

When values share a denominator or control, examine induced dependence. Do not treat overlapping or non-overlapping error bars as a substitute for the planned inferential analysis.

## 6. Style and accessibility

Default to Matplotlib and Seaborn for Python-based static figures; use Plotly, R/ggplot2, MATLAB, or LaTeX/PGF when the task or delivery medium warrants them. Missing tools may be installed later with permission.

Apply:

- a restrained colourblind-safe palette;
- redundant line style, marker, or direct label when colour alone is insufficient;
- sufficient contrast for projection and print;
- legible text at final physical size;
- consistent font family and hierarchy across a document;
- modest line weights and marker sizes;
- light or absent grid lines unless they aid quantitative reading;
- minimal spines and purposeful tick marks;
- no decorative gradients, shadows, pseudo-3D, or excessive saturation;
- direct labelling where it reduces legend lookup;
- black-and-white distinguishability when printing is plausible.

Test colour accessibility and grayscale distinguishability for important figures. Do not encode ordered magnitude with a categorical palette or categories with a continuous palette.

Assign each visual channel one stable semantic role. For example, colour may identify training seed while marker shape identifies condition, or colour may identify condition while line opacity identifies individual versus mean trajectories. Do not change that mapping between related figures. Avoid decorative colour changes within a single series.

Design the semantic map before plotting:

| Channel | Suitable use | Guardrail |
|---|---|---|
| position on common scale | primary quantitative comparison | prefer this over area, angle or colour for precise values |
| colour hue | unordered identity such as condition or seed | keep category count manageable and use redundant coding |
| luminance or sequential colour | ordered magnitude | use a perceptually uniform sequence and a labelled colourbar |
| diverging colour | signed deviation from a meaningful centre | name and visually mark the centre |
| marker shape | secondary categorical identity | use a small, clearly distinguishable set |
| open/filled marker | individual versus summary or status | state the meaning and preserve edge contrast |
| line thickness or opacity | emphasis or individual-versus-aggregate layer | never make a faint layer scientifically invisible |
| text label | exact sparse values or identifiers | avoid overlap and excessive decimal precision |

Every visible encoding must be decoded by a direct label, legend, panel key or standalone caption. Explicitly define, where used:

- marker shape;
- marker fill or open/filled state;
- colour;
- line style, opacity and thickness;
- error bar or interval meaning;
- text annotations and reference lines.

For sparse plots with only a few decision-relevant points, add exact values when this improves verification and does not create overlap. Prefer automated collision-aware placement; do not hand-place labels without checking the exported figure.

### 6.1 Title, panel and caption hierarchy

Follow the controlling venue first. Otherwise:

- for a manuscript figure, normally omit an internal `Figure X` label and use the document caption below the figure for the number and full explanation;
- do not place `Figure X` inside the graphic and then repeat a different title beneath it;
- use one short centred in-figure heading only when the figure must stand alone, such as a gallery or presentation export;
- prefer concise panel headings (`A`, `B`, and a short descriptive phrase) over a second explanatory subtitle;
- move sample size, uncertainty, replication, limitations and encoding explanations to the standalone caption unless they are essential to decode the geometry;
- maintain a deliberate typography hierarchy: global heading if used, panel headings, axis labels, ticks/annotations, then caption in the host document.

Do not add a small subtitle merely to narrate the chart. Explanatory prose belongs in the caption and accompanying Results text.

## 7. Tables and captions

Tables must include:

- descriptive title and sequential number;
- variable names, units, and consistent precision;
- definitions for abbreviations and symbols;
- sample sizes and missingness where relevant;
- explicit interval or uncertainty definitions;
- notes describing transformations, tests, and multiplicity corrections;
- source or provenance when data are external.

Do not duplicate every table value in prose. Use prose to state the pattern, magnitude, uncertainty, and implication.

A figure caption should be able to stand largely on its own. Include:

1. what is shown;
2. conditions, groups, or dataset;
3. meaning of encodings and panels;
4. `n` and replication unit;
5. summary and uncertainty definition;
6. relevant statistical or smoothing method;
7. source or adaptation credit where required;
8. the principal interpretive takeaway without overstating causality.

The caption is part of the scientific evidence chain even though it is not embedded in the plotted image. In accompanying Results prose, report the comparison, magnitude and uncertainty that answer the research question; do not merely restate every visible value. Use Discussion prose for mechanisms, alternative explanations and implications, with evidential status made explicit.

## 8. Production and verification

For static final figures, prefer PDF or SVG and also provide a PNG preview at 300 dpi or higher. Embed or outline fonts where the publication workflow requires it. Use explicit physical dimensions and inspect at final size.

Before delivery:

1. generate a tidy analysis table from source data;
2. generate figures from that table, not by manually retyping values;
3. compare every plotted value, label, condition order, and interval against the table;
4. verify axis limits, transformations, legends, and units;
5. inspect vector and raster exports for clipping, overlap, aliasing, and font substitution;
6. confirm caption-to-figure agreement;
7. test grayscale and colour accessibility where material;
8. render the figure in its target document or slide to verify actual legibility.

Add three distinct review records:

- **calculation QA:** source-to-table and table-to-geometry agreement;
- **semantic QA:** estimand, unit, aggregation, encoding and caption correctness;
- **perceptual QA:** hierarchy, contrast, overlap, final-size legibility and accessibility.

Automated checks for non-blank pixels, file dimensions, hashes or greyscale export do not establish semantic or perceptual quality. A manual review must record the actual reviewer, viewed files, final display size, defects found and revisions made. When the same actor created and reviewed the figure, label the review as self-review rather than independent or blind review.

For a figure family, create a visual-semantics register with one row per figure: question, geometry, unit, aggregation, colour meaning, marker meaning, line/fill meaning, interval meaning, caption location, accessibility check and unresolved limitation. This register makes inconsistent mappings visible before release.

Also verify that every colour, marker, fill state, line weight and annotation is explained exactly once in an accessible location, and that sparse decision-relevant values are directly readable where appropriate.

Treat any table-to-figure mismatch as a result-integrity defect, not a cosmetic issue.

## 9. Evidence anchors and anti-copy boundaries

- Rougier, Droettboom and Bourne (2014) anchors audience, message, medium, standalone captions, distrust of defaults, colour semantics, non-misleading scales, contextual chartjunk, message-before-beauty and tool choice.
- Crameri, Shephard and Heron (2020) anchors perceptual uniformity, colour-vision accessibility and sequential/diverging/cyclic map selection from data topology.
- Weissgerber et al. (2015) anchors raw-data and pairing visibility for small continuous samples. It is not a universal prohibition on bar charts.
- Agarwal et al. (2021) provides strong examples of performance profiles, point-and-interval small multiples and suite-level comparison matrices. Its statistical geometry follows a multi-task benchmark structure and must not be copied into a single-task design without justification.
- Matejka and Fitzmaurice (2017) demonstrates that identical common summaries can coexist with radically different raw structure, supporting raw-data diagnostics before aggregation.
- Benavoli, Corani and Mangili (2016) warns that mean-rank post-hoc comparisons can depend on the algorithm pool, so a critical-difference diagram is conditional on a justified comparison method rather than a default prestige graphic.
- The Visualize-ML Book 2 repository supplies geometry, layout and Matplotlib implementation patterns. Its instructional titles, palettes and dense diagrams are not publication rules. In particular, a diverging heatmap in a tutorial does not justify a diverging palette for data lacking a meaningful midpoint.
- The Visualize-ML Book 4 repository supplies matrix, transformation, projection, eigendecomposition and SVD teaching patterns. Its aligned heatmap blocks are useful explanatory grammar, but missing legends, colour bars or scale semantics must be repaired before academic release.

Do not imitate a university, journal or book as a prestige style. Extract the governing principle, check it against the current venue and data, and document any adaptation.
