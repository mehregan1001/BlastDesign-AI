# BlastDesign-AI: Evidence-Aware Comparison of Legacy Mine-Blasting Burden Models

**Author:** Alireza Mehregan  
**Project:** BlastDesign-AI  
**Research stage:** Reproducible methodological reconstruction and comparative assessment  
**Software status:** Python package with 250 passing automated tests

## 1. Research background

BlastDesign-AI reconstructs and modernizes a legacy mine-blasting design program originally developed as part of an MSc thesis in mining engineering.

The original software integrated empirical and semi-empirical relationships describing blast geometry, fragmentation, ground vibration, airblast, and flyrock.

The current Python implementation begins by reassessing seven legacy burden-design relationships through transparent model registration, applicability screening, structural comparison, and explicit decision safeguards.

The original research did not provide an independently collected operational blast dataset. Therefore, the present results are interpreted as comparative research outputs rather than field-validated engineering recommendations.

## 2. Research question

When several historical burden-design equations are applied to the same reference blasting scenario, how much disagreement remains after accounting for documented implementation branches and model-applicability evidence?

A related question is whether a software system can prevent apparently precise numerical outputs from being misrepresented as validated blast-design recommendations.

## 3. Legacy burden models

The reconstructed model collection includes:

1. Ash.
2. Bhandari.
3. López Jimeno.
4. Konya, 1972.
5. Konya, 1983.
6. Rustan.
7. Tatiya–Al-Ajmi.

The reference scenario includes a 251 mm blasthole diameter, ANFO explosive conditions where applicable, and an 85 MPa rock-strength input for the relevant strength-dependent relationship.

This reference scenario is a reconstructed analytical example. It is not an independent field-validation dataset.

## 4. Evidence classification

Each model receives an applicability classification according to the evidence available for its implemented calculation branch.

| Evidence tier | Interpretation | Number of models |
|---|---|---:|
| A | Documented implementation branch matches the reference scenario. | 2 |
| B | Some applicable conditions are documented, but important domain information remains unresolved. | 2 |
| C | Broader applicability or calibration conditions remain unresolved. | 3 |

These evidence tiers describe implementation and applicability transparency. They do not establish independent predictive accuracy.

No model in the current comparison has been independently validated against a suitable site-specific blast dataset.

## 5. Individual burden estimates

| Model | Evidence tier | Estimated burden, m |
|---|---|---:|
| Ash | B | 6.275000 |
| Bhandari | C | 6.874000 |
| López Jimeno | A | 5.773000 |
| Konya, 1972 | C | 5.527324 |
| Konya, 1983 | C | 5.689716 |
| Rustan | A | 6.983189 |
| Tatiya–Al-Ajmi | B | 5.839370 |

## 6. Evidence-conditioned comparison

Three screening scenarios were evaluated:

| Scenario | Models | Mean burden, m | Median burden, m | Population standard deviation, m | Burden range, m |
|---|---:|---:|---:|---:|---:|
| All legacy models | 7 | 6.137371 | 5.839370 | 0.543940 | 1.455865 |
| Audited and partially documented models | 4 | 6.217640 | 6.057185 | 0.482221 | 1.210189 |
| Audited implementation branches only | 2 | 6.378094 | 6.378094 | 0.605094 | 1.210189 |

Restricting the comparison to the two audited implementation branches increases the mean burden by approximately 0.240723 m, or 3.922%, relative to the full seven-model comparison.

However, the audited-only scenario still produces a burden range of approximately 1.210 m.

## 7. Main scientific finding

Applicability screening changes the composition and central tendency of the model ensemble, but substantial disagreement remains even between the two models with documented implementation-branch matches.

This remaining spread represents structural disagreement between empirical equations.

It must not be interpreted as:

- A statistical confidence interval.
- A probabilistic uncertainty bound.
- Evidence of predictive accuracy.
- A validated site-specific design recommendation.

Distinguishing structural model disagreement from validated predictive uncertainty is essential when historical engineering formulas are incorporated into modern decision-support software.

## 8. Decision-safety mechanism

Because independent site-specific validation is unavailable, the software enforces the following decision state:

```text
Decision gate: RESEARCH_COMPARATOR_ONLY
Output mode: COMPARATIVE_RANGE_WITH_EVIDENCE_WARNING
Recommended burden: None
```

The system therefore permits transparent comparison while preventing an unsupported final engineering recommendation.

## 9. Reproducibility and software quality

The project currently includes:

