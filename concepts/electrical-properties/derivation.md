# Mathematical Derivations — Electrical Properties

- **Concept ID:** `materials-science.fundamentals.electrical-properties` | **Version:** `0.1.0`

## Identities vs. Constitutive Transport Relations

The reciprocal relation $\sigma = 1/\rho$ and uniform-bar integration $R = \rho L/A$ are mathematical definitions/consequences of the **empirical linear constitutive law** $J = \sigma E$ (Ohm's law). Drift mobility μ and linear metallic ρ(T) are idealized transport approximations valid only over limited field and temperature ranges [ashcroft1976; kittel2005].

## Derivation 1: Separating Resistance R from Intrinsic Resistivity ρ

- **Starting Principles:** Uniform homogeneous bar of length L (m), constant cross-sectional area A (m²), isotropic conductivity σ (S/m), carrying steady uniform current I (A) under axial voltage drop V (V).
- **Steps:** Uniformity yields constant electric field $E = V/L$ and current density $J = I/A$. Substituting into $J = \sigma E$:
  $$\frac{I}{A} = \sigma \frac{V}{L} \implies R \equiv \frac{V}{I} = \frac{L}{\sigma A} = \rho \frac{L}{A}, \qquad \rho \equiv \frac{1}{\sigma}$$
- **Dimensional Check & Limitations:** [ρ] = [R][A]/[L] = Ω·m; [σ] = (Ω·m)⁻¹ = S/m [bipm2026]. Breaks down for non-uniform shapes, AC skin effect, contact resistance, or non-Ohmic solids.

## Derivation 2: Microscopic Drift Conductivity (σ = n|q|μ) and Ambipolar Extension

- **Starting Principles:** Mobile charge carriers of concentration n (m⁻³) and charge q (C) acquire steady average drift speed $|v_d| = \mu E$ proportional to moderate field E, defining drift mobility μ (m²/(V·s)).
- **Steps:** In interval Δt, carriers crossing area A occupy volume $A|v_d|\Delta t$, transporting charge $\Delta Q = n|q|A|v_d|\Delta t$. Current density is:
  $$J = \frac{\Delta Q}{A\Delta t} = n|q||v_d| = n|q|\mu E \implies \sigma = n|q|\mu$$
  In a semiconductor with electrons (n, −e, μ_e) and holes (p, +e, μ_h), opposite charges drift in opposite directions so electric currents add:
  $$\sigma_{\mathrm{semi}} = e(n\mu_e + p\mu_h)$$
- **Dimensional Check & Limitations:** [m⁻³][C][m²/(V·s)] = A/(V·m) = S/m. Mobility saturates at high fields and varies with phonon/impurity scattering [sze2007].

## Derivation 3: Linear Dielectric Polarization and Intrinsic Boltzmann Scaling

- **Linear Isotropic Dielectric:** Electric displacement satisfies $D = \varepsilon_0 E + P = \varepsilon_0 \varepsilon_r E$ (C/m²). Solving for polarization gives:
  $$P = \varepsilon_0(\varepsilon_r - 1)E$$
  Dimensional check: [F/m][1][V/m] = C/m². Vacuum (ε_r = 1) gives P = 0.
- **Intrinsic Semiconductor Thermal Scaling:** Under non-degenerate Boltzmann statistics ($E_g \gg k_B T$) with intrinsic neutrality $n_i = p_i$ and mass-action law $n_i^2 = N_c N_v \exp(-E_g / (k_B T))$ [kittel2005; sze2007], taking the square root yields the dimensionless exponential factor:
  $$n_i = \sqrt{N_c N_v}\exp\!\left(-\frac{E_g}{2 k_B T}\right), \qquad f_B \equiv \exp\!\left(-\frac{E_g}{2 k_B T}\right)$$
  Dimensional check: [E_g]/[k_B T] = J / [(J/K)(K)] = 1.

## References

[callister2018], [kittel2005], [ashcroft1976], [sze2007], [mohr2025], [bipm2026].
