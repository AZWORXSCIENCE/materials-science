# Scientific Evidence and Provenance Record — Elasticity

- **Concept ID:** `materials-science.fundamentals.elasticity`
- **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Date Compiled:** `2026-12-17`

## 1. Research Methodology and Claim-to-Source Mapping

Elastic constitutive equations, thermodynamic stability criteria, crystal and orthotropic anisotropy benchmarks, and viscoelastic models were grounded in peer-reviewed NBS/NIST evaluations, USDA wood mechanics data, and standard solid-state/materials textbooks.

| Claim / Empirical Reference | Citation Key | Specific Source Location | Verification & Measurement Context |
| :--- | :--- | :--- | :--- |
| Hooke's law, stress–strain definitions, elastic vs. plastic, Maxwell viscoelasticity | `callister2018`, `ashby2017` | Callister Ch. 6, 15; Ashby Ch. 2 | Establishes five-way distinction among elasticity, stiffness, strength, hardness, and toughness. |
| Cubic stiffness constants (C₁₁, C₁₂, C₄₄), adiabatic vs. isothermal bulk modulus (~3.0% for Cu), nonlinearity | `kittel2005`, `ledbetter1974`, `ledbetter1973` | Kittel Ch. 3; JPCRD 3(4):897–935; JPCRD 2(3):531–617 | Documents ultrasonic vs. static measurement context and Born/isotropic stability relations. |
| Sintered α-alumina E = 416(30) GPa, G = 169(1) GPa, K = 257(50) GPa, ν = 0.231(1) | `munro1997` | *J. Am. Ceram. Soc.* 80(8):1919–1928; NIST SRD 30 | 20 °C, ≥ 99.5% purity, ≥ 98% dense, 5 µm grain size; internal consistency confirmed (2G(1 + ν) = 416.08 GPa). |
| Orthotropic wood elastic ratios (Douglas-fir E_L = 13,600 MPa at 12% MC vs. 11,100 MPa green; E_T/E_L = 0.050) | `fpl2021` | FPL-GTR-282 Ch. 5, Tables 5-1 & 5-2 | Illustrates natural anisotropy and moisture sensitivity; bending E_L includes shear deflection (~10% adjustment). |
| Flaw-governed brittle fracture of glass despite high elastic modulus | `bansal1986` | *Handbook of Glass Properties*, Ch. 10 & 12 | Confirms stiffness does not determine tensile strength. |
| SI units & uncertainty principles | `bipm2026`, `jcgm2008` | BIPM SI Brochure v4.01; GUM 2008 | Verifies Pa = J/m³ and Type A/B uncertainty interpretation. |

## 2. Mathematical & Computational Verification

Isotropic G(E, ν) and K(E, ν), structural stiffness k_struct, strain energy density u_e, and Maxwell exponential decay were verified algebraically and dimensionally. All 12 tests in `test_cases.json` derive from exact rational hand calculations. Sandbox prototype verification (`py_compile`, AST audit, 12/12 deterministic tests) achieved **PASS (12/12)**; final emitted text re-execution is **NOT RUN**.

## 3. Empirical vs. Synthetic Distinction, Limitations, and Governance

`SYNTHETIC_UNIAXIAL_POINTS` and all `examples.py` test inputs are explicitly synthetic hypothetical numbers (`data_origin: "synthetic_classroom_model"`), separated from NIST/USDA empirical values cited in `theory.md`. Practical component sizing, load ratings, failure prediction, reinforcement design, and weapon-related material performance are strictly excluded. This is an AI-generated research draft awaiting independent human scientific review and formal rights clearance at validation level `L0` and license `NOASSERTION`.
