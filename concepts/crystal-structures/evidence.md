# Scientific Evidence and Provenance Record — Crystal Structures

- **Concept ID:** `materials-science.fundamentals.crystal-structures`
- **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Date Compiled:** `2026-12-17`

## 1. Research Methodology and Source Provenance

Crystallographic definitions, symmetry classifications, packing equations, and empirical lattice constants were compiled exclusively from authoritative textbooks, IUCr standards, and national metrology publications, cross-checked for exact bibliographic details and SI unit consistency.

| Claim / Empirical Reference | Citation Key | Specific Source Location | Verification Notes & Measurement Context |
| :--- | :--- | :--- | :--- |
| Unit cell, primitive cell, metric determinant V = (a, b, c) | `iucr_dictionary`, `aroyo2016` | Entry *Unit cell* (rev. Jul 2026); Vol. A Ch. 1.2 | Authoritative IUCr crystallographic definitions. |
| Lattice + basis, SC/BCC/FCC/HCP packing, defects, Bragg diffraction | `callister2018`, `kittel2005`, `ashcroft1976`, `doitpoms_crystallography` | Callister Ch. 3–4; Kittel Ch. 1–2, 20–21; Ashcroft Ch. 4–7; DoITPoMS TLP | Cross-verified exact APF formulas and HCP 2-atom primitive basis. |
| Exact N_A = 6.02214076 × 10²³ mol⁻¹ & SI prefixes | `mohr2025`, `bipm2026` | CODATA 2022 / NIST SP 961; BIPM SI Brochure 9th ed. v4.01 | Exact SI defining constant (zero uncertainty). |
| Silicon SRM 640f a = 0.5431144 ± 0.000008 nm at 22.5 °C | `black2020` | *Powder Diffraction* 35(3), 2020, Tables I–II | Float-zone Si milled (1–10 µm), annealed 1000 °C/2 h in Ar; NIST Bragg–Brentano diffractometer, Cu Kα₁ λ = 0.15405929 nm; Type A + Type B expanded uncertainty. |
| IUPAC 2021 standard atomic weights (Cu, Al, Fe, Si) | `prohaska2022` | *Pure Appl. Chem.* 94(5):573–600, Table 1 | Natural terrestrial origin; Si interval [28.084, 28.086] (abridged 28.085(1)); Cu 63.546(3); Al 26.9815384(3); Fe 55.845(2). |
| Room-temperature Cu (3.61 Å), Al (4.05 Å), α-Fe (2.87 Å) lattice constants | `kittel2005`, `grossman2018` | Kittel Ch. 1 crystal table; MIT 3.091 | Ambient-temperature elemental textbook reference values rounded to 3 significant figures. |

## 2. Mathematical, Dimensional, and Computational Verification

- **Mathematical Verification:** Gram-determinant volume, atom-sharing sums, APF algebraic cancellations (π/6, π√3/8, π/(3√2)), HCP ideal axial ratio √(8/3), cubic d_hkl, and density ρ = nM/(V_c N_A) were derived analytically and verified for SI dimensional consistency.
- **Independent Expected-Value Reasoning:** All 12 test expectations in `test_cases.json` were computed independently via closed-form algebra and 50-digit arbitrary-precision arithmetic (`mpmath`), confirming SRM 640f d₁₁₁ = 3.13567245 × 10⁻¹⁰ m and 2θ = 28.441°.
- **Actual Test Execution Status:**
  - Sandbox prototype verification (`py_compile`, AST safety audit, 12/12 deterministic tests on identical function logic): **PASS (12/12)**.
  - Post-sandbox refinement: `EMPIRICAL_REFERENCE_CRYSTALS` dictionary entries for Cu/Al/Fe were aligned to Kittel's 3-significant-figure table (0.361, 0.405, 0.287 nm); no function logic changed.
  - Final serialized raw-text export re-execution: **NOT RUN**.

## 3. Empirical vs. Synthetic Distinction, Variability, and Limitations

`SYNTHETIC_CRYSTAL_EXAMPLES` in `examples.py` holds explicitly hypothetical hard-sphere classroom inputs (`data_origin: "synthetic_classroom_model"`), whereas `EMPIRICAL_REFERENCE_CRYSTALS` contains literature-sourced ambient-temperature values (`data_origin: "empirical_reference"`) that vary with temperature, purity, residual stress, and surface oxidation [black2020]. IEEE-754 binary64 arithmetic limits relative precision to ~10⁻¹⁵, and hard-sphere geometry cannot predict directional covalent angles, real HCP c/a deviations, or finite-temperature defect equilibria.

## 4. Governance and Compliance Disclosures

- **AI-Generated Research Disclosure:** Drafted via AI-assisted scientific research synthesis under AZWORXSCIENCE Mission 08.
- **Pending Independent Human Scientific Review:** Deferred; not independently peer-reviewed by human subject-matter experts.
- **Pending Formal Rights Clearance:** Deferred; commercial publisher copyrights remain with respective rights holders, and no copyrighted passages have been reproduced.
- **Validation Level & License:** Strictly `L0` and `NOASSERTION`. No certification or laboratory endorsement is granted.
