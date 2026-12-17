# Scientific Evidence and Provenance Record — Electrical Properties

- **Concept ID:** `materials-science.fundamentals.electrical-properties`
- **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Date Compiled:** `2026-12-17`

## 1. Research Methodology and Claim-to-Source Mapping

Electronic band concepts, Ohmic transport derivations, dielectric polarization, conceptual superconductivity, and elemental reference resistivities were compiled from JPCRD critical evaluations, IEC/BIPM/CODATA metrology standards, and established solid-state textbooks.

| Claim / Empirical Reference | Citation Key | Specific Source Location | Verification & Measurement Context |
| :--- | :--- | :--- | :--- |
| Band structure, conductors/semiconductors/insulators, dielectrics, superconductivity (Al T_c ≈ 1.14 K, Pb T_c ≈ 7.19 K) | `callister2018`, `kittel2005`, `ashcroft1976`, `grossman2018` | Callister Ch. 18; Kittel Ch. 7–8, 10, 16; Ashcroft Ch. 8, 28, 34; MIT 3.091 | Elementary band theory developed locally without adding external Quantum Science concept IDs. |
| Pure Cu resistivity 1.678 × 10⁻⁸ Ω·m (293 K) & 1.725 × 10⁻⁸ Ω·m (300 K) | `matula1979` | JPCRD 8(4):1147–1298 (1979) | Well-annealed high-purity bulk copper; total resistivity corrected for thermal expansion. |
| Pure Al resistivity 2.650 × 10⁻⁸ Ω·m (293 K) & 2.733 × 10⁻⁸ Ω·m (300 K), Matthiessen's rule | `desai1984` | JPCRD 13(4):1131–1172 (1984) | Well-annealed unoxidized ≥ 99.99% pure Al; uncertainty within ±1% below 400 K. |
| High-purity Si (1.12 eV) and GaAs (1.42 eV) room-temperature band gaps | `sze2007` | *Physics of Semiconductor Devices* 3rd ed., Ch. 1 & App. G | Atmospheric pressure, high-purity crystals; E_g narrows with heavy doping or rising T. |
| IEC 60028 100% IACS = 5.800 × 10⁷ S/m (1.7241 µΩ·cm at 20 °C) | `iec60028` | IEC 60028:1925 Ed. 2.0 | International standard annealed copper reference benchmark. |
| Exact CODATA 2022 e, k_B, and recommended ε₀ = 8.8541878188(14) × 10⁻¹² F/m | `mohr2025`, `bipm2026`, `jcgm2008` | JPCRD 54(3):033105 (2025); NIST SP 961; BIPM SI Brochure v4.01 | Exact e and k_B; standard uncertainty 1.4 × 10⁻²¹ F/m for ε₀. |

## 2. Mathematical, Numerical, and Computational Verification

All 12 tests in `test_cases.json` were verified independently against exact CODATA 2022 constants and 50-digit `mpmath` arithmetic (confirming f_B(1.12 eV, 300 K) = 3.912136991019177 × 10⁻¹⁰). Sandbox prototype verification (`py_compile`, AST audit, 12/12 deterministic tests) recorded **PASS (12/12)**; final emitted text re-execution is **NOT RUN**.

## 3. Empirical vs. Synthetic Distinction, Limitations, and Governance

`SYNTHETIC_ELECTRICAL_MODELS` uses hypothetical classroom parameters (`data_origin: "synthetic_classroom_model"`), while `EMPIRICAL_REFERENCE_ELECTRICAL` cites evaluated experimental benchmarks with temperature and purity context. Live electrical procedures, wiring, high-voltage testing, real circuit sizing, and semiconductor fabrication or doping are strictly excluded. AI-generated research draft; independent human scientific review and formal rights clearance remain pending at `L0` and `NOASSERTION`.
