# Mathematical Derivations — Material Selection

- **Concept ID:** `materials-science.fundamentals.material-selection` | **Version:** `0.1.0`

## Mathematical Decision Frameworks vs. Physical Laws

Dimensional normalization, Pareto dominance, and weighted additive aggregation are **mathematical decision-theory conventions**, not universal physical laws. Rankings depend explicitly on normalization rules, candidate-set bounds, and subjective weight choices [ashby2000; ashby2017].

## Derivation 1: Dimensional Elimination via Normalization

- **Problem Statement:** Candidate $i \in \{1,\dots,n\}$ has raw quantitative attributes $x_{ij}$ carrying distinct SI units $[U_j]$ across criteria $j \in \{1,\dots,m\}$. Summing $\sum_j w_j x_{ij}$ violates dimensional homogeneity whenever $[U_j] \neq [U_k]$ [bipm2026].
- **Min-Max Affine Scaling:** For $x_{j,\max} > x_{j,\min}$:
  $$n_{ij}^{\max} = \frac{x_{ij} - x_{j,\min}}{x_{j,\max} - x_{j,\min}}, \qquad n_{ij}^{\min} = \frac{x_{j,\max} - x_{ij}}{x_{j,\max} - x_{j,\min}}$$
  Dimensional check: $[U_j]/[U_j] = 1$ (dimensionless). Bounds: $0 \le n_{ij} \le 1$, invariant to positive linear unit rescaling (e.g., GPa → Pa). Degenerate limit ($x_{j,\max} = x_{j,\min}$): define $n_{ij} \equiv 1$ so tied criteria avoid 0/0 division.
- **Ratio-to-Ideal Scaling ($x_{ij} > 0$):** $r_{ij}^{\max} = x_{ij}/x_{j,\max}$ and $r_{ij}^{\min} = x_{j,\min}/x_{ij}$ also cancel $[U_j]/[U_j] = 1$, mapping onto (0, 1] while preserving proportionality ratios.

## Derivation 2: Weighted Sum Bounds and Weight-Sensitivity Crossover

- **Convex Combination Property:** For normalized scores $n_{ij} \in [0, 1]$ and weights satisfying $w_j \ge 0$, $\sum_{j=1}^m w_j = 1$:
  $$S_i(\mathbf{w}) = \sum_{j=1}^{m} w_j n_{ij} \implies 0 \le \min_j n_{ij} \le S_i(\mathbf{w}) \le \max_j n_{ij} \le 1$$
- **Two-Criterion Rank-Reversal Crossover:** Let $w_1 = w \in [0,1]$ and $w_2 = 1 - w$. Candidate A outranks B whenever $S_A(w) - S_B(w) > 0$:
  $$w(n_{A1} - n_{B1}) + (1-w)(n_{A2} - n_{B2}) > 0$$
  When A and B are mutually non-dominated ($n_{A1} > n_{B1}$ and $n_{A2} < n_{B2}$), solving $S_A(w^*) = S_B(w^*)$ gives the unique crossover weight:
  $$w^* = \frac{n_{B2} - n_{A2}}{(n_{A1} - n_{B1}) + (n_{B2} - n_{A2})} \in (0, 1)$$
  Candidate B ranks higher for $w < w^*$ and A ranks higher for $w > w^*$, showing analytically how subjective preferences shift rankings along the Pareto front [ashby2000].

## Derivation 3: Pareto Dominance and Ashby Power-Law Indices

- **Pareto Dominance:** Candidate a dominates b ($a \succ b$) iff a is no worse than b on all criteria and strictly better on at least one. Strictly dominated candidates cannot strictly maximize $S_i(\mathbf{w})$ for any strictly positive weight vector ($w_j > 0$), since $n_{aj} \ge n_{bj}\;\forall j$ with strict inequality for some k implies $\sum w_j n_{aj} > \sum w_j n_{bj}$.
- **Ashby Index Example (Conceptual Minimum-Mass Stiff Tie):** Given fixed length L and required axial stiffness $k_{\mathrm{req}} = E A / L$, eliminating free cross-sectional area $A = k_{\mathrm{req}} L / E$ from mass $m = \rho A L$ gives:
  $$m = (k_{\mathrm{req}} L^2)\left(\frac{\rho}{E}\right)$$
  Minimizing mass maximizes the material index $M = E/\rho$ (power-law form $P_1^a/P_2^b$ with a = 1, b = 1) independently of geometry [ashby2017].
- **Limitations:** Weighted sums cannot access non-convex interior Pareto points and can undergo rank reversal when candidates enter or exit a min-max pool [ashby2000].

## References

[ashby2017], [ashby2000], [callister2018], [bipm2026], [jcgm2008], [iso14040].
