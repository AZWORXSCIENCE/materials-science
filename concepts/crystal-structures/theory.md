# Crystal Structures

- **Concept ID:** `materials-science.fundamentals.crystal-structures`
- **Version:** `0.1.0`
- **Domain:** `materials-science`
- **Validation Level:** `L0` (Educational Draft)

## 1. Scientific Introduction

Solid matter derives much of its mechanical, thermal, electrical, and optical character from the three-dimensional spatial arrangement of its constituent atoms, ions, or molecules [callister2018; kittel2005]. In crystalline solids—such as ordinary table salt (NaCl), copper, aluminum, quartz, and high-purity silicon—atomic positions repeat periodically over distances spanning thousands to billions of atomic diameters, establishing **long-range order (LRO)**. By contrast, amorphous (non-crystalline) solids such as window glass or vitreous silica maintain **short-range order (SRO)** governed by local chemical bonding (for example, corner-sharing SiO₄ tetrahedra) while lacking three-dimensional translational periodicity [callister2018; grossman2018].

## 2. Learning Objectives

1. Distinguish crystalline solids from amorphous solids using short-range and long-range order.
2. Define lattice, lattice point, basis (motif), crystal structure, primitive unit cell, and conventional unit cell.
3. Quantify unit-cell geometry, coordination numbers, atom counts, and hard-sphere atomic packing factors (APF) for simple cubic (SC), body-centered cubic (BCC), face-centered cubic (FCC), and ideal hexagonal close-packed (HCP) structures.
4. Interpret fractional atomic coordinates, crystallographic directions [uvw], introductory Miller indices (hkl), and cubic interplanar spacing d_hkl.
5. Explain single crystals, polycrystalline grains, grain boundaries, point defects, conceptual dislocations, and conceptual Bragg diffraction.
6. Critically evaluate the assumptions and limits of rigid hard-sphere models relative to real chemical bonding.

## 3. Relevant Atomic and Structural Foundations

Building on atomic structure and chemical bonding [flowers2019], solid-state geometry reflects energy minimization under interatomic attraction and short-range Pauli repulsion. Non-directional metallic bonds favor high-coordination, densely packed arrangements (FCC, HCP, BCC), whereas strongly directional covalent bonds (such as sp³ tetrahedral bonding in silicon or diamond) produce open networks with lower coordination numbers (CN = 4) [callister2018; ashcroft1976]. Ionic solids balance electrostatic attraction with stoichiometric charge neutrality and cation-to-anion radius ratios.

## 4. Definitions

A **crystal lattice (Bravais lattice)** is an infinite, mathematically periodic three-dimensional array of geometric **lattice points** in which every point has an identical environment and orientation [kittel2005; iucr_dictionary]. A lattice point is purely geometric and need not coincide with a single atom [doitpoms_crystallography]. Attaching an identical atom or group of atoms—called the **basis (motif)**—with fixed fractional coordinates to every lattice point constructs the physical crystal: **Crystal Structure = Bravais Lattice + Basis** [kittel2005; doitpoms_crystallography].

A **unit cell** is a parallelepiped built on three basis vectors **a**, **b**, **c** whose periodic translation tiles three-dimensional space without gaps or overlaps [iucr_dictionary]. Its geometry is specified by six **lattice parameters**: edge lengths a, b, c (SI unit: m, commonly expressed in nm where 1 nm = 10⁻⁹ m) and interaxial angles α (between **b** and **c**), β (between **a** and **c**), and γ (between **a** and **b**) [callister2018; doitpoms_crystallography]. A **primitive unit cell** has the smallest possible volume and contains exactly one lattice point, whereas a **conventional unit cell** may be non-primitive (containing 2 or 4 lattice points, as in BCC or FCC) when a larger orthogonal or symmetric cell displays the full rotational **crystal symmetry** more transparently [kittel2005; aroyo2016; iucr_dictionary]. Three-dimensional translational periodicity restricts all crystal lattices to **7 crystal systems** (cubic, tetragonal, orthorhombic, hexagonal, trigonal/rhombohedral, monoclinic, triclinic) and **14 Bravais lattices** [aroyo2016; doitpoms_crystallography].

Within a crystal, the **coordination number (CN)** counts equidistant nearest-neighbor atoms surrounding a reference atom, and the **atomic packing factor (APF)** is the dimensionless fraction of unit-cell volume occupied by touching rigid atomic spheres [callister2018; doitpoms_crystallography]. Atomic positions inside a cell are expressed via dimensionless **fractional coordinates** (u, v, w) such that $\mathbf{r} = u\mathbf{a} + v\mathbf{b} + w\mathbf{c}$. Crystallographic directions use reduced integer triplets [uvw] (symmetric family ⟨uvw⟩), and families of parallel lattice planes use **Miller indices** (hkl) (symmetric family {hkl}), obtained by taking reciprocals of axis intercepts and clearing fractions [callister2018; iucr_dictionary].

