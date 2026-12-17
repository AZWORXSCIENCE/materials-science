"""Educational material taxonomy and property-comparison utilities for AZWORXSCIENCE.

Concept ID: materials-science.fundamentals.material-classification
Version: 0.1.0
Domain: materials-science
Validation Level: L0 (educational draft; explicitly synthetic attributes only)

Unit conventions:
- Mass in kg, volume in m^3, density in kg/m^3.
- Young's modulus in Pa; specific stiffness (E / rho) in m^2/s^2.
- Electrical conductivity in S/m.
- Volume fractions and porosity are dimensionless in [0, 1].
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence, Tuple

VALID_BONDING_MODES = {
    "metallic",
    "ionic",
    "covalent",
    "mixed_ionic_covalent",
    "covalent_secondary_intermolecular",
}

VALID_CRYSTALLINITY_STATES = {
    "crystalline",
    "semicrystalline",
    "amorphous",
    "hierarchical_cellular",
}

# Explicitly synthetic classroom profiles (not measured vendor specifications)
SYNTHETIC_MATERIAL_PROFILES: Dict[str, Dict[str, object]] = {
    "synthetic_everyday_metal": {
        "electrical_conductivity_s_m": 4.0e7,
        "dominant_bonding": "metallic",
        "crystallinity": "crystalline",
        "is_multiphase_composite": False,
        "is_biological_origin": False,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_common_ceramic": {
        "electrical_conductivity_s_m": 1.0e-12,
        "dominant_bonding": "mixed_ionic_covalent",
        "crystallinity": "crystalline",
        "is_multiphase_composite": False,
        "is_biological_origin": False,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_silicate_glass": {
        "electrical_conductivity_s_m": 1.0e-13,
        "dominant_bonding": "mixed_ionic_covalent",
        "crystallinity": "amorphous",
        "is_multiphase_composite": False,
        "is_biological_origin": False,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_everyday_polymer": {
        "electrical_conductivity_s_m": 1.0e-14,
        "dominant_bonding": "covalent_secondary_intermolecular",
        "crystallinity": "semicrystalline",
        "is_multiphase_composite": False,
        "is_biological_origin": False,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_covalent_semiconductor": {
        "electrical_conductivity_s_m": 1.0e-2,
        "dominant_bonding": "covalent",
        "crystallinity": "crystalline",
        "is_multiphase_composite": False,
        "is_biological_origin": False,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_wood_analog": {
        "electrical_conductivity_s_m": 1.0e-11,
        "dominant_bonding": "covalent_secondary_intermolecular",
        "crystallinity": "hierarchical_cellular",
        "is_multiphase_composite": True,
        "is_biological_origin": True,
        "data_origin": "synthetic_classroom_model",
    },
}

# Explicitly synthetic educational spans illustrating overlap across classes
SYNTHETIC_CLASS_SPANS: Dict[str, Dict[str, Tuple[float, float]]] = {
    "metals_synthetic_span": {
        "density_kg_m3": (1700.0, 19300.0),
        "youngs_modulus_gpa": (40.0, 400.0),
        "electrical_conductivity_s_m": (1.0e6, 6.0e7),
    },
    "ceramics_and_glasses_synthetic_span": {
        "density_kg_m3": (2200.0, 6000.0),
        "youngs_modulus_gpa": (60.0, 450.0),
        "electrical_conductivity_s_m": (1.0e-15, 1.0e-9),
    },
    "polymers_synthetic_span": {
        "density_kg_m3": (850.0, 2200.0),
        "youngs_modulus_gpa": (0.1, 5.0),
        "electrical_conductivity_s_m": (1.0e-16, 1.0e-10),
    },
    "natural_wood_synthetic_span": {
        "density_kg_m3": (350.0, 1100.0),
        "youngs_modulus_gpa": (6.0, 18.0),
        "electrical_conductivity_s_m": (1.0e-14, 1.0e-8),
    },
}


def _validate_positive_finite(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    val = float(value)
    if not math.isfinite(val) or val <= 0.0:
        raise ValueError(f"{name} must be finite and strictly positive.")
    return val


def bulk_density_kg_m3(mass_kg: float, volume_m3: float) -> float:
    """Compute macroscopic bulk density rho = m / V in kg/m^3."""
    return _validate_positive_finite(mass_kg, "mass_kg") / _validate_positive_finite(volume_m3, "volume_m3")


def specific_stiffness_m2_s2(youngs_modulus_pa: float, density_kg_m3: float) -> float:
    """Compute specific stiffness E / rho in m^2/s^2 (= Pa * m^3 / kg)."""
    return _validate_positive_finite(youngs_modulus_pa, "youngs_modulus_pa") / _validate_positive_finite(
        density_kg_m3, "density_kg_m3"
    )


def rule_of_mixtures_density_kg_m3(
    densities_kg_m3: Sequence[float], volume_fractions: Sequence[float]
) -> float:
    """Compute idealized void-free composite density rho_c = sum(f_i * rho_i) in kg/m^3."""
    if not densities_kg_m3 or len(densities_kg_m3) != len(volume_fractions):
        raise ValueError("densities_kg_m3 and volume_fractions must be non-empty and of equal length.")
    total_fraction = 0.0
    weighted_density = 0.0
    for idx, (rho, frac) in enumerate(zip(densities_kg_m3, volume_fractions)):
        r = _validate_positive_finite(rho, f"densities_kg_m3[{idx}]")
        if isinstance(frac, bool) or not isinstance(frac, (int, float)):
            raise TypeError(f"volume_fractions[{idx}] must be a real number.")
        f = float(frac)
        if not math.isfinite(f) or f < 0.0 or f > 1.0:
            raise ValueError(f"volume_fractions[{idx}] must lie in [0, 1].")
        total_fraction += f
        weighted_density += f * r
    if not math.isclose(total_fraction, 1.0, rel_tol=0.0, abs_tol=1.0e-9):
        raise ValueError("volume_fractions must sum to 1.0 within 1e-9.")
    return weighted_density


def relative_porosity_density_kg_m3(
    theoretical_density_kg_m3: float, porosity_fraction: float
) -> float:
    """Compute bulk density of a porous solid rho_bulk = rho_theoretical * (1 - porosity)."""
    rho_th = _validate_positive_finite(theoretical_density_kg_m3, "theoretical_density_kg_m3")
    if isinstance(porosity_fraction, bool) or not isinstance(porosity_fraction, (int, float)):
        raise TypeError("porosity_fraction must be a real number.")
    phi = float(porosity_fraction)
    if not math.isfinite(phi) or phi < 0.0 or phi >= 1.0:
        raise ValueError("porosity_fraction must lie in [0, 1).")
    return rho_th * (1.0 - phi)


def classify_synthetic_material(
    electrical_conductivity_s_m: float,
    dominant_bonding: str,
    crystallinity: str,
    is_multiphase_composite: bool = False,
    is_biological_origin: bool = False,
) -> Dict[str, object]:
    """Assign conceptual material class labels from explicitly synthetic educational attributes."""
    sigma = _validate_positive_finite(electrical_conductivity_s_m, "electrical_conductivity_s_m")
    if not isinstance(dominant_bonding, str) or dominant_bonding not in VALID_BONDING_MODES:
        raise ValueError(f"dominant_bonding must be one of {sorted(VALID_BONDING_MODES)}.")
    if not isinstance(crystallinity, str) or crystallinity not in VALID_CRYSTALLINITY_STATES:
        raise ValueError(f"crystallinity must be one of {sorted(VALID_CRYSTALLINITY_STATES)}.")
    if not isinstance(is_multiphase_composite, bool) or not isinstance(is_biological_origin, bool):
        raise TypeError("is_multiphase_composite and is_biological_origin must be booleans.")

    secondary_tags: List[str] = []
    if is_biological_origin:
        secondary_tags.append("natural_material")
    if is_multiphase_composite:
        secondary_tags.append("composite")

    if is_biological_origin and is_multiphase_composite:
        primary = "natural_composite"
    elif is_multiphase_composite:
        primary = "composite"
    elif dominant_bonding == "metallic" and sigma >= 1.0e5:
        primary = "metal_or_alloy"
    elif dominant_bonding == "covalent" and 1.0e-6 <= sigma <= 1.0e5:
        primary = "semiconductor"
    elif dominant_bonding in {"ionic", "mixed_ionic_covalent"}:
        if crystallinity == "amorphous":
            primary = "glass"
            secondary_tags.append("amorphous_ceramic_overlap")
        else:
            primary = "ceramic"
    elif dominant_bonding == "covalent_secondary_intermolecular":
        primary = "polymer"
    elif dominant_bonding == "covalent" and sigma < 1.0e-6:
        primary = "covalent_ceramic_or_network_solid"
    else:
        primary = "hybrid_or_borderline_material"
        secondary_tags.append("overlapping_classification")

    tag_map = {
        "amorphous": "amorphous_solid",
        "crystalline": "crystalline_solid",
        "semicrystalline": "semicrystalline_solid",
        "hierarchical_cellular": "anisotropic_cellular_structure",
    }
    secondary_tags.append(tag_map[crystallinity])

    return {
        "primary_class": primary,
        "secondary_tags": sorted(set(secondary_tags)),
        "electrical_regime_hint": (
            "conductor" if sigma >= 1.0e5 else ("semiconductor_range" if sigma >= 1.0e-6 else "insulator")
        ),
        "educational_caveat": (
            "Heuristic educational taxonomy only; real materials exhibit overlapping classes and microstructure-driven variability."
        ),
    }


def span_order_of_magnitude_ratio(low_value: float, high_value: float) -> float:
    """Return high_value / low_value ratio (>= 1) for a positive property span."""
    lo = _validate_positive_finite(low_value, "low_value")
    hi = _validate_positive_finite(high_value, "high_value")
    if hi < lo:
        raise ValueError("high_value must be greater than or equal to low_value.")
    return hi / lo


def intervals_overlap(
    interval_a: Tuple[float, float], interval_b: Tuple[float, float]
) -> bool:
    """Return True if two closed numeric property intervals [a_min, a_max] and [b_min, b_max] overlap."""
    if len(interval_a) != 2 or len(interval_b) != 2:
        raise ValueError("Each interval must be a 2-tuple (min_val, max_val).")
    a0, a1 = float(interval_a[0]), float(interval_a[1])
    b0, b1 = float(interval_b[0]), float(interval_b[1])
    if not all(math.isfinite(x) for x in (a0, a1, b0, b1)):
        raise ValueError("Interval endpoints must be finite.")
    if a1 < a0 or b1 < b0:
        raise ValueError("Interval upper bound must be >= lower bound.")
    return max(a0, b0) <= min(a1, b1)
