# Two Borel weights and a matrix coefficient with linearly growing cohomology

Date: 2026-11-18T11:38:03+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

The 528-dimensional algebra below changes the left tensor at all
weights and passes the square-zero-ideal Cartan determinant test.
Its coefficient is invisible to every irreducible Lie input killed
by the old selector. The change has bounded multiplicity, and both
regular injective dimensions are infinite. A second, four-dimensional
coefficient reaches linear multiplicity while preserving the same
orthogonality across all old Lie inputs killed by the selector.

## Restriction to a two-dimensional Lie subalgebra

Inside g=sl₂⊕kt take the subalgebra b spanned by F and H+t, with
[H+t,F]=−2F. Use its trivial one-dimensional representation.
Define the Γ-module T as its exterior cochains, placed in exterior
degrees 0,1,2 starting at old vertex four. In T the form e acts
as zero, f wedges with the F-coordinate, h and z wedge with the
same coordinate y, and s is the cochain differential d with
d f=2y f and d y=0. These maps respect the old Γ relations by
restriction of exterior forms and the Lie differential. Its dimension
vector is t₂=(0,0,1,2,1)ᵀ.

For the irreducible N(V_m,b₀) the projective resolution computes
RHom(N(V_m,b₀),T) by the Lie cochains of b on the dual of the
restricted V_m, with the central scalar included. First take
cohomology of kF, then of k(H+t). The invariant dual line evaluates
the highest-weight vector and has H+t eigenvalue −m−b₀. The degree-one
quotient dual line evaluates the lowest-weight vector and gains
weight +2 from the F-coordinate form, giving m+2−b₀. The
one-dimensional quotient Lie algebra has cohomology in degrees zero
and one for eigenvalue zero and none otherwise. The two possible
eigenvalues vanish at different parameters in characteristic zero,
and the two-column spectral sequence has no higher differential.
Consequently the cohomology dimensions are one in degrees 0,1 on
M_m and one in degrees 1,2 on L_m, and vanish in every degree
at all other central scalars. The case m=0 is included.

Ordinary J⊗T=0. In the
[right-projective bimodule presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md)
all cokernel classes are generated over the left Γ by b₄ tensored
with the top of T. To see this, express each T-vector by exterior
monomials on its top. The row relation ∂_i(a) with a exterior
replaces every w_i term by a b_i term, and the left exterior
action on b_i is the usual exterior multiplication. In row four
the relation from e kills b₄(im D_e) and the relation from h−z
kills b₄(im(D_h−I)). These images are the two different coordinate
lines, exhausting the generators.

Set K=Tor₁(J,T) and use the
[universal ordinary bimodule extension](2026-11-18-113308-two-five-simple-algebras-changing-every-positive-reflected-step.md). The old corner
matrices give dim K=−J_c G⁻¹t₂=(2,10,18,14,4)ᵀ. The algebra has
dimension 336+48·4=528. With C₀(y)=G+yJ_c one has

    t₂ᵀ C₀(y)⁻¹ =
      (4y², −4y²−2y, 4y²+4y+1, −4y²−6y−3, 4y²+8y+6).

Its product with dim K is zero, so the graded determinant stays one.
The [sublinear comparison](2026-11-18-113803-sublinear-changes-cannot-repair-the-regular-resolution-along-a-growing-family.md) gives infinite left regular
dimension and the right endpoint H₀ gives infinite right regular
dimension. The same conclusion holds for the universal extension
attached to any finite iterated extension of SL₂-conjugates of T.
Ordinary J tensor still vanishes by right exactness and the total
cohomology on each M_m is at most twice the filtration length by
the long exact sequences; conjugating the Lie subalgebra preserves
the restriction cohomology of V_m. In establishing ordinary vanishing
after conjugation, the D-matrices carry the adjoint sl₂ action on
their span, so the two independent generator relations are transported
together.

## The extra weight grading of the 528-dimensional algebra

Assign weights −2,+2,0,0,0 to the arrows e,f,h,z,s. The two return
coefficients have weights −1 and +1, as also follows from the C and D
matrices in the presentation. These weights grade Γ,J,T and the
universal extension. Write p for the weight variable, y for the
degree in the ideal, and let E_r(p) be the coefficient of xʳ in

    (1+p⁻²x)(1+p²x)(1+x)³.

