# Electrical Properties

- **Concept ID:** `materials-science.fundamentals.electrical-properties`
- **Version:** `0.1.0` | **Domain:** `materials-science` | **Validation Level:** `L0`

## 1. Scientific Introduction

Electrical conductivity spans more than 24 orders of magnitude across ordinary solids—from pure annealed copper (σ ≈ 5.96 × 10⁷ S/m at 293 K [matula1979]) down to glass and polymer insulators (σ < 10⁻¹⁴ S/m [callister2018]). Explaining this immense range requires distinguishing **intrinsic material properties** (conductivity σ and resistivity ρ) from **geometry-dependent resistance (R)**, and introducing elementary **electronic band theory** directly from atomic orbitals.

## 2. Learning Objectives

1. Distinguish intrinsic electrical conductivity (σ), intrinsic resistivity (ρ = 1/σ), and geometry-dependent resistance (R = ρ L/A).
2. Explain electric charge carriers (electrons, holes, ions) and idealized Ohmic drift conduction (J = σ E, σ = n|q|μ).
3. Use introductory electronic band theory (valence band, conduction band, band gap E_g) developed locally to distinguish conductors, semiconductors, and insulators.
4. Contrast the opposite temperature dependences of metals and intrinsic semiconductors.
5. Explain anisotropic conductivity, dielectric polarization, conceptual superconductivity, and limits of elementary linear Ohmic models.

## 3. Atomic Foundations and Elementary Electronic Band Structure (Developed Locally)

In an isolated atom, electrons occupy discrete quantized energy levels. When ~10²³ atoms assemble into a periodic solid, overlapping valence orbitals split under the Pauli exclusion principle into closely spaced quasi-continuous **energy bands** separated by forbidden **band gaps** where bulk electronic states cannot exist [kittel2005; ashcroft1976; grossman2018]. The **valence band** is the highest energy band occupied by bonding valence electrons at 0 K, the **conduction band** is the next higher band of empty mobile states, and the **band gap (E_g)** is the energy separation between them (1 eV = 1.602176634 × 10⁻¹⁹ J [mohr2025]).

Band filling defines three conceptual room-temperature regimes [callister2018; kittel2005]:
1. **Conductors (Metals):** Either a partially filled valence band (e.g., copper) or overlapping valence and conduction bands (E_g = 0). Infinitesimal electric fields accelerate electrons into adjacent empty states, yielding high carrier densities (~10²⁸ m⁻³).
2. **Semiconductors:** Filled valence band at 0 K separated from an empty conduction band by a moderate gap (high-purity silicon has E_g = 1.12 eV and GaAs has E_g = 1.42 eV at 300 K, atmospheric pressure [sze2007]). Thermal energy promotes electrons to the conduction band, leaving positively charged **holes** in the valence band; both carriers contribute to current.
3. **Insulators:** Wide band gap (typically E_g > 4 eV), leaving negligible thermally excited bulk carriers at ambient temperature.

## 4. Core Definitions and Mathematical Relationships

**Electrical resistivity (ρ, Ω·m)** and **electrical conductivity (σ, S/m, where 1 S = 1 Ω⁻¹)** are exact intrinsic reciprocals: $\sigma = 1/\rho$ [bipm2026]. The IEC 60028 International Annealed Copper Standard defines 100% IACS = 5.800 × 10⁷ S/m (1.7241 µΩ·cm at 20 °C) [iec60028]. **Electrical resistance (R, Ω)** depends on specimen geometry—length L and uniform cross-sectional area A:
$$R = \rho \frac{L}{A} = \frac{L}{\sigma A}$$
In an idealized linear isotropic Ohmic medium, current density J (A/m²) is proportional to electric field E (V/m):
$$J = \sigma E, \qquad \sigma = n |q| \mu, \qquad \sigma_{\mathrm{semi}} = e(n\mu_e + p\mu_h)$$
where μ (m²/(V·s)) is carrier drift mobility [callister2018]. In ionic solids at elevated temperatures, mobile ions can also carry charge.

## 5. Structure–Property Connections and Physical Principles

