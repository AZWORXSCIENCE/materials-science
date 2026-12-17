# Mathematical Derivations — Elasticity

- **Concept ID:** `materials-science.fundamentals.elasticity` | **Version:** `0.1.0`

## Constitutive Models vs. Mathematical Definitions

Definitions $\sigma = F/A_0$, $\varepsilon = \Delta L/L_0$, and $u_e = \int \sigma\,d\varepsilon$ are kinematic/work definitions, whereas Hooke's law ($\sigma = E\varepsilon$) and Maxwell relaxation are **idealized constitutive models** valid only over restricted material, strain, rate, and temperature regimes [callister2018; kittel2005].

## Derivation 1: Structural Stiffness vs. Material Stiffness

- **Starting Principles:** Uniform prismatic bar of length L₀ (m), undeformed cross-sectional area A₀ (m²), homogeneous isotropic Young's modulus E (Pa), loaded axially by force F (N) within linear small-strain bounds.
- **Steps:** Substitute $\sigma = F/A_0$ and $\varepsilon = \Delta L/L_0$ into Hooke's law $\sigma = E\varepsilon$:
  $$\frac{F}{A_0} = E\frac{\Delta L}{L_0} \implies F = \left(\frac{E A_0}{L_0}\right)\Delta L = k_{\mathrm{struct}}\Delta L$$
- **Dimensional Check:** [E A₀ / L₀] = (N/m²)(m²)/m = N/m.
- **Interpretation:** E is an intrinsic material constant (invariant to specimen size), whereas k_struct scales linearly with A₀ and inversely with L₀.

## Derivation 2: Isotropic Relations Among E, G, K, and ν

- **Starting Principles:** Superposition of 3D generalized Hooke's law in an isotropic linear elastic solid along orthogonal Cartesian axes (x, y, z) [kittel2005]:
  $$\varepsilon_x = \frac{1}{E}\left[\sigma_x - \nu(\sigma_y + \sigma_z)\right], \quad \varepsilon_y = \frac{1}{E}\left[\sigma_y - \nu(\sigma_z + \sigma_x)\right], \quad \varepsilon_z = \frac{1}{E}\left[\sigma_z - \nu(\sigma_x + \sigma_y)\right]$$
- **Part A — Bulk Modulus K:** Apply uniform hydrostatic pressure P: $\sigma_x = \sigma_y = \sigma_z = -P$. Each principal strain is $\varepsilon_x = \varepsilon_y = \varepsilon_z = -(P/E)(1 - 2\nu)$. For infinitesimal strains, volumetric strain is $\Delta V/V_0 \approx \varepsilon_x + \varepsilon_y + \varepsilon_z = -3(P/E)(1 - 2\nu)$. Since $K = -P / (\Delta V/V_0)$:
  $$K = \frac{E}{3(1 - 2\nu)}$$
- **Part B — Shear Modulus G:** Pure shear stress τ in the xy-plane is statically equivalent to principal normal stresses $\sigma_1 = +\tau$, $\sigma_2 = -\tau$, $\sigma_3 = 0$ rotated by 45°. Principal strains are $\varepsilon_1 = (\tau/E)(1+\nu)$ and $\varepsilon_2 = -(\tau/E)(1+\nu)$. Small-angle geometry of the rotated square gives engineering shear strain $\gamma = \varepsilon_1 - \varepsilon_2 = 2(\tau/E)(1+\nu)$. Comparing with $\gamma = \tau/G$:
  $$G = \frac{E}{2(1 + \nu)}$$
- **Dimensional Check, Stability Bounds, & Limitations:** Since ν is dimensionless, [G] = [K] = [E] = Pa. Positive elastic strain energy requires G > 0 and K > 0, enforcing −1 < ν < 0.5 [ledbetter1973]. Fails for anisotropic single crystals ($2C_{44} \neq C_{11}-C_{12}$) and orthotropic wood [fpl2021].

## Derivation 3: Elastic Strain Energy Density and Maxwell Relaxation

- **Elastic Strain Energy Density:** Quasi-static reversible work done per unit initial volume $V_0 = A_0 L_0$ as force increases from 0 to F is:
  $$u_e = \frac{1}{A_0 L_0}\int_0^{\Delta L} F'\,d(\Delta L') = \int_0^{\varepsilon} \sigma'\,d\varepsilon' = \int_0^{\varepsilon} E\varepsilon'\,d\varepsilon' = \frac{1}{2}E\varepsilon^2 = \frac{1}{2}\sigma\varepsilon$$
  Dimensional check: [Pa][1] = N/m² = (N·m)/m³ = J/m³.
- **Maxwell Stress Relaxation:** Series coupling of a linear spring ($\dot{\varepsilon}_e = \dot{\sigma}/E$) and Newtonian dashpot ($\dot{\varepsilon}_v = \sigma/\eta$) gives total strain rate $\dot{\varepsilon} = \dot{\sigma}/E + \sigma/\eta$. Holding strain constant ($\dot{\varepsilon} = 0$) yields $d\sigma/dt = -(E/\eta)\sigma = -\sigma/\tau_{\mathrm{rel}}$ with $\tau_{\mathrm{rel}} = \eta/E$ (s). Integrating from $\sigma(0) = \sigma_0$:
  $$\sigma(t) = \sigma_0 \exp\!\left(-\frac{t}{\tau_{\mathrm{rel}}}\right)$$
  Special cases: t = 0 → σ = σ₀; t → ∞ → σ → 0 (fluid-like long-time decay, so real crosslinked solids require multi-element viscoelastic models) [callister2018].

## References

[callister2018], [kittel2005], [ledbetter1973], [ledbetter1974], [fpl2021].
