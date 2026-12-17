"""Idealized thermal property calculations for AZWORXSCIENCE.

Concept ID: materials-science.fundamentals.thermal-properties
Version: 0.1.0
Domain: materials-science
Validation Level: L0 (educational draft; NOT for high-temperature design or thermal safety systems)

Unit conventions:
- Temperature in K (with Celsius-to-Kelvin helper); temperature change delta_T in K.
- Mass in kg, density in kg/m^3, length/thickness in m, area in m^2.
- Energy in J, heat rate in W, heat capacity in J/K, specific heat in J/(kg*K).
- Thermal conductivity k in W/(m*K), thermal diffusivity alpha in m^2/s.
- Linear thermal expansion alpha_L in K^-1; thermal resistance R_th in K/W; latent heat in J/kg.
"""

from __future__ import annotations

import math
from typing import Dict

# Explicitly synthetic classroom datasets
SYNTHETIC_THERMAL_SAMPLES: Dict[str, Dict[str, object]] = {
    "synthetic_high_k_metal": {
        "k_w_m_k": 200.0,
        "rho_kg_m3": 4000.0,
        "cp_j_kg_k": 500.0,
        "alpha_l_per_k": 1.5e-5,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_ceramic_insulator": {
        "k_w_m_k": 2.0,
        "rho_kg_m3": 2500.0,
        "cp_j_kg_k": 800.0,
        "alpha_l_per_k": 5.0e-6,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_polymer_insulator": {
        "k_w_m_k": 0.25,
        "rho_kg_m3": 1000.0,
        "cp_j_kg_k": 1500.0,
        "alpha_l_per_k": 1.0e-4,
        "data_origin": "synthetic_classroom_model",
    },
}

# Literature-sourced empirical ~293-300 K reference values (educational comparison only)
EMPIRICAL_REFERENCE_THERMAL: Dict[str, Dict[str, object]] = {
    "sintered_alpha_alumina_20C": {
        "k_w_m_k": 33.0,
        "k_uncertainty_w_m_k": 2.0,
        "rho_kg_m3": 3984.0,
        "cp_j_kg_k": 755.0,
        "alpha_l_per_k": 4.6e-6,
        "alpha_diffusivity_m2_s": 1.11e-5,
        "temperature_k": 293.15,
        "source": "NIST SRD 30 / Munro (1997), J. Am. Ceram. Soc. 80(8):1919-1928 (primary evaluated table)",
        "data_origin": "empirical_reference",
    },
    "pure_copper_300K": {
        "k_w_m_k": 401.0,
        "temperature_k": 300.0,
        "source": "Ho, Powell, and Liley (1972), J. Phys. Chem. Ref. Data 1(2):279-421 (4.01 W/(cm*K) at 300 K)",
        "data_origin": "empirical_reference",
    },
    "pure_aluminum_300K": {
        "k_w_m_k": 237.0,
        "cp_j_kg_k_298K": 897.0,
        "temperature_k": 300.0,
        "source": "Secondary thermophysical compilations citing Ho, Powell, and Liley (1972) and Chase (1998); primary table check deferred to human review",
        "data_origin": "empirical_reference_secondary_pending_primary_check",
    },
}


