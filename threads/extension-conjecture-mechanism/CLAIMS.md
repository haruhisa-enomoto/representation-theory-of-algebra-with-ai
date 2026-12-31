# Durable claims on the mechanism of bounded self-extensions

### 1. A two-column obstruction over a central truncated polynomial ring

Status: proved/agent

Statement: Let A be finite-dimensional and free over a central k[t]/(tᵐ), m≥2, and set R=A/tA. For finite right R-modules U,V with Extⁱ_R(U,V)=0 for i≥2, the inflated modules satisfy dim Extⁿ_A(U,V)=dim Hom_R(U,V)+dim Ext¹_R(U,V) for every n≥1. In particular a simple U with bounded self-Ext over A must have some nonzero self-Ext over R in degree at least two.

Evidence:

- [The repeated rows of the change-of-rings spectral sequence](notes/2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md#why-cancellation-is-possible-in-a-central-nilpotent-extension)

Dependencies: none.

### 2. Simple-pair Ext under scalar deformation

Status: proved/agent

Statement: Scaling Tang’s central cubic parameter gives a flat family of dimension 387 over the affine line over any characteristic-zero field. Its zero fibre is k[t]/(t³)⊗R with R=A/tA, and its nonzero fibres are isomorphic to A. For vertex simples S_i,S_j set W=e_iFe_j in Tang’s graded Koszul algebra F and L equal to left multiplication by the i-th component of δx. Their Ext Hilbert series is Hilb(W)/(1−q) at zero and (1+q)Hilb(W/LW)+q²Hilb(ker L/im L)/(1−q) elsewhere.

Evidence:

- [Family and cochain calculation](notes/2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md)

Dependencies: extension-conjecture-proof:100 (Tang’s algebra and resolution).

### 3. Projective multiplicities after the last marked return

Status: proved/agent

Statement: In Tang’s characteristic-zero algebra the n-th minimal projective term for the right simple at 11 has multiplicities (1,2,3,3,2,1,0) at vertices (1,3,5,6,8,9,11) for every n≥9. The threshold is sharp.

Evidence:

- [Restriction of the six pairs to the seven coefficient spaces](notes/2026-11-30-215547-scalar-deformation-and-the-minimal-resolution.md#where-the-minimal-resolution-goes)

Dependencies: 2.

### 4. The regular module target and generalized Auslander–Reiten

Status: proved/agent

Statement: For Tang’s characteristic-zero A, let B=k[t]/(t³) and R=A/tA. A finite right A-module has finite projective dimension precisely when it is B-free. Every finite right R-module N inflated to A satisfies Extⁿ_A(N,A)≅Extⁿ_R(N,R) for n≥0. The marked simple S has infinite projective dimension and Extⁿ_A(S,S⊕A)=0 for n>10, so numerical GARC fails.

Evidence:

- [Restriction, change of rings and the GARC witness](notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md)

Dependencies: extension-conjecture-proof:100.

### 5. The syzygies are nonrigid and have infinitely many summand types

Status: proved/agent

Statement: Let S be the marked right simple of Tang’s characteristic-zero algebra. For every r≥0, ΩʳS has nonzero first self-Ext and vanishing self-Ext in degrees above ten. Its syzygies have bounded dimensions and involve infinitely many isomorphism classes of indecomposable summands. No ΩʳS is an ordinary ARC counterexample.

Evidence:

- [Restriction of the first extension and the obstruction to periodicity](notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md#why-passing-to-syzygies-cannot-produce-an-arc-witness-here)

Dependencies: 3, 4.

### 6. Arbitrarily late last extensions with bounded-dimensional targets

Status: proved/agent

Statement: For Tang's marked right simple S, write Yᵣ=ΩʳS. For r≥1 the last nonzero degree of Ext*(S,Yᵣ) lies in [r,r+10], and for r>10 the same bounds hold for the last self-extension of S⊕Yᵣ. Both families have bounded dimension. More generally, over a finite field any module M of infinite projective dimension with Extⁿ(M,M⊕A)=0 for n≫0 over a finite-dimensional algebra A has dim ΩʳM tending to infinity.

Evidence:

- [The resolution extension and dimension shifting](notes/2026-11-30-225618-moving-the-last-extension.md)

Dependencies: 3, 4.

### 7. Modular reduction gives exact syzygy periods and changes the Yoneda algebra

Status: proved/agent

Statement: For Tang's ordinary presentation in characteristic p≥5, the dimension is 387 and the marked simple has least eventual syzygy period 2p. Its self-Ext Hilbert series is h(q)(1+q^(2p+1))/(1−q^(2p)), for h(q)=(1+q)(1+q²+q⁴)(1+q³). The full Yoneda algebra of the semisimple quotient is finite on both sides over a polynomial subalgebra generated in degree 2p. It is left and right Noetherian in these characteristics and neither left nor right Noetherian in characteristic zero.

Evidence: [Specialization of the finite resolution and the comparison of degree 2p](notes/2026-12-01-093631-late-self-extensions-and-noetherianity-in-positive-characteristic.md).

Dependencies: extension-conjecture-proof:100, gorenstein-symmetry-counterexample:20.

### 8. A common period without a separability assumption

Status: proved/agent

Statement: Let k be any field of characteristic p>0 and A finite-dimensional
and free over a central B=k[t]/(tᵐ), m≥2. Suppose g=gldim(A/tA) finite.
Let N be twice the smallest p-power P≥1 with 2P≥g. For every finite
A-module M one has Ω^{r+N}M ≅ ΩʳM for minimal syzygies at r≥g+2.
If pd M is infinite, the restriction from self-Ext over A to self-Ext
over B is nonzero in every degree jN, j≥1.

Evidence:

- [Scalar Jordan blocks and the relative resolution](notes/2026-12-31-184314-a-common-period-without-separability.md)
- [Exact-pair comparison](notes/2026-12-31-183130-uniform-periods-over-truncated-polynomial-deformations.md)
- [Earlier locally finite field case](notes/2026-12-01-093631-late-self-extensions-and-noetherianity-in-positive-characteristic.md#a-restriction-on-changing-the-finite-field)

Dependencies: extension-conjecture-mechanism:12 (exact-pair construction).

### 9. A cyclic cover has a self-orthogonal simple with nonrigid Gorenstein-projective syzygies

Status: proved/agent

Statement: For the length-grading cover of Tang's characteristic-zero algebra modulo m≥9, the weight-zero lift L of the marked simple has infinite projective dimension, Extⁱ(L,L)=0 for every i>0, and nonzero degree-ten Ext into the regular module. For every r≥10, G=ΩʳL is nonprojective and Gorenstein-projective, with dim Ext¹(G,G)=1 and Extⁱ(G,G)=0 for all i≥2.

Evidence: [Weights in the ordinary and complete projective resolutions](notes/2026-12-01-093807-ordinary-and-stable-self-extensions-in-a-cyclic-cover.md).

Dependencies: 4, gorenstein-symmetry-counterexample:20.

### 10. The order-three associator detects scalar periodicity

Status: proved/agent

Statement: Let A be finite-dimensional and free over a central
k[t]/(t³), with R=A/tA. Let α and β be the linear multiplication
coefficient and the order-three associator of a unital expansion
through order two. For every nonzero finite right R-module U the
degree-two scalar identity lifts to Ext²_A(U,U) exactly when the
bar class β_U lies in Ext¹_R(U,U) composed with α_U. A free
associative lift of A modulo t⁴ therefore forces nonzero self-Ext
for every such U in every positive even degree.

Evidence: [The bar classes and the scalar edge](notes/2026-12-31-182916-the-associator-and-the-degree-three-differential.md).

Dependencies: none.

### 11. Computing Ext from cubic overlaps

Status: proved/agent

Statement: Under the hypotheses of claim 10, suppose A is nonnegatively
graded, t has degree one, A₀ is a product of copies of k, and R is
Koszul. For vertex simples S_i,S_j set W=Ext*_R(S_i,S_j). Then
Ext*_A(S_i,S_j) is the cohomology of copies W h_b for b≥0, |h_b|=b,
with differential (−1)^b floor(b/2) L lowering b by two. Here L is
composition with the cubic class β_(S_i), computed on overlaps by
c(ℓ⊗1−1⊗ℓ) from the corrections tℓ+t²c to quadratic multiplication.
In characteristic zero and finite-dimensional W, bounded Ext is
equivalent to ker L=im L.

Evidence: [Cubic overlaps and the complete graded calculation](notes/2026-12-31-182916-the-associator-and-the-degree-three-differential.md).

Dependencies: 10.

### 12. Periods over arbitrary fields of positive characteristic

Status: proved/agent

Statement: Let A be finite-dimensional over a field of characteristic
p>0, free over k[t]/(tᵐ), m≥2, with at=tσ(a) for an automorphism
σ fixing t. Set R=A/tA. Let N(d) be twice the smallest p-power P≥1
with 2P≥d. For nonzero finite U of projective dimension d over R,
Ext_A^(jN(d))(U,U twisted by σ^(−jmN(d)/2)) is nonzero for every j≥1,
and the minimal syzygies repeat eventually up to the twist at j=1.
If t is central and the diagonal R-bimodule has finite projective
dimension D, the diagonal A-bimodule has an eventually N(D)-periodic
projective resolution.

Evidence: [Exact pairs and the bimodule comparison](notes/2026-12-31-183130-uniform-periods-over-truncated-polynomial-deformations.md).

Dependencies: none.

### 13. Geometric twists leave a low-degree obstruction

Status: proved/agent

Statement: Let A be a finite-dimensional nonnegatively graded algebra
in characteristic p>0, A₀=E a product of copies of the field. Suppose
t in A₁ commutes with E, tA=At, A is left free over k[t]/(t³), and
A/tA is Koszul. On an E-bimodule complement V to tE in A₁ assume
at=tσ(a) for an invertible E-bimodule map. For some m≥1, at
a vertex e with eVe=0 the simple has nonzero self-Ext in degree
2j, 2j+2 or 2j+4 whenever mp divides j>0. If the fibre has no
degree-one loops, such V is automatic. For diagonalizable twists
whose eigenvalues generate a group lacking elements of order two
or lacking elements of order three, the alternatives 2j and 2j+2
suffice at every vertex even when eVe is nonzero. For integral
powers of an indeterminate one may take m=1.

Evidence: [The moving constant term](notes/2026-12-31-183727-a-degree-two-obstruction-to-geometric-coefficients.md).

Dependencies: none.

### 14. Ordinary Auslander–Reiten for normal truncated parameters

Status: proved/agent

Statement: Over a finite-dimensional algebra, a nonprojective finite
module X with Ext^{>0}(X,A)=0, Ext¹(X,X)=0 and eventually vanishing
self-Ext has minimal syzygy dimensions tending to infinity. For A free
on one side over k[t]/(tᵐ), m≥2, with tA=At and g=gldim(A/tA) finite,
every finite module has bounded syzygy dimensions. Thus ordinary ARC
holds on both sides. If M of infinite projective dimension has eventually
vanishing self-Ext, ΩʳM has nonzero first self-Ext for every r≥g.
This applies to Tang's algebra and its finite cyclic length-grading covers.

Evidence: [Rigidity and the scalar Tor bound](notes/2026-12-31-184314-ordinary-arc-for-normal-parameters.md).

Dependencies: gorenstein-symmetry-counterexample:20, extension-conjecture-mechanism:2.
