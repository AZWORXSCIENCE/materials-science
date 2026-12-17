"""Idealized electrical property and introductory band-model calculations for AZWORXSCIENCE.

Concept ID: materials-science.fundamentals.electrical-properties
Version: 0.1.0
Domain: materials-science
Validation Level: L0 (educational draft; NOT for electrical wiring, circuit sizing, or device fabrication)

Unit conventions:
- Resistivity rho in Ohm*m; conductivity sigma in S/m; resistance R in Ohm.
- Length in m, area in m^2, electric field E in V/m, current density J in A/m^2.
- Carrier concentration in m^-3, mobility in m^2/(V*s), band gap E_g in eV (converted to J).
- Temperature in K, temperature coefficient alpha_T in K^-1, polarization P in C/m^2.
- Relative permittivity epsilon_r and %IACS are dimensionless.
"""

from __future__ import annotations

import math
from typing import Dict

# Exact SI defining constants (CODATA 2022 / BIPM SI Brochure 9th ed., revised 2026)
ELEMENTARY_CHARGE_C: float = 1.602176634e-19
BOLTZMANN_CONSTANT_J_K: float = 1.380649e-23
# CODATA 2022 recommended vacuum electric permittivity (uncertainty +/- 1.4e-21 F/m)
VACUUM_PERMITTIVITY_F_M: float = 8.8541878188e-12
# IEC 60028:1925 International Annealed Copper Standard (100% IACS at 20 deg C)
IACS_100_CONDUCTIVITY_S_M: float = 5.800e7

SYNTHETIC_ELECTRICAL_MODELS: Dict[str, Dict[str, object]] = {
    "synthetic_ohmic_conductor": {
        "resistivity_ohm_m": 2.0e-8,
        "alpha_temp_per_k": 4.0e-3,
        "band_gap_ev": 0.0,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_intrinsic_semiconductor": {
        "band_gap_ev": 1.0,
        "n_m3": 1.0e16,
        "mu_e_m2_v_s": 0.10,
        "p_m3": 1.0e16,
        "mu_h_m2_v_s": 0.04,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_linear_dielectric": {
        "band_gap_ev": 8.0,
        "relative_permittivity": 4.0,
        "data_origin": "synthetic_classroom_model",
    },
}

