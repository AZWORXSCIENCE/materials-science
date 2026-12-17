# Material Selection

- **Concept ID:** `materials-science.fundamentals.material-selection`
- **Version:** `0.1.0` | **Domain:** `materials-science` | **Validation Level:** `L0`

## 1. Scientific Introduction

No single solid maximizes stiffness, minimizes density, minimizes thermal conductivity, and maximizes recyclability simultaneously. **Scientific material selection** is the systematic, transparent methodology for comparing candidate materials against functional requirements, conceptual constraints, and competing objectives [ashby2017; callister2018]. Rigorous comparison strictly separates **quantitative physical material properties** (reported in consistent SI units with stated variability) from **subjective decision preferences** (weights reflecting user priorities in a specific context).

## 2. Learning Objectives

1. Translate benign functional goals into conceptual screening constraints, objective directions, and dimensionally consistent material-property tables.
2. Apply dimensionless normalization (min-max and ratio-to-ideal) before aggregating criteria with distinct SI units.
3. Identify **Pareto-efficient (non-dominated)** candidates and explain multi-objective trade-offs.
4. Perform weighted multi-criteria scoring and **weight-sensitivity analysis** showing why rankings depend on assumptions rather than establishing a universally superior material.
5. Account for data quality, material variability, measurement uncertainty, durability, recyclability, ISO 14040 life-cycle perspective, and the gap between classroom comparison and professional engineering selection.

## 3. Structural Foundations and Selection Methodology

Following Ashby's systematic four-stage framework [ashby2017; ashby2000]:
1. **Translation:** Specify the benign function (e.g., an educational non-load-bearing insulated tray or display panel), pass/fail **constraints**, and **objectives** (properties to maximize or minimize).
2. **Screening:** Filter out candidates violating any hard constraint.
3. **Ranking & Trade-Off Analysis:** Rank surviving candidates using physically derived performance indices ($M = P_1^a / P_2^b$, such as specific stiffness E/ρ) or, under conflicting objectives, determine the **Pareto front** and apply dimensionless multi-criteria scoring [ashby2000].
4. **Documentation & Verification:** Audit source provenance, specimen variability, uncertainty, durability, and environmental life-cycle impacts before interpreting rankings [jcgm2008; iso14040].

## 4. Definitions and Mathematical Relationships

Directly summing raw density (kg/m³) and thermal conductivity (W/(m·K)) violates **dimensional consistency** [bipm2026]. Criteria must first be normalized to dimensionless scores:
- **Min-Max Normalization ([0, 1]):** For maximization, $n_{ij}^{\max} = (x_{ij} - x_{j,\min}) / (x_{j,\max} - x_{j,\min})$; for minimization, $n_{ij}^{\min} = (x_{j,\max} - x_{ij}) / (x_{j,\max} - x_{j,\min})$ (assigning 1.0 uniformly when all candidates tie).
- **Ratio-to-Ideal Normalization ((0, 1] for $x_{ij} > 0$):** $r_{ij}^{\max} = x_{ij}/x_{j,\max}$ (maximize) or $r_{ij}^{\min} = x_{j,\min}/x_{ij}$ (minimize).
- **Weighted Sum Score:** With subjective non-negative weights summing to 1:
  $$S_i = \sum_{j=1}^{m} w_j n_{ij}, \qquad \sum_{j=1}^{m} w_j = 1, \quad w_j \ge 0$$

Candidate A **dominates** candidate B if A is at least as good as B on every criterion and strictly better on at least one. Candidates dominated by no others compose the **Pareto-efficient (non-dominated) set** [ashby2000].

## 5. Worked Educational Comparison (Explicitly Hypothetical Candidates)

Consider four hypothetical benign non-load-bearing panel candidates compared on minimizing density ρ (kg/m³), minimizing thermal conductivity k (W/(m·K)), maximizing stiffness E (GPa), and maximizing a dimensionless recyclability index:

