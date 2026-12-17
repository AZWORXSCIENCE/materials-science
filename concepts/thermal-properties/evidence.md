# Scientific Evidence and Provenance Record — Thermal Properties

- **Concept ID:** `materials-science.fundamentals.thermal-properties`
- **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Date Compiled:** `2026-12-17`

## 1. Research Methodology and Claim-to-Source Mapping

Thermophysical definitions, electron/phonon conduction mechanisms, anharmonic thermal expansion, and empirical reference properties were verified against NIST/NBS critical data reviews, flash-diffusivity metrology literature, and standard textbooks.

| Claim / Empirical Reference | Citation Key | Specific Source Location | Verification & Measurement Context |
| :--- | :--- | :--- | :--- |
| Phonon heat capacity, anharmonic expansion, Fourier conduction | `callister2018`, `kittel2005`, `ashcroft1976` | Callister Ch. 19; Kittel Ch. 5; Ashcroft Ch. 22–25 | Connects quantized lattice vibrations and anharmonic potential curvature to c_p and α_L. |
| Pure Cu k = 401 W/(m·K) at 300 K; k = k_e + k_g; Lorenz L₀ = 2.443 × 10⁻⁸ V² K⁻² | `ho1972` | JPCRD 1(2):279–421 (1972) | Recommended value (4.01 W/(cm·K)) for highest-purity well-annealed Cu; note: primary data table for Al (p. 305) was not in the inspected excerpt, so secondary-cited Al 237 W/(m·K) is flagged for human primary-table verification. |
| Sintered α-alumina (20 °C): k = 33(2) W/(m·K), c_p = 755(15) J/(kg·K), α_L = 4.6(2) × 10⁻⁶ K⁻¹, α = 0.111(20) cm²/s | `munro1997` | *J. Am. Ceram. Soc.* 80(8):1919–1928; NIST SRD 30 | Primary evaluated NIST SRD 30 table; ≥ 99.5% purity, ≥ 98% dense, 5 µm grain size; k/(ρ c_p) = 0.1097 cm²/s matches within uncertainty. |
| Copper SRM 736 thermal expansion standard (~16.5 × 10⁻⁶ K⁻¹ near 293 K) | `hahn1970` | *J. Appl. Phys.* 41(13):5096–5101 | NBS SRM 736 dilatometry 20–800 K; exact 293 K tabular decimal awaits primary-table verification during human review. |
| Phase-transition c_p/enthalpy discontinuities & standard-state reference tables | `chase1998` | NIST-JANAF 4th ed., JPCRD Monograph 9 | Primary intro verified; secondary-cited pure Al c_p ≈ 897 J/(kg·K) at 298.15 K is tagged in `examples.py` for direct primary-table confirmation during human review. |
| Flash thermal diffusivity (k = α ρ c_p, Fo₁/₂ ≈ 0.1388) | `parker1961`, `jcgm2008` | *J. Appl. Phys.* 32(9):1679–1684; GUM 2008 | Notes idealizations (instantaneous pulse, adiabatic disc) and uncertainty propagation into k. |
| Wood moisture-dependent thermal properties & SI Celsius–Kelvin offset (273.15) | `fpl2021`, `bipm2026` | FPL-GTR-282 Ch. 4; BIPM SI Brochure v4.01 | Exact Kelvin offset and anisotropic moisture-dependent wood properties. |

## 2. Mathematical, Numerical, and Computational Verification

`volumetric_expansion_exact_vs_linear` implements the cancellation-free Horner form `eps * (3.0 + eps * (3.0 + eps))`, matching 50-digit `mpmath` to < 10⁻¹⁴ relative error. Sandbox prototype verification (`py_compile`, AST audit, 12/12 deterministic tests on identical function logic) achieved **PASS (12/12)**; post-sandbox metadata caveat updates did not alter any tested function, and final emitted text re-execution is **NOT RUN**.

## 3. Empirical vs. Synthetic Distinction, Limitations, and Governance

`SYNTHETIC_THERMAL_SAMPLES` is explicitly marked `synthetic_classroom_model`; `EMPIRICAL_REFERENCE_THERMAL` carries condition tags and explicitly distinguishes primary-verified entries (`sintered_alpha_alumina_20C`, `pure_copper_300K`) from secondary-cited entries pending human primary-table check (`pure_aluminum_300K`). High-temperature experiments, heating equipment construction, and real-world thermal insulation/safety specifications are strictly excluded. AI-generated research draft; independent human scientific review and formal rights clearance remain pending at `L0` and `NOASSERTION`.