EMPIRICAL_REFERENCE_ELECTRICAL: Dict[str, Dict[str, object]] = {
    "pure_copper_293K": {
        "resistivity_ohm_m": 1.678e-8,
        "temperature_k": 293.0,
        "source": "Matula (1979), J. Phys. Chem. Ref. Data 8(4):1147-1298",
        "data_origin": "empirical_reference",
    },
    "pure_copper_300K": {
        "resistivity_ohm_m": 1.725e-8,
        "temperature_k": 300.0,
        "source": "Matula (1979), J. Phys. Chem. Ref. Data 8(4):1147-1298",
        "data_origin": "empirical_reference",
    },
    "pure_aluminum_293K": {
        "resistivity_ohm_m": 2.650e-8,
        "uncertainty_percent": 1.0,
        "temperature_k": 293.0,
        "source": "Desai, James, and Ho (1984), J. Phys. Chem. Ref. Data 13(4):1131-1172",
        "data_origin": "empirical_reference",
    },
    "high_purity_silicon_300K": {
        "band_gap_ev": 1.12,
        "temperature_k": 300.0,
        "source": "Sze and Ng (2007), Physics of Semiconductor Devices, 3rd ed., Ch. 1",
        "data_origin": "empirical_reference",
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


def _validate_non_negative_finite(value: float, name: str) -> float:
    val = _validate_finite(value, name)
    if val < 0.0:
        raise ValueError(f"{name} must be non-negative.")
    return val


def conductivity_from_resistivity_s_m(resistivity_ohm_m: float) -> float:
    """Compute intrinsic electrical conductivity sigma = 1 / rho in S/m."""
    return 1.0 / _validate_positive_finite(resistivity_ohm_m, "resistivity_ohm_m")


def resistivity_from_conductivity_ohm_m(conductivity_s_m: float) -> float:
    """Compute intrinsic electrical resistivity rho = 1 / sigma in Ohm*m."""
    return 1.0 / _validate_positive_finite(conductivity_s_m, "conductivity_s_m")


def homogeneous_bar_resistance_ohm(
    resistivity_ohm_m: float, length_m: float, cross_section_area_m2: float
) -> float:
    """Compute geometry-dependent resistance R = rho * L / A (Ohm) of an abstract homogeneous bar."""
    return _validate_positive_finite(resistivity_ohm_m, "resistivity_ohm_m") * (
        _validate_positive_finite(length_m, "length_m")
        / _validate_positive_finite(cross_section_area_m2, "cross_section_area_m2")
    )


def ohmic_current_density_a_m2(conductivity_s_m: float, electric_field_v_m: float) -> float:
    """Compute idealized Ohmic current density J = sigma * E in A/m^2."""
    return _validate_positive_finite(conductivity_s_m, "conductivity_s_m") * _validate_finite(
        electric_field_v_m, "electric_field_v_m"
    )


def charge_carrier_conductivity_s_m(
    carrier_density_m3: float, carrier_charge_c: float, mobility_m2_v_s: float
) -> float:
    """Compute single-carrier drift conductivity sigma = n * |q| * mu in S/m."""
    n = _validate_non_negative_finite(carrier_density_m3, "carrier_density_m3")
    q = _validate_finite(carrier_charge_c, "carrier_charge_c")
    if q == 0.0:
        raise ValueError("carrier_charge_c must be non-zero.")
    return n * abs(q) * _validate_non_negative_finite(mobility_m2_v_s, "mobility_m2_v_s")


def ambipolar_semiconductor_conductivity_s_m(
    n_m3: float, mu_e_m2_v_s: float, p_m3: float, mu_h_m2_v_s: float
) -> float:
    """Compute two-carrier semiconductor conductivity sigma = e * (n*mu_e + p*mu_h) in S/m."""
    return ELEMENTARY_CHARGE_C * (
        _validate_non_negative_finite(n_m3, "n_m3") * _validate_non_negative_finite(mu_e_m2_v_s, "mu_e_m2_v_s")
        + _validate_non_negative_finite(p_m3, "p_m3") * _validate_non_negative_finite(mu_h_m2_v_s, "mu_h_m2_v_s")
    )


def linear_metal_resistivity_ohm_m(
    rho_ref_ohm_m: float, alpha_temp_per_k: float, temp_k: float, temp_ref_k: float = 293.15
) -> float:
    """Compute linearized metallic resistivity rho(T) = rho_ref * [1 + alpha_T * (T - T_ref)]."""
    rho_ref = _validate_positive_finite(rho_ref_ohm_m, "rho_ref_ohm_m")
    alpha_t = _validate_finite(alpha_temp_per_k, "alpha_temp_per_k")
    t = _validate_positive_finite(temp_k, "temp_k")
    t_ref = _validate_positive_finite(temp_ref_k, "temp_ref_k")
    rho_t = rho_ref * (1.0 + alpha_t * (t - t_ref))
    if rho_t <= 0.0:
        raise ValueError("Linearized resistivity became non-positive; temperature is outside valid linear range.")
    return rho_t


def band_gap_ev_to_joules(band_gap_ev: float) -> float:
    """Convert electronic band gap from electronvolts (eV) to SI joules (J)."""
    return _validate_non_negative_finite(band_gap_ev, "band_gap_ev") * ELEMENTARY_CHARGE_C


def intrinsic_carrier_boltzmann_factor(band_gap_ev: float, temp_k: float) -> float:
    """Compute dimensionless intrinsic excitation factor exp(-E_g / (2 * k_B * T))."""
    eg_j = band_gap_ev_to_joules(band_gap_ev)
    t = _validate_positive_finite(temp_k, "temp_k")
    return math.exp(-eg_j / (2.0 * BOLTZMANN_CONSTANT_J_K * t))


def classify_electronic_regime_by_band_gap(band_gap_ev: float) -> str:
    """Return conceptual room-temperature electronic regime label from band gap E_g (eV)."""
    eg = _validate_non_negative_finite(band_gap_ev, "band_gap_ev")
    if eg == 0.0:
        return "conductor_or_band_overlap"
    if eg <= 4.0:
        return "semiconductor_conceptual"
    return "insulator_conceptual"


def percent_iacs_from_conductivity(conductivity_s_m: float) -> float:
    """Express conductivity as dimensionless percentage of IEC 60028 100% IACS (5.800e7 S/m)."""
    return (_validate_positive_finite(conductivity_s_m, "conductivity_s_m") / IACS_100_CONDUCTIVITY_S_M) * 100.0


def dielectric_polarization_c_m2(relative_permittivity: float, electric_field_v_m: float) -> float:
    """Compute linear isotropic dielectric polarization P = epsilon_0 * (epsilon_r - 1) * E (C/m^2)."""
    eps_r = _validate_finite(relative_permittivity, "relative_permittivity")
    if eps_r < 1.0:
        raise ValueError("relative_permittivity for a passive static dielectric must satisfy epsilon_r >= 1.0.")
    return VACUUM_PERMITTIVITY_F_M * (eps_r - 1.0) * _validate_finite(electric_field_v_m, "electric_field_v_m")
