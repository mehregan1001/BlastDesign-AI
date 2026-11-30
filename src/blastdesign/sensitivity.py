"""Controlled sensitivity analyses for reconstructed burden models."""

from __future__ import annotations

from collections.abc import Iterable

import pandas as pd

from .audit import gole_gohar_reference_inputs
from .comparison import evaluate_conventional_burden_models
from .validation import positive_float


DEFAULT_DIAMETER_GRID_MM = tuple(
    float(value)
    for value in range(181, 312, 10)
)

DEFAULT_UCS_GRID_MPA = (
    40.0,
    54.999,
    55.0,
    69.999,
    70.0,
    85.0,
    110.0,
    110.001,
    180.0,
    180.001,
    220.0,
)


DEFAULT_EXPLOSIVE_DENSITY_GRID_G_CM3 = (
    0.70,
    0.75,
    0.80,
    0.85,
    0.90,
    0.95,
    1.00,
)
DEFAULT_ROCK_DENSITY_GRID_G_CM3 = (
    1.80,
    2.10,
    2.40,
    2.60,
    2.75,
    3.00,
    3.30,
    3.75,
    4.00,
    4.37,
    4.80,
    5.30,
)
DEFAULT_ASH_BURDEN_RATIO_GRID = (
    20.0,
    22.5,
    25.0,
    27.5,
    30.0,
    32.5,
    35.0,
    37.5,
    40.0,
)
def build_gole_gohar_ash_burden_ratio_sensitivity_table(
    ash_burden_ratios: Iterable[float] | None = None,
) -> pd.DataFrame:
    """Build a seven-model Ash burden-ratio comparison.

    The dimensionless Ash burden ratio varies while hole diameter
    and all other reconstructed Gole Gohar inputs remain fixed.

    The default grid spans the currently implemented 20–40 interval.
    It is an analytical parameter-sensitivity grid, not a universal
    calibration domain or a recommended operational range.
    """

    if ash_burden_ratios is None:
        raw_values = list(
            DEFAULT_ASH_BURDEN_RATIO_GRID
        )
    else:
        if isinstance(ash_burden_ratios, (str, bytes)):
            raise TypeError(
                "ash_burden_ratios must be an iterable "
                "of numerical values."
            )

        try:
            raw_values = list(ash_burden_ratios)
        except TypeError as error:
            raise TypeError(
                "ash_burden_ratios must be an iterable "
                "of numerical values."
            ) from error

    if not raw_values:
        raise ValueError(
            "At least one Ash burden-ratio value is required."
        )

    ratio_values = [
        positive_float(value, "ash_burden_ratio")
        for value in raw_values
    ]

    if len(set(ratio_values)) != len(ratio_values):
        raise ValueError(
            "Ash burden-ratio values must be unique."
        )

    if any(
        not 20.0 <= ratio <= 40.0
        for ratio in ratio_values
    ):
        raise ValueError(
            "Ash burden-ratio values must be between "
            "20 and 40."
        )

    ratio_values.sort()

    reference_inputs = gole_gohar_reference_inputs()
    reference_ratio = positive_float(
        reference_inputs["ash_burden_ratio"],
        "ash_burden_ratio",
    )

    tables = []

    for ratio in ratio_values:
        scenario_inputs = reference_inputs.copy()
        scenario_inputs["ash_burden_ratio"] = ratio

        model_table = evaluate_conventional_burden_models(
            **scenario_inputs
        )

        model_table.insert(
            0,
            "ash_burden_ratio",
            ratio,
        )

        tables.append(model_table)

    result = pd.concat(tables, ignore_index=True)

    fixed_inputs = reference_inputs.copy()
    fixed_inputs.pop("ash_burden_ratio")

    result.attrs["analysis_type"] = (
        "one_factor_at_a_time"
    )
    result.attrs["varied_parameter"] = (
        "ash_burden_ratio"
    )
    result.attrs["reference_ash_burden_ratio"] = (
        reference_ratio
    )
    result.attrs["fixed_inputs"] = fixed_inputs
    result.attrs["sampled_interval"] = {
        "minimum": ratio_values[0],
        "maximum": ratio_values[-1],
    }
    result.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    result.attrs["parameter_warning"] = (
        "The Ash burden ratio is an empirical model "
        "coefficient. The sampled interval represents "
        "deterministic parameter sensitivity, not calibrated "
        "uncertainty or a recommended operational range."
    )

    return result