- - Reusable burden-model and sensitivity-analysis code under `src/blastdesign`.
- Evidence-aware decision-report and validation code under `src/blastdesign_ai`.
- Reconstructed burden-model implementations.
- An evidence-aware burden decision-report builder.
- A reusable decision-contract validator.
- An explicitly defined package interface.
- Automated tests covering model behavior, report construction, decision safeguards, and public API consistency.
- A complete automated test suite containing 250 passing tests.
- Version-controlled source code and research outputs.

The automated checks include safeguards against unsupported recommendations, duplicated model identifiers, inconsistent numerical ranges, missing model information, and unsupported validation claims.

## 10. Limitations

The present research stage does not include:

- Independently collected mine-blast measurements.
- Site-specific empirical calibration.
- External predictive validation.
- A trained machine-learning model.
- A probabilistically calibrated uncertainty model.
- A field-ready burden recommendation.

These limitations are explicitly documented and enforced within the software decision logic.

## 11. Future research directions

Potential extensions include:

1. Reconstructing additional fragmentation, vibration, airblast, and flyrock relationships from the legacy BlastDesign framework.
2. Incorporating peer-reviewed post-2010 developments in blast design and predictive modeling.
3. Performing systematic parameter-sensitivity and scenario analyses.
4. Integrating traceable operational datasets when suitable observations become available.
5. Comparing interpretable statistical or machine-learning models against empirical baselines.
6. Introducing calibrated predictive uncertainty only when supported by adequate validation data.
7. Developing constrained, multi-objective mining-engineering decision-support workflows.

The underlying methodological principles—model provenance, applicability checks, uncertainty-aware comparison, explicit decision safeguards, and reproducible testing—may also transfer to other mining-engineering problems, including adaptive underground stope dimensioning.

Such transfer would require its own domain-specific models, geotechnical inputs, and validation evidence.

## 12. Current conclusion

BlastDesign-AI demonstrates that historical mine-blasting relationships can be reconstructed within a transparent and testable Python research framework.

The present comparison identifies persistent structural disagreement among burden equations and demonstrates an explicit software mechanism for preventing unsupported design recommendations when independent validation evidence is unavailable.

## 13. Controlled UCS sensitivity analysis

A deterministic one-factor sensitivity analysis was performed for uniaxial compressive strength (UCS). Hole diameter, explosive density, rock density, explosive type, and other reference inputs were held constant at the reconstructed Gole Gohar scenario values.

The sampled grid deliberately includes values immediately below, at, and immediately above the documented empirical classification boundaries.

| UCS interval, MPa | López Jimeno burden, m | Tatiya–Al-Ajmi burden, m | Seven-model range, m |
|---|---:|---:|---:|
| UCS < 55 | 7.028 | 6.940860 | 1.500676 |
| 55 ≤ UCS < 70 | 7.028 | 5.839370 | 1.500676 |
| 70 ≤ UCS ≤ 110 | 5.773 | 5.839370 | 1.455865 |
| 110 < UCS ≤ 180 | 5.773 | 5.089080 | 1.894109 |
| UCS > 180 | 5.271 | 5.089080 | 1.894109 |

Only two of the seven reconstructed equations respond to UCS:

- López Jimeno changes at 70 MPa and immediately above 180 MPa.
- Tatiya–Al-Ajmi changes at 55 MPa and immediately above 110 MPa.
- Ash, Bhandari, Konya 1972, Konya 1983, and Rustan remain constant because UCS is not an explicit input to their reconstructed equations.

The abrupt numerical changes reflect discrete empirical strength-class rules. They must not be interpreted as abrupt physical changes in rock behavior.

The largest sampled seven-model range is approximately **1.894 m**, occurring immediately above the Tatiya–Al-Ajmi 110 MPa boundary. At the reference UCS of **85 MPa**, the analysis reproduces the established seven-model range of approximately **1.456 m**.

This is a deterministic model-structure sensitivity analysis. It does not provide:

- A calibrated prediction interval.
- A statistical confidence interval.
- Evidence that one model is more accurate.
- A site-specific operational burden recommendation.

The reproducible analysis is available in:

```text
notebooks/ucs_sensitivity_comparison.ipynb
```

Its version-controlled numerical artifacts are:

```text
data/processed/ucs_sensitivity_model_outputs.csv
data/processed/ucs_sensitivity_ensemble_summary.csv
data/processed/ucs_sensitivity_model_response_summary.csv
```

Automated artifact-consistency tests verify that these saved CSV files match results regenerated directly from the current implementation.