def _validate_finite(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite.")
    return val


def _validate_positive_finite(value: float, name: str) -> float:
    val = _validate_finite(value, name)
    if val <= 0.0:
        raise ValueError(f"{name} must be strictly positive.")
    return val


def celsius_to_kelvin(temp_c: float) -> float:
    """Convert temperature from degrees Celsius to SI kelvin using exact offset 273.15."""
    tk = _validate_finite(temp_c, "temp_c") + 273.15
    if tk < 0.0:
        raise ValueError("Temperature cannot be below absolute zero (0 K / -273.15 C).")
    return tk


def total_heat_capacity_j_k(mass_kg: float, specific_heat_j_kg_k: float) -> float:
    """Compute extensive heat capacity C = m * c_p in J/K."""
    return _validate_positive_finite(mass_kg, "mass_kg") * _validate_positive_finite(
        specific_heat_j_kg_k, "specific_heat_j_kg_k"
    )


def volumetric_heat_capacity_j_m3_k(density_kg_m3: float, specific_heat_j_kg_k: float) -> float:
    """Compute volumetric heat capacity C_vol = rho * c_p in J/(m^3 * K)."""
    return _validate_positive_finite(density_kg_m3, "density_kg_m3") * _validate_positive_finite(
        specific_heat_j_kg_k, "specific_heat_j_kg_k"
    )


def sensible_heat_energy_j(mass_kg: float, specific_heat_j_kg_k: float, delta_t_k: float) -> float:
    """Compute sensible heat transfer Q = m * c_p * delta_T (J) assuming constant c_p and no phase change."""
    return (
        _validate_positive_finite(mass_kg, "mass_kg")
        * _validate_positive_finite(specific_heat_j_kg_k, "specific_heat_j_kg_k")
        * _validate_finite(delta_t_k, "delta_t_k")
    )


def thermal_diffusivity_m2_s(
    thermal_conductivity_w_m_k: float, density_kg_m3: float, specific_heat_j_kg_k: float
) -> float:
    """Compute thermal diffusivity alpha = k / (rho * c_p) in m^2/s."""
    return _validate_positive_finite(thermal_conductivity_w_m_k, "thermal_conductivity_w_m_k") / (
        _validate_positive_finite(density_kg_m3, "density_kg_m3")
        * _validate_positive_finite(specific_heat_j_kg_k, "specific_heat_j_kg_k")
    )


def linear_thermal_expansion_m(
    initial_length_m: float, alpha_l_per_k: float, delta_t_k: float, max_fractional_strain: float = 0.05
) -> float:
    """Compute idealized linear expansion delta_L = alpha_L * L_0 * delta_T (m) within small-strain bounds."""
    l0 = _validate_positive_finite(initial_length_m, "initial_length_m")
    strain = _validate_finite(alpha_l_per_k, "alpha_l_per_k") * _validate_finite(delta_t_k, "delta_t_k")
    limit = _validate_positive_finite(max_fractional_strain, "max_fractional_strain")
    if abs(strain) > limit:
        raise ValueError(f"Thermal strain magnitude {abs(strain)} exceeds small-expansion linear bound {limit}.")
    return l0 * strain


def volumetric_expansion_exact_vs_linear(alpha_l_per_k: float, delta_t_k: float) -> Dict[str, float]:
    """Compare exact isotropic cubic expansion 3*eps + 3*eps^2 + eps^3 against linear 3*eps.

    Uses the Horner-factored polynomial eps*(3 + eps*(3 + eps)) to avoid catastrophic cancellation
    that occurs when evaluating (1 + eps)^3 - 1 directly for small thermal strains.
    """
    eps = _validate_finite(alpha_l_per_k, "alpha_l_per_k") * _validate_finite(delta_t_k, "delta_t_k")
    if eps <= -1.0:
        raise ValueError("Linear thermal contraction alpha_L * delta_T cannot be <= -1.")
    linear_frac = 3.0 * eps
    exact_frac = eps * (3.0 + eps * (3.0 + eps))
    abs_diff = abs(eps * eps * (3.0 + eps))
    rel_err = 0.0 if exact_frac == 0.0 else abs_diff / abs(exact_frac)
    return {
        "linear_approx_delta_v_over_v0": linear_frac,
        "exact_isotropic_delta_v_over_v0": exact_frac,
        "absolute_truncation_error": abs_diff,
        "relative_truncation_error": rel_err,
    }


def fourier_1d_steady_heat_rate_w(
    thermal_conductivity_w_m_k: float, area_m2: float, delta_t_k: float, thickness_m: float
) -> float:
    """Compute 1D steady-state conductive heat transfer rate Q_dot = k * A * delta_T / L (W)."""
    return (
        _validate_positive_finite(thermal_conductivity_w_m_k, "thermal_conductivity_w_m_k")
        * _validate_positive_finite(area_m2, "area_m2")
        * _validate_finite(delta_t_k, "delta_t_k")
    ) / _validate_positive_finite(thickness_m, "thickness_m")


def thermal_resistance_conduction_k_w(
    thickness_m: float, thermal_conductivity_w_m_k: float, area_m2: float
) -> float:
    """Compute geometry-dependent 1D conductive thermal resistance R_th = L / (k * A) in K/W."""
    return _validate_positive_finite(thickness_m, "thickness_m") / (
        _validate_positive_finite(thermal_conductivity_w_m_k, "thermal_conductivity_w_m_k")
        * _validate_positive_finite(area_m2, "area_m2")
    )


def ideal_thermal_equilibrium_temperature_k(
    m1_kg: float, c1_j_kg_k: float, t1_k: float, m2_kg: float, c2_j_kg_k: float, t2_k: float
) -> float:
    """Compute adiabatic equilibrium temperature of two isolated constant-c_p solids (no phase change)."""
    cap1 = _validate_positive_finite(m1_kg, "m1_kg") * _validate_positive_finite(c1_j_kg_k, "c1_j_kg_k")
    cap2 = _validate_positive_finite(m2_kg, "m2_kg") * _validate_positive_finite(c2_j_kg_k, "c2_j_kg_k")
    return (
        cap1 * _validate_positive_finite(t1_k, "t1_k") + cap2 * _validate_positive_finite(t2_k, "t2_k")
    ) / (cap1 + cap2)


def latent_phase_change_energy_j(mass_kg: float, specific_latent_heat_j_kg: float) -> float:
    """Compute isothermal latent heat Q_L = m * L_f (J) for an idealized first-order phase transition."""
    return _validate_positive_finite(mass_kg, "mass_kg") * _validate_positive_finite(
        specific_latent_heat_j_kg, "specific_latent_heat_j_kg"
    )