def build_gole_gohar_diameter_sensitivity_table(
    hole_diameters_mm: Iterable[float] | None = None,
) -> pd.DataFrame:
    """Build the historical seven-model diameter-sensitivity comparison.
    
    The retained comparison window is greater than 180 mm through 311 mm.
    It selects the Lopez Jimeno large-hole branch. Rustan (1992), Eq. 22,
    reports 89–381 mm; 311 mm remains this study's historical upper limit.

    Supplemental model_source_scope attributes flag sampled Tatiya values
    outside the 25–304 mm interval reported in the article's abstract.
    These attributes cover that diameter check only and are lost in CSV.

    The comparison window is not a universal model-validation domain.
    """

    if hole_diameters_mm is None:
        raw_diameters = list(
            DEFAULT_DIAMETER_GRID_MM
        )
    else:
        if isinstance(
            hole_diameters_mm,
            (str, bytes),
        ):
            raise TypeError(
                "hole_diameters_mm must be an iterable "
                "of numerical values."
            )

        try:
            raw_diameters = list(
                hole_diameters_mm
            )
        except TypeError as error:
            raise TypeError(
                "hole_diameters_mm must be an iterable "
                "of numerical values."
            ) from error

    if not raw_diameters:
        raise ValueError(
            "At least one hole diameter is required."
        )

    diameters = [
        positive_float(
            value,
            "hole_diameter_mm",
        )
        for value in raw_diameters
    ]

    if len(set(diameters)) != len(diameters):
        raise ValueError(
            "Hole-diameter values must be unique."
        )

    for diameter in diameters:
        if not 180.0 < diameter <= 311.0:
            raise ValueError(
                "Diameter sensitivity requires values "
                "greater than 180 mm and no greater "
                "than 311 mm."
            )

    diameters.sort()

    reference_inputs = (
        gole_gohar_reference_inputs()
    )

    tables = []

    for diameter in diameters:
        scenario_inputs = (
            reference_inputs.copy()
        )
        scenario_inputs[
            "hole_diameter_mm"
        ] = diameter

        model_table = (
            evaluate_conventional_burden_models(
                **scenario_inputs
            )
        )

        model_table.insert(
            0,
            "hole_diameter_mm",
            diameter,
        )

        tables.append(model_table)

    result = pd.concat(
        tables,
        ignore_index=True,
    )

    fixed_inputs = reference_inputs.copy()
    reference_diameter = fixed_inputs.pop(
        "hole_diameter_mm"
    )

    result.attrs["analysis_type"] = (
        "one_factor_at_a_time"
    )
    result.attrs["varied_parameter"] = (
        "hole_diameter_mm"
    )
    result.attrs["reference_hole_diameter_mm"] = (
        reference_diameter
    )
    result.attrs["fixed_inputs"] = fixed_inputs
    result.attrs["comparison_window_mm"] = {
        "lower_bound_exclusive": 180.0,
        "upper_bound_inclusive": 311.0,
    }
    result.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    result.attrs["window_warning"] = (
        "The historical comparison window is greater than 180 mm through 311 "
        "mm and selects the Lopez Jimeno large-hole branch. Rustan (1992), "
        "Eq. 22, reports 89–381 mm; 311 mm is the retained study limit. The "
        "Tatiya–Al-Ajmi abstract reports 25–304 mm; sampled values outside "
        "that interval are listed in model_source_scope. The window is not "
        "a universal validation domain for all models."
    )
    result.attrs["model_source_scope"] = {
        "CONV_TATIYA": {
            "parameter": "hole_diameter_mm",
            "reported_interval_mm": {
                "minimum": 25.0,
                "maximum": 304.0,
            },
            "sampled_values_outside_reported_interval_mm": [
                diameter for diameter in diameters
                if not 25.0 <= diameter <= 304.0
            ],
            "source_doi": "10.1080/13895260008953310",
            "evidence_basis": "authors_institutional_abstract",
            "interpretation_warning": (
                "Diameter membership alone does not establish applicability "
                "or validation. The abstract reports ANFO and limestone "
                "trials; the original article's full text remains unchecked. "
                "This metadata is not a complete seven-model scope audit."
            ),
        },
    }

    return result

def build_gole_gohar_rock_density_sensitivity_table(
    rock_densities_g_cm3: Iterable[float] | None = None,
) -> pd.DataFrame:
    """Build a seven-model rock-density comparison.

    Rock density varies while explosive density and all other reconstructed
    Gole Gohar inputs remain fixed.

    The default grid is a broad exploratory computational interval spanning
    common host rocks, low-density rock, and unusually dense ore-rich
    endmembers. It is not a frequency distribution, a universal geological
    range, a model-validation domain, or a recommended operational range.
    Input values must use the density definition intended by the source
    equation and must not mix mineral density with intact-rock bulk density.
    """

    if rock_densities_g_cm3 is None:
        raw_values = list(
            DEFAULT_ROCK_DENSITY_GRID_G_CM3
        )
    else:
        if isinstance(
            rock_densities_g_cm3,
            (str, bytes),
        ):
            raise TypeError(
                "rock_densities_g_cm3 must be an "
                "iterable of numerical values."
            )

        try:
            raw_values = list(
                rock_densities_g_cm3
            )
        except TypeError as error:
            raise TypeError(
                "rock_densities_g_cm3 must be an "
                "iterable of numerical values."
            ) from error

    if not raw_values:
        raise ValueError(
            "At least one rock-density value is required."
        )

    density_values = [
        positive_float(
            value,
            "rock_density_g_cm3",
        )
        for value in raw_values
    ]

    if len(set(density_values)) != len(density_values):
        raise ValueError(
            "Rock-density values must be unique."
        )

    density_values.sort()

    reference_inputs = gole_gohar_reference_inputs()

    explosive_density = positive_float(
        reference_inputs["explosive_density_g_cm3"],
        "explosive_density_g_cm3",
    )

    tables = []

    for rock_density in density_values:
        scenario_inputs = reference_inputs.copy()

        scenario_inputs[
            "rock_density_g_cm3"
        ] = rock_density

        model_table = (
            evaluate_conventional_burden_models(
                **scenario_inputs
            )
        )

        model_table.insert(
            0,
            "rock_density_g_cm3",
            rock_density,
        )

        model_table.insert(
            1,
            "explosive_to_rock_density_ratio",
            explosive_density / rock_density,
        )

        tables.append(model_table)

    result = pd.concat(
        tables,
        ignore_index=True,
    )

    fixed_inputs = reference_inputs.copy()

    reference_rock_density = fixed_inputs.pop(
        "rock_density_g_cm3"
    )

    result.attrs["analysis_type"] = (
        "one_factor_at_a_time"
    )

    result.attrs["varied_parameter"] = (
        "rock_density_g_cm3"
    )

    result.attrs[
        "reference_rock_density_g_cm3"
    ] = reference_rock_density

    result.attrs[
        "reference_explosive_to_rock_density_ratio"
    ] = (
        explosive_density
        / reference_rock_density
    )

    result.attrs["fixed_inputs"] = fixed_inputs

    result.attrs["sampled_interval_g_cm3"] = {
        "minimum": density_values[0],
        "maximum": density_values[-1],
    }

    result.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )

    result.attrs["density_warning"] = (
        "The sampled interval is a broad exploratory computational grid. "
        "Its endpoints include uncommon geological endmembers and do not "
        "represent an equally probable or universally applicable rock-density "
        "range. Mineral, grain, dry-bulk, saturated-bulk, and in-situ density "
        "must not be treated as interchangeable."
    )

    return result
   
