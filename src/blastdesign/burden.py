"""Audited conventional burden relationships from legacy BlastDesign.

These functions reproduce the equations used in the MSc-era software.  They
are engineering models, not field-validated design recommendations.  Modern
mode will later add applicability filtering, uncertainty and calibration.
"""

from __future__ import annotations

from .validation import positive_float


def ash_burden(hole_diameter_mm, burden_ratio=25.0) -> float:
    """Ash: B = K_B d, with d converted from millimetres to metres."""
    diameter_m = positive_float(hole_diameter_mm, "hole_diameter_mm") / 1000.0
    ratio = positive_float(burden_ratio, "burden_ratio")
    if not 20 <= ratio <= 40:
        raise ValueError("Ash burden_ratio must be between 20 and 40.")
    return ratio * diameter_m


def bhandari_burden(hole_diameter_mm) -> float:
    """Bhandari and Vutukuri: B = 24d + 0.85, with d and B in metres."""
    diameter_m = positive_float(hole_diameter_mm, "hole_diameter_mm") / 1000.0
    return 24.0 * diameter_m + 0.85


def lopez_jimeno_burden(
    hole_diameter_mm,
    ucs_mpa,
    explosive_type="ANFO",
) -> float:
    """Piecewise López Jimeno burden tables for small and large holes."""
    diameter_mm = positive_float(hole_diameter_mm, "hole_diameter_mm")
    ucs = positive_float(ucs_mpa, "ucs_mpa")
    diameter_m = diameter_mm / 1000.0

    if diameter_mm <= 165:
        if ucs < 70:
            factor = 39.0
        elif ucs <= 120:
            factor = 37.0
        elif ucs <= 180:
            factor = 35.0
        else:
            factor = 33.0
        return factor * diameter_m

    if diameter_mm <= 180:
        raise ValueError(
            "López Jimeno documents small holes through 165 mm and large "
            "holes above 180 mm; 165–180 mm is an unsupported gap."
        )

    if not isinstance(explosive_type, str):
        raise TypeError("explosive_type must be a string.")
    explosive = explosive_type.strip().upper().replace("-", "")
    if explosive == "ANFO":
        factors = (28.0, 23.0, 21.0)
    elif explosive in {"EMULSION", "WATERGEL", "WATER GEL"}:
        factors = (38.0, 32.0, 30.0)
    else:
        raise ValueError("Large-hole table supports ANFO, emulsion or watergel.")

    if ucs < 70:
        factor = factors[0]
    elif ucs <= 180:
        factor = factors[1]
    else:
        factor = factors[2]
    return factor * diameter_m


def konya_1972_burden(
    hole_diameter_mm,
    explosive_density_g_cm3,
    rock_density_g_cm3,
) -> float:
    """Return the legacy metric Konya (1972) reconstruction.

    Retains exponent 0.33 rather than substituting an exact cube root.
    The shared hole-diameter input assumes equal charge diameter; this
    function has no separate charge-diameter or decoupling argument.
    See docs/KONYA_SOURCE_AUDIT.md for the FHWA source definitions.
    """
    diameter_m = positive_float(hole_diameter_mm, "hole_diameter_mm") / 1000.0
    rho_e = positive_float(explosive_density_g_cm3, "explosive_density_g_cm3")
    rho_r = positive_float(rock_density_g_cm3, "rock_density_g_cm3")
    return 37.8 * diameter_m * (rho_e / rho_r) ** 0.33


def konya_1983_burden(
    hole_diameter_mm,
    explosive_density_g_cm3,
    rock_density_g_cm3,
) -> float:
    """Return B = 12 d (2 rho_e/rho_r + 1.5), with d in metres.

    FHWA (1991), Eq. 6.2, uses explosive charge diameter. The legacy
    hole_diameter_mm name is retained; the shared comparator assumes
    equal hole and charge diameters. No separate charge geometry is
    represented. See docs/KONYA_SOURCE_AUDIT.md for the source check.
    """
    diameter_m = positive_float(hole_diameter_mm, "hole_diameter_mm") / 1000.0
    rho_e = positive_float(explosive_density_g_cm3, "explosive_density_g_cm3")
    rho_r = positive_float(rock_density_g_cm3, "rock_density_g_cm3")
    return 12.0 * diameter_m * (2.0 * rho_e / rho_r + 1.5)


def rustan_burden(hole_diameter_mm) -> float:
    """Return the normalized practical burden from Rustan (1992), Eq. 22.
    
    The existing metre-based expression is B_p1 = 18.1 * d**0.689.
    B_p1 corresponds to S/B = 1, not an arbitrary-spacing prescription.
    The conflicting Figure 5 coefficient is recorded in the source audit.
    """
    diameter_m = positive_float(hole_diameter_mm, "hole_diameter_mm") / 1000.0
    return 18.1 * diameter_m**0.689


def rustan_applicability(hole_diameter_mm) -> str:
    """Screen the 89–381 mm interval reported by Rustan (1992), Eq. 22.

    This diameter screen does not verify other source conditions or
    establish site-specific predictive accuracy.
    """
    diameter_mm = positive_float(hole_diameter_mm, "hole_diameter_mm")
    if diameter_mm < 89:
        return "Outside documented domain: below 89 mm"
    if diameter_mm <= 381:
        return "Within documented 89–381 mm domain"
    return "Extrapolation: above documented 381 mm limit"


def tatiya_al_ajmi_coefficients(ucs_mpa) -> dict:
    """Return the ANFO coefficients reproduced by Tatiya (2013), p. 705.

    Eq. 17.17 uses hole diameter and burden in metres. The coefficient
    units are 1/m for a, dimensionless for b, and metres for c.
    This later author source does not independently validate the package.
    """
    ucs = positive_float(ucs_mpa, "ucs_mpa")
    if ucs < 55:
        return {"strength_class": "UCS < 55 MPa", "a": -40.0, "b": 35.9, "c": 0.45}
    if ucs <= 110:
        return {
            "strength_class": "55 <= UCS <= 110 MPa",
            "a": -30.0,
            "b": 29.4,
            "c": 0.35,
        }
    return {"strength_class": "UCS > 110 MPa", "a": -20.0, "b": 24.1, "c": 0.30}


def tatiya_al_ajmi_burden(
    hole_diameter_mm,
    ucs_mpa,
    explosive_type="ANFO",
) -> float:
    """Tatiya–Al-Ajmi: B = ad² + bd + c, with d and B in metres.

    Tatiya (2013), p. 705, Eq. 17.17 reproduces these ANFO coefficients.
    The 2000 article's institutional abstract reports 25–304 mm and trials
    in limestone. This legacy scalar function does not screen diameter or
    lithology; numerical acceptance does not establish source applicability.
    """
    if not isinstance(explosive_type, str):
        raise TypeError("explosive_type must be a string.")
    if explosive_type.strip().upper() != "ANFO":
        raise ValueError("Audited Tatiya–Al-Ajmi coefficients apply only to ANFO.")
    diameter_m = positive_float(hole_diameter_mm, "hole_diameter_mm") / 1000.0
    coefficients = tatiya_al_ajmi_coefficients(ucs_mpa)
    return (
        coefficients["a"] * diameter_m**2
        + coefficients["b"] * diameter_m
        + coefficients["c"]
    )