## 5. Mathematical Relationships

For a general parallelepiped unit cell, volume follows from the metric determinant [iucr_dictionary]:
$$V_c = abc\sqrt{1 - \cos^2\alpha - \cos^2\beta - \cos^2\gamma + 2\cos\alpha\cos\beta\cos\gamma}$$
For cubic cells (a = b = c, α = β = γ = 90°), $V_c = a^3$; for a primitive hexagonal cell (a = b ≠ c, α = β = 90°, γ = 120°), $V_c = (\sqrt{3}/2)a^2 c$ [kittel2005]. Under the idealized hard-sphere model ($\mathrm{APF} = n \cdot \frac{4}{3}\pi R^3 / V_c$):

| Structure | Conventional Cell Atoms (n) | Primitive Cell Atoms | CN | Nearest-Neighbor Relation | Exact APF | Numeric APF |
| :--- | :---: | :---: | :---: | :--- | :--- | :---: |
| SC | 1 | 1 | 6 | $a = 2R$ | $\pi/6$ | 0.5236 |
| BCC | 2 | 1 | 8 | $a = 4R/\sqrt{3}$ | $\pi\sqrt{3}/8$ | 0.6802 |
| FCC | 4 | 1 | 12 | $a = 2\sqrt{2}R$ | $\pi/(3\sqrt{2})$ | 0.7405 |
| Ideal HCP | 6 (3-cell prism) | 2 | 12 | $a = 2R,\; c/a = \sqrt{8/3}$ | $\pi/(3\sqrt{2})$ | 0.7405 |

Comparing primitive and conventional cells resolves a classic structural distinction: SC, BCC, and FCC are Bravais lattices with a 1-atom basis (1 atom per primitive cell), whereas HCP is not a Bravais lattice—it is a primitive hexagonal Bravais lattice paired with a **2-atom basis** at fractional coordinates (0, 0, 0) and (2/3, 1/3, 1/2) [kittel2005; ashcroft1976].

In cubic crystals, the (hkl) plane normal aligns with [hkl] and adjacent parallel planes have interplanar spacing:
$$d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}$$
Theoretical defect-free crystal density connects atomic mass and unit-cell volume via the exact CODATA 2022 Avogadro constant N_A = 6.02214076 × 10²³ mol⁻¹ [mohr2025; bipm2026]:
$$\rho = \frac{nM}{V_c N_A}$$

## 6. Structure–Property Connections

Atomic packing and crystal symmetry strongly shape macroscopic behavior. Close-packed FCC metals (such as copper and aluminum) possess dense {111} planes and ⟨110⟩ directions providing 12 slip systems, contributing to the high room-temperature ductility of annealed FCC metals relative to many HCP metals that have fewer easy basal slip systems [callister2018].

Real engineering solids are rarely perfect **single crystals** (one uninterrupted lattice orientation). Ordinary metals and ceramics are usually **polycrystalline**, composed of many crystalline **grains** separated by **grain boundaries** where crystal orientation shifts abruptly. Real crystals also contain thermodynamic and processing imperfections [callister2018; kittel2005]: **point defects (0D)** include vacancies (missing atoms, thermodynamically present at T > 0 K), self-interstitials, and substitutional or interstitial impurities; **dislocations (1D, conceptual)** include edge dislocations (termination of an extra half-plane of atoms) and screw dislocations (helical distortion) whose glide enables plastic deformation at stresses far below the theoretical shear strength of an ideal crystal; and **planar defects (2D)** include grain boundaries, twin boundaries, stacking faults, and free surfaces.

## 7. Physical Principles: Conceptual Diffraction

Because X-ray wavelengths (typically 0.05–0.25 nm) match crystal interplanar spacings, periodic lattices act as three-dimensional diffraction gratings [kittel2005]. Constructive interference of monochromatic waves scattered elastically from adjacent parallel planes spaced by d_hkl obeys **Bragg's law**:
$$n_{\mathrm{ord}}\lambda = 2 d_{hkl} \sin\theta$$
Because $\sin\theta \le 1$, diffraction requires $\lambda \le 2 d_{hkl}$. Measuring diffraction peak angles helps determine interplanar spacings, lattice constants, and crystal symmetry non-destructively [callister2018; black2020].

## 8. Worked Examples

