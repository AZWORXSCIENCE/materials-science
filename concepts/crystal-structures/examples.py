"""Educational crystal geometry and packing calculations for AZWORXSCIENCE.

Concept ID: materials-science.fundamentals.crystal-structures
Version: 0.1.0
Domain: materials-science
Validation Level: L0 (educational draft; not for experimental or safety-critical use)

Unit conventions:
- Lengths in SI meters (m), with explicit nanometer (nm) conversion helper.
- Volumes in cubic meters (m^3).
- Angles in degrees (deg) for human-readable I/O, converted internally to radians.
- Molar mass in kg/mol; density in kg/m^3.
- APF, coordination number, fractional coordinates, and Miller indices are dimensionless.
"""

from __future__ import annotations

import math
from typing import Dict, Tuple

# Exact SI defining constant (CODATA 2022 / BIPM SI Brochure 9th ed., revised 2026)
AVOGADRO_CONSTANT_MOL_INV: float = 6.02214076e23

# Explicitly labeled synthetic hard-sphere classroom models
SYNTHETIC_CRYSTAL_EXAMPLES: Dict[str, Dict[str, object]] = {
    "synthetic_sc_sphere": {
        "structure": "SC",
        "atomic_radius_nm": 0.150,
        "molar_mass_kg_mol": 0.050,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_bcc_sphere": {
        "structure": "BCC",
        "atomic_radius_nm": 0.125,
        "molar_mass_kg_mol": 0.056,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_fcc_sphere": {
        "structure": "FCC",
        "atomic_radius_nm": 0.140,
        "molar_mass_kg_mol": 0.064,
        "data_origin": "synthetic_classroom_model",
    },
    "synthetic_hcp_ideal": {
        "structure": "HCP",
        "atomic_radius_nm": 0.160,
        "molar_mass_kg_mol": 0.024,
        "data_origin": "synthetic_classroom_model",
    },
}

