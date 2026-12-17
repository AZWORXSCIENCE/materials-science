# Scientific Evidence and Provenance Record — Material Classification

- **Concept ID:** `materials-science.fundamentals.material-classification`
- **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Date Compiled:** `2026-12-17`

## 1. Research Methodology and Claim-to-Source Mapping

Taxonomy definitions, bonding–structure relationships, and empirical reference illustrations were synthesized from peer-reviewed materials reference compilations and university textbooks.

| Claim / Reference Observation | Citation Key | Specific Source Location | Verification & Measurement Context |
| :--- | :--- | :--- | :--- |
| Classification of metals, ceramics, polymers, composites, semiconductors | `callister2018`, `ashby2017` | Callister Ch. 1, 12, 14, 16; Ashby Ch. 2–3 | Establishes material families, overlapping property charts, and specific stiffness. |
| Chemical bonding taxonomy (metallic, ionic, covalent, intermolecular) | `flowers2019`, `callister2018`, `grossman2018` | OpenStax Chemistry 2e; Callister Ch. 2; MIT 3.091 | Connects valence bonding to structural order and property trends. |
| Sintered α-alumina ρ = 3984(2) kg/m³, E = 416(30) GPa | `munro1997` | *J. Am. Ceram. Soc.* 80(8):1919–1928; NIST SRD 30 | 20 °C, purity ≥ 99.5%, ≥ 98% theoretical density, nominal 5 µm grain size. |
| Vitreous silica amorphous tetrahedral network | `bansal1986` | *Handbook of Glass Properties*, Ch. 2 | Corner-sharing SiO₄ non-crystalline 3D structure. |
| Wood as hierarchical orthotropic natural composite | `fpl2021` | FPL-GTR-282, Ch. 3–5 | Properties depend strongly on species, grain direction, specific gravity, and moisture content. |
| Coherent SI derived units (E/ρ in m²/s²) | `bipm2026` | BIPM SI Brochure 9th ed. v4.01 | Verifies Pa·m³/kg = m²/s². |

## 2. Mathematical & Computational Verification

Void-free rule-of-mixtures density, porosity scaling, and specific stiffness dimensions were verified analytically. All 12 test cases in `test_cases.json` derive from exact rational arithmetic and explicit taxonomy decision rules. Sandbox prototype verification (`py_compile`, AST audit, 12/12 deterministic tests) recorded **PASS (12/12)**; final emitted text re-execution is **NOT RUN**.

## 3. Empirical vs. Synthetic Distinction, Limitations, and Governance

`SYNTHETIC_MATERIAL_PROFILES` and `SYNTHETIC_CLASS_SPANS` in `examples.py` are strictly synthetic educational data (`data_origin: "synthetic_classroom_model"`), separated from NIST/USDA empirical values cited in `theory.md`. Heuristic taxonomy rules cannot substitute for laboratory characterization, and industrial alloy recipes and polymer synthesis procedures are excluded. This is an AI-generated draft awaiting independent human scientific review and formal rights clearance, strictly at validation level `L0` and license `NOASSERTION`.
