# Mathematical Derivations — Material Classification

- **Concept ID:** `materials-science.fundamentals.material-classification` | **Version:** `0.1.0`

## Mathematical Identities vs. Idealized Constitutive Assumptions

Mass conservation for a non-reacting mixture yields an **exact accounting identity** for composite density conditioned on the idealized physical assumptions of zero interfacial voids and additive constituent volumes. Taxonomy boundaries, by contrast, are empirical/conceptual conventions rather than physical laws.

## Derivation 1: Void-Free Composite Density (Rule of Mixtures)

- **Starting Principles:** Conservation of mass $m_c = \sum_{i=1}^N m_i$ and assumed additivity of phase volumes $V_c = \sum_{i=1}^N V_i$ (zero porosity, zero volume change on mixing).
- **Variables & Units:** $m_i$ mass of phase i (kg), $V_i$ volume of phase i (m³), $\rho_i = m_i/V_i$ phase density (kg/m³), $f_i = V_i/V_c$ volume fraction (1, dimensionless).
- **Steps:**
  $$\rho_c = \frac{m_c}{V_c} = \frac{\sum_{i=1}^N m_i}{V_c} = \frac{\sum_{i=1}^N \rho_i V_i}{V_c} = \sum_{i=1}^N \rho_i \left(\frac{V_i}{V_c}\right) = \sum_{i=1}^N f_i \rho_i, \quad \sum_{i=1}^N f_i = 1$$
- **Dimensional Check:** [1][kg m⁻³] = kg m⁻³.
- **Special Cases & Limitations:** Two-phase composite: $\rho_c = f_1 \rho_1 + (1-f_1)\rho_2$. Real composites often contain trapped voids ($\sum f_{\text{solid},i} < 1$), lowering bulk density below the void-free prediction [callister2018].

## Derivation 2: Porosity-Adjusted Bulk Density

- **Starting Principles:** Treat a porous solid of total geometric volume $V_{\mathrm{tot}} = V_{\mathrm{solid}} + V_{\mathrm{void}}$ as a two-phase mixture of solid skeleton ($\rho_{\mathrm{th}}$) and gas-filled pores ($\rho_{\mathrm{void}} \ll \rho_{\mathrm{th}}$).
- **Steps:** Defining porosity $\phi = V_{\mathrm{void}} / V_{\mathrm{tot}} \in [0, 1)$, solid volume fraction is $1 - \phi$. From Derivation 1:
  $$\rho_{\mathrm{bulk}} = (1 - \phi)\rho_{\mathrm{th}} + \phi \rho_{\mathrm{void}} \approx \rho_{\mathrm{th}}(1 - \phi)$$
- **Dimensional Check & Limitations:** [kg m⁻³][1] = kg m⁻³. At φ = 0, ρ_bulk = ρ_th; φ → 1 is unphysical for a solid skeleton. Neglects pore fluid mass (inaccurate for water-saturated wood or porous media) [fpl2021].

## Derivation 3: Dimensional Analysis of Specific Stiffness

- **Starting Principles:** Specific stiffness $E_{\mathrm{spec}} = E / \rho$ measures axial elastic stiffness per unit mass [ashby2017].
- **Dimensional Proof:** Since 1 Pa = 1 N/m² = 1 kg m⁻¹ s⁻² [bipm2026]:
  $$\left[\frac{E}{\rho}\right] = \frac{\text{kg m}^{-1}\text{s}^{-2}}{\text{kg m}^{-3}} = \text{m}^2\text{s}^{-2}$$
- **Interpretation:** $\sqrt{E/\rho}$ has units of velocity (m/s), corresponding directly to the idealized longitudinal acoustic wave speed in a thin rod.

## References

[callister2018], [ashby2017], [fpl2021], [bipm2026].
