"""Source transcription and diameter-scope checks; no field-accuracy claim."""

import pytest

from blastdesign import (
    build_gole_gohar_diameter_sensitivity_table,
    tatiya_al_ajmi_burden,
    tatiya_al_ajmi_coefficients,
)


@pytest.mark.parametrize(
    "ucs, source_coefficients, expected_burden_m",
    [
        (40.0, (-40.0, 35.9, 0.45), 6.940860),
        (85.0, (-30.0, 29.4, 0.35), 5.839370),
        (150.0, (-20.0, 24.1, 0.30), 5.089080),
    ],
)
def test_coefficients_and_metric_conversion_match_author_book(
    ucs, source_coefficients, expected_burden_m,
):
    # Tatiya (2013), printed p. 705, Eq. 17.17 and the three UCS classes.
    # These constants were transcribed from the page, not read from code.
    # The 251 mm results are calculated checks, not published field values.
    coefficients = tatiya_al_ajmi_coefficients(ucs)
    assert tuple(coefficients[key] for key in ("a", "b", "c")) == source_coefficients
    assert tatiya_al_ajmi_burden(251.0, ucs) == pytest.approx(
        expected_burden_m, rel=1e-12, abs=0.0,
    )


def test_default_comparison_flags_311_mm_with_source_and_limits():
    table = build_gole_gohar_diameter_sensitivity_table()
    scope = table.attrs["model_source_scope"]["CONV_TATIYA"]

    # The 2000 paper's institutional abstract reports 25–304 mm.
    assert scope["reported_interval_mm"] == {"minimum": 25.0, "maximum": 304.0}
    assert scope["sampled_values_outside_reported_interval_mm"] == [311.0]
    assert scope["source_doi"] == "10.1080/13895260008953310"
    assert scope["evidence_basis"] == "authors_institutional_abstract"
    assert "does not establish applicability or validation" in scope["interpretation_warning"]
    assert "not a complete seven-model scope audit" in scope["interpretation_warning"]
    assert table.attrs["decision_gate"] == "RESEARCH_COMPARATOR_ONLY"
    # Flagging does not remove the historical endpoint or any numerical row.
    assert table.shape == (98, 4)
    assert table.loc[table["hole_diameter_mm"].eq(311.0), "model_id"].nunique() == 7


@pytest.mark.parametrize(
    "diameters, expected_outside",
    [
        ([304.0, 251.0], []),
        ([304.001, 304.0], [304.001]),
        ([311.0, 301.0, 305.0], [305.0, 311.0]),
    ],
)
def test_custom_grid_scope_uses_sampled_values_and_reported_endpoint(
    diameters, expected_outside,
):
    original = diameters.copy()
    table = build_gole_gohar_diameter_sensitivity_table(diameters)
    scope = table.attrs["model_source_scope"]["CONV_TATIYA"]
    assert scope["sampled_values_outside_reported_interval_mm"] == expected_outside
    assert diameters == original


def test_scope_metadata_is_independent_between_calls():
    first = build_gole_gohar_diameter_sensitivity_table()
    first.attrs["model_source_scope"]["CONV_TATIYA"][
        "sampled_values_outside_reported_interval_mm"
    ].clear()
    second = build_gole_gohar_diameter_sensitivity_table()
    assert second.attrs["model_source_scope"]["CONV_TATIYA"][
        "sampled_values_outside_reported_interval_mm"
    ] == [311.0]