The matrix G(p) has entries E_{j−i} for j≥i and zero below the
diagonal. Put d=p+p⁻¹ and B_{ij}=δ_{ij}+δ_{i,j+1}−E_{5−i}δ_{j4}.
The right-projective presentation gives J_c(p)=d B G(p). Its F_i
terms give the first two deltas and its Q_i term gives the last.
The weighted vectors of T and K are t₂(p)=(0,0,p²,1+p²,1)ᵀ and
k(p)=−d B t₂(p). Thus the full matrix is

    C(y,p)=G(p)+y J_c(p)+y k(p)t₂(p⁻¹)ᵀ.

The determinants obtained by substitution in this five-by-five matrix are

    det C(y,2)   = −(15y−2)(885y+512)/1024,
    det C(y,1/2) =  (15y+8)(1185y+2)/16.

Finite regular injective dimension on either side requires the
determinant and its reciprocal under (y,p)↦(y⁻¹,p⁻¹) to differ by
a Laurent unit. Indeed a finite graded resolution of the dual
regular summands gives the determinant ratio as a Laurent
polynomial, and its reciprocal substitution is its inverse.
Such graded resolutions exist when the ungraded pd is finite:
the radical is homogeneous, and homogeneous projective covers
lift the ordinary minimal resolution. At y=2/15 the first displayed
determinant vanishes and the second at y⁻¹ does not. The extra grading
therefore also detects both infinite dimensions in this example.

## A two-row matrix coefficient

Use a two-dimensional coefficient space at each of old vertices 4
and 3, with other rows zero. Let the maps on the top be

    s=0,  z=I,  e=−D_eᵀ,  f=−D_fᵀ,  h=−D_hᵀ,

where D_e=2E₁₂, D_f=2E₂₁, D_h=diag(1,−1). Call this module T₂.
All length-two relations hold by its support. Its cochain complex
on N(V_m,b₀) has only degrees zero and one. Its differential is
the transpose of Σ_{x=e,f,h}D_x⊗ρ_{V_m}(xᵛ)−b₀I, in the original
coefficient basis. The old selector at central character zero has
eigenvalues −m and m+2 of multiplicities m and m+2. Subtracting that
selector from 2I interchanges its two eigenvalues. Consequently

    b₀=−m:   dim Hom(N(V_m,b₀),T₂)=dim Ext¹(N(V_m,b₀),T₂)=m+2,
    b₀=m+2:  both dimensions are m,
    otherwise both dimensions are zero.

The module is indecomposable because h,e,f generate the full matrix
algebra and z identifies its two vertex spaces. For general W, decompose it over ℚ into sl₂-isotypic pieces.
On each piece the central operator commutes with sl₂. The eigenvalue
calculation applies with that operator in place of the scalar on each
existing Clebsch–Gordan summand. For m=0 the old selector omits the
−m eigenvalue. At central character zero it kills N(V₀,0) while T₂
detects it. For positive highest weight, vanishing of the old selector therefore
implies vanishing of RHom(N(W),T₂). At highest weight zero the new
complex is acyclic precisely when zero is absent from the central
spectrum.

There is an important endpoint consequence of this exception:
M₀=N(V₀,0) itself is killed by J on the left, but D M₀⊗^L J raises
to D M₁ and is nonzero. It does not satisfy the two-sided
annihilation condition of the [regular comparison](2026-11-18-113803-sublinear-changes-cannot-repair-the-regular-resolution-along-a-growing-family.md).
On irreducibles where both derived J tests vanish, the spectra
above give precisely the required orthogonality. The same holds for
finite W with both tests zero by the isotypic decomposition and the
right selector obtained by reflection.

Ordinary J⊗T₂=0. In row four the z relation eliminates w₄, leaving
the quotient of k²⊗k² by the differences D_x⊗I−I⊗(−D_xᵀ) for
x=e,f,h. A functional on this quotient corresponds to a matrix
anticommuting with D_e,D_f,D_h. Anticommuting with D_e,D_f forces
it to commute with their commutator 4D_h, and D_h is invertible.
The functional is therefore zero. As for T, exterior monomials
on the top generate, so vanishing at b₄ kills the ordinary tensor.

The universal algebra for T₂ has dimension 336+112·4=784.
With a=(0,0,0,1,1)ᵀ the vectors are 2a and
2(2,10,20,18,6)ᵀ for the coefficient and its Tor respectively.
Substitution in C₀(y) gives the determinant 1−24y−16y².
Its leading coefficient excludes finite regular dimension on
either side. The matrix coefficient nevertheless supplies linear
multiplicity at every old M_m and detects M₀.

## Canonical implications

The 528-dimensional algebra and every filtered collection of its
conjugate Borel coefficients are excluded by growth at fixed tensor
depth. The two-row matrix coefficient meets the linear-growth and
two-sided Lie-orthogonality tests simultaneously. Its own universal
extension fails the ideal-graded determinant test.