def build_gole_gohar_ucs_sensitivity_table(
    ucs_values_mpa: Iterable[float] | None = None,
) -> pd.DataFrame:
    """Build a seven-model UCS-sensitivity comparison.

    The default grid explicitly samples the strength-class boundaries
    used by Lopez Jimeno and Tatiya-Al-Ajmi, including values immediately
    below and above the discontinuities.

    The sampled interval is a classification probe, not a universal
    validation domain for all models.
    """

    if ucs_values_mpa is None:
        raw_values = list(DEFAULT_UCS_GRID_MPA)
    else:
        if isinstance(ucs_values_mpa, (str, bytes)):
            raise TypeError(
                "ucs_values_mpa must be an iterable "
                "of numerical values."
            )

        try:
            raw_values = list(ucs_values_mpa)
        except TypeError as error:
            raise TypeError(
                "ucs_values_mpa must be an iterable "
                "of numerical values."
            ) from error

    if not raw_values:
        raise ValueError(
            "At least one UCS value is required."
        )

    ucs_values = [
        positive_float(value, "ucs_mpa")
        for value in raw_values
    ]

    if len(set(ucs_values)) != len(ucs_values):
        raise ValueError(
            "UCS values must be unique."
        )

    ucs_values.sort()

    reference_inputs = gole_gohar_reference_inputs()
    tables = []

    for ucs in ucs_values:
        scenario_inputs = reference_inputs.copy()
        scenario_inputs["ucs_mpa"] = ucs

        model_table = evaluate_conventional_burden_models(
            **scenario_inputs
        )

        model_table.insert(
            0,
            "ucs_mpa",
            ucs,
        )

        tables.append(model_table)

    result = pd.concat(
        tables,
        ignore_index=True,
    )

    fixed_inputs = reference_inputs.copy()
    reference_ucs = fixed_inputs.pop("ucs_mpa")

    result.attrs["analysis_type"] = (
        "one_factor_at_a_time"
    )
    result.attrs["varied_parameter"] = "ucs_mpa"
    result.attrs["reference_ucs_mpa"] = reference_ucs
    result.attrs["fixed_inputs"] = fixed_inputs
    result.attrs["sampled_interval_mpa"] = {
        "minimum": ucs_values[0],
        "maximum": ucs_values[-1],
    }
    result.attrs["classification_boundaries_mpa"] = {
        "lopez_jimeno": (70.0, 180.0),
        "tatiya_al_ajmi": (55.0, 110.0),
    }
    result.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    result.attrs["boundary_warning"] = (
        "The grid probes discrete strength-class transitions. "
        "It is not a continuous material-response model or a "
        "universal validation domain."
    )

    return result


def build_gole_gohar_explosive_density_sensitivity_table(
    explosive_densities_g_cm3: Iterable[float] | None = None,
) -> pd.DataFrame:
    """Build a seven-model explosive-density comparison.

    Explosive density varies while rock density and all other
    reconstructed Gole Gohar inputs remain fixed.

    The default grid is an exploratory computational window
    around the reference density. It is not a universal
    validation domain or a recommended operational range.
    """

    if explosive_densities_g_cm3 is None:
        raw_values = list(
            DEFAULT_EXPLOSIVE_DENSITY_GRID_G_CM3
        )
    else:
        if isinstance(
            explosive_densities_g_cm3,
            (str, bytes),
        ):
            raise TypeError(
                "explosive_densities_g_cm3 must be an "
                "iterable of numerical values."
            )

        try:
            raw_values = list(
                explosive_densities_g_cm3
            )
        except TypeError as error:
            raise TypeError(
                "explosive_densities_g_cm3 must be an "
                "iterable of numerical values."
            ) from error

    if not raw_values:
        raise ValueError(
            "At least one explosive-density value is required."
        )

    density_values = [
        positive_float(
            value,
            "explosive_density_g_cm3",
        )
        for value in raw_values
    ]

    if len(set(density_values)) != len(density_values):
        raise ValueError(
            "Explosive-density values must be unique."
        )

    density_values.sort()

    reference_inputs = gole_gohar_reference_inputs()

    rock_density = positive_float(
        reference_inputs["rock_density_g_cm3"],
        "rock_density_g_cm3",
    )

    tables = []

    for explosive_density in density_values:
        scenario_inputs = reference_inputs.copy()

        scenario_inputs[
            "explosive_density_g_cm3"
        ] = explosive_density

        model_table = (
            evaluate_conventional_burden_models(
                **scenario_inputs
            )
        )

        model_table.insert(
            0,
            "explosive_density_g_cm3",
            explosive_density,
        )

        model_table.insert(
            1,
            "explosive_to_rock_density_ratio",
            explosive_density / rock_density,
        )

        tables.append(model_table)

    result = pd.concat(
        tables,
        ignore_index=True,
    )

    fixed_inputs = reference_inputs.copy()

    reference_explosive_density = fixed_inputs.pop(
        "explosive_density_g_cm3"
    )

    result.attrs["analysis_type"] = (
        "one_factor_at_a_time"
    )

    result.attrs["varied_parameter"] = (
        "explosive_density_g_cm3"
    )

    result.attrs[
        "reference_explosive_density_g_cm3"
    ] = reference_explosive_density

    result.attrs[
        "reference_explosive_to_rock_density_ratio"
    ] = (
        reference_explosive_density
        / rock_density
    )

    result.attrs["fixed_inputs"] = fixed_inputs

    result.attrs["sampled_interval_g_cm3"] = {
        "minimum": density_values[0],
        "maximum": density_values[-1],
    }

    result.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )

    result.attrs["density_warning"] = (
        "The sampled interval is an exploratory computational "
        "window around the reference value. It is not a "
        "recommended explosive-density range or a universal "
        "model-validation domain."
    )

    return result
    
