"""Idealized linear elasticity and introductory viscoelasticity examples for AZWORXSCIENCE.

Concept ID: materials-science.fundamentals.elasticity
Version: 0.1.0
Domain: materials-science
Validation Level: L0 (educational draft; NOT for structural design, load rating, or failure analysis)

Unit conventions:
- Force in N, length in m, cross-sectional area in m^2.
- Stress, E, G, K, and cubic C_ij in Pa (= N/m^2 = J/m^3).
- Engineering normal/shear strain, Poisson's ratio, and Zener ratio are dimensionless.
- Structural axial stiffness in N/m; strain energy density in J/m^3; time in s.
- Sign convention: tension positive (+), compression negative (-).
"""

from __future__ import annotations

import math
from typing import Dict, Sequence

# Explicitly hypothetical synthetic stress-strain points for classroom linear fitting
SYNTHETIC_UNIAXIAL_POINTS: Dict[str, object] = {
    "strains_dimensionless": [0.0000, 0.0005, 0.0010, 0.0015, 0.0020],
    "stresses_pa": [0.0, 5.0e7, 1.0e8, 1.5e8, 2.0e8],
    "hypothetical_true_modulus_pa": 1.0e11,
    "data_origin": "synthetic_classroom_model",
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


def engineering_normal_stress_pa(force_n: float, initial_area_m2: float) -> float:
    """Compute engineering normal stress sigma = F / A_0 in Pa (tension > 0, compression < 0)."""
    return _validate_finite(force_n, "force_n") / _validate_positive_finite(initial_area_m2, "initial_area_m2")


def engineering_normal_strain(delta_length_m: float, initial_length_m: float) -> float:
    """Compute dimensionless engineering normal strain epsilon = delta_L / L_0."""
    dl = _validate_finite(delta_length_m, "delta_length_m")
    l0 = _validate_positive_finite(initial_length_m, "initial_length_m")
    if dl <= -l0:
        raise ValueError("delta_length_m must exceed -initial_length_m so deformed length stays positive.")
    return dl / l0


def engineering_shear_stress_pa(shear_force_n: float, parallel_area_m2: float) -> float:
    """Compute average engineering shear stress tau = F_s / A in Pa."""
    return _validate_finite(shear_force_n, "shear_force_n") / _validate_positive_finite(
        parallel_area_m2, "parallel_area_m2"
    )


def engineering_shear_strain(lateral_displacement_m: float, height_m: float) -> float:
    """Compute small-angle dimensionless engineering shear strain gamma = delta_x / h."""
    return _validate_finite(lateral_displacement_m, "lateral_displacement_m") / _validate_positive_finite(
        height_m, "height_m"
    )


def hookes_law_uniaxial_stress_pa(
    youngs_modulus_pa: float, normal_strain: float, max_linear_strain: float = 0.01
) -> float:
    """Compute uniaxial linear elastic stress sigma = E * epsilon (Pa) within small-strain bounds."""
    e = _validate_positive_finite(youngs_modulus_pa, "youngs_modulus_pa")
    eps = _validate_finite(normal_strain, "normal_strain")
    limit = _validate_positive_finite(max_linear_strain, "max_linear_strain")
    if abs(eps) > limit:
        raise ValueError(f"normal_strain magnitude {abs(eps)} exceeds small-strain linear bound {limit}.")
    return e * eps


def isotropic_elastic_constants_from_e_nu(
    youngs_modulus_pa: float, poissons_ratio: float
) -> Dict[str, float]:
    """Derive shear modulus G and bulk modulus K (Pa) for a homogeneous isotropic linear elastic solid."""
    e = _validate_positive_finite(youngs_modulus_pa, "youngs_modulus_pa")
    nu = _validate_finite(poissons_ratio, "poissons_ratio")
    if not (-1.0 < nu < 0.5):
        raise ValueError("poissons_ratio for a stable isotropic linear elastic solid must satisfy -1 < nu < 0.5.")
    return {
        "E_pa": e,
        "nu": nu,
        "G_pa": e / (2.0 * (1.0 + nu)),
        "K_pa": e / (3.0 * (1.0 - 2.0 * nu)),
    }


def transverse_strain_uniaxial(axial_strain: float, poissons_ratio: float) -> float:
    """Compute idealized transverse strain epsilon_trans = -nu * epsilon_axial (dimensionless)."""
    eps = _validate_finite(axial_strain, "axial_strain")
    nu = _validate_finite(poissons_ratio, "poissons_ratio")
    if not (-1.0 < nu < 0.5):
        raise ValueError("poissons_ratio must satisfy -1 < nu < 0.5 for isotropic stability.")
    return -nu * eps


def axial_structural_stiffness_n_m(
    youngs_modulus_pa: float, cross_section_area_m2: float, length_m: float
) -> float:
    """Compute idealized axial bar stiffness k = E * A / L in N/m (geometry-dependent)."""
    e = _validate_positive_finite(youngs_modulus_pa, "youngs_modulus_pa")
    area = _validate_positive_finite(cross_section_area_m2, "cross_section_area_m2")
    length = _validate_positive_finite(length_m, "length_m")
    return (e * area) / length


def elastic_strain_energy_density_j_m3(youngs_modulus_pa: float, normal_strain: float) -> float:
    """Compute reversible uniaxial elastic strain energy density u_e = 0.5 * E * epsilon^2 (J/m^3)."""
    e = _validate_positive_finite(youngs_modulus_pa, "youngs_modulus_pa")
    eps = _validate_finite(normal_strain, "normal_strain")
    return 0.5 * e * eps * eps


def cubic_zener_anisotropy_ratio(c11_pa: float, c12_pa: float, c44_pa: float) -> float:
    """Compute dimensionless Zener anisotropy ratio A_Z = 2 * C44 / (C11 - C12) for cubic crystals."""
    c11 = _validate_finite(c11_pa, "c11_pa")
    c12 = _validate_finite(c12_pa, "c12_pa")
    c44 = _validate_positive_finite(c44_pa, "c44_pa")
    if (c11 - c12) <= 0.0 or (c11 + 2.0 * c12) <= 0.0:
        raise ValueError("Cubic elastic constants violate Born mechanical stability conditions.")
    return (2.0 * c44) / (c11 - c12)


def fit_linear_elastic_modulus_pa(
    strains: Sequence[float], stresses_pa: Sequence[float]
) -> Dict[str, float]:
    """Fit zero-intercept Young's modulus E = sum(eps*sigma) / sum(eps^2) to synthetic elastic data."""
    if len(strains) < 2 or len(strains) != len(stresses_pa):
        raise ValueError("strains and stresses_pa must have equal length >= 2.")
    eps_list = [_validate_finite(x, "strain") for x in strains]
    sig_list = [_validate_finite(y, "stress_pa") for y in stresses_pa]
    s_xx = sum(x * x for x in eps_list)
    if s_xx <= 0.0:
        raise ValueError("At least one non-zero strain point is required.")
    e_fit = sum(x * y for x, y in zip(eps_list, sig_list)) / s_xx
    if e_fit <= 0.0:
        raise ValueError("Fitted modulus must be strictly positive for a physical elastic solid.")
    mean_y = sum(sig_list) / len(sig_list)
    ss_tot = sum((y - mean_y) ** 2 for y in sig_list)
    ss_res = sum((y - e_fit * x) ** 2 for x, y in zip(eps_list, sig_list))
    return {"fitted_modulus_pa": e_fit, "r_squared": 1.0 if ss_tot == 0.0 else 1.0 - (ss_res / ss_tot)}


def maxwell_stress_relaxation_pa(
    initial_stress_pa: float, time_s: float, relaxation_time_s: float
) -> float:
    """Compute idealized Maxwell viscoelastic stress relaxation sigma(t) = sigma_0 * exp(-t / tau)."""
    sig0 = _validate_finite(initial_stress_pa, "initial_stress_pa")
    t = _validate_finite(time_s, "time_s")
    if t < 0.0:
        raise ValueError("time_s must be non-negative.")
    tau = _validate_positive_finite(relaxation_time_s, "relaxation_time_s")
    return sig0 * math.exp(-t / tau)
