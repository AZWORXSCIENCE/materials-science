# Scientific Evidence and Provenance Record — Material Selection

- **Concept ID:** `materials-science.fundamentals.material-selection`
- **Version:** `0.1.0` | **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Date Compiled:** `2026-12-17`

## 1. Research Methodology and Claim-to-Source Mapping

Selection workflow principles, Pareto trade-off theory, multi-criteria weighting limitations, uncertainty interpretation, and life-cycle assessment frameworks were grounded in peer-reviewed materials-selection literature and international standards.

| Claim / Methodological Foundation | Citation Key | Specific Source Location | Verification & Context |
| :--- | :--- | :--- | :--- |
| Translation–screening–ranking workflow, material indices, eco-attributes | `ashby2017`, `callister2018` | Ashby Ch. 1–4, 8, 14; Callister Ch. 22 | Establishes separation of constraints, objectives, and performance indices. |
| Multi-objective Pareto trade-offs & sensitivity of weighted scoring | `ashby2000` | *Acta Materialia* 48(1):359–369 (2000) | Demonstrates mathematically why conflicting objectives yield trade-off surfaces rather than a universal optimum. |
| Life-cycle assessment (LCA) 4-phase iterative framework, functional unit, value-choice transparency | `iso14040` | ISO 14040:2006 Clauses 3–5 | Establishes cradle-to-grave perspective and explicit sensitivity checks. |
| Uncertainty & variability in empirical material databases | `jcgm2008`, `munro1997`, `fpl2021`, `bipm2026` | GUM 2008; NIST SRD 30; FPL-GTR-282; BIPM SI Brochure v4.01 | Illustrates property scatter (±30 GPa for alumina E, moisture dependence in wood) and SI dimensional consistency. |

## 2. Mathematical, Numerical, and Computational Verification

All 12 test cases in `test_cases.json`—covering Pareto dominance pruning, tied-value degenerate normalization, deterministic alphabetical tie-breaking, and three-scenario weight-sensitivity reversals—were computed independently to 50 digits via `mpmath`. Sandbox prototype verification (`py_compile`, AST audit, 12/12 deterministic tests) recorded **PASS (12/12)**; final emitted text re-execution is **NOT RUN**.

## 3. Empirical vs. Synthetic Distinction, Limitations, and Governance

`SYNTHETIC_CANDIDATES` is strictly hypothetical (`data_origin: "synthetic_classroom_model"`) for benign, non-load-bearing classroom demonstration only. Safety-critical design, procurement specifications, structural certification, weapon-related optimization, and hazardous-environment selection are strictly excluded. AI-generated research draft; independent human scientific review and formal rights clearance remain pending at `L0` and `NOASSERTION`.