_REQUIRED_SENSITIVITY_COLUMNS = {
    "hole_diameter_mm",
    "model_id",
    "model_name",
    "burden_m",
}


def _validate_sensitivity_table(
    sensitivity_table: pd.DataFrame,
) -> None:
    """Validate the structure of a seven-model sensitivity table."""

    if not isinstance(
        sensitivity_table,
        pd.DataFrame,
    ):
        raise TypeError(
            "sensitivity_table must be a pandas DataFrame."
        )

    missing_columns = (
        _REQUIRED_SENSITIVITY_COLUMNS.difference(
            sensitivity_table.columns
        )
    )

    if missing_columns:
        raise ValueError(
            "Missing sensitivity-table columns: "
            f"{sorted(missing_columns)}"
        )

    if sensitivity_table.empty:
        raise ValueError(
            "The sensitivity table must not be empty."
        )

    if sensitivity_table.duplicated(
        subset=[
            "hole_diameter_mm",
            "model_id",
        ]
    ).any():
        raise ValueError(
            "The sensitivity table contains duplicate "
            "diameter-model combinations."
        )

    model_counts = (
        sensitivity_table.groupby(
            "hole_diameter_mm"
        )["model_id"]
        .nunique()
    )

    if not model_counts.eq(7).all():
        raise ValueError(
            "Every diameter must contain exactly seven "
            "unique burden models."
        )


def build_diameter_ensemble_summary(
    sensitivity_table: pd.DataFrame,
) -> pd.DataFrame:
    """Summarize deterministic model disagreement by diameter."""

    _validate_sensitivity_table(
        sensitivity_table
    )

    summary = (
        sensitivity_table.groupby(
            "hole_diameter_mm",
            as_index=False,
        )
        .agg(
            model_count=(
                "model_id",
                "nunique",
            ),
            mean_burden_m=(
                "burden_m",
                "mean",
            ),
            median_burden_m=(
                "burden_m",
                "median",
            ),
            minimum_burden_m=(
                "burden_m",
                "min",
            ),
            maximum_burden_m=(
                "burden_m",
                "max",
            ),
        )
        .sort_values("hole_diameter_mm")
        .reset_index(drop=True)
    )

    summary["range_m"] = (
        summary["maximum_burden_m"]
        - summary["minimum_burden_m"]
    )

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    summary.attrs["interpretation_warning"] = (
        "The reported ranges represent deterministic "
        "model-form disagreement, not confidence intervals."
    )

    return summary


def build_model_diameter_response_summary(
    sensitivity_table: pd.DataFrame,
    reference_diameter_mm: float = 251.0,
) -> pd.DataFrame:
    """Summarize each model's response across the diameter window."""

    _validate_sensitivity_table(
        sensitivity_table
    )

    reference_diameter = positive_float(
        reference_diameter_mm,
        "reference_diameter_mm",
    )

    rows = []

    for model_id, group in (
        sensitivity_table.groupby(
            "model_id",
            sort=False,
        )
    ):
        model_names = (
            group["model_name"]
            .drop_duplicates()
            .tolist()
        )

        if len(model_names) != 1:
            raise ValueError(
                f"Model {model_id!r} has inconsistent names."
            )

        ordered = (
            group.sort_values(
                "hole_diameter_mm"
            )
            .reset_index(drop=True)
        )

        reference_rows = ordered[
            ordered["hole_diameter_mm"].eq(
                reference_diameter
            )
        ]

        if len(reference_rows) != 1:
            raise ValueError(
                f"Model {model_id!r} must contain exactly "
                f"one row at {reference_diameter} mm."
            )

        lower_row = ordered.iloc[0]
        upper_row = ordered.iloc[-1]
        reference_row = reference_rows.iloc[0]

        lower_burden = float(
            lower_row["burden_m"]
        )
        upper_burden = float(
            upper_row["burden_m"]
        )
        endpoint_change = (
            upper_burden - lower_burden
        )

        rows.append(
            {
                "model_id": str(model_id),
                "model_name": model_names[0],
                "lower_diameter_mm": float(
                    lower_row[
                        "hole_diameter_mm"
                    ]
                ),
                "upper_diameter_mm": float(
                    upper_row[
                        "hole_diameter_mm"
                    ]
                ),
                "burden_at_lower_endpoint_m": (
                    lower_burden
                ),
                "reference_diameter_mm": (
                    reference_diameter
                ),
                "reference_burden_m": float(
                    reference_row["burden_m"]
                ),
                "burden_at_upper_endpoint_m": (
                    upper_burden
                ),
                "endpoint_change_m": (
                    endpoint_change
                ),
                "endpoint_change_percent": (
                    endpoint_change
                    / lower_burden
                    * 100.0
                ),
                "burden_range_m": float(
                    ordered["burden_m"].max()
                    - ordered["burden_m"].min()
                ),
            }
        )

    summary = pd.DataFrame(rows)

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    summary.attrs["interpretation_warning"] = (
        "Endpoint changes describe deterministic equation "
        "responses and do not establish predictive accuracy."
    )

    return summary


