# Mathematical Derivations — Thermal Properties

- **Concept ID:** `materials-science.fundamentals.thermal-properties` | **Version:** `0.1.0`

## Conservation Laws vs. Empirical Constitutive Approximations

Energy conservation ($\Delta U = Q$ for rigid constant-pressure sensible heating) and the cubic binomial identity $(1+\varepsilon)^3 - 1 = 3\varepsilon + 3\varepsilon^2 + \varepsilon^3$ are **fundamental laws / algebraic identities**, whereas Fourier's law ($\mathbf{q} = -k\nabla T$) and constant-c_p / constant-α_L linearizations are **empirical constitutive approximations** [callister2018; kittel2005].

## Derivation 1: Sensible Heat and Adiabatic Two-Body Equilibrium

- **Starting Principles:** Constant-pressure specific heat $c_p(T) = (1/m)(\delta Q / dT)_p$ (J/(kg·K)), assuming constant c_p over [T_i, T_f] and no phase transitions.
- **Steps:** Integrating $dQ = m c_p\,dT$ gives $Q = m c_p \Delta T$. For two isolated bodies (m₁, c₁, T₁) and (m₂, c₂, T₂) exchanging heat only with each other until reaching common T_eq, energy conservation $Q_1 + Q_2 = 0$ yields:
  $$m_1 c_1 (T_{\mathrm{eq}} - T_1) + m_2 c_2 (T_{\mathrm{eq}} - T_2) = 0 \implies T_{\mathrm{eq}} = \frac{m_1 c_1 T_1 + m_2 c_2 T_2}{m_1 c_1 + m_2 c_2}$$
- **Dimensional Check & Limitations:** [J/K][K] / [J/K] = K. Equal heat capacities yield the arithmetic mean (T₁ + T₂)/2. Invalid when environmental heat losses, phase transitions, or strong c_p(T) variations occur.

## Derivation 2: Small Thermal-Expansion Approximation (α_V ≈ 3α_L)

- **Starting Principles:** An isotropic cube of initial edge L₀ and volume $V_0 = L_0^3$ undergoes uniform temperature change ΔT with constant linear expansion coefficient α_L (K⁻¹). Let dimensionless thermal strain $\varepsilon_{\mathrm{th}} = \alpha_L \Delta T$.
- **Steps:** Each orthogonal edge expands identically to $L = L_0(1 + \varepsilon_{\mathrm{th}})$, so deformed volume is $V = V_0(1 + \varepsilon_{\mathrm{th}})^3$. Expanding the exact binomial:
  $$\frac{\Delta V}{V_0} = (1 + \varepsilon_{\mathrm{th}})^3 - 1 = 3\varepsilon_{\mathrm{th}} + 3\varepsilon_{\mathrm{th}}^2 + \varepsilon_{\mathrm{th}}^3$$
  When $|\varepsilon_{\mathrm{th}}| \ll 1$, quadratic and cubic terms are negligible, giving:
  $$\frac{\Delta V}{V_0} \approx 3\varepsilon_{\mathrm{th}} = 3\alpha_L \Delta T \implies \alpha_V \approx 3\alpha_L$$
- **Dimensional & Numerical Check:** α_L ΔT is dimensionless ([K⁻¹][K] = 1). In floating-point computation, Horner evaluation $\varepsilon_{\mathrm{th}}(3 + \varepsilon_{\mathrm{th}}(3 + \varepsilon_{\mathrm{th}}))$ eliminates catastrophic cancellation present in $(1 + \varepsilon_{\mathrm{th}})^3 - 1$ for tiny strains.
- **Limitations:** Fails for anisotropic crystals ($\alpha_V = \alpha_a + \alpha_b + \alpha_c$), orthotropic wood [fpl2021], or large strains.

## Derivation 3: 1D Steady-State Fourier Conduction and Thermal Diffusivity

- **Starting Principles:** 1D Fourier law $q_x = -k(dT/dx)$ (W/m²) and energy conservation without internal heat sources in a homogeneous constant-k slab of thickness L and area A with isothermal faces T(0) = T_hot and T(L) = T_cold.
- **Steady-State Integration:** At steady state ($\partial T/\partial t = 0$), heat flux $q_x = \dot{Q}/A$ is uniform, so $d^2 T/dx^2 = 0$ and $dT/dx = -\Delta T / L$, yielding:
  $$\dot{Q} = k A \frac{\Delta T}{L}, \qquad R_{\mathrm{th}} = \frac{\Delta T}{\dot{Q}} = \frac{L}{k A}$$
  Dimensional check: [Q̇] = (W/(m·K))(m²)(K)/m = W; [R_th] = K/W.
- **Thermal Diffusivity from Transient Conservation:** Equating net conductive inflow $-\partial q_x/\partial x = k(\partial^2 T/\partial x^2)$ to volumetric energy storage rate $\rho c_p (\partial T/\partial t)$ yields the 1D heat diffusion equation:
  $$\frac{\partial T}{\partial t} = \left(\frac{k}{\rho c_p}\right)\frac{\partial^2 T}{\partial x^2} = \alpha \frac{\partial^2 T}{\partial x^2}$$
  Dimensional check: [α] = (J/(s·m·K)) / [(kg/m³)(J/(kg·K))] = m²/s [parker1961; bipm2026].

## References

[callister2018], [kittel2005], [ho1972], [parker1961], [hahn1970], [bipm2026].