1. **Silicon NIST SRM 640f Theoretical Density and (111) Bragg Diffraction (Empirical Reference):** Certified float-zone silicon powder (diamond cubic, n = 8) has a = 0.5431144 ± 0.000008 nm (5.431144 × 10⁻¹⁰ m) at 22.5 °C [black2020] and IUPAC 2021 abridged standard molar mass M = 28.085(1) g/mol (0.028085 kg/mol, terrestrial interval 28.084–28.086 g/mol) [prohaska2022]. Cell volume is V_c = a³ = 1.60204 × 10⁻²⁸ m³, giving theoretical density ρ = (8 × 0.028085) / (1.60204 × 10⁻²⁸ × 6.02214076 × 10²³) ≈ 2328.8 kg/m³ (2.329 g/cm³). For (111) planes, d₁₁₁ = 0.5431144 / √3 ≈ 0.313567 nm. Using Cu Kα₁ wavelength λ = 0.15405929 nm, first-order Bragg diffraction gives sin θ = λ / (2 d₁₁₁) ≈ 0.245656, yielding θ ≈ 14.221° (2θ ≈ 28.441°), matching the NIST SRM 640f information table [black2020].
2. **FCC Copper Hard-Sphere Radius and Density Sensitivity (Kittel Reference):** Using Kittel's room-temperature rounded lattice parameter for FCC copper (n = 4, a = 0.361 nm = 3.61 × 10⁻¹⁰ m) [kittel2005] and IUPAC molar mass M = 63.546(3) g/mol [prohaska2022], the hard-sphere atomic radius is R = a√2 / 4 ≈ 0.1276 nm and cell volume is V_c = 4.7046 × 10⁻²⁹ m³, yielding ρ ≈ 8972 kg/m³. Because density scales as a⁻³, rounding a by ~0.14% shifts calculated density by ~0.4%—illustrating why metrological precision matters in crystallographic work.

## 9. Material Variability

Lattice parameters are not universal constants: they shift with temperature (thermal expansion), hydrostatic pressure, solute alloying, residual stress, crystallite size, and isotopic distribution [black2020; prohaska2022]. For instance, NIST SRM 640f silicon powder exhibits a slightly larger certified lattice constant (0.5431144 nm) than unmilled single-crystal float-zone silicon (0.543102055 nm), attributed in part to hydrostatic tensile stress exerted by a compressed native surface oxide layer on micrometer-scale particles [black2020].

## 10. Scientific Assumptions

Idealized crystallographic equations assume infinite, static, defect-free periodic lattices at constant temperature and zero external stress. Hard-sphere calculations assume identical, incompressible spheres touching along nearest-neighbor vectors, and ideal HCP assumes c/a = √(8/3) ≈ 1.632993. Theoretical density assumes exact stoichiometry, zero vacancies or pores, and standard terrestrial isotopic abundances.

## 11. Measurement Considerations

High-accuracy powder diffraction requires strict temperature stabilization (e.g., 22.5 °C monitored to ±0.002 °C in NIST SRM 640f certification), calibrated incident radiation wavelengths, geometric aberration corrections, and explicit Type A (statistical) and Type B (systematic) uncertainty budgets [black2020]. Peak broadening reflects both finite crystallite domain size and microstrain, so single raw peak positions cannot reliably establish a lattice parameter without calibration standards [black2020].

## 12. Common Misconceptions

- **Equating lattice with crystal structure:** A lattice is a geometric point array; combining it with a multi-atom basis (e.g., 2 atoms in HCP or diamond cubic) produces the crystal structure [kittel2005].
- **Treating HCP as a Bravais lattice:** HCP uses a primitive hexagonal Bravais lattice with a 2-atom motif [ashcroft1976].
- **Viewing atoms as rigid billiard balls:** Electron clouds deform continuously, so effective atomic radii vary with coordination number, charge state, and bonding type.
- **Misreading Miller index 0:** A zero index indicates a plane *parallel* to that crystallographic axis (intercept at ∞, reciprocal 1/∞ = 0), not a plane passing through the origin along it [callister2018].

## 13. Model Limitations

Hard-sphere models approximate non-directional metallic close packing reasonably well, yet fail to explain open directional covalent lattices (such as silicon with APF ≈ 0.34), deviations of real HCP metals from c/a = √(8/3), or temperature-driven allotropic phase transitions (such as BCC α-Fe transforming to FCC γ-Fe upon heating) [callister2018; kittel2005]. This educational module excludes laboratory diffractometer operation, radiation safety protocols, and crystal-growth synthesis procedures.

## 14. Connections to Related Disciplines

Crystal geometry links **Chemistry** (orbitals, ionic radii, stoichiometry) [flowers2019], **Physics** (reciprocal lattices, phonons, electronic Brillouin zones, wave interference) [kittel2005], and **Mathematics** (linear algebra, vector triple products, symmetry groups) [aroyo2016], establishing the structural basis for Material Classification, Elasticity, Thermal Properties, and Electrical Properties.

## 15. Summary

Crystalline solids combine translational Bravais lattices with atomic bases into periodic architectures quantified by unit cells, lattice parameters, fractional coordinates, and Miller indices. Idealized hard-sphere models establish benchmark packing efficiencies (SC 0.5236, BCC 0.6802, FCC and ideal HCP 0.7405) and theoretical densities, while real polycrystalline solids feature grain boundaries, point defects, dislocations, and directional chemical bonds that critically govern engineering properties.