_REQUIRED_UCS_SENSITIVITY_COLUMNS = {
    "ucs_mpa",
    "model_id",
    "model_name",
    "burden_m",
}


def _validate_ucs_sensitivity_table(
    sensitivity_table: pd.DataFrame,
) -> None:
    """Validate a seven-model UCS-sensitivity table."""

    if not isinstance(sensitivity_table, pd.DataFrame):
        raise TypeError(
            "sensitivity_table must be a pandas DataFrame."
        )

    missing_columns = (
        _REQUIRED_UCS_SENSITIVITY_COLUMNS.difference(
            sensitivity_table.columns
        )
    )

    if missing_columns:
        raise ValueError(
            "Missing UCS-sensitivity columns: "
            f"{sorted(missing_columns)}"
        )

    if sensitivity_table.empty:
        raise ValueError(
            "The UCS-sensitivity table must not be empty."
        )

    if sensitivity_table.duplicated(
        subset=["ucs_mpa", "model_id"]
    ).any():
        raise ValueError(
            "The UCS-sensitivity table contains duplicate "
            "UCS-model combinations."
        )

    model_counts = (
        sensitivity_table.groupby("ucs_mpa")["model_id"]
        .nunique()
    )

    if not model_counts.eq(7).all():
        raise ValueError(
            "Every UCS value must contain exactly seven "
            "unique burden models."
        )


def build_ucs_ensemble_summary(
    sensitivity_table: pd.DataFrame,
) -> pd.DataFrame:
    """Summarize deterministic model disagreement by UCS."""

    _validate_ucs_sensitivity_table(sensitivity_table)

    summary = (
        sensitivity_table.groupby(
            "ucs_mpa",
            as_index=False,
        )
        .agg(
            model_count=("model_id", "nunique"),
            mean_burden_m=("burden_m", "mean"),
            median_burden_m=("burden_m", "median"),
            minimum_burden_m=("burden_m", "min"),
            maximum_burden_m=("burden_m", "max"),
        )
        .sort_values("ucs_mpa")
        .reset_index(drop=True)
    )

    summary["range_m"] = (
        summary["maximum_burden_m"]
        - summary["minimum_burden_m"]
    )

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    summary.attrs["interpretation_warning"] = (
        "Changes reflect discrete empirical strength-class "
        "transitions and model-form disagreement, not "
        "calibrated predictive uncertainty."
    )

    return summary


def build_model_ucs_response_summary(
    sensitivity_table: pd.DataFrame,
    reference_ucs_mpa: float = 85.0,
) -> pd.DataFrame:
    """Summarize each model's response across sampled UCS classes."""

    _validate_ucs_sensitivity_table(sensitivity_table)

    reference_ucs = positive_float(
        reference_ucs_mpa,
        "reference_ucs_mpa",
    )

    rows = []

    for model_id, group in sensitivity_table.groupby(
        "model_id",
        sort=False,
    ):
        model_names = (
            group["model_name"]
            .drop_duplicates()
            .tolist()
        )

        if len(model_names) != 1:
            raise ValueError(
                f"Model {model_id!r} has inconsistent names."
            )

        ordered = (
            group.sort_values("ucs_mpa")
            .reset_index(drop=True)
        )

        reference_rows = ordered[
            ordered["ucs_mpa"].eq(reference_ucs)
        ]

        if len(reference_rows) != 1:
            raise ValueError(
                f"Model {model_id!r} must contain exactly "
                f"one row at {reference_ucs} MPa."
            )

        burdens = ordered["burden_m"].astype(float)
        distinct_burden_count = int(burdens.nunique())

        rows.append(
            {
                "model_id": str(model_id),
                "model_name": model_names[0],
                "distinct_burden_count": (
                    distinct_burden_count
                ),
                "responds_to_ucs": (
                    distinct_burden_count > 1
                ),
                "reference_ucs_mpa": reference_ucs,
                "reference_burden_m": float(
                    reference_rows.iloc[0]["burden_m"]
                ),
                "minimum_burden_m": float(
                    burdens.min()
                ),
                "maximum_burden_m": float(
                    burdens.max()
                ),
                "burden_range_m": float(
                    burdens.max() - burdens.min()
                ),
            }
        )

    summary = pd.DataFrame(rows)

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    summary.attrs["interpretation_warning"] = (
        "A model response indicates deterministic equation "
        "dependence on UCS classes, not predictive accuracy."
    )

    return summary
_REQUIRED_EXPLOSIVE_DENSITY_COLUMNS = {
    "explosive_density_g_cm3",
    "explosive_to_rock_density_ratio",
    "model_id",
    "model_name",
    "burden_m",
}