The decision state remains:

```text
Decision gate: RESEARCH_COMPARATOR_ONLY
Recommended burden: None
```

## Controlled explosive-density sensitivity analysis

A deterministic one-factor sensitivity analysis was performed for explosive density. Hole diameter, rock density, UCS, explosive type, and all other inputs were held constant at the reconstructed Gole Gohar reference values.

Explosive density was sampled from **0.70 to 1.00 g/cm³** in increments of **0.05 g/cm³**. The reference value is **0.85 g/cm³**. This grid is an exploratory analytical range and must not be interpreted as a recommended operational explosive-density range.

Only two reconstructed equations respond explicitly to explosive density:

- Konya 1972.
- Konya 1983.

Ash, Bhandari, López Jimeno, Rustan, and Tatiya–Al-Ajmi remain constant because explosive density is not an explicit input to their reconstructed equations.

Selected results are:

| Explosive density, g/cm³ | Konya 1972 burden, m | Konya 1983 burden, m | Seven-model range, m |
|---:|---:|---:|---:|
| 0.70 | 5.184287 | 5.482943 | 1.798902 |
| 0.85 | 5.527324 | 5.689716 | 1.455865 |
| 1.00 | 5.831854 | 5.896490 | 1.210189 |

Across the sampled endpoints:

- The Konya 1972 burden increases by approximately **0.648 m**.
- The Konya 1983 burden increases by approximately **0.414 m**.
- The seven-model burden range decreases from approximately **1.799 m** to **1.210 m**.
- The reference density reproduces the established seven-model range of approximately **1.456 m**.

The reduction in ensemble range does not demonstrate improved predictive accuracy. It occurs because two equations respond to explosive density while the remaining five are unchanged, and because the identities of the limiting models can change across the sampled grid.

These results represent deterministic model-structure sensitivity. They do not provide:

- A calibrated prediction interval.
- A statistical confidence interval.
- Evidence that either Konya equation is more accurate.
- A recommended explosive product or density.
- A site-specific operational burden recommendation.

The reproducible analysis is available in:

