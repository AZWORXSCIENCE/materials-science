# Elasticity

- **Concept ID:** `materials-science.fundamentals.elasticity`
- **Version:** `0.1.0` | **Domain:** `materials-science` | **Validation Level:** `L0`

## 1. Scientific Introduction

When a solid experiences small external forces—such as a rubber band stretched gently or a wooden ruler flexed slightly—its atoms displace slightly from equilibrium potential-energy minima and return to their original positions upon unloading. This **reversible deformation** is **elasticity** [callister2018]. Quantifying elastic behavior cleanly requires normalizing force by area (**stress**) and length change by initial length (**strain**), separating intrinsic material stiffness from specimen geometry.

## 2. Learning Objectives

1. Define engineering normal stress, shear stress, normal strain, and shear strain with SI units and explicit sign conventions.
2. Apply uniaxial Hooke's law, Poisson's ratio, isotropic elastic constant interrelations (E, G, K, ν), and elastic strain energy density within small-strain bounds.
3. Clearly distinguish intrinsic **material stiffness** (Young's modulus E, in Pa) from geometry-dependent **structural stiffness** ($k_{\mathrm{struct}} = E A_0 / L_0$, in N/m).
4. Separate elasticity, stiffness, hardness, strength, toughness, and elastic vs. plastic deformation.
5. Contrast linear isotropic models against nonlinear elasticity, crystal and natural-material anisotropy, temperature softening, and introductory viscoelastic relaxation.

## 3. Atomic and Structural Foundations

Near equilibrium atomic spacing r₀, interatomic potential energy U(r) approximates a parabola $U(r) \approx U(r_0) + \frac{1}{2}k_{\mathrm{bond}}(r - r_0)^2$, where bond stiffness $k_{\mathrm{bond}} = (d^2 U/dr^2)_{r_0}$ sets the linear restoring force [callister2018; kittel2005]. Strongly bonded ceramics and refractory metals possess steep potential wells and high Young's moduli (e.g., sintered α-alumina E = 416(30) GPa [munro1997]), whereas polymers governed by weak van der Waals inter-chain forces exhibit shallow wells and much lower moduli. As temperature rises, anharmonic thermal expansion widens average bond spacing, flattening U(r) curvature and gradually reducing elastic moduli [ledbetter1974].

## 4. Definitions and Sign Conventions

**Engineering normal stress** is $\sigma = F/A_0$ (Pa = N/m²), with tension positive (+) and compression negative (−). **Engineering normal strain** is $\varepsilon = \Delta L/L_0 = (L - L_0)/L_0$ (dimensionless, unit 1; elongation positive, shortening negative). **Engineering shear stress and strain** are $\tau = F_s/A$ (Pa) and $\gamma = \Delta x/h \approx \theta$ (dimensionless small-angle shear) [callister2018]. **Young's modulus (E)** measures uniaxial stiffness, **shear modulus (G)** resists shape-changing shear, and **bulk modulus (K)** resists uniform hydrostatic volume change (all in Pa or GPa). **Poisson's ratio (ν)** is the dimensionless ratio $-\varepsilon_{\mathrm{trans}}/\varepsilon_{\mathrm{axial}}$, bounded by −1 < ν < 0.5 for a thermodynamically stable unconstrained isotropic linear elastic solid [kittel2005; ledbetter1973].

Elastic deformation is reversible, whereas **plastic deformation** is permanent (driven by dislocation glide in crystals or chain slippage in polymers beyond the yield threshold) [callister2018]. Five distinct mechanical properties must never be conflated [callister2018; ashby2017]: (1) **elasticity** (recoverable deformation); (2) **stiffness** (elastic slope E); (3) **strength** (stress causing yielding or fracture—window glass is stiffer than polycarbonate yet shatters at far lower tensile stress when surface flaws exist [bansal1986]); (4) **hardness** (resistance to local surface indentation); and (5) **toughness** (energy absorbed per unit volume prior to fracture).

## 5. Mathematical Relationships

For an idealized homogeneous, isotropic, isothermal linear elastic solid at small strains ($|\varepsilon| \ll 1$):
$$\sigma = E\varepsilon, \qquad \tau = G\gamma, \qquad G = \frac{E}{2(1+\nu)}, \qquad K = \frac{E}{3(1-2\nu)}$$
Only two of (E, G, K, ν) are independent. For a uniform axially loaded bar, **structural stiffness** combines material stiffness E with cross-sectional area A₀ and length L₀:
$$k_{\mathrm{struct}} = \frac{F}{\Delta L} = \frac{E A_0}{L_0}$$
A short thick polymer rod can exhibit greater structural stiffness k_struct than a long thin metal wire despite the metal's far larger Young's modulus E. Reversible **elastic strain energy density** stored per unit volume during linear loading is:
$$u_e = \int_0^\varepsilon \sigma'\,d\varepsilon' = \frac{1}{2}\sigma\varepsilon = \frac{1}{2}E\varepsilon^2 \quad (\text{J/m}^3)$$

## 6. Structure–Property Connections and Physical Principles

- **Nonlinear Elasticity:** Elastomers recover reversibly from strains exceeding 100% through entropic chain uncoiling with strongly curved stress–strain response; even crystalline copper shows weak higher-order elastic nonlinearity at elevated stresses [ledbetter1974].
- **Isotropy vs. Anisotropy:** Single crystals are generally elastically anisotropic. Cubic crystals require three independent stiffness constants (C₁₁, C₁₂, C₄₄), quantified by the dimensionless **Zener anisotropy ratio** $A_Z = 2C_{44}/(C_{11}-C_{12})$ (A_Z = 1 for isotropy) [kittel2005; ledbetter1974]. Wood is **orthotropic** with 9 independent elastic constants along longitudinal (L), radial (R), and tangential (T) axes; at ~12% moisture content, Douglas-fir exhibits E_L = 13,600 MPa whereas E_R/E_L = 0.068 and E_T/E_L = 0.050 [fpl2021]. Random polycrystalline aggregates average grain orientations into approximate macroscopic isotropy: for sintered α-alumina at 20 °C, G = 169(1) GPa and ν = 0.231(1) yield 2G(1 + ν) = 416.1 GPa, consistent with evaluated E = 416(30) GPa [munro1997].
- **Introductory Viscoelasticity:** Polymers frequently combine elastic energy storage with time-dependent viscous dissipation. In the idealized **Maxwell model** under constant strain, stress decays exponentially: $\sigma(t) = \sigma_0 \exp(-t/\tau_{\mathrm{rel}})$ [callister2018].

## 7. Worked Examples (Hypothetical Educational Values)

1. **Hypothetical Linear Elastic Rod:** An abstract prismatic rod with synthetic E = 100 GPa (1.0 × 10¹¹ Pa), ν = 0.25, A₀ = 1.0 × 10⁻⁴ m², and L₀ = 0.50 m carries axial tension F = 10,000 N. Then σ = 1.0 × 10⁸ Pa (100 MPa), ε = 0.0010, ΔL = 5.0 × 10⁻⁴ m, ε_trans = −0.00025, structural stiffness k_struct = 2.0 × 10⁷ N/m, and elastic energy density u_e = 5.0 × 10⁴ J/m³.
2. **Isotropic Moduli:** For synthetic E = 120 GPa and ν = 0.25, G = 120 / (2 × 1.25) = 48 GPa and K = 120 / (3 × 0.50) = 80 GPa.

## 8. Material Variability, Assumptions, and Measurement Considerations

Elastic moduli vary with temperature, porosity, crystallographic texture, and moisture (Douglas-fir E_L drops from 13,600 MPa at 12% moisture content to 11,100 MPa when green [fpl2021]). Measurement context matters: ultrasonic wave-velocity methods measure dynamic *adiabatic* moduli, which exceed static *isothermal* bulk moduli by ~3.0% in copper at room temperature [ledbetter1974], while bending tests of wood include shear deflection (~10% adjustment to approximate pure axial E_L) [fpl2021]. All Hooke's-law calculations assume homogeneous, isotropic, isothermal small-strain linearity.

## 9. Common Misconceptions and Model Limitations

Common errors include assuming high E guarantees high strength or construction suitability, conflating intrinsic modulus E with structural stiffness k_struct, and extrapolating linear Hooke's law past yielding or fracture. Linear constitutive models cannot predict yield strength, brittle fracture toughness, fatigue life, or creep rupture. This module is strictly educational and excludes component sizing, load ratings, structural reinforcement, failure design, or weapon-related performance calculations.

## 10. Connections to Related Disciplines and Summary

Elasticity links Newtonian mechanics and atomic bonding curvature to **Material Selection**. Within small reversible strains, Hooke's law, isotropic/anisotropic moduli, and elastic energy density quantify stiffness rigorously while distinguishing material stiffness from structural geometry, strength, and permanent plasticity.