def _validate_explosive_density_table(
    sensitivity_table: pd.DataFrame,
) -> None:
    """Validate a seven-model explosive-density table."""

    if not isinstance(
        sensitivity_table,
        pd.DataFrame,
    ):
        raise TypeError(
            "sensitivity_table must be a pandas DataFrame."
        )

    missing_columns = (
        _REQUIRED_EXPLOSIVE_DENSITY_COLUMNS.difference(
            sensitivity_table.columns
        )
    )

    if missing_columns:
        raise ValueError(
            "Missing explosive-density columns: "
            f"{sorted(missing_columns)}"
        )

    if sensitivity_table.empty:
        raise ValueError(
            "The explosive-density table must not be empty."
        )

    if sensitivity_table.duplicated(
        subset=[
            "explosive_density_g_cm3",
            "model_id",
        ]
    ).any():
        raise ValueError(
            "The explosive-density table contains duplicate "
            "density-model combinations."
        )

    model_counts = (
        sensitivity_table.groupby(
            "explosive_density_g_cm3"
        )["model_id"]
        .nunique()
    )

    if not model_counts.eq(7).all():
        raise ValueError(
            "Every explosive-density value must contain "
            "exactly seven unique burden models."
        )

    ratio_counts = (
        sensitivity_table.groupby(
            "explosive_density_g_cm3"
        )["explosive_to_rock_density_ratio"]
        .nunique()
    )

    if not ratio_counts.eq(1).all():
        raise ValueError(
            "Each explosive-density value must have exactly "
            "one density ratio."
        )


def build_explosive_density_ensemble_summary(
    sensitivity_table: pd.DataFrame,
) -> pd.DataFrame:
    """Summarize model disagreement by explosive density."""

    _validate_explosive_density_table(
        sensitivity_table
    )

    summary = (
        sensitivity_table.groupby(
            [
                "explosive_density_g_cm3",
                "explosive_to_rock_density_ratio",
            ],
            as_index=False,
        )
        .agg(
            model_count=(
                "model_id",
                "nunique",
            ),
            mean_burden_m=(
                "burden_m",
                "mean",
            ),
            median_burden_m=(
                "burden_m",
                "median",
            ),
            minimum_burden_m=(
                "burden_m",
                "min",
            ),
            maximum_burden_m=(
                "burden_m",
                "max",
            ),
        )
        .sort_values(
            "explosive_density_g_cm3"
        )
        .reset_index(drop=True)
    )

    summary["range_m"] = (
        summary["maximum_burden_m"]
        - summary["minimum_burden_m"]
    )

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )

    summary.attrs["interpretation_warning"] = (
        "Changes represent deterministic equation responses "
        "and model-form disagreement, not calibrated "
        "predictive uncertainty."
    )

    return summary


def build_model_explosive_density_response_summary(
    sensitivity_table: pd.DataFrame,
    reference_explosive_density_g_cm3: float = 0.85,
) -> pd.DataFrame:
    """Summarize each model's explosive-density response."""

    _validate_explosive_density_table(
        sensitivity_table
    )

    reference_density = positive_float(
        reference_explosive_density_g_cm3,
        "reference_explosive_density_g_cm3",
    )

    rows = []

    for model_id, group in sensitivity_table.groupby(
        "model_id",
        sort=False,
    ):
        model_names = (
            group["model_name"]
            .drop_duplicates()
            .tolist()
        )

        if len(model_names) != 1:
            raise ValueError(
                f"Model {model_id!r} has inconsistent names."
            )

        ordered = (
            group.sort_values(
                "explosive_density_g_cm3"
            )
            .reset_index(drop=True)
        )

        reference_rows = ordered[
            ordered["explosive_density_g_cm3"].eq(
                reference_density
            )
        ]

        if len(reference_rows) != 1:
            raise ValueError(
                f"Model {model_id!r} must contain exactly "
                f"one row at {reference_density} g/cm3."
            )

        lower_row = ordered.iloc[0]
        upper_row = ordered.iloc[-1]
        reference_row = reference_rows.iloc[0]

        burdens = ordered["burden_m"].astype(float)

        lower_burden = float(
            lower_row["burden_m"]
        )

        upper_burden = float(
            upper_row["burden_m"]
        )

        endpoint_change = (
            upper_burden - lower_burden
        )

        distinct_burden_count = int(
            burdens.nunique()
        )

        rows.append(
            {
                "model_id": str(model_id),
                "model_name": model_names[0],
                "distinct_burden_count": (
                    distinct_burden_count
                ),
                "responds_to_explosive_density": (
                    distinct_burden_count > 1
                ),
                "lower_explosive_density_g_cm3": float(
                    lower_row[
                        "explosive_density_g_cm3"
                    ]
                ),
                "upper_explosive_density_g_cm3": float(
                    upper_row[
                        "explosive_density_g_cm3"
                    ]
                ),
                "burden_at_lower_endpoint_m": (
                    lower_burden
                ),
                "reference_explosive_density_g_cm3": (
                    reference_density
                ),
                "reference_density_ratio": float(
                    reference_row[
                        "explosive_to_rock_density_ratio"
                    ]
                ),
                "reference_burden_m": float(
                    reference_row["burden_m"]
                ),
                "burden_at_upper_endpoint_m": (
                    upper_burden
                ),
                "endpoint_change_m": (
                    endpoint_change
                ),
                "endpoint_change_percent": (
                    endpoint_change
                    / lower_burden
                    * 100.0
                ),
                "burden_range_m": float(
                    burdens.max() - burdens.min()
                ),
            }
        )

    summary = pd.DataFrame(rows)

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )

    summary.attrs["interpretation_warning"] = (
        "A model response indicates deterministic dependence "
        "on the explosive-to-rock density ratio, not "
        "predictive accuracy."
    )

    return summary

_REQUIRED_ROCK_DENSITY_COLUMNS = {
    "rock_density_g_cm3",
    "explosive_to_rock_density_ratio",
    "model_id",
    "model_name",
    "burden_m",
}