```text
## Controlled rock-density sensitivity analysis

A deterministic one-factor-at-a-time sensitivity analysis was performed for rock density. Explosive density, hole diameter, uniaxial compressive strength, explosive type, Ash burden ratio, and all other reconstructed reference inputs were held constant.

The sampled rock-density grid is:

```text
1.80, 2.10, 2.40, 2.60, 2.75, 3.00,
3.30, 3.75, 4.00, 4.37, 4.80, 5.30 g/cm³
```

This is a deliberately broad exploratory computational grid. It spans comparatively low-density rock, the central range occupied by many common competent rocks, dense ore-rich materials, and uncommon mineral-dominated endmembers.

The grid is not:

- A frequency distribution of rocks encountered in open-pit mines.
- A universal geological classification.
- A documented applicability range for every burden equation.
- A recommended operational density interval.
- Evidence that all sampled values are equally common.

Representative values compiled by the British Geological Survey place sandstone commonly around 2.1–2.65 g/cm³, many granitic and metamorphic rocks around 2.6–2.9 g/cm³, and several mafic rocks near 2.9–3.1 g/cm³. The same compilation includes lower-density materials such as chalk near 1.85 g/cm³.

Dense ore minerals can exceed 5 g/cm³. USGS documentation lists approximate mineral densities of 5.02 g/cm³ for pyrite, 5.18 g/cm³ for magnetite, and 5.26 g/cm³ for hematite. These mineral values must not automatically be interpreted as intact-rock or in-situ rock-mass bulk densities.

Relevant geological sources include:

- [British Geological Survey rock-density compilation](https://earthwise.bgs.ac.uk/index.php/OR/15/065_Appendix_4_-_Bulking_of_soils_%26_rocks_classification_descriptions)
- [USGS massive-sulfide ore-mineral density table](https://pubs.usgs.gov/sir/2010/5070/c/Chapter7SIR10-5070-C-3.pdf)

### Density-definition safeguard

The term *rock density* requires an explicit measurement basis. The following quantities are not interchangeable:

- Mineral density.
- Grain or particle density.
- Intact dry-bulk density.
- Intact saturated-bulk density.
- Loose or broken-rock bulk density.
- In-situ rock-mass density.

The reconstructed Gole Gohar reference value of **4.37 g/cm³** is retained to preserve analytical reproducibility. Its original measurement basis should be audited before using it for site-specific interpretation.

### Model responses

Only the Konya 1972 and Konya 1983 equations respond to rock density in the current seven-model reconstruction because both explicitly use the explosive-to-rock density ratio.

| Model | Burden at 1.80 g/cm³, m | Reference burden at 4.37 g/cm³, m | Burden at 5.30 g/cm³, m | Endpoint change, m | Endpoint change, % |
|---|---:|---:|---:|---:|---:|
| Konya 1972 | 7.406855 | 5.527324 | 5.186361 | −2.220494 | −29.978906 |
| Konya 1983 | 7.362667 | 5.689716 | 5.484113 | −1.878553 | −25.514580 |

Ash, Bhandari, López Jimeno, Rustan, and Tatiya–Al-Ajmi remain numerically constant because rock density is absent from their reconstructed equation inputs. This structural insensitivity does not demonstrate that rock density has no physical effect on blasting performance.

### Ensemble disagreement

| Sampled condition | Rock density, g/cm³ | Explosive-to-rock density ratio | Mean burden, m | Seven-model range, m |
|---|---:|---:|---:|---:|
| Lower endpoint | 1.80 | 0.472222 | 6.644869 | 1.633855 |
| Minimum-range plateau | 2.40–3.75 | 0.354167–0.226667 | 6.447441–6.205939 | 1.210189 |
| Reference scenario | 4.37 | 0.194508 | 6.137371 | 1.455865 |
| Upper endpoint | 5.30 | 0.160377 | 6.059290 | 1.796828 |

The minimum sampled range is a plateau covering the sampled densities from 2.40 through 3.75 g/cm³. Throughout this interval, the responsive Konya outputs remain within an ensemble envelope defined by unchanged models.

Therefore, the plateau must not be interpreted as:

- An optimum rock density.
- An optimum density ratio.
- A calibrated design region.
- Evidence of superior predictive accuracy.
- A site-specific burden recommendation.

The increase in ensemble range toward the upper sampled densities represents changing structural disagreement among the empirical equations. It is not a statistical confidence interval or calibrated predictive uncertainty.

### Reproducible outputs

The analysis is available in:

```text
notebooks/rock_density_sensitivity_comparison.ipynb
outputs/figures/rock_density_sensitivity_comparison.png
data/processed/rock_density_sensitivity_model_outputs.csv
data/processed/rock_density_sensitivity_ensemble_summary.csv
data/processed/rock_density_sensitivity_model_response_summary.csv
```

Automated tests verify grid validation, reference-scenario reproduction, density-ratio calculations, responsive-model identification, monotonic Konya behavior, ensemble-summary calculations, research-safety metadata, and saved-artifact consistency.

The decision gate remains:

```text
RESEARCH_COMPARATOR_ONLY
```
## Controlled Ash burden-ratio sensitivity analysis

### Method

A deterministic one-factor-at-a-time analysis was performed for the dimensionless coefficient used by the reconstructed Ash burden relationship:

```text
B = K_B d
```

where `B` is burden in metres, `K_B` is the dimensionless Ash burden ratio, and `d` is hole diameter in metres.

The Ash burden ratio was sampled at:

```text
20.0, 22.5, 25.0, 27.5, 30.0, 32.5, 35.0, 37.5, 40.0
```

The hole diameter remained fixed at the reconstructed reference value of 251 mm. All other scenario inputs were also held constant.

The reference Ash burden ratio is 25. The sampled 20–40 interval corresponds to the current implementation constraint; it is not asserted to be a universal calibration domain or operationally recommended interval.

### Deterministic results

Only the Ash equation responds to the varied coefficient. The other six burden equations remain constant because the Ash burden ratio is not an input to those models.

| Scenario | Ash burden ratio | Ash burden, m | Seven-model mean, m | Seven-model range, m |
|---|---:|---:|---:|---:|
| Lower endpoint | 20.0 | 5.020000 | 5.958085 | 1.963189 |
| Reference scenario | 25.0 | 6.275000 | 6.137371 | 1.455865 |
| Upper endpoint | 40.0 | 10.040000 | 6.675228 | 4.512676 |

Across the sampled endpoints, the Ash burden increases by **5.020 m**, corresponding to a **100%** increase relative to its lower-endpoint value.

The minimum sampled seven-model range is approximately **1.456 m** and occurs at Ash burden ratios **22.5, 25.0, and 27.5**.

At these three sampled ratios, the Ash estimate lies between:

- The fixed minimum estimate from Konya 1972.
- The fixed maximum estimate from Rustan.

Consequently, changing the Ash estimate within this interval does not alter the ensemble minimum or maximum. The resulting minimum-range plateau must not be interpreted as an optimized burden-ratio interval.

At an Ash burden ratio of 20, the Ash estimate becomes the minimum of the seven-model ensemble. At sufficiently high sampled ratios, the Ash estimate becomes the maximum. At the upper endpoint of 40, the ensemble range increases to approximately **4.513 m**.

### Scientific interpretation

This analysis demonstrates that model-ensemble spread may change substantially when an empirical coefficient is varied, even though only one model in the ensemble responds.

The calculated response represents:

- Deterministic sensitivity to an empirical equation coefficient.
- Structural disagreement between reconstructed burden equations.
- The effect of moving one model relative to six fixed comparison models.

It does not represent:

- A calibrated probability distribution for the Ash coefficient.
- A confidence interval.
- A predictive-uncertainty bound.
- Evidence that one sampled ratio is more accurate.
- Identification of an optimal operational burden ratio.
- A field-ready blasting recommendation.

The decision gate therefore remains:

```text
RESEARCH_COMPARATOR_ONLY
```

### Reproducibility

The analysis is reproduced through:

```text
notebooks/ash_burden_ratio_sensitivity_comparison.ipynb
outputs/figures/ash_burden_ratio_sensitivity_comparison.png
data/processed/ash_burden_ratio_sensitivity_model_outputs.csv
data/processed/ash_burden_ratio_sensitivity_ensemble_summary.csv
data/processed/ash_burden_ratio_sensitivity_model_response_summary.csv
```

Automated tests verify the coefficient grid, input validation, reference-scenario reproduction, linear Ash response, invariance of the other six models, ensemble-summary calculations, research-safety metadata, and saved-artifact consistency.

## Integrated deterministic sensitivity synthesis

The five controlled one-factor-at-a-time analyses were combined to examine the numerical response structure of the complete seven-model comparison.

| Analysis | Reference value | Sample count | Responding models | Reference range, m | Minimum sampled range, m | Maximum sampled range, m |
|---|---:|---:|---:|---:|---:|---:|
| Hole diameter | 251 mm | 14 | 7 | 1.455865 | 1.394229 | 1.722230 |
| UCS | 85 MPa | 11 | 2 | 1.455865 | 1.455865 | 1.894109 |
| Explosive density | 0.85 g/cm³ | 7 | 2 | 1.455865 | 1.210189 | 1.798902 |
| Rock density | 4.37 g/cm³ | 12 | 2 | 1.455865 | 1.210189 | 1.796828 |
| Ash burden ratio | 25 | 9 | 1 | 1.455865 | 1.455865 | 4.512676 |

Every analysis reproduces the established reference mean burden of approximately 6.137371 m and reference seven-model range of approximately 1.455865 m.

### Reconstructed model–parameter dependencies

| Model | Hole diameter | UCS | Explosive density | Rock density | Ash burden ratio | Responsive parameter count |
|---|---:|---:|---:|---:|---:|---:|
| Ash | Yes | No | No | No | Yes | 2 |
| Bhandari | Yes | No | No | No | No | 1 |
| López Jimeno | Yes | Yes | No | No | No | 2 |
| Konya 1972 | Yes | No | Yes | Yes | No | 3 |
| Konya 1983 | Yes | No | Yes | Yes | No | 3 |
| Rustan | Yes | No | No | No | No | 1 |
| Tatiya–Al-Ajmi | Yes | Yes | No | No | No | 2 |

The matrix describes numerical dependencies in the reconstructed implementations:

- Hole diameter affects all seven equations.
- UCS affects López Jimeno and Tatiya–Al-Ajmi through discrete empirical strength classifications.
- Explosive density and rock density affect the two Konya equations through the explosive-to-rock density ratio.
- The Ash burden ratio affects only the Ash equation.

### Interpretation limitations

The cross-analysis results are descriptive summaries of five separately designed computational experiments. They are not directly comparable measures of physical sensitivity because the analyses use different units, grid widths, classifications, and mathematical response structures.

The large range observed at the upper Ash burden-ratio endpoint is partly determined by the selected dimensionless interval and the direct linear dependence of the Ash equation. It must not be interpreted as evidence that the Ash ratio is more important than diameter, UCS, or density under field conditions.

Similarly, explosive density and rock density are mathematically linked through the density ratio in the Konya equations. Their separate one-factor analyses do not represent independent physical mechanisms or model interactions.

The synthesis therefore does not provide:

- A global sensitivity ranking.
- Variance-based sensitivity indices.
- Calibrated parameter uncertainty.
- Predictive confidence intervals.
- Evidence of causal importance.
- Independent field validation.
- An optimized or operational blast-design recommendation.

The reproducible synthesis is available in:

- `notebooks/integrated_sensitivity_synthesis.ipynb`
- `outputs/figures/integrated_sensitivity_synthesis.png`
- `data/processed/integrated_sensitivity_summary.csv`
- `data/processed/model_parameter_dependency_matrix.csv`

The enforced decision state remains `RESEARCH_COMPARATOR_ONLY`.

## Controlled joint explosive-density and rock-density analysis

### Computational design

Both density inputs were varied over a Cartesian grid while hole diameter
(251 mm), UCS (85 MPa), explosive-type label (ANFO), and Ash burden ratio (25)
were held fixed. Seven explosive densities from 0.70 to 1.00 g/cm³ were
combined with twelve rock densities from 1.80 to 5.30 g/cm³. The resulting
84 density pairs were each evaluated with all seven reconstructed equations,
giving 588 model-output rows.

The rock-density grid includes 2.75 g/cm³ and the reference value of
4.37 g/cm³. It is an exploratory computational grid rather than a frequency
distribution of mine lithologies, a universal geological range, or an
operational recommendation. Mineral, grain, dry-bulk, saturated-bulk, and
in-situ density definitions must not be treated as interchangeable.
Holding the ANFO label fixed does not establish the physical realizability
or unchanged explosive performance of every sampled density setting.

### Density-ratio dependence

For the current implemented equations, let q = rho_e / rho_r and let d
denote hole diameter in metres:

```text
Konya 1972: B = 37.8 d q^0.33
Konya 1983: B = 12 d (2q + 1.5)
```

The exponent 0.33 preserves the reconstruction and is not replaced by 1/3.
The minimum sampled ratio is 0.70 / 5.30 = 0.132075, the maximum is
1.00 / 1.80 = 0.555556, and the reference ratio is
0.85 / 4.37 = 0.194508 (values rounded to six decimal places).

Only the two Konya equations respond to the joint density grid. Increasing
explosive density at fixed rock density increases their calculated burdens;
increasing rock density at fixed explosive density decreases them.
Proportional density changes preserve q and therefore preserve both burdens
at fixed diameter. A reproducible check using pairs (0.75, 3.00) and
(0.90, 3.60) g/cm³ confirms equal outputs at q = 0.25.
This ratio dependence describes the implemented equations and does not
establish two independent physical mechanisms in blasting.

### Per-model responses

| Model | Burden at minimum ratio, m | Reference burden, m | Burden at maximum ratio, m | Ratio-endpoint change, m | Ratio-endpoint change, % |
|---|---:|---:|---:|---:|---:|
| Konya 1972 | 4.864485 | 5.527324 | 7.814939 | 2.950454 | 60.652969 |
| Konya 1983 | 5.313623 | 5.689716 | 7.864667 | 2.551044 | 48.009507 |

Ratio-endpoint change means the burden at the maximum sampled ratio minus
the burden at the minimum sampled ratio. Percentage change uses the burden
at the minimum ratio as its baseline. It is a joint-grid comparison and
differs from the negative endpoint change in the rock-density-only sweep.
The other five reconstructed models remain constant across this grid.

### Seven-model disagreement

At the reference pair, the mean burden is 6.137371 m and the range is
1.455865 m. The smallest sampled range is 1.210189 m and is attained by
44 sampled density pairs. The largest sampled range is 2.118704 m,
at explosive density 0.70 g/cm³ and rock density 5.30 g/cm³.

The minimum-range plateau occurs where both Konya estimates fall between
the fixed López Jimeno and Rustan estimates, which then define the ensemble
extremes. It does not identify an optimal explosive or rock condition.
These extrema depend on the selected grid; they do not establish physical
parameter importance or a universal ranking of model accuracy.

The range remains structural disagreement among reconstructed equations.
It is not a confidence interval or a calibrated prediction interval.
The `RESEARCH_COMPARATOR_ONLY` decision gate remains in force, and the
analysis does not produce a field-ready burden recommendation.

### Reproducibility

The analysis is implemented in `src/blastdesign/joint_density.py` and exported
through the public `blastdesign` interface. Reproducible outputs include:

- `notebooks/joint_density_sensitivity_comparison.ipynb`
- `outputs/figures/joint_density_sensitivity_comparison.png`
- `data/processed/joint_density_sensitivity_model_outputs.csv`
- `data/processed/joint_density_sensitivity_ensemble_summary.csv`
- `data/processed/joint_density_sensitivity_model_response_summary.csv`

The figure retains the uneven rock-density spacing. Nearest-sample colour
cells show the two Konya burden surfaces on a shared scale and the ensemble
range on a separate scale. The reference pair and a constant reference-ratio
line are marked explicitly. The colour cells are a display of sampled
calculations rather than continuous field measurements.

The CSV export script is `scripts/generate_joint_density_artifacts.py`.
DataFrame metadata are not serialized into CSV; interpretation and density
measurement warnings are recorded in the source and notebook.
Automated tests verify Cartesian coverage, density ratios, agreement with
both existing one-factor sweeps, reference reproduction, proportional-pair
invariance, response direction, summary statistics, invalid-input rejection,
metadata handling, and consistency of saved CSV artifacts.

## Analytical local density elasticities of the Konya equations

The density-grid comparison is extended with analytical local
elasticities of the two reconstructed Konya burden equations. This
analysis describes their implemented mathematical structure.

Let $q = \rho_e / \rho_r$, with both densities expressed in g/cm3 using
the density definitions intended by the source equations. For diameter
$d$ in metres and burden $B$ in metres, the implementations are:

$$
B_{1972} = 37.8\,d\,q^{0.33},
\qquad
B_{1983} = 12\,d\,(2q + 1.5).
$$

The exponent remains 0.33, matching the reconstructed implementation.
It is not replaced with one third.

For an input $x$, local elasticity is defined by

$$
E_x = \frac{x}{B}\frac{\partial B}{\partial x},
$$

with the other inputs held fixed. Differentiation gives

$$
E_{\rho_e}^{1972} = 0.33,
\qquad E_{\rho_r}^{1972} = -0.33,
$$

$$
E_{\rho_e}^{1983} = \frac{2q}{2q + 1.5}
= \frac{q}{q + 0.75},
\qquad E_{\rho_r}^{1983} = -E_{\rho_e}^{1983}.
$$

At the reference density pair, 0.85 and 4.37 g/cm3, the ratio is
approximately 0.194508. The reference results are:

| Model | Explosive-density elasticity | Rock-density elasticity |
|---|---:|---:|
| Konya 1972 | +0.330000 | -0.330000 |
| Konya 1983 | +0.205936 | -0.205936 |

The Cartesian grid uses the existing 7 explosive-density values from
0.70 to 1.00 g/cm3 and 12 rock-density values from 1.80 to 5.30 g/cm3.
At fixed reference diameter, 251 mm, it evaluates 84 pairs and returns
168 rows for the two equations. The sampled Konya 1983
explosive-density elasticity has minimum approximately 0.149733 at
0.70/5.30 g/cm3 and maximum approximately 0.425532 at 1.00/1.80 g/cm3.
Konya 1972 retains constant elasticities throughout this grid.

For Konya 1983, explosive-density elasticity increases with the density
ratio. At fixed rock density it therefore increases with explosive
density, and at fixed explosive density it decreases with rock density.
The diameter factor cancels from both equations' density elasticities.

The differential relation $\mathrm{d}B/B = E_x\,\mathrm{d}x/x$ describes
small fractional changes when only $x$ varies. At the reference pair,
for example, a small 1% increase in explosive density corresponds to
approximately a 0.33% burden increase for Konya 1972 and a 0.206%
increase for Konya 1983. This is a local approximation, not a general
exact rule for finite changes. The changed-input equation should be
evaluated when a finite response is required.

Opposite density-elasticity signs arise because both implementations
depend on the same density ratio. They do not establish two separately
validated physical mechanisms. Larger elasticity means a stronger local
fractional response of the reconstructed equation. It does not establish
greater predictive importance, field sensitivity, causal influence,
model accuracy, or calibrated uncertainty.

The sampled density pairs remain exploratory computational scenarios.
Their numerical acceptance does not establish geological or explosive-
product feasibility. Mineral, grain, dry-bulk, saturated-bulk, and
in-situ densities must not be treated as interchangeable.

Reproducible outputs are:

- `data/processed/konya_density_elasticity_reference.csv`
- `data/processed/konya_density_elasticity_grid.csv`
- `data/processed/konya_density_elasticity_metadata.json`
- `outputs/figures/konya_density_elasticity_comparison.png`

The [comparison notebook](../notebooks/konya_density_elasticity_comparison.ipynb)
and `scripts/generate_konya_density_elasticity_artifacts.py` use the same
export routine. CSV numbers retain computational precision, while the
JSON sidecar preserves column units and analysis attributes.

Automated checks cover analytical derivatives against numerical finite
differences, ratio invariance, reference reproduction, complete grid
structure, input validation, metadata, and saved-data consistency.
The project suite currently passes 250 tests and 228 subtests.

The analysis retains `RESEARCH_COMPARATOR_ONLY` and provides no
operational burden recommendation.

<!-- BEGIN PUBLIC API COMPATIBILITY -->
## Software-interface stability and reproducibility

The v1.0 interface baseline records the declared public imports, function
arguments and defaults, reference-scenario inputs, default grids, and
research DataFrame column schemas. Three compatibility tests check that
baseline; existing equation and saved-artifact tests continue to check the
calculations. The [compatibility policy](API_COMPATIBILITY.md) defines how
future changes are versioned.

The installed-wheel check uses a fresh temporary environment and verifies
that the tested package is imported from that environment rather than the
source checkout. Its result establishes software-installation and regression
evidence for the tested configuration. It does not establish predictive
accuracy or independent field validation. The existing
`RESEARCH_COMPARATOR_ONLY` decision gate and research limitations remain.
<!-- END PUBLIC API COMPATIBILITY -->

<!-- BEGIN RUSTAN SOURCE REVIEW -->
## Rustan source-page audit

Visual inspection of Rustan (1992), printed pages 146–147 (E6–E7 in the doctoral
thesis reprint), confirms Eq. 18's normalization
`B_p1 = sqrt(B_p * S_p)` and Eq. 22's **89–381 mm** open-pit diameter interval.
The applicability helper is corrected to that interval. The existing 181–311 mm
diameter-comparison grid is retained independently for reproducibility.

Eq. 22 prints **18.1**, while Figure 5's surface-mine label prints **18.8**. The
implementation continues following the explicit numbered equation with 18.1;
the conflicting figure label is recorded as an unresolved source discrepancy.
No numerical burden expression or saved numerical artifact changes.

Rustan's normalized practical burden is not an arbitrary-spacing burden
prescription. The seven-model study compares reconstructed legacy outputs;
complete harmonization of their engineering target definitions remains open.
This limits interpretation of the ensemble spread as disagreement about an
identical operational design target. Historical evidence-tier CSVs remain
unchanged archival records.

See [the Rustan source-page audit](RUSTAN_SOURCE_AUDIT.md). The
`RESEARCH_COMPARATOR_ONLY` decision gate remains in force.
<!-- END RUSTAN SOURCE REVIEW -->

<!-- BEGIN BURDEN QUANTITY AUDIT -->
## Engineering definitions and comparability

The evaluator's shared hole-diameter input and `burden_m` column reproduce the
legacy comparison but do not establish identical original-source quantities.
Ensemble statistics are descriptive summaries of reconstructed formula outputs.
The contributions of equation differences and unresolved definition/condition
differences have not been separated. A/B/C tiers do not certify quantity
equivalence. See the [definition audit](BURDEN_QUANTITY_AUDIT.md).
Historical results are retained; `RESEARCH_COMPARATOR_ONLY` still applies.
<!-- END BURDEN QUANTITY AUDIT -->

## Tatiya-Al-Ajmi coefficient and diameter-scope follow-up

Visual inspection of Tatiya (2013), printed p. 705, Eq. 17.17 confirms the
three coefficient sets and the use of metres for hole diameter and burden.
This is a later author account; the full 2000 article remains unchecked.
The original article's institutional abstract reports 25-304 mm, ANFO,
and limestone trials. Its reported scope does not validate the reconstructed
Gole Gohar reference scenario.

The retained diameter sweep includes 311 mm, beyond that reported interval.
The diameter-table builder now records that sample in
`attrs["model_source_scope"]["CONV_TATIYA"]`. Custom grids receive the same
diameter check against their actual values. This diagnostic covers one model
and one source condition; it is not a complete applicability classification.
CSV loses these attributes, so the [source audit](TATIYA_SOURCE_AUDIT.md)
must accompany interpretation of the historical numerical tables.

Equations, grids, numerical artifacts, interface schemas, and historical tiers
are preserved. Source transcription checks and scope-boundary regressions
extend the tests; they do not supply independent field validation or resolve
all cross-model target definitions. `RESEARCH_COMPARATOR_ONLY` remains in force.