- **Temperature Dependence — Metals vs. Semiconductors:** In metals, carrier density n stays essentially constant, while stronger lattice vibrations (phonons) at higher temperatures increase scattering and lower mobility, raising ρ. By **Matthiessen's rule** [desai1984], total resistivity sums a temperature-independent defect/impurity term ρ₀ plus a phonon term ρ_i(T), linearized locally as $\rho(T) = \rho_{\mathrm{ref}}[1 + \alpha_T(T - T_{\mathrm{ref}})]$. Well-annealed pure copper increases from 1.678 × 10⁻⁸ Ω·m (293 K) to 1.725 × 10⁻⁸ Ω·m (300 K) [matula1979]; well-annealed ≥ 99.99% pure aluminum increases from 2.650 × 10⁻⁸ Ω·m (293 K) to 2.733 × 10⁻⁸ Ω·m (300 K, ±1% uncertainty below 400 K) [desai1984]. In intrinsic semiconductors, by contrast, the dimensionless Boltzmann thermal-excitation factor $f_B = \exp(-E_g / (2 k_B T))$ rises exponentially with T, outweighing mobility reduction so conductivity rises sharply [kittel2005; sze2007].
- **Anisotropic Conductivity:** Low-symmetry or layered crystals (such as graphite, with delocalized in-plane π electrons) exhibit direction-dependent conductivity represented by a tensor rather than a scalar [ashcroft1976].
- **Dielectric Polarization:** Under an electric field, bound charges inside an insulator shift slightly (electronic, ionic, and orientational polarization), yielding dipole moment per unit volume $P = \varepsilon_0(\varepsilon_r - 1)E$ (C/m²), where ε₀ = 8.8541878188(14) × 10⁻¹² F/m [mohr2025] and ε_r ≥ 1 is static relative permittivity [callister2018; kittel2005].
- **Superconductivity (Conceptual):** Below a critical temperature T_c (e.g., pure bulk Al T_c ≈ 1.14 K, Pb T_c ≈ 7.19 K), superconductors enter a macroscopic quantum state displaying zero DC electrical resistance and magnetic flux expulsion (**Meissner effect**) [kittel2005].

## 6. Worked Examples

1. **Pure Copper vs. 100% IACS Benchmark:** From Matula's pure copper resistivity at 293 K (1.678 × 10⁻⁸ Ω·m [matula1979]), σ = 1/ρ ≈ 5.959 × 10⁷ S/m, equal to 102.75% IACS relative to the IEC 60028 commercial copper standard (5.800 × 10⁷ S/m [iec60028]).
2. **Intrinsic Boltzmann Excitation Contrast at 300 K:** Using exact CODATA 2022 constants (e = 1.602176634 × 10⁻¹⁹ C, k_B = 1.380649 × 10⁻²³ J/K [mohr2025]), silicon (E_g = 1.12 eV [sze2007]) yields f_B(300 K) ≈ 3.912 × 10⁻¹⁰, whereas a hypothetical wide-gap insulator with E_g = 9.0 eV yields f_B ≈ 2.53 × 10⁻⁷⁶—more than 66 orders of magnitude smaller. Warming silicon from 300 K to 400 K increases f_B by ~224.9×.
3. **Synthetic Dielectric Polarization:** For a hypothetical linear dielectric (ε_r = 4.0) in an abstract field E = 1000 V/m, P = (8.8541878188 × 10⁻¹²)(3.0)(1000) ≈ 2.656 × 10⁻⁸ C/m².

## 7. Material Variability, Assumptions, and Measurement Considerations

Electrical resistivity is extraordinarily sensitive to trace impurities, cold working, annealing, and grain size: impure or cold-worked aluminum exhibits substantially higher ρ than well-annealed ≥ 99.99% bulk specimens [desai1984], and heavily doped semiconductors experience band-gap narrowing [sze2007]. Linear Ohmic equations assume homogeneous, isothermal media under moderate static fields without contact resistance or thermal expansion distortion.

## 8. Common Misconceptions and Model Limitations

Common misconceptions include treating resistance R as an intrinsic material constant, assuming insulators contain no charges (they contain bound charges that polarize), and assuming Ohm's law holds universally. Elementary Ohmic linearity breaks down in semiconductor junctions, high fields (drift-velocity saturation and dielectric breakdown), Joule self-heating, cryogenic residual plateaus, and superconductors. This module excludes live electrical procedures, wiring, high-voltage testing, real circuit component sizing, and semiconductor fabrication or doping.

## 9. Connections to Related Disciplines and Summary

Electrical properties bridge atomic orbitals, solid-state quantum mechanics, and thermal scattering (Wiedemann–Franz relation [ho1972]) into **Material Selection**. Separating intrinsic σ and ρ from geometric R, and linking band gaps to carrier mobility and polarization, explains how solids span conductors, semiconductors, and dielectrics.