def _validate_rock_density_table(
    sensitivity_table: pd.DataFrame,
) -> None:
    """Validate a seven-model rock-density table."""

    if not isinstance(
        sensitivity_table,
        pd.DataFrame,
    ):
        raise TypeError(
            "sensitivity_table must be a pandas DataFrame."
        )

    missing_columns = (
        _REQUIRED_ROCK_DENSITY_COLUMNS.difference(
            sensitivity_table.columns
        )
    )

    if missing_columns:
        raise ValueError(
            "Missing rock-density columns: "
            f"{sorted(missing_columns)}"
        )

    if sensitivity_table.empty:
        raise ValueError(
            "The rock-density table must not be empty."
        )

    if sensitivity_table.duplicated(
        subset=[
            "rock_density_g_cm3",
            "model_id",
        ]
    ).any():
        raise ValueError(
            "The rock-density table contains duplicate "
            "density-model combinations."
        )

    model_counts = (
        sensitivity_table.groupby(
            "rock_density_g_cm3"
        )["model_id"]
        .nunique()
    )

    if not model_counts.eq(7).all():
        raise ValueError(
            "Every rock-density value must contain "
            "exactly seven unique burden models."
        )

    ratio_counts = (
        sensitivity_table.groupby(
            "rock_density_g_cm3"
        )["explosive_to_rock_density_ratio"]
        .nunique()
    )

    if not ratio_counts.eq(1).all():
        raise ValueError(
            "Each rock-density value must have exactly "
            "one density ratio."
        )


def build_rock_density_ensemble_summary(
    sensitivity_table: pd.DataFrame,
) -> pd.DataFrame:
    """Summarize model disagreement by rock density."""

    _validate_rock_density_table(
        sensitivity_table
    )

    summary = (
        sensitivity_table.groupby(
            [
                "rock_density_g_cm3",
                "explosive_to_rock_density_ratio",
            ],
            as_index=False,
        )
        .agg(
            model_count=(
                "model_id",
                "nunique",
            ),
            mean_burden_m=(
                "burden_m",
                "mean",
            ),
            median_burden_m=(
                "burden_m",
                "median",
            ),
            minimum_burden_m=(
                "burden_m",
                "min",
            ),
            maximum_burden_m=(
                "burden_m",
                "max",
            ),
        )
        .sort_values(
            "rock_density_g_cm3"
        )
        .reset_index(drop=True)
    )

    summary["range_m"] = (
        summary["maximum_burden_m"]
        - summary["minimum_burden_m"]
    )

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )

    summary.attrs["interpretation_warning"] = (
        "Changes represent deterministic equation responses "
        "and model-form disagreement, not calibrated "
        "predictive uncertainty."
    )

    return summary

def build_model_rock_density_response_summary(
    sensitivity_table: pd.DataFrame,
    reference_rock_density_g_cm3: float = 4.37,
) -> pd.DataFrame:
    """Summarize each model's rock-density response."""

    _validate_rock_density_table(
        sensitivity_table
    )

    reference_density = positive_float(
        reference_rock_density_g_cm3,
        "reference_rock_density_g_cm3",
    )

    rows = []

    for model_id, group in sensitivity_table.groupby(
        "model_id",
        sort=False,
    ):
        model_names = (
            group["model_name"]
            .drop_duplicates()
            .tolist()
        )

        if len(model_names) != 1:
            raise ValueError(
                f"Model {model_id!r} has inconsistent names."
            )

        ordered = (
            group.sort_values(
                "rock_density_g_cm3"
            )
            .reset_index(drop=True)
        )

        reference_rows = ordered[
            ordered["rock_density_g_cm3"].eq(
                reference_density
            )
        ]

        if len(reference_rows) != 1:
            raise ValueError(
                f"Model {model_id!r} must contain exactly "
                f"one row at {reference_density} g/cm3."
            )

        lower_row = ordered.iloc[0]
        upper_row = ordered.iloc[-1]
        reference_row = reference_rows.iloc[0]

        burdens = ordered["burden_m"].astype(float)

        lower_burden = float(
            lower_row["burden_m"]
        )

        upper_burden = float(
            upper_row["burden_m"]
        )

        endpoint_change = (
            upper_burden - lower_burden
        )

        distinct_burden_count = int(
            burdens.nunique()
        )

        rows.append(
            {
                "model_id": str(model_id),
                "model_name": model_names[0],
                "distinct_burden_count": (
                    distinct_burden_count
                ),
                "responds_to_rock_density": (
                    distinct_burden_count > 1
                ),
                "lower_rock_density_g_cm3": float(
                    lower_row["rock_density_g_cm3"]
                ),
                "upper_rock_density_g_cm3": float(
                    upper_row["rock_density_g_cm3"]
                ),
                "burden_at_lower_endpoint_m": (
                    lower_burden
                ),
                "reference_rock_density_g_cm3": (
                    reference_density
                ),
                "reference_density_ratio": float(
                    reference_row[
                        "explosive_to_rock_density_ratio"
                    ]
                ),
                "reference_burden_m": float(
                    reference_row["burden_m"]
                ),
                "burden_at_upper_endpoint_m": (
                    upper_burden
                ),
                "endpoint_change_m": (
                    endpoint_change
                ),
                "endpoint_change_percent": (
                    endpoint_change
                    / lower_burden
                    * 100.0
                ),
                "burden_range_m": float(
                    burdens.max() - burdens.min()
                ),
            }
        )

    summary = pd.DataFrame(rows)

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )

    summary.attrs["interpretation_warning"] = (
        "A model response indicates deterministic dependence "
        "on the explosive-to-rock density ratio, not "
        "predictive accuracy."
    )

    return summary