| Hypothetical Candidate | ρ (kg/m³, min) | k (W/(m·K), min) | E (GPa, max) | Recyclability (max) | Pareto Status |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `CAND_POLY_A` (Polymer) | 1000 | 0.20 | 2.5 | 0.65 | Dominated by `CAND_WOOD_D` |
| `CAND_METAL_B` (Light Metal) | 2700 | 180.0 | 70.0 | 0.90 | **Pareto-efficient** |
| `CAND_GLASS_C` (Glass Plate) | 2500 | 1.10 | 72.0 | 0.80 | **Pareto-efficient** |
| `CAND_WOOD_D` (Cellulose Board) | 650 | 0.14 | 11.0 | 0.75 | **Pareto-efficient** |

Evaluating three subjective weighting scenarios under min-max normalization demonstrates strong rank sensitivity:
- **Lightweight + Insulation Priority** (weights 0.40, 0.40, 0.10, 0.10): **`CAND_WOOD_D`** ranks first (0.8522), followed by `CAND_POLY_A` (0.7316), `CAND_GLASS_C` (0.5969), and `CAND_METAL_B` (0.1971).
- **Stiffness + Recyclability Priority** (weights 0.05, 0.05, 0.50, 0.40): **`CAND_METAL_B`** flips to first (0.8856), followed by `CAND_GLASS_C` (0.7946), `CAND_WOOD_D` (0.3212), and `CAND_POLY_A` (0.0914).
- **Equal Weights** (0.25 each): **`CAND_GLASS_C`** ranks first (0.6731), ahead of `CAND_WOOD_D` (0.6306), `CAND_METAL_B` (0.4928), and `CAND_POLY_A` (0.4572).

Each Pareto-efficient candidate ranks first under a reasonable priority set, demonstrating quantitatively that weighted scores depend on assumptions and never establish a universally superior material.

## 6. Data Quality, Variability, Measurement Uncertainty, and Sustainability

Real property databases report typical ranges rather than universal constants: sintered α-alumina carries ±30 GPa uncertainty on Young's modulus [munro1997], and wood properties shift markedly across species and moisture states [fpl2021]. When score gaps fall within propagated data uncertainty, top rankings are statistically indistinguishable [jcgm2008].

Responsible comparison also incorporates **durability** (resistance to corrosion, moisture, UV, or wear), **recyclability** (ease of recovery without severe downcycling), and **life-cycle assessment (LCA)** under **ISO 14040:2006** [iso14040; ashby2017]. ISO 14040 establishes four iterative phases—(1) goal and scope definition (specifying a **functional unit** and system boundary, such as cradle-to-grave), (2) life-cycle inventory analysis (LCI), (3) life-cycle impact assessment (LCIA), and (4) interpretation with sensitivity checks—explicitly emphasizing that subjective value choices must be documented transparently [iso14040].

## 7. Scientific Assumptions, Misconceptions, and Model Limitations

Weighted additive scoring assumes preferential independence and linear compensability across criteria; min-max scaling can exhibit rank reversal if the candidate set changes [ashby2000]. Common misconceptions include adding unnormalized numbers across mixed units, treating weights as objective science, and equating a classroom ranking with real-world qualification.

Preliminary educational comparisons differ fundamentally from **professional engineering selection**, which requires supplier lot certification, mechanical/environmental qualification tests, manufacturing and joining compatibility, failure-mode audits, cost/supply-chain analysis, and regulatory compliance [ashby2017; callister2018]. This package strictly excludes procurement specifications, structural certification, weapon-related optimization, and hazardous-environment selection.

## 8. Connections to Related Disciplines and Summary

Material selection integrates **Elasticity**, **Thermal Properties**, and **Electrical Properties** with decision mathematics and environmental life-cycle principles. Separating objective material data from subjective weighting preferences, screening constraints, and sensitivity checks ensures scientifically honest comparisons.
