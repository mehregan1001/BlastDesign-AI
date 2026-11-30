# BlastDesign-AI
[![Automated tests](https://github.com/mehregan1001/BlastDesign-AI/actions/workflows/tests.yml/badge.svg)](https://github.com/mehregan1001/BlastDesign-AI/actions/workflows/tests.yml)

## Status: Stable research software interface (v1.0.0)

Version 1.0.0 establishes the documented public software interface for
reproducible comparisons of the reconstructed equations. Independent
field validation and operational blast-design suitability remain outside
the current research scope.
BlastDesign-AI is under active development and has not been validated for operational or safety-critical blasting decisions. The current repository is published to document the project concept, initial computational work and planned development.

BlastDesign-AI builds on the author’s MSc research and the original BlastDesign engineering model for drilling-and-blasting design under technical, safety and environmental constraints. The present project aims to extend that work with Python-based data analysis and machine-learning methods.


### Evidence-aware reconstruction and modernization of legacy mine-blasting design software

BlastDesign-AI is a Python research project that reconstructs and modernizes a mine-blasting design program originally developed during an MSc research project in mining engineering at Imam Khomeini International University, Iran.

The original BlastDesign software integrated empirical and semi-empirical models describing blast geometry, rock fragmentation, ground vibration, airblast, and flyrock.

The current project reassesses these legacy relationships using transparent Python implementations, model-applicability screening, structural uncertainty analysis, explicit decision safeguards, and automated software testing.

> **Current research status:** Comparative research framework only. No site-specific operational design recommendation is issued without independent calibration and validation.

## Research motivation

Historical blasting formulas frequently produce different results for the same design inputs. Averaging those outputs without checking their assumptions, applicability, or supporting evidence can create a misleading impression of certainty.

BlastDesign-AI addresses this problem by asking:

1. Which empirical relationships can be reconstructed reproducibly?
2. Which calculation branches are demonstrably applicable to a specified scenario?
3. How much disagreement remains between alternative models?
4. Can decision-support software prevent unsupported engineering recommendations when validation evidence is insufficient?

## Current implementation

The first completed research component examines seven burden-design models:

- Ash.
- Bhandari.
- López Jimeno.
- Konya, 1972.
- Konya, 1983.
- Rustan.
- Tatiya–Al-Ajmi.

Each relationship is assessed using documented implementation conditions and assigned an evidence tier:

| Tier | Meaning | Models |
|---|---|---:|
| A | Documented implementation branch matches the reference scenario. | 2 |
| B | Some applicability conditions are documented, but important evidence remains incomplete. | 2 |
| C | Important applicability or calibration conditions remain unresolved. | 3 |

Evidence tiers indicate the transparency of implementation and applicability checks. They do not establish independent predictive accuracy.

## Initial research finding

For the reconstructed reference scenario, the burden estimates are:

| Model | Tier | Burden, m |
|---|---|---:|
| Ash | B | 6.275 |
| Bhandari | C | 6.874 |
| López Jimeno | A | 5.773 |
| Konya, 1972 | C | 5.527 |
| Konya, 1983 | C | 5.690 |
| Rustan | A | 6.983 |
| Tatiya–Al-Ajmi | B | 5.839 |

Screening the models by available applicability evidence produces:

| Comparison scenario | Models | Mean burden, m | Burden range, m |
|---|---:|---:|---:|
| All legacy models | 7 | 6.137 | 1.456 |
| Audited and partially documented models | 4 | 6.218 | 1.210 |
| Audited implementation branches only | 2 | 6.378 | 1.210 |

The two audited model branches still disagree by approximately **1.210 m**.

This disagreement represents structural differences between empirical equations. It is not a confidence interval, a calibrated uncertainty estimate, or evidence that either result is correct for a particular mine.

<!-- BEGIN BURDEN QUANTITY AUDIT -->
### Engineering definitions in the comparison

The seven-model statistics summarize reconstructed legacy formula outputs.
Their diameter definitions, burden targets, and charging/geometry assumptions
have not yet been fully harmonized across the original sources.
The spread may reflect definition and source-condition differences as well as
equation differences; these contributions have not been separated.
See the [definition audit](docs/BURDEN_QUANTITY_AUDIT.md).
The decision gate remains `RESEARCH_COMPARATOR_ONLY`.
<!-- END BURDEN QUANTITY AUDIT -->

## Diameter sensitivity analysis

A controlled one-factor-at-a-time analysis was performed by varying hole diameter from 181 to 311 mm while keeping the other reference inputs fixed.

![Diameter sensitivity comparison](docs/figures/diameter_sensitivity_comparison.png)

All seven model outputs increase with diameter, although at different rates. The seven-model range is 1.455865 m at the 251 mm reference diameter. Across the sampled interval, it reaches its lowest sampled value of 1.394229 m at 271 mm and increases to 1.722230 m at 311 mm.

The changing range reflects structural differences and ranking changes among the empirical equations. It does not identify an optimal diameter or represent calibrated predictive uncertainty.

See the [detailed diameter sensitivity analysis](docs/diameter_sensitivity_analysis.md) for the fixed inputs, numerical interpretation, limitations, and reproducibility information.

<!-- BEGIN RUSTAN SOURCE REVIEW -->
### Rustan source clarification

The visually checked Rustan (1992) Eq. 22 reports **89–381 mm**. The historical
181–311 mm all-model comparison grid is retained as a study choice. The
applicability helper now uses the published 381 mm upper bound.

Rustan's output is normalized practical burden for `S/B = 1`. Eq. 22's coefficient
**18.1** is retained; Figure 5's conflicting **18.8** label is documented. The
comparison remains a research comparison of legacy equation outputs, with source
definitions still requiring harmonization across models.

See [the Rustan source-page audit](docs/RUSTAN_SOURCE_AUDIT.md) for the verified
page readings, compatibility implications, and interpretation limits.
<!-- END RUSTAN SOURCE REVIEW -->

### Tatiya-Al-Ajmi source scope

Tatiya's 2013 book, printed p. 705, confirms the three reconstructed coefficient
sets and their metric units. The 2000 article's institutional abstract reports
25-304 mm, ANFO, and limestone trials. The historical **311 mm** sample therefore
exceeds that reported diameter scope. The diameter-table builder flags such
samples in `table.attrs["model_source_scope"]["CONV_TATIYA"]`; CSV exports do not
retain these attributes. Equations and historical numbers are unchanged.
An in-range diameter does not establish applicability or validation. See the
[Tatiya source audit](docs/TATIYA_SOURCE_AUDIT.md) for evidence and access limits.

## Controlled UCS sensitivity analysis

The project includes a deterministic one-factor analysis of uniaxial compressive strength while the other reconstructed Gole Gohar inputs remain fixed.

Only two equations respond to UCS:

- López Jimeno changes at 70 MPa and immediately above 180 MPa.
- Tatiya–Al-Ajmi changes at 55 MPa and immediately above 110 MPa.
- The other five equations remain constant because UCS is not an explicit input.

| UCS interval, MPa | Seven-model burden range, m |
|---|---:|
| UCS < 70 | 1.501 |
| 70 ≤ UCS ≤ 110 | 1.456 |
| UCS > 110 | 1.894 |

These step changes represent empirical strength-class transitions, not abrupt physical changes in rock behavior or calibrated predictive uncertainty.

The reproducible notebook is:

```text
notebooks/ucs_sensitivity_comparison.ipynb
```

Its version-controlled numerical outputs are stored under:

```text
data/processed/ucs_sensitivity_*.csv

## Controlled explosive-density sensitivity

BlastDesign-AI includes a deterministic one-factor analysis of explosive density from **0.70 to 1.00 g/cm³**, with the reconstructed reference value at **0.85 g/cm³**.

Only the Konya 1972 and Konya 1983 equations respond explicitly to explosive density. The other five reconstructed burden equations remain constant.

| Explosive density, g/cm³ | Konya 1972 burden, m | Konya 1983 burden, m | Seven-model range, m |
|---:|---:|---:|---:|
| 0.70 | 5.184287 | 5.482943 | 1.798902 |
| 0.85 | 5.527324 | 5.689716 | 1.455865 |
| 1.00 | 5.831854 | 5.896490 | 1.210189 |

Across the sampled endpoints, the Konya 1972 result changes by approximately **0.648 m**, while the Konya 1983 result changes by approximately **0.414 m**.

The changing seven-model range represents structural behavior among the reconstructed equations. It is not evidence of increasing accuracy, a calibrated uncertainty interval, or a recommended explosive-density range.

![Deterministic explosive-density sensitivity comparison](outputs/figures/explosive_density_sensitivity_comparison.png)

The reproducible notebook is:

```text
notebooks/explosive_density_sensitivity_comparison.ipynb
```
## Controlled rock-density sensitivity analysis

A controlled one-factor-at-a-time analysis varies rock density from **1.80 to 5.30 g/cm³** while holding explosive density and all other reconstructed Gole Gohar inputs constant.

The grid deliberately spans low-density rock, common competent host-rock densities, dense ore-rich rock, and uncommon mineral-dominated endmembers. It is an exploratory computational grid, not a frequency distribution, a universal geological range, or a model-validation domain.

Only two reconstructed equations respond directly to rock density:

- Konya 1972 decreases from approximately **7.407 m** at 1.80 g/cm³ to **5.186 m** at 5.30 g/cm³, an endpoint change of approximately **−2.220 m** or **−29.98%**.
- Konya 1983 decreases from approximately **7.363 m** to **5.484 m**, an endpoint change of approximately **−1.879 m** or **−25.51%**.
- Ash, Bhandari, López Jimeno, Rustan, and Tatiya–Al-Ajmi remain constant because rock density is not an explicit input to their reconstructed equations.

| Sampled condition | Rock density, g/cm³ | Explosive-to-rock density ratio | Mean burden, m | Seven-model range, m |
|---|---:|---:|---:|---:|
| Lower endpoint | 1.80 | 0.472222 | 6.644869 | 1.633855 |
| Minimum-range plateau | 2.40–3.75 | 0.354167–0.226667 | 6.447441–6.205939 | 1.210189 |
| Reference scenario | 4.37 | 0.194508 | 6.137371 | 1.455865 |
| Upper endpoint | 5.30 | 0.160377 | 6.059290 | 1.796828 |

The minimum sampled range forms a plateau rather than identifying a unique optimum. Across this plateau, the two density-responsive Konya estimates remain inside an envelope defined by unchanged models. It must not be interpreted as an optimum rock density or an optimum blast-design condition.

Density definitions also require care. Mineral density, grain density, dry-bulk density, saturated-bulk density, and in-situ rock-mass density are not interchangeable. The reconstructed reference value of **4.37 g/cm³** is retained for reproducibility, but its original measurement basis requires further provenance auditing before site-specific interpretation.

Representative geological context for the exploratory grid is provided by the [British Geological Survey rock-density compilation](https://earthwise.bgs.ac.uk/index.php/OR/15/065_Appendix_4_-_Bulking_of_soils_%26_rocks_classification_descriptions) and [USGS density data for massive-sulfide ore minerals](https://pubs.usgs.gov/sir/2010/5070/c/Chapter7SIR10-5070-C-3.pdf).

Reproducible outputs are available in:

- `notebooks/rock_density_sensitivity_comparison.ipynb`
- `outputs/figures/rock_density_sensitivity_comparison.png`
- `data/processed/rock_density_sensitivity_model_outputs.csv`
- `data/processed/rock_density_sensitivity_ensemble_summary.csv`
- `data/processed/rock_density_sensitivity_model_response_summary.csv`

## Controlled Ash burden-ratio sensitivity analysis

A deterministic one-factor-at-a-time analysis varies the dimensionless Ash burden ratio from 20 to 40 while keeping hole diameter and all other reconstructed Gole Gohar inputs fixed.

The implemented Ash relationship is:

```text
B = K_B d
```

where `K_B` is the dimensionless Ash burden ratio and `d` is the hole diameter in metres. With the reference diameter fixed at 0.251 m, the Ash estimate responds linearly to the varied coefficient.

| Scenario | Ash burden ratio | Ash burden, m | Seven-model range, m |
|---|---:|---:|---:|
| Lower endpoint | 20.0 | 5.020000 | 1.963189 |
| Reference scenario | 25.0 | 6.275000 | 1.455865 |
| Upper endpoint | 40.0 | 10.040000 | 4.512676 |

Only the Ash equation responds to this parameter. The other six reconstructed models remain constant and serve as deterministic controls.

The minimum sampled seven-model range of approximately **1.456 m** occurs at ratios **22.5, 25.0, and 27.5**. This plateau does not identify an optimal burden ratio. It occurs because the corresponding Ash estimates lie between the fixed minimum and maximum estimates produced by other equations.

At the upper sampled ratio of 40, the Ash equation becomes the largest estimate and increases the seven-model range to approximately **4.513 m**.

The 20–40 interval is the currently implemented analytical constraint for the reconstructed Ash relationship. It is not presented as:

- A universally applicable calibration range.
- A probability distribution for the Ash coefficient.
- A validated predictive-uncertainty interval.
- Evidence that any sampled ratio is optimal.
- A site-specific operational recommendation.

Reproducible outputs are provided in:

```text
notebooks/ash_burden_ratio_sensitivity_comparison.ipynb
outputs/figures/ash_burden_ratio_sensitivity_comparison.png
data/processed/ash_burden_ratio_sensitivity_model_outputs.csv
data/processed/ash_burden_ratio_sensitivity_ensemble_summary.csv
data/processed/ash_burden_ratio_sensitivity_model_response_summary.csv
```
## Integrated sensitivity synthesis

The five controlled one-factor-at-a-time analyses were combined into a reproducible cross-analysis synthesis.

| Analysis | Sampled interval | Responding models | Reference range, m | Minimum sampled range, m | Maximum sampled range, m |
|---|---:|---:|---:|---:|---:|
| Hole diameter | 181–311 mm | 7 | 1.455865 | 1.394229 | 1.722230 |
| UCS | 40–220 MPa | 2 | 1.455865 | 1.455865 | 1.894109 |
| Explosive density | 0.70–1.00 g/cm³ | 2 | 1.455865 | 1.210189 | 1.798902 |
| Rock density | 1.80–5.30 g/cm³ | 2 | 1.455865 | 1.210189 | 1.796828 |
| Ash burden ratio | 20–40 | 1 | 1.455865 | 1.455865 | 4.512676 |

All five analyses reproduce the same seven-model range at the reconstructed reference scenario.

The model–parameter dependency matrix identifies numerical dependencies in the currently implemented equations:

| Model | Hole diameter | UCS | Explosive density | Rock density | Ash burden ratio |
|---|---:|---:|---:|---:|---:|
| Ash | Yes | No | No | No | Yes |
| Bhandari | Yes | No | No | No | No |
| López Jimeno | Yes | Yes | No | No | No |
| Konya 1972 | Yes | No | Yes | Yes | No |
| Konya 1983 | Yes | No | Yes | Yes | No |
| Rustan | Yes | No | No | No | No |
| Tatiya–Al-Ajmi | Yes | Yes | No | No | No |

A `Yes` value means only that the reconstructed equation changes somewhere on the corresponding sampled grid. It does not establish causal influence, field importance, predictive accuracy, or independent validation.

The ranges from different analyses must not be interpreted as a universal parameter-importance ranking. Each analysis uses a different physical unit, sampled interval, empirical domain, and response structure. In particular, the large sampled Ash-ratio range reflects its selected interval and direct equation structure; it does not establish that the Ash coefficient is the most important physical blast-design parameter.

Reproducible synthesis outputs are available in:

- `notebooks/integrated_sensitivity_synthesis.ipynb`
- `outputs/figures/integrated_sensitivity_synthesis.png`
- `data/processed/integrated_sensitivity_summary.csv`
- `data/processed/model_parameter_dependency_matrix.csv`
  
## Controlled joint-density sensitivity analysis

A Cartesian analysis varies explosive density and rock density together while
hole diameter, UCS, explosive-type label, and Ash burden ratio remain fixed.
The default grids combine seven explosive densities (0.70-1.00 g/cm³) with
twelve rock densities (1.80-5.30 g/cm³), producing 84 density pairs and 588
outputs from the seven reconstructed models.

Only Konya 1972 and Konya 1983 respond to these density inputs. Both equations
depend on the explosive-to-rock density ratio: proportional changes in the
two densities preserve their calculated burdens at fixed hole diameter.

| Sampled result | Seven-model range, m |
|---|---:|
| Reference pair: explosive 0.85, rock 4.37 g/cm³ | 1.455865 |
| Minimum, attained by 44 sampled pairs | 1.210189 |
| Maximum: explosive 0.70, rock 5.30 g/cm³ | 2.118704 |

These are grid-dependent structural comparisons. The minimum-range plateau
does not identify an optimal explosive, rock condition, or blast design.
The broad rock-density grid includes uncommon geological endmembers; density
measurement bases must remain consistent with the intended source equation.
The fixed ANFO label does not establish that every sampled explosive density
corresponds to a realizable product with unchanged energy or performance.

The reproducible notebook is
`notebooks/joint_density_sensitivity_comparison.ipynb`. Its three-panel figure
shows both Konya burden surfaces and the seven-model range on the actual
density coordinates. Three saved CSV tables under `data/processed/` contain
model outputs, ensemble summaries, and model response summaries.
Regenerate the CSV files with:

```bash
python scripts/generate_joint_density_artifacts.py
```

The analysis retains the `RESEARCH_COMPARATOR_ONLY` decision gate.

## Analytical Konya density elasticities

The reconstructed Konya equations are also compared through dimensionless
local density elasticities, holding other inputs fixed. For the density
ratio `q = explosive_density / rock_density`, Konya 1972 has explosive-density
elasticity `0.33`, while Konya 1983 has elasticity `q / (q + 0.75)`.
Rock-density elasticity is the negative of explosive-density elasticity
for both equations.

| Model | Reference explosive-density elasticity | Reference rock-density elasticity |
|---|---:|---:|
| Konya 1972 | +0.330000 | -0.330000 |
| Konya 1983 | +0.205936 | -0.205936 |

The reference pair is 0.85 g/cm3 explosive density and 4.37 g/cm3 rock
density, at a hole diameter of 251 mm. The existing 7-by-12 density grid
contains 84 pairs and produces 168 rows for these two equations. Sampled
Konya 1983 explosive-density elasticities range from approximately
0.149733 to 0.425532.

Elasticity describes a differential fractional equation response. Its
percentage interpretation is local. A finite input change generally
requires reevaluating the burden equation. These results do not establish
field sensitivity, predictive accuracy, calibrated uncertainty, or an
operational recommendation.

The [comparison notebook](notebooks/konya_density_elasticity_comparison.ipynb)
shows the analytical ratio response and the sampled density-pair values.
Regenerate the two CSV tables, metadata JSON file, and figure with:

```text
python scripts/generate_konya_density_elasticity_artifacts.py
```

The JSON sidecar preserves units, scenario inputs, sampled intervals,
and interpretation warnings that CSV does not retain. All outputs keep
the `RESEARCH_COMPARATOR_ONLY` decision gate.

<!-- BEGIN PUBLIC API COMPATIBILITY -->
## Public API and compatibility

The supported imports, arguments, defaults, physical units, and research-table
schemas are documented in the [compatibility policy](docs/API_COMPATIBILITY.md)
and [public API reference](docs/PUBLIC_API_REFERENCE.md). A saved JSON baseline
and compatibility tests make unexpected interface changes visible.

Test the normal installed package with:

```text
python scripts/check_wheel_installation.py
```

This creates a temporary environment, verifies wheel imports and metadata,
runs the suite against the installed package, and checks its validator.
Software-interface stability and scientific field validation are distinct;
the research-comparator scope remains in force.
<!-- END PUBLIC API COMPATIBILITY -->

## Decision safeguards

Because independent site-specific validation is not available, the software enforces:

```text
Decision gate: RESEARCH_COMPARATOR_ONLY
Output mode: COMPARATIVE_RANGE_WITH_EVIDENCE_WARNING
Recommended burden: None
```

These safeguards prevent a comparative research result from being misrepresented as an operational blasting recommendation.

## Software structure

Important project components include:

```text
docs/burden_model_research_note.md
src/blastdesign_ai/__init__.py
src/blastdesign_ai/__main__.py
src/blastdesign_ai/decision_contract.py
src/blastdesign_ai/decision_report.py
tests/test_burden.py
tests/test_core.py
tests/test_decision_contract.py
tests/test_decision_report.py
tests/test_public_api.py
tests/test_cli.py
```

The software includes:

- Reusable burden decision-report construction.
- Explicit decision-contract validation.
- A documented public Python package interface.
- A command-line report validator.
- Automated checks for unsupported recommendations and inconsistent model outputs.
- A full test suite with **250 passing tests**.

## Run the automated tests

From Anaconda Prompt on Windows:

```bat
conda activate mining-ai
cd /d F:\Projects\BlastDesign-AI
python -m pytest -v
```

Expected result:

```text
250 passed, 228 subtests passed
```
## Regenerate the integrity manifest

<!-- BEGIN STAGED CHECKSUM POLICY -->
The manifest records selected **staged Git contents**. Stage the intended input
files before generating it. Then stage `CHECKSUMS.sha256` and run
`python scripts/generate_checksums.py --check` before committing.
The [checksum policy](docs/CHECKSUM_MANIFEST.md) explains inventory coverage,
line endings, binary files, and historical outputs requiring recovery.
<!-- END STAGED CHECKSUM POLICY -->

The repository includes a deterministic SHA-256 manifest covering reproducibility-critical source code, tests, notebooks, documentation, source materials, and processed research artifacts.

From the project root, run:

```bat
python scripts\generate_checksums.py
```

This regenerates:

```text
CHECKSUMS.sha256
```

The manifest supports integrity checking and records the exact state of important research files included in a release.
## Validate the research decision report

From the project root:

```bat
blastdesign-validate data\processed\burden_decision_report_step_24_21.json
```

Expected output:

```text
Contract validation: PASSED
Decision policy: research-comparator safeguards enforced
```

## Research limitations

The current project does not claim:

- Independent field validation.
- Site-specific calibration.
- A field-ready blasting recommendation.
- A trained machine-learning model.
- A probabilistically calibrated uncertainty estimate.

The absence of independent operational data is treated as an explicit methodological limitation rather than concealed behind apparently precise numerical outputs.

## Planned development

Future research directions include:

1. Expanding the reconstruction to fragmentation, ground vibration, airblast, and flyrock.
2. Reviewing relevant post-2010 developments in empirical and data-driven blast modeling.
3. Performing systematic sensitivity and scenario analyses.
4. Integrating traceable operational datasets when available.
5. Comparing interpretable machine-learning methods against empirical baselines.
6. Introducing uncertainty calibration only when supported by appropriate validation data.
7. Developing transparent multi-objective mining-engineering decision-support workflows.

The general methodological approach—model provenance, applicability screening, structural disagreement, explicit uncertainty, and decision safeguards—may also be relevant to other mining-engineering problems, including adaptive underground stope dimensioning.

Any extension to stope design would require separate geotechnical models, domain-specific inputs, and independent validation.

## Additional research documentation

See:

```text
docs/burden_model_research_note.md
```

for the detailed research background, evidence classification, numerical results, methodological limitations, and future development directions.

## Author

**Alireza Mehregan**

Mining engineer and research engineer working on computational mining, empirical model reconstruction, uncertainty-aware engineering analysis, and the integration of Python-based data science into mining research.
## License

BlastDesign-AI is released under the [MIT License](LICENSE).
## Copyright Information
Copyright © 2026 Alireza Mehregan. All rights reserved. Licensing terms will be added in a later project release.
