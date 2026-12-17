# Mathematical Derivations — Crystal Structures

- **Concept ID:** `materials-science.fundamentals.crystal-structures` | **Version:** `0.1.0`

## Mathematical Identities vs. Idealized Physical Models

Unit-cell volume, periodic site-sharing sums, and interplanar spacing in an abstract lattice are **exact mathematical identities** of Euclidean geometry. By contrast, hard-sphere lattice-radius relations ($a = 2R$, $a = 4R/\sqrt{3}$, $a = 2\sqrt{2}R$) and atomic packing factors are **idealized geometric models** assuming rigid spheres in contact, while Bragg's law is a **wave-interference model** assuming coherent elastic scattering.

## Derivation 1: General Unit-Cell Volume (Metric Tensor Form)

- **Starting Principles:** A unit cell is spanned by basis vectors **a**, **b**, **c** (units: m) with interaxial angles α = ∠(b, c), β = ∠(a, c), γ = ∠(a, b) (units: rad). Volume equals the scalar triple product $V_c = |\mathbf{a} \cdot (\mathbf{b} \times \mathbf{c})|$ [iucr_dictionary].
- **Steps:** Define the Gram (metric) matrix $G_{ij} = \mathbf{e}_i \cdot \mathbf{e}_j$ for $(\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3)=(\mathbf{a},\mathbf{b},\mathbf{c})$:
  $$G = \begin{pmatrix} a^2 & ab\cos\gamma & ac\cos\beta \\ ab\cos\gamma & b^2 & bc\cos\alpha \\ ac\cos\beta & bc\cos\alpha & c^2 \end{pmatrix}$$
  Because $V_c^2 = \det(G)$, expanding the determinant gives:
  $$\det(G) = a^2 b^2 c^2 \left(1 - \cos^2\alpha - \cos^2\beta - \cos^2\gamma + 2\cos\alpha\cos\beta\cos\gamma\right)$$
  Taking the positive square root yields:
  $$V_c = abc\sqrt{1 - \cos^2\alpha - \cos^2\beta - \cos^2\gamma + 2\cos\alpha\cos\beta\cos\gamma}$$
- **Dimensional Check:** [m][m][m]√[1] = m³.
- **Special Cases & Limitations:** Cubic (α = β = γ = 90°, a = b = c): $V_c = a^3$. Primitive hexagonal (α = β = 90°, γ = 120°, a = b): $\cos 120^\circ = -1/2 \implies V_c = (\sqrt{3}/2)a^2 c$. Requires a strictly positive radicand (non-coplanar basis vectors).

## Derivation 2: Atom-Sharing Accounting and Hard-Sphere APF (SC, BCC, FCC, Ideal HCP)

- **Coordinate & Sharing Convention:** In a periodic tiling of identical cells, a cubic corner is shared by 8 adjacent cells (weight 1/8), a face center by 2 cells (weight 1/2), an edge center by 4 cells (weight 1/4), and an interior point by 1 cell (weight 1) [doitpoms_crystallography].
- **Atom Counts (n, dimensionless):**
  - SC: $n_{\text{SC}} = 8(1/8) = 1$.
  - BCC: $n_{\text{BCC}} = 8(1/8) + 1(1) = 2$.
  - FCC: $n_{\text{FCC}} = 8(1/8) + 6(1/2) = 4$.
  - HCP (conventional 3-primitive-cell hexagonal prism): 12 corners shared by 6 prisms (12 × 1/6 = 2), 2 basal face centers shared by 2 prisms (2 × 1/2 = 1), and 3 interior mid-plane atoms (3 × 1 = 3), totaling n = 6 (2 atoms per primitive hexagonal cell).
- **Hard-Sphere APF Derivations** ($\mathrm{APF} = n V_{\text{sphere}} / V_c$ with $V_{\text{sphere}} = \frac{4}{3}\pi R^3$):
  1. **SC:** Spheres touch along cube edge ⟨100⟩: $a = 2R \implies V_c = 8R^3$, so $\mathrm{APF}_{\text{SC}} = \frac{4}{3}\pi R^3 / (8R^3) = \pi/6 \approx 0.523599$.
  2. **BCC:** Spheres touch along body diagonal ⟨111⟩: $\sqrt{3}\,a = 4R \implies a = 4R/\sqrt{3}$ and $V_c = 64R^3 / (3\sqrt{3})$, giving $\mathrm{APF}_{\text{BCC}} = 2(\frac{4}{3}\pi R^3) / (64R^3/(3\sqrt{3})) = \pi\sqrt{3}/8 \approx 0.680175$.
  3. **FCC:** Spheres touch along face diagonal ⟨110⟩: $\sqrt{2}\,a = 4R \implies a = 2\sqrt{2}R$ and $V_c = 16\sqrt{2}R^3$, giving $\mathrm{APF}_{\text{FCC}} = 4(\frac{4}{3}\pi R^3) / (16\sqrt{2}R^3) = \pi/(3\sqrt{2}) \approx 0.740480$.
  4. **Ideal HCP:** Basal-plane atoms touch ($a = 2R$). A mid-plane atom sits directly above the centroid of an equilateral basal triangle of side a, at horizontal projection $a/\sqrt{3}$ from each vertex, forming a regular tetrahedron of edge a and height c/2. By the Pythagorean theorem:
     $$\left(\frac{c}{2}\right)^2 + \left(\frac{a}{\sqrt{3}}\right)^2 = a^2 \implies \frac{c^2}{4} = \frac{2}{3}a^2 \implies \frac{c}{a} = \sqrt{\frac{8}{3}} \approx 1.632993$$
     The primitive HCP cell has n = 2 and volume $V_{\text{prim}} = (\sqrt{3}/2)a^2 c = 8\sqrt{2}R^3$, giving $\mathrm{APF}_{\text{HCP,ideal}} = 2(\frac{4}{3}\pi R^3)/(8\sqrt{2}R^3) = \pi/(3\sqrt{2}) \approx 0.740480$.
- **Dimensional Check & Limitations:** [m³]/[m³] = 1 (dimensionless; R³ cancels identically). Real atoms have deformable electron densities, and real HCP metals frequently deviate from $c/a = \sqrt{8/3}$ [kittel2005; callister2018].

## Derivation 3: Cubic Interplanar Spacing and Theoretical Density

- **Cubic d_hkl:** For a cubic lattice of edge a, the plane (hkl) nearest the origin intercepts Cartesian axes at (a/h, 0, 0), (0, a/k, 0), and (0, 0, a/l), giving $(h/a)x + (k/a)y + (l/a)z = 1$. The perpendicular distance from the origin to $Ax + By + Cz = 1$ is $d = 1/\sqrt{A^2+B^2+C^2}$:
  $$d_{hkl} = \frac{1}{\sqrt{(h/a)^2 + (k/a)^2 + (l/a)^2}} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}$$
  Dimensional check: [m]/√[1] = m. Undefined when (h, k, l) = (0, 0, 0).
- **Theoretical Density:** One unit cell contains n atoms, representing $n/N_A$ mol and mass $m_c = nM/N_A$. Dividing by $V_c$ yields $\rho = nM/(V_c N_A)$ with SI units (kg mol⁻¹) / (m³ · mol⁻¹) = kg m⁻³ [callister2018; mohr2025]. Assumes zero vacancies, zero porosity, and fixed temperature.

## References

[callister2018], [kittel2005], [ashcroft1976], [iucr_dictionary], [doitpoms_crystallography], [mohr2025].