# Literature-sourced empirical room-temperature lattice constants (educational reference only)
EMPIRICAL_REFERENCE_CRYSTALS: Dict[str, Dict[str, object]] = {
    "silicon_srm640f": {
        "structure": "diamond_cubic",
        "atoms_per_conventional_cell": 8,
        "a_nm": 0.5431144,
        "a_uncertainty_nm": 0.000008,
        "temperature_c": 22.5,
        "molar_mass_kg_mol": 0.028085,
        "source": "NIST SRM 640f (Black et al., 2020); IUPAC 2021 (Prohaska et al., 2022)",
        "data_origin": "empirical_reference",
    },
    "copper_fcc_rt": {
        "structure": "FCC",
        "atoms_per_conventional_cell": 4,
        "a_nm": 0.361,
        "temperature_c": 25.0,
        "molar_mass_kg_mol": 0.063546,
        "source": "Kittel (2005) Ch. 1 (3.61 A); IUPAC 2021 (Prohaska et al., 2022)",
        "data_origin": "empirical_reference",
    },
    "aluminum_fcc_rt": {
        "structure": "FCC",
        "atoms_per_conventional_cell": 4,
        "a_nm": 0.405,
        "temperature_c": 25.0,
        "molar_mass_kg_mol": 0.0269815384,
        "source": "Kittel (2005) Ch. 1 (4.05 A); IUPAC 2021 (Prohaska et al., 2022)",
        "data_origin": "empirical_reference",
    },
    "alpha_iron_bcc_rt": {
        "structure": "BCC",
        "atoms_per_conventional_cell": 2,
        "a_nm": 0.287,
        "temperature_c": 25.0,
        "molar_mass_kg_mol": 0.055845,
        "source": "Kittel (2005) Ch. 1 (2.87 A); IUPAC 2021 (Prohaska et al., 2022)",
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
        raise ValueError(f"{name} must be finite and strictly positive.")
    return val


def _normalize_structure(structure: str) -> str:
    if not isinstance(structure, str):
        raise TypeError("structure must be a string.")
    key = structure.strip().upper()
    if key not in {"SC", "BCC", "FCC", "HCP"}:
        raise ValueError("structure must be one of 'SC', 'BCC', 'FCC', or 'HCP'.")
    return key


def nm_to_m(length_nm: float) -> float:
    """Convert a non-negative length from nanometers (nm) to SI meters (m)."""
    val = _validate_finite(length_nm, "length_nm")
    if val < 0.0:
        raise ValueError("length_nm must be non-negative.")
    return val * 1.0e-9


def atoms_per_conventional_cell(structure: str) -> int:
    """Return number of atoms in the conventional unit cell of monatomic SC, BCC, FCC, or HCP."""
    return {"SC": 1, "BCC": 2, "FCC": 4, "HCP": 6}[_normalize_structure(structure)]


def atoms_per_primitive_cell(structure: str) -> int:
    """Return number of atoms in the primitive cell of monatomic SC, BCC, FCC, or HCP."""
    return {"SC": 1, "BCC": 1, "FCC": 1, "HCP": 2}[_normalize_structure(structure)]


def coordination_number(structure: str) -> int:
    """Return nearest-neighbor coordination number for idealized SC, BCC, FCC, or ideal HCP."""
    return {"SC": 6, "BCC": 8, "FCC": 12, "HCP": 12}[_normalize_structure(structure)]


def hard_sphere_lattice_parameters_m(structure: str, atomic_radius_m: float) -> Dict[str, float]:
    """Compute idealized hard-sphere conventional lattice parameters in meters."""
    key = _normalize_structure(structure)
    r = _validate_positive_finite(atomic_radius_m, "atomic_radius_m")
    if key == "SC":
        return {"a_m": 2.0 * r}
    if key == "BCC":
        return {"a_m": 4.0 * r / math.sqrt(3.0)}
    if key == "FCC":
        return {"a_m": 2.0 * math.sqrt(2.0) * r}
    a = 2.0 * r
    c_over_a = math.sqrt(8.0 / 3.0)
    return {"a_m": a, "c_m": a * c_over_a, "c_over_a": c_over_a}


def atomic_packing_factor(structure: str) -> float:
    """Return dimensionless idealized hard-sphere atomic packing factor (APF)."""
    key = _normalize_structure(structure)
    if key == "SC":
        return math.pi / 6.0
    if key == "BCC":
        return (math.pi * math.sqrt(3.0)) / 8.0
    return math.pi / (3.0 * math.sqrt(2.0))


def unit_cell_volume_m3(
    a_m: float,
    b_m: float,
    c_m: float,
    alpha_deg: float = 90.0,
    beta_deg: float = 90.0,
    gamma_deg: float = 90.0,
) -> float:
    """Compute parallelepiped unit-cell volume (m^3) from lattice parameters (a, b, c, alpha, beta, gamma)."""
    a = _validate_positive_finite(a_m, "a_m")
    b = _validate_positive_finite(b_m, "b_m")
    c = _validate_positive_finite(c_m, "c_m")
    for angle, label in ((alpha_deg, "alpha_deg"), (beta_deg, "beta_deg"), (gamma_deg, "gamma_deg")):
        ang = _validate_finite(angle, label)
        if not (0.0 < ang < 180.0):
            raise ValueError(f"{label} must lie strictly between 0 and 180 degrees.")
    ca = math.cos(math.radians(alpha_deg))
    cb = math.cos(math.radians(beta_deg))
    cg = math.cos(math.radians(gamma_deg))
    radicand = 1.0 - ca * ca - cb * cb - cg * cg + 2.0 * ca * cb * cg
    if radicand <= 0.0:
        raise ValueError("Interaxial angles do not form a geometrically valid 3D unit cell.")
    return a * b * c * math.sqrt(radicand)


def fractional_to_cartesian_cubic(u: float, v: float, w: float, a_m: float) -> Tuple[float, float, float]:
    """Convert dimensionless fractional coordinates (u, v, w) in a cubic cell of edge a_m to Cartesian (m)."""
    a = _validate_positive_finite(a_m, "a_m")
    return (_validate_finite(u, "u") * a, _validate_finite(v, "v") * a, _validate_finite(w, "w") * a)


def cubic_interplanar_spacing_m(a_m: float, h: int, k: int, l: int) -> float:
    """Compute cubic interplanar spacing d_hkl = a / sqrt(h^2 + k^2 + l^2) in meters."""
    a = _validate_positive_finite(a_m, "a_m")
    for idx, name in ((h, "h"), (k, "k"), (l, "l")):
        if isinstance(idx, bool) or not isinstance(idx, int):
            raise TypeError(f"Miller index {name} must be an integer.")
    denom_sq = h * h + k * k + l * l
    if denom_sq == 0:
        raise ValueError("Miller indices (h, k, l) cannot all be zero.")
    return a / math.sqrt(float(denom_sq))


def theoretical_crystal_density_kg_m3(
    atoms_per_cell: int, molar_mass_kg_mol: float, cell_volume_m3: float
) -> float:
    """Compute idealized defect-free crystal density rho = (n * M) / (V_c * N_A) in kg/m^3."""
    if isinstance(atoms_per_cell, bool) or not isinstance(atoms_per_cell, int) or atoms_per_cell <= 0:
        raise ValueError("atoms_per_cell must be a positive integer.")
    molar_mass = _validate_positive_finite(molar_mass_kg_mol, "molar_mass_kg_mol")
    volume = _validate_positive_finite(cell_volume_m3, "cell_volume_m3")
    return (atoms_per_cell * molar_mass) / (volume * AVOGADRO_CONSTANT_MOL_INV)


def bragg_diffraction_angle_deg(wavelength_m: float, d_spacing_m: float, order_n: int = 1) -> float:
    """Compute conceptual Bragg angle theta (degrees) from n * lambda = 2 * d * sin(theta)."""
    lam = _validate_positive_finite(wavelength_m, "wavelength_m")
    d = _validate_positive_finite(d_spacing_m, "d_spacing_m")
    if isinstance(order_n, bool) or not isinstance(order_n, int) or order_n <= 0:
        raise ValueError("order_n must be a positive integer.")
    sin_theta = (order_n * lam) / (2.0 * d)
    if sin_theta > 1.0:
        raise ValueError("No physical diffraction solution: n * wavelength exceeds 2 * d_spacing.")
    return math.degrees(math.asin(sin_theta))
