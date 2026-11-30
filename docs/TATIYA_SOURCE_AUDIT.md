# Tatiya-Al-Ajmi coefficient and diameter-scope audit

Review date: 30 November 2026.

## Evidence and access limits

Ratan Raj Tatiya's *Surface and Underground Excavations: Methods, Techniques
and Equipment*, second edition (CRC Press/Balkema, 2013), printed p. 705,
Section 17.5.5.4, Eq. 17.17, was visually inspected. It reproduces the quadratic
and its three coefficient sets. Printed p. 752, reference 26, links the account
to the 2000 Tatiya-Al-Ajmi article. This is a later account by one of the
authors; the full 2000 article was not obtained or inspected.

The book identifies `d` as hole diameter in metres and `B` as burden in metres:

```text
B = a d^2 + b d + c
```

| UCS class, MPa | a, 1/m | b, dimensionless | c, m |
|---|---:|---:|---:|
| below 55 | -40 | 35.9 | 0.45 |
| 55 through 110 | -30 | 29.4 | 0.35 |
| above 110 | -20 | 24.1 | 0.30 |

All signs, values, and units agree with the reconstruction. The account
describes ANFO and limestone trials and discusses calibration for transfer.
It does not establish applicability to the project's iron-ore reference case.
The preceding Atlas Copco geometry discussion is not treated here as a newly
verified universal constraint on this polynomial.

The [authors' institutional record](https://squ.elsevierpure.com/en/publications/evaluation-of-the-atlas-copco-relation-between-burden-and-blast-h/)
for the 2000 article reports diameters **25-304 mm**, ANFO, and trials at two
Omani limestone mines. That interval is recorded as an abstract-reported scope,
not a complete validation domain. The book page labels burden but does not
complete practical/maximum/nominal target harmonization across all seven models.

## Consequence for the retained comparison

The historical default diameter grid contains 14 values from 181 to 311 mm.
Its **311 mm** sample exceeds the abstract-reported upper endpoint. At that
sample the Tatiya result is an extrapolated equation output relative to this
reported interval. The 251 mm reference diameter is within the interval;
diameter membership alone does not establish transferability or field accuracy.

The diameter-table builder now supplies supplemental
`table.attrs["model_source_scope"]["CONV_TATIYA"]` metadata containing the
reported interval, sampled values outside it, DOI, evidence basis, and a warning.
The default outside list is `[311.0]`; custom grids are checked against their
actual sampled diameters. This is a Tatiya diameter check, not a declaration
that the other six models' source conditions have been satisfied.

CSV does not retain DataFrame attributes. Users of the saved numerical tables
must retain this audit and its scope note alongside those tables. The existing
CSV files and notebooks remain historical numerical records, not newly
executed or validated outputs of this source review.

## Compatibility and checks

- The scalar polynomial, coefficients, accepted arguments, reference inputs,
  sampling grid, DataFrame columns, and numerical artifacts are unchanged.
- The scalar function still accepts positive diameters without a range screen;
  its docstring now states that limitation. It still enforces ANFO.
- Source-based regression cases check all three coefficient sets and metric
  conversion. Boundary and custom-grid checks exercise the new diagnostic.
- Existing API-baseline and saved-artifact tests check compatibility and numbers.
  Neither those tests nor source transcription measure predictive accuracy.

No version, release date, historical tier, or published tag is changed. The
decision gate remains `RESEARCH_COMPARATOR_ONLY`.

## Source locators

- Tatiya (2013), ISBN 978-0-415-62119-9:
  [publisher record](https://www.routledge.com/Surface-and-Underground-Excavations-Methods-Techniques-and-Equipment/Tatiya/p/book/9780415621199).
  The inspected [PDF copy](https://minemountain.in/assets/uploads/attachment_36061686899462.pdf)
  has 886 pages; printed pp. 705 and 752 are PDF pages 744 and 791.
  Its SHA-256 is
  `466d60b8a66f678dbc4e9a1c11222b9e89a7e0a67374cfd5be51f761ebcab1fb`.
  The copyrighted book is not redistributed in this repository.
- Tatiya, R.R., and Al-Ajmi, A. (2000), *International Journal of Surface Mining,
  Reclamation and Environment*, 14(2), 151-160,
  [DOI: 10.1080/13895260008953310](https://doi.org/10.1080/13895260008953310).
  Only the institutional abstract and publication metadata were inspected.