_REQUIRED_ASH_BURDEN_RATIO_COLUMNS = {
    "ash_burden_ratio",
    "model_id",
    "model_name",
    "burden_m",
}


def _validate_ash_burden_ratio_table(
    sensitivity_table: pd.DataFrame,
) -> None:
    """Validate a seven-model Ash burden-ratio table."""

    if not isinstance(sensitivity_table, pd.DataFrame):
        raise TypeError(
            "sensitivity_table must be a pandas DataFrame."
        )

    missing_columns = (
        _REQUIRED_ASH_BURDEN_RATIO_COLUMNS.difference(
            sensitivity_table.columns
        )
    )

    if missing_columns:
        raise ValueError(
            "Missing Ash burden-ratio columns: "
            f"{sorted(missing_columns)}"
        )

    if sensitivity_table.empty:
        raise ValueError(
            "The Ash burden-ratio table must not be empty."
        )

    if sensitivity_table.duplicated(
        subset=[
            "ash_burden_ratio",
            "model_id",
        ]
    ).any():
        raise ValueError(
            "The Ash burden-ratio table contains duplicate "
            "ratio-model combinations."
        )

    model_counts = sensitivity_table.groupby(
        "ash_burden_ratio"
    )["model_id"].nunique()

    if not model_counts.eq(7).all():
        raise ValueError(
            "Every Ash burden-ratio value must contain "
            "exactly seven unique burden models."
        )


def build_ash_burden_ratio_ensemble_summary(
    sensitivity_table: pd.DataFrame,
) -> pd.DataFrame:
    """Summarize model disagreement by Ash burden ratio."""

    _validate_ash_burden_ratio_table(
        sensitivity_table
    )

    summary = (
        sensitivity_table.groupby(
            "ash_burden_ratio",
            as_index=False,
        )
        .agg(
            model_count=(
                "model_id",
                "nunique",
            ),
            mean_burden_m=(
                "burden_m",
                "mean",
            ),
            median_burden_m=(
                "burden_m",
                "median",
            ),
            minimum_burden_m=(
                "burden_m",
                "min",
            ),
            maximum_burden_m=(
                "burden_m",
                "max",
            ),
        )
        .sort_values("ash_burden_ratio")
        .reset_index(drop=True)
    )

    summary["range_m"] = (
        summary["maximum_burden_m"]
        - summary["minimum_burden_m"]
    )

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    summary.attrs["interpretation_warning"] = (
        "Changes represent deterministic response to an "
        "empirical model coefficient and structural "
        "model disagreement, not calibrated predictive "
        "uncertainty."
    )

    return summary


def build_model_ash_burden_ratio_response_summary(
    sensitivity_table: pd.DataFrame,
    reference_ash_burden_ratio: float = 25.0,
) -> pd.DataFrame:
    """Summarize each model's Ash burden-ratio response."""

    _validate_ash_burden_ratio_table(
        sensitivity_table
    )

    reference_ratio = positive_float(
        reference_ash_burden_ratio,
        "reference_ash_burden_ratio",
    )

    rows = []

    for model_id, group in sensitivity_table.groupby(
        "model_id",
        sort=False,
    ):
        model_names = (
            group["model_name"]
            .drop_duplicates()
            .tolist()
        )

        if len(model_names) != 1:
            raise ValueError(
                f"Model {model_id!r} has inconsistent names."
            )

        ordered = (
            group.sort_values("ash_burden_ratio")
            .reset_index(drop=True)
        )

        reference_rows = ordered[
            ordered["ash_burden_ratio"].eq(
                reference_ratio
            )
        ]

        if len(reference_rows) != 1:
            raise ValueError(
                f"Model {model_id!r} must contain exactly "
                f"one row at Ash burden ratio "
                f"{reference_ratio}."
            )

        lower_row = ordered.iloc[0]
        upper_row = ordered.iloc[-1]
        reference_row = reference_rows.iloc[0]

        burdens = ordered["burden_m"].astype(float)

        lower_burden = float(
            lower_row["burden_m"]
        )
        upper_burden = float(
            upper_row["burden_m"]
        )
        endpoint_change = (
            upper_burden - lower_burden
        )
        distinct_burden_count = int(
            burdens.nunique()
        )

        rows.append(
            {
                "model_id": str(model_id),
                "model_name": model_names[0],
                "distinct_burden_count": (
                    distinct_burden_count
                ),
                "responds_to_ash_burden_ratio": (
                    distinct_burden_count > 1
                ),
                "lower_ash_burden_ratio": float(
                    lower_row["ash_burden_ratio"]
                ),
                "upper_ash_burden_ratio": float(
                    upper_row["ash_burden_ratio"]
                ),
                "burden_at_lower_endpoint_m": (
                    lower_burden
                ),
                "reference_ash_burden_ratio": (
                    reference_ratio
                ),
                "reference_burden_m": float(
                    reference_row["burden_m"]
                ),
                "burden_at_upper_endpoint_m": (
                    upper_burden
                ),
                "endpoint_change_m": (
                    endpoint_change
                ),
                "endpoint_change_percent": (
                    endpoint_change
                    / lower_burden
                    * 100.0
                ),
                "burden_range_m": float(
                    burdens.max() - burdens.min()
                ),
            }
        )

    summary = pd.DataFrame(rows)

    summary.attrs["decision_gate"] = (
        "RESEARCH_COMPARATOR_ONLY"
    )
    summary.attrs["interpretation_warning"] = (
        "A model response indicates deterministic "
        "dependence on the Ash burden coefficient, "
        "not predictive accuracy or field validation."
    )

    return summary
