# Durable claims: FD Atlas problems and conjectures

### 1. Strict wildness is not preserved under degeneration

Status: proved/literature

Statement: Let k be algebraically closed. Every d-dimensional strictly
wild k-algebra degenerates in alg(d) to
B_d = k[z₁,...,z_(d-1)]/(z_i z_j : 1 ≤ i,j ≤ d-1), which is not strictly
wild. In particular the five-dimensional path algebra of the three-arrow
Kronecker quiver degenerates to B_5, a controlled wild algebra which is
not strictly wild. Hence FDA23-069, the literal complexity hierarchy in
Atlas Conjecture 15.48, is false. For every d ≥ 5 the strictly wild locus
in alg(d) is not closed under degeneration.

Evidence:

- [Strict and controlled wildness in 00519 II](notes/2026-12-06-105454-four-hexagon-preprints.md#00519-ii-strict-wildness-under-degeneration)
- [Earlier agent proof, explicit family, and source audit](notes/2026-09-06-104258-strict-wildness-lost-under-degeneration.md)

Dependencies: none.

### 2. Maximal Ext-orthogonality reduces to the regular category

Status: proved/agent

Statement: Let A be a finite-dimensional 2-representation-infinite
algebra over a field. In mod-A write P=add{tau_2^(-i)A : i>=0},
I=add{tau_2^i DA : i>=0}, and
R={X : nu_2^j X is a module for every integer j}, where nu_2 is the
derived Serre functor shifted by -2. The full additive summand-closed
subcategories C satisfying C=C^perp1=perp1 C are exactly
add(P union S union I), where S is a full additive summand-closed
subcategory of R equal to both its Ext^1-perpendicular subcategories
inside R. Ext^1 is ambient module Ext and no functorial-finiteness
condition is imposed. In particular, if R is nonzero and contains no
nonzero rigid object, no such C exists, although add(P union I) has
infinitely many indecomposables and is maximal among rigid subcategories.

Evidence:

- [Proof and source match](notes/2026-09-06-193653-maximal-orthogonality-and-regular-surface-modules.md)

Dependencies: Herschend--Iyama--Oppermann arXiv:1205.1272v1,
trichotomy and perpendicular formulas; Iyama--Solberg arXiv:1608.04179v2,
higher Auslander--Reiten duality; exact locators in the evidence note.

### 3. Smooth surface algebras cannot supply Iyama's maximal family

Status: proved/agent

Statement: Let k be algebraically closed, X a smooth connected projective
surface with ample inverse canonical bundle, and T a tilting bundle such
that A=End_X(T) is 2-representation-infinite. Under RHom_X(T,-), the
regular category R of Claim 2 is exactly coh_0 X. Every nonzero module
N in R satisfies dim_k Ext^1_A(N,N)=2 dim_k End_A(N).
Consequently mod-A has no full additive summand-closed C satisfying
C=C^perp1=perp1 C. This includes the Beilinson algebra of P^2 and the
tensor product of two two-arrow Kronecker path algebras, over every
algebraically closed field. For these algebras add(P union I) is an
infinite maximal rigid subcategory that fails both perpendicular
equalities. See 105 for an example outside this scope.

Evidence:

- [Geometric proof and explicit instances](notes/2026-09-06-193653-maximal-orthogonality-and-regular-surface-modules.md#smooth-anticanonically-polarized-surfaces)

Dependencies: Claim 2; Serre duality and Serre vanishing; the standard
tilting bundles on P^2 and P^1 times P^1, checked in the evidence note.

### 4. Global dimension need not interpolate under derived equivalence

Status: proved/agent

Statement: Over C there are 25-dimensional gentle algebras A and B,
each with five simple modules, which are derived equivalent and have
global dimensions 4 and 8, respectively, while every finite-dimensional
algebra derived equivalent to A has global dimension in {4,6,8}.
Thus the interpolation question FDA23-044 (Atlas Question 13.40,
attributed to Kalck) has a negative answer.

Evidence:

- [Proof, presentations, parity obstruction, and source audit](notes/2026-09-06-220149-gaps-in-derived-global-dimensions.md)
- [QPA endpoint verification](../../results/fd-atlas-problem-resolution/derived-global-dimension-gap.md)

Dependencies: Ni arXiv:2608.22929v1 for the endpoint construction and
derived equivalence; Amiot--Plamondon--Schroll arXiv:1904.02555v3 for
the numerical derived invariant and derived closure of gentle algebras.

### 5. A derived-class bound for quadratic monomial global dimension

Status: proved/agent

Statement: Let A be a finite-dimensional algebra of finite global dimension
over a field k, with n isomorphism classes of simple modules and c blocks.
Every quadratic monomial algebra B that is k-linearly derived equivalent
to A satisfies gldim B ≤ n−c+dim_k HH¹(A). This bound is sharp. More
generally, for each integer L there are only finitely many monomial
algebras, up to isomorphism, derived equivalent to A and admitting an
admissible monomial presentation with minimal relation lengths at most L.

Evidence:

- [Proof and unresolved boundary](notes/2026-09-07-005432-monomial-derived-bounds-and-cartan-trace.md)

Dependencies: standard derived invariance of HH¹, the number of simples,
and the number of blocks.

### 6. Cartan trace is not a derived invariant among monomial algebras

Status: proved/agent

Statement: Over every field there are basic finite-dimensional monomial
algebras related by a classical tilting module whose Cartan matrices have
different traces. Thus derived equivalence of monomial algebras does not
imply similarity of their Cartan matrices.

Evidence:

- [Explicit tilting pair and source audit](notes/2026-09-07-005432-monomial-derived-bounds-and-cartan-trace.md#an-explicit-failure-of-cartan-trace-invariance)
- [QPA verification over Q and F_2](../../results/fd-atlas-problem-resolution/cartan-trace-tilting.md)

Dependencies: the classical tilting theorem.

### 7. Numerical mesh conditions do not force Liu's component conclusion

Status: proved/agent

Statement: There exists a connected locally finite acyclic unvalued stable
translation quiver Γ, with four immediate predecessors at every vertex,
and a positive integer function ℓ satisfying every additive mesh equation,
such that infinitely many vertices have value two, each τ-orbit has finite
sublevel sets, adjacent values have ratio between 1/9 and 9, and every
directed path contains at most 2^d vertices with ℓ≤d for every d≥1.
In particular these numerical conditions do not imply Γ≅Z A∞. No
realization as a component of a finite-dimensional algebra is asserted.

Evidence:

- [Construction, proof, and source audit](notes/2026-09-10-114925-liu-allocation-and-a-branching-mesh-obstruction.md)

Dependencies: none.

### 8. One-point extension formula for old almost split sequences

Status: proved/agent

Statement: Let R be a finite-dimensional k-algebra, M a finite right
R-module, B=[[k,M],[0,R]], jX=(0,X,0), and
cY=(Hom_R(M,Y),Y,ev). If 0→Y→E→N→0 is an almost split R-sequence,
then 0→cY→(Hom_R(M,Y),E,i ev)→jN→0 is the almost split B-sequence
ending at jN, where i:Y→E is the original injection. If E is
indecomposable, its displayed B-replacement is indecomposable; if also
Hom_R(M,Y)≠0, the inflated map jE→jN is not irreducible over B.

Evidence:

- [Direct factorization and minimality proof](notes/2026-09-10-115531-one-point-extensions-change-the-old-irreducible-maps.md)

Dependencies: none.

### 9. Constructibility forces bounded virtual-degeneration certificates

Status: proved/agent

Statement: Fix a finite-dimensional complex algebra A and a finite left
A-module M. An exact certificate for a module N of dimension dim M is
0→U→E→W→0 with N⊕E≅M⊕U⊕W; its size is dim E. The virtual-degeneration
locus V_M is constructible if and only if its minimum certificate sizes
are uniformly bounded. Consequently equality of Hom order and virtual
degeneration for all comparisons starting at M forces such a bound.
For an algebraic family N_t on an irreducible complex curve, if infinitely
many parameters are virtual degenerations of M but only finitely many
admit a certificate of size at most s for each s, then every parameter
satisfies Hom order and all but countably many fail virtual degeneration.
On A¹, when A,M and the family are defined over a countable subfield k₀,
every parameter transcendental over k₀ is then a counterexample.

Evidence:

- [Proof, source audit and excluded quantum-exterior families](notes/2026-09-10-200439-virtual-degeneration-certificates-and-constructibility.md)

Dependencies: the classical exact-sequence characterization of virtual
degeneration, checked in Smalø–Valenta Proposition 2.1 and its proof;
Chevalley's theorem and Noether normalization.

### 10. Uniform finite tests are equivalent to Hom-order completeness

Status: proved/agent

Statement: Fix positive integers a,d and either one characteristic or all
characteristics. Equality of Hom order and virtual degeneration for all
a-dimensional algebras and d-dimensional left-module pairs over the
corresponding algebraically closed fields is equivalent to an integer b
such that Hom inequalities against all modules of dimension at most b
force an exact certificate 0→U→E→W→0 with N⊕E≅M⊕U⊕W and dim E≤b.
Validity over one uncountable algebraically closed field suffices for this
bound throughout its characteristic. Consequently, at bounded algebra and
module dimensions over such a field, either unbounded minimum certificate
sizes among virtual comparisons or unbounded first Hom-witness dimensions
among non-Hom comparisons forces a counterexample to FDA23-066.

Evidence:

- [Proof and scope checks](notes/2026-09-13-150631-uniform-hom-tests-and-virtual-certificates.md)

Dependencies: the exact-certificate characterization checked in the evidence
of Claim 9; first-order compactness and fixed-characteristic completeness
of algebraically closed fields; Chevalley's theorem.

### 11. Hom order forces submodule and quotient filtrations

Status: proved/agent

Statement: For finite left modules over a finite-dimensional algebra over
any field, incoming Hom inequalities against every submodule of M force
each submodule of M to have a finite filtration with factors embedding
into N. Dually, outgoing inequalities against every quotient of M force
each quotient to have a finite filtration with factors that are quotients
of N. For a basic algebra over an algebraically closed field, a full
Hom comparison M≤hom N therefore implies S(M)⊆C(N), where S(N) is the
set of submodule dimension vectors and C(N) its generated additive monoid.
In characteristic zero it also implies conv S(M)⊆conv S(N).

Evidence:

- [Proof, source input and excluded Kronecker family](notes/2026-09-13-152716-hom-order-filtrations-and-submodule-obstructions.md)

Dependencies: incoming/outgoing Hom-order equivalence for equal-dimensional
modules; Fei's general-presentation description of submodule polytopes,
arXiv:1911.10513v6, for the convex assertion only.

### 12. Reconstruction for semisimple and algebraic self-injective cluster-tilting algebras

Status: proved/agent

Statement: Let C be an idempotent-complete Hom-finite K-linear triangulated
category with [2] a Serre functor and T a 2-cluster-tilting object.
If Γ=End_C(T) is semisimple, C is triangle equivalent to the homotopy
category of 2-periodic complexes of finite projective right Γ-modules,
over any field K and without an algebraicity assumption. More generally,
among algebraic categories C with self-injective Γ and separable Γ/J(Γ),
the algebra Γ determines C up to triangle equivalence. In the latter
case T[2]≅T for basic T, and [2] on add(T) corresponds to -⊗_Γ DΓ.

Evidence:

- [Proof, exact source hypotheses, and excluded finite examples](notes/2026-09-13-161109-reconstruction-boundaries-for-cluster-tilting-algebras.md)

Dependencies: the cluster-tilting quotient equivalence in Atlas Theorem 4.49;
Jasso–Muro arXiv:2208.14413v6, injectivity theorem, `source/main.tex`,
lines 5856–5878, for the algebraic self-injective assertion.

### 13. Linear rank inequalities give thin-module Hom comparisons

Status: proved/agent

Statement: Over an algebraically closed field k, let T_S be the thin
representation of the inward n-leaf star supported at the center and
the leaves in S, with identity nonzero arrows. Suppose integers c_S
satisfy sum c_S=0 and sum_{S containing i} c_S=0 for every leaf i.
Set M=⊕_{c_S>0}T_{S^c}^{c_S} and N=⊕_{c_S<0}T_{S^c}^{−c_S}.
Then M and N have equal dimension vectors, and M≤hom N is equivalent
to sum c_S dim(sum_{i∈S}U_i)≥0 for every arrangement of finite-dimensional
subspaces U_1,...,U_n over k. If the rank defect is the dimension of a
covariant functor obtained by finite direct sums, kernels, images and
cokernels from vertex evaluation functors and natural maps, then M≤virt N.
In particular the Ingleton pair
M=T_34⊕T_24⊕T_23⊕T_14⊕T_13 and
N=T_234⊕T_134⊕T_12⊕T_4⊕T_3 is virtually comparable in every characteristic.

Evidence:

- [Transport identity and explicit finite-functor proof](notes/2026-09-13-163037-rank-inequalities-and-thin-star-modules.md)

Dependencies: the Smalø–Valenta exact functor criterion checked in Claim 9's
evidence; the abelian property of finitely presented functors on mod-A.

### 14. Hom order does not imply virtual degeneration

Status: proved/literature

Statement: Over the complex three-arrow Kronecker algebra there are modules M,N of dimension vector (12,18) with integral arrow matrices. M⊕M degenerates to N⊕N, and both Hom inequalities hold against every finite module. For every finite module Z, M⊕Z fails to degenerate to N⊕Z.

Evidence: [00521 II, proof and matrix verification](notes/2026-12-06-105454-four-hexagon-preprints.md#00521-ii-bongartzs-hom-order-and-virtual-degeneration) · [Earlier agent witness in dimension 1164](notes/2026-09-13-170356-hom-order-without-virtual-degeneration.md).

Dependencies: none within this catalog.

### 15. A global-dimension bound for finite-dimensional Koszul algebras

Status: proved/agent

Statement: Let A be a finite-dimensional nonnegatively graded k-algebra
generated in degree one over A_0=k^n. If A is Koszul and has finite
global dimension d, then
d≤Σ_i ell_i−min_i ell_i≤dim_k A−n, where
ell_i=max{r : e_i A_r≠0}. In particular FDA23-043 holds for these
algebras over every field, and J(A)^3=0 gives d≤2(n−1).

Evidence:

- [Graded-Cartan proof and non-Koszul boundary](notes/2026-09-13-174846-koszul-global-dimension-bound.md)

Dependencies: minimal graded projective resolutions and the defining
linearity property of a Koszul algebra.

### 16. Graded Cartan inverse degree does not bound global dimension

Status: proved/agent

Statement: For every field k and integer r≥1 there is a finite-dimensional
positively graded split basic k-algebra A_r with dim_k A_r=18^r,
gl.dim A_r=4r and deg(C_{A_r}(z)^{-1})=3r, where
C_{A_r}(z)_ij=Σ_d dim_k(e_i (A_r)_d e_j)z^d is its graded Cartan matrix.

Evidence:

- [Explicit resolutions and tensor-power proof](notes/2026-09-13-181510-graded-cartan-cancellation.md)
- [QPA verification of the base algebra](../../results/fd-atlas-problem-resolution/2026-09-13-graded-cartan-cancellation.md)

Dependencies: minimal projective resolutions and tensor products over a field.

### 17. One cluster-tilting algebra in inequivalent 2CY categories

Status: proved/agent

Statement: There is a connected 99-dimensional complex algebra A,
with Z(A)=C and not self-injective, and Hom-finite idempotent-complete
algebraic 2CY categories C_λ, λ∈C*, with basic cluster-tilting objects
T_λ and End(T_λ)≅A, such that a C-linear triangle equivalence taking
T_λ to T_μ forces λ/μ to be a root of unity. Each unpointed
triangle-equivalence class contains at most countably many C_λ
with λ positive real. In particular uncountably many inequivalent
categories have the same cluster-tilting endomorphism algebra,
refuting FDA23-013.

Evidence:

- [Toda-bracket proof and passage to unpointed categories](notes/2026-09-13-190815-toda-brackets-and-cluster-reconstruction.md)
- [Common algebra and potentials](notes/2026-09-13-184405-one-jacobian-algebra-with-inequivalent-potentials.md)
- [Local resolution certificate](../../results/fd-atlas-problem-resolution/2026-09-13-local-toda-resolution.md)

Dependencies: Hua–Zhou's local Jacobian algebra; Hua–Keller's negative
cohomology comparison; Adachi–Iyama–Reiten's cluster-tilting correspondence
and g-vector injectivity.

### 18. Two-vertex monomial algebras of finite global dimension

Status: proved/agent

Statement: Let Q be a loopless two-vertex quiver with p and q arrows in
the two directions, r=p+q, and I an admissible monomial ideal over any
field k. Then kQ/I has finite global dimension if and only if I is
quadratic, exactly one of ab,ba lies in I for every opposite-arrow pair,
and the graph on arrows with edges a→b for ab not in I is acyclic.
In that case gl.dim(kQ/I)≤r, its Loewy length is at most r+1, and
its dimension is at most F_(r+3), where F_0=0,F_1=1 are Fibonacci numbers.
All three bounds are sharp as Q varies with r fixed.

Evidence:

- [Classification and bounds](notes/2026-09-13-193543-two-vertex-monomial-fixed-quiver-bounds.md)
- [Two arrows in each direction: QPA verification](../../results/fd-atlas-problem-resolution/2026-09-13-two-vertex-monomial.md)

Dependencies: cyclic-rotation obstruction for finite-global-dimension
monomial algebras (Happel–Zacharia); minimal resolutions of principal path
ideals.

### 19. Trace bounds for cycles with one multiple edge

Status: proved/agent

Statement: Let Q be a finite quiver whose strongly connected components
are loopless singletons or directed cycles with parallel arrows on at
most one edge. Assign b(C)=1 to a singleton, b(C)=2n−1 to an ordinary
n-cycle, and b(C)=3n−2 to an n-cycle with a multiple edge; put
B=Σ_C b(C). Over any field, an admissible quotient A=kQ/I whose natural
map A/[A,A]→A/rad A is an isomorphism satisfies (rad A)^B=0 and
dim A≤Σ_(l<B) #Q_l, where Q_l is the set of length-l paths. In particular
d(Q) and g(Q) are finite for each field, allowing arbitrary relations.
For a single cycle the stated Loewy-length bounds are sharp.

Evidence:

- [Trace relations, filtration argument and sharpness](notes/2026-09-13-203059-trace-bounds-for-cycles-with-limited-branching.md)

Dependencies: Keller's Hochschild-homology theorem; Schofield's
dimension-to-global-dimension bound; scalar extension for split algebras.

### 20. Monomial bounds for the triangle of multiplicities (2,2,1)

Status: proved/agent

Statement: For the directed triangle with two arrows on each of two edges
and one arrow on the third, every admissible monomial quotient over any
field whose closed paths have zero cyclic rotations satisfies
(rad A)^13=0. Consequently the dimensions and global dimensions of its
finite-global-dimension monomial quotients are uniformly bounded. More generally the
componentwise bound of Claim 19 holds for monomial quotients with the
same trace hypothesis when components of this triangle type are also
permitted, assigning them b(C)=13.

Evidence:

- [Four-arrow graph and periodic-path proof](notes/2026-09-13-203059-trace-bounds-for-cycles-with-limited-branching.md#the-smallest-two-edge-branching-case)

Dependencies: Claim 19's componentwise bound; monomial cyclic-rotation
obstruction; Schofield's dimension-to-global-dimension bound.

### 21. Cyclic trace vanishing does not bound dimension on a fixed quiver

Status: proved/agent

Statement: There is a loopless quiver Q with five vertices and ten arrows
such that, over every field k, there are admissible monomial quotients
A_N=kQ/I_N for every N≥1 with Loewy length N+1, unbounded dimension,
and natural isomorphisms A_N/[A_N,A_N]→k^5. Every A_N has infinite
global dimension. In particular, the monomial cyclic-rotation condition
alone does not give a fixed-quiver dimension bound.

Evidence:

- [Infinite-word construction and uniform syzygy obstruction](notes/2026-09-13-204815-unbounded-monomial-algebras-with-trivial-positive-trace.md)
- [Finite path verification](../../results/fd-atlas-problem-resolution/2026-09-13-trace-obstruction.md)

Dependencies: Badkobeh–Ochem's conjugacy-avoiding five-letter word;
minimal resolutions of principal path ideals in monomial algebras.

### 22. Sharp trace bounds for the two-vertex four-arrow quiver

Status: proved/agent

Statement: Let Q have two arrows in each direction between two vertices.
Over every field k, every admissible quotient A=kQ/I whose natural map
A/[A,A]→A/rad A is an isomorphism satisfies dim_k A≤20 and
(rad A)^7=0, allowing arbitrary inhomogeneous relations. Both bounds
are sharp under the trace hypothesis. In particular d(Q) and g(Q) are
finite over every field.

Evidence:

- [Matrix-pencil classification and filtered trace argument](notes/2026-09-13-210728-four-arrow-trace-bound.md)
- [Quadratic census and sharpness verification](../../results/fd-atlas-problem-resolution/2026-09-13-four-arrow-trace-bound.md)

Dependencies: Keller's trace theorem; Schofield's dimension-to-global-
dimension bound; scalar extension for split algebras.

### 23. A geometric finite-field model untwists Serre powers

Status: proved/agent

Statement: Let A have finite global dimension over a field k of positive characteristic. Suppose A over an algebraic closure of k is isomorphic to a scalar extension of a d-dimensional algebra over F_q. A twisted (m,l)-Calabi–Yau identity for A implies an untwisted (Nm,Nl)-identity over k, with N=|GL_d(F_q)|.

Evidence:

- [Bimodule descent and the finite-model bound](notes/2026-11-20-213218-serre-twists-finite-models-and-poset-covers.md)

Dependencies: Chan–Darpö–Iyama–Marczinzik, arXiv:2012.11927v4, bimodule criterion for Serre powers.

### 24. Cyclic covers obstruct twisted Serre periodicity of incidence algebras

Status: proved/agent; eight-point application verified-computationally

Statement: For a finite poset incidence algebra over any field, including associative nonzero scalar deformations of interval multiplication, a twisted (m,l)-Calabi–Yau identity implies the same twisted type on every finite cyclic cover defined by an interval grading. FDA23-012 holds in this class for every poset with at most eight elements.

Evidence:

- [Cover argument and the outer character group](notes/2026-11-20-213218-serre-twists-finite-models-and-poset-covers.md)
- [Exact poset census and covering certificates](../../results/fd-atlas-problem-resolution/poset-serre-obstructions.md)

Dependencies: Chan–Darpö–Iyama–Marczinzik, arXiv:2012.11927v4, one-sided characterization of twisted fractional Calabi–Yau type.

### 25. A wild algebra over its ground field can fail controlled wildness

Status: proved/agent (refutation of FDA23-010)

Statement: For K a separable closure of F₂(t), L=K(√t), and Q the three-arrow Kronecker quiver, LQ viewed as a ten-dimensional K-algebra is wild, is not controlled wild and is not controlled endo wild under the definitions in FD Atlas §2.2. No nonzero endomorphism-algebra quotient of an A-module is K as a K-algebra, where A=LQ.

Evidence:

- [Self-contained proof, exact field scope and audit handoff](notes/2026-11-20-215053-wild-without-controlled-wildness.md)
- [Exact witness matrices and reproduction command](../../results/fd-atlas-problem-resolution/inseparable-kronecker-wildness.md)

Dependencies: none beyond elementary field theory, primary decomposition and linear algebra.

### 26. Minimal wild rational algebras have unbounded numbers of simples

Status: proved/literature

Statement: If L/k is cyclic Galois of degree d>1, every even n≥4 occurs as the number of simples of a connected basic hereditary k-algebra of dimension d(2n+1), strictly wild over k with all nonzero-ideal quotients nonwild over k. In particular n=12 gives dimension 50 over ℚ, ℝ and every finite field.

Evidence: [00517 III, embedding and all-ideal proof](notes/2026-12-06-105454-four-hexagon-preprints.md#00517-iii-minimal-wild-algebras-over-the-ground-field) · [Earlier 208-dimensional rational construction](notes/2026-11-20-220458-minimal-wild-three-cycles.md).

Dependencies: none within this catalog.

### 27. A transition graph bounds string components outside homogeneous tubes

Status: proved/agent (sufficient criterion relevant to FDA23-062)

Statement: For a quadratic monomial string algebra over an algebraically closed field, form the finite graph of legal consecutive letters. If no directed cycle lies on a walk from a letter admitting both predecessor signs to one admitting both successor signs, all but finitely many Auslander–Reiten components are homogeneous tubes. This includes the one-domestic algebra k⟨a,b⟩/(a²,b²,ab). For all one-domestic string algebras the required finiteness also follows from Ringel’s count of stable non-tube components and the hook rule.

Evidence:

- [Proof, explicit transition table and hook calculations](notes/2026-11-20-222009-one-domestic-string-component-screen.md)

Dependencies: Butler–Ringel’s hook/cohook and band classification for string algebras; Ringel, Infinite length modules, p. 58, for the all-one-domestic string consequence.

### 28. One-domestic one-point extensions of the four-subspace algebra

Status: proved/agent (subclass of FDA23-062)

Statement: Every 1-domestic one-point extension of the hereditary algebra of four leaves pointing to a sink has only finitely many nonhomogeneous Auslander–Reiten components. The extension having three new paths, two identified and the third zero, is 1-domestic with precisely four components other than homogeneous tubes.

Evidence:

- [Full proof, node identification on irreducibles, and the two-step continuation](notes/2026-11-20-224258-four-subspace-extensions-and-node-gluing.md)
- [Enumeration and exclusion of the remaining module configurations](notes/2026-11-20-222009-one-domestic-string-component-screen.md)

Dependencies: Euclidean hereditary representation theory; Simson–Skowroński, Elements III, XV.2, XV.4, XVII.4–5 for the structure of domestic linear extensions; Claim 27 is not needed.

### 29. Two successive extensions at the three-path algebra

Status: proved/agent (subclass of FDA23-062)

Statement: For the algebra in Claim 28 with two equal paths and a third zero, its ten one-point extensions by modules with one-dimensional top at the extension vertex consist of eight one-domestic examples with finitely many exceptional components and two which fail one-domesticity.

Evidence: [Tits forms, boundedness and the seven remaining cases](notes/2026-11-20-225146-two-step-tits-forms.md); [the other three cases and the node argument](notes/2026-11-20-224258-four-subspace-extensions-and-node-gluing.md).

Dependencies: Claim 28; de la Peña's isotropic corank criterion; de la Peña–Skowroński's Tits form bound; the structure theorems for domestic cycle-finite algebras and strongly simply connected algebras of polynomial growth.

### 30. Characterization of local one-domestic algebras

Status: proved/agent (local case of FDA23-062)

Statement: A local finite-dimensional algebra over an algebraically closed field is one-domestic exactly when its radical J satisfies dim J/J²=2 and either J²=0 or dim J²=1, J³=0 and its quadratic multiplication is nondegenerate or rank one with independent linear factors. Every such algebra has finitely many Auslander–Reiten components other than homogeneous tubes.

Evidence: [Complete local classification and component argument](notes/2026-11-20-225350-one-domestic-local-algebras.md).

Dependencies: Butler–Ringel's string and band classification, the two-Kronecker classification, and the node argument of Claim 28.

### 31. Three quadratic corners at two simple modules

Status: proved/agent (FDA23-062, independent audit pending)

Statement: The nine-dimensional algebra with a²=cb, ba=db, bc=d², ac=cd=0 and radical cube zero has μ(4n)=1, μ(d)=0 for other d>0, and finitely many AR components outside homogeneous stable tubes.

Evidence: [Projective kernels, four subspaces and a flag, Jordan matrices and the component proof](notes/2026-11-20-231233-three-quadratic-corners.md).

Dependencies: Simson–Skowroński III, Euclidean hereditary and domestic tubular extensions; Crawley-Boevey–Hoshino.

### 32. An open set of nine-dimensional algebras of domesticity at most one

Status: proved/agent (FDA23-068, independent audit pending)

Statement: In alg(9) over an algebraically closed field, the specified Peirce-rank, cyclicity and nonzero-product conditions define an open set. Its representation-infinite points are exactly the orbits of the three-corner algebras A(q), q nonzero, and each is one-domestic. A second explicit open neighborhood in alg(10) has exactly one infinite-type orbit, a one-dimensional socle extension of A(1). More generally, for connected algebras with monogenic corners, a common cyclic generator for both sides of the forward bimodule, a one-dimensional reverse bimodule and two nonzero products, all bounded-domestic points have ambient open neighborhoods. The only infinite bounded cases under those hypotheses have dimensions 8, 9 and 10. With both diagonal corners local monogenic, the entire stated bimodule class is also classified for arbitrary products, including zero ones: every bounded-domestic point has an ambient open neighborhood of bound one.

Evidence: [Parameter-dependent flag reduction, tubular quadratic inequality and classification of the entire open set](notes/2026-11-20-232000-open-neighborhood-of-the-three-corner-algebra.md).

Dependencies: Claim 31 for q=1; Ringel's root theorem for tubular algebras and the separated-quiver criterion.

### 33. Four nonzero quadratic corners force unboundedly many families

Status: proved/agent (independent audit pending)

Statement: For the ten-dimensional truncated two-vertex algebra in which the two routes between each ordered pair are nonzero and proportional by arbitrary fixed scalars, dimension 4ℓ requires at least (ℓ−1)/2 families for every odd prime ℓ, in all characteristics. The same prime-dimension bound holds with zero coefficients if each axis-parallel line of the coefficient cube is nonempty. Every remaining four-nonzero-corner case, even with zero paths or larger corners, is nondomestic via a string quotient or the same cube criterion.

Evidence: [Exact-sequence transformations, indecomposability and the fixed-dimension bound](notes/2026-11-20-234200-four-corners-euclidean-algorithm.md).

Dependencies: Exact-sequence linear algebra, Krull–Schmidt, and string/band classification for the monomial quotient cases.

### 34. Twisted three-corner algebras have exactly five nonhomogeneous components

Status: proved/agent (two nine-dimensional families in FDA23-062; independent audit pending)

Statement: Over any algebraically closed field the two normalized three-corner families with nontrivial nonzero twist have exactly five components other than homogeneous stable tubes: a projective-containing tube, an injective-containing tube, a component containing both simples, and two stable tubes of rank two. The six positive-source real-root series occupy exactly the first and third components. All arrows incident to them are determined.

Evidence: [Classification of pointed indecomposables, complete neighbor table, almost split sequences, and exhaustive component count](notes/2026-11-20-235700-twisted-triangle-ar-components.md); [exact DTr check](notes/2026-11-21-twisted-triangle-ar-check.py).

Dependencies: Claims 31–32 for the full flag reduction and one-domesticity, Euclidean hereditary four-subspace structure, and Auslander's finite-component theorem.

### 35. One-domestic algebras have a unique minimal representation-infinite quotient

Status: proved/agent (general reduction for FDA23-062; independent audit pending)

Statement: Over an algebraically closed field the ideals defining representation-infinite quotients of a 1-domestic algebra are precisely the subideals of one ideal. For every representation-infinite quotient only finitely many indecomposables per dimension fail to factor through it. For a quotient of any tame algebra, all but finitely many of its homogeneous tubes with bounded mouth dimension persist intact through every quasi-length. For a basic algebra, all but finitely many indecomposables outside its minimal representation-infinite quotient have annihilator contained in the ideal defining that quotient.

Evidence: [Proof, singular three-corner matrix reduction, and flagged Kronecker normal forms](notes/2026-11-21-002800-one-domestic-quotient-and-singular-triangle.md); [finite-field verification of the c-map normal forms](notes/2026-11-21-singular-triangle-map-check.py).

Dependencies: Second Brauer–Thrall, the homogeneous-tube theorem for tame algebras, and the representation-finite multiplicative basis theorem for the last clause. The uniqueness also follows from Crawley-Boevey’s generic-module count.

### 36. A common top Hom degree excludes presilting objects throughout a generated subcategory

Status: proved/agent (obstruction for FDA23-049; independent audit pending)

Statement: Let a finite simple-minded collection in a Hom-finite Krull–Schmidt triangulated category have a common positive top Hom degree N with nonzero Hom in that degree for every ordered pair. Every nonzero object of its thick closure has a positive self-Hom. This rules out two classes of proposed extra summands in Mattoo’s rational-surface phantom. Universally, the finite-projective-dimension summand bound is equivalent to the rank bound for presilting complexes.

Evidence: [Rank-preserving transfer, highest-degree proof, source hypotheses, and next cone test](notes/2026-11-21-004300-presilting-rank-and-phantom-obstruction.md).

Dependencies: Chang–Tang’s complexes-as-modules comparison, Koenig–Yang Proposition 5.4, and Mattoo’s pairwise Hom computations.

### 37. Degree-zero two-term cones in the projected rational-surface generator cannot supply a presilting summand

Status: proved/agent (FDA23-049 phantom search; independent audit pending)

Statement: In Mattoo’s ten-point phantom, take the projections of the twelve nontrivial members of the full ambient collection with H and 2H. Every nonzero indecomposable summand of every two-term degree-zero cone on these generators has a positive self-Hom. The cones of all nonzero degree-three maps from the projected 2H bundle to a projected exceptional-divisor bundle are indecomposable, with self-Hom dimensions 1,405 in degree −1 and 9,360 in degree 5. The note also determines two projected fiber endomorphism algebras and gives a necessary endpoint test for every object in the phantom.

Evidence: [Source correction, proofs and general endpoint formula](notes/2026-11-21-010900-phantom-cone-self-maps.md); [top-degree check](notes/2026-11-21-phantom-cone-top-check.py); [four-section endomorphism computation](notes/2026-11-21-phantom-conic-order-check.py).

Dependencies: Krah’s full ambient collection and Mattoo’s projection bar complex and forward Ext calculation, applied to ordinary line bundles and Cartier divisors.

### 38. The top self-Hom test vanishes on canonical representatives of the rational-surface phantom

Status: proved/agent (FDA23-049 partial, independent audit pending)

Statement: The degree-three Hom bimodule of the twelve projected strong generators factors naturally into a contravariant Ext factor and ten covariant factors. Every phantom object has an ordinary representative on which all ten covariant complexes are exact, forcing its endpoint quotient to vanish at every length.

Evidence: [Bimodule, acyclicity and exact ordinary-complex restart](notes/2026-11-21-013000-phantom-top-bimodule.md).

Dependencies: none.

### 39. Minimal Cartan basis obstructions for radical square of dimension at most two

Status: proved/agent (FDA23-021 partial, independent audit pending)

Statement: Over an algebraically closed field, all minimal obstructions whose basic algebra has radical square of dimension at most two have an explicit matrix parametrization. It includes the all-characteristic classification through dimension five. For commutative four-input simple-spectrum pencils over characteristic zero the good cross-ratio invariant takes exactly 81 values.

Evidence: [One-output forms and dimension five](notes/2026-11-21-013625-minimal-cartan-bases.md), [arbitrary two-dimensional radical square](notes/2026-11-21-014900-two-dimensional-radical-square.md), [four-point pencil criterion](notes/2026-11-21-014100-commutative-cartan-pencils.md) and [integral enumeration](notes/2026-11-21-cartan-quartic-pencils.py).

Dependencies: none.

### 40. Minimal Cartan basis obstructions with one-dimensional radical corners

Status: proved/agent (FDA23-021 partial, independent audit pending)

Statement: For a basic algebra over an algebraically closed field with every radical corner of dimension at most one, the quotient-minimal obstructions for each support table are its nontrivial characters on integral second homology modulo the images from socle deletions, up to table automorphisms.

Evidence: [All-length classification and closed oriented surfaces](notes/2026-11-21-013626-thin-cartan-obstruction.md), [integer boundary checks](notes/2026-11-21-cartan-basis-check.py).

Dependencies: none.

### 41. All failures in commutative three-generator radical-cube-zero local algebras are quotient-minimal

Status: proved/agent (FDA23-021 partial, independent audit pending)

Statement: Over any algebraically closed field, the only failures in this class have Hilbert function (1,3,3). They are exactly the ternary nets outside the finite union of multiplicative table orbits, and every such failure is minimal. For diagonal quadratic products in any embedding dimension, at least three outputs preclude minimality. In characteristic zero four-generator three-output commutative nets are classified by the reduced determinant, the 81 four-point values, and the finite basis tables.

Evidence: [Full classification, varying-quotient obstruction and explicit Hesse example](notes/2026-11-21-015010-varying-pencil-quotients.md).

Dependencies: none.

### 42. The socle quotient puts minimal Cartan basis obstructions in minimal relation spaces

Status: proved/agent (FDA23-021 general reduction, independent audit pending)

Statement: Every basic minimal obstruction is obtained by relaxing subspaces of the minimal relations of its hereditarily based full socle quotient. For one-dimensional two-sided socle the parameter set in each projective relation dual is a rank-open set minus finitely many automorphism orbits. For larger socles every adjacent hyperplane system must be hereditarily based.

Evidence: [Reconstruction, intrinsic socle test, orbit action and all-quotient criterion](notes/2026-11-21-022500-socle-and-minimal-relations.md).

Dependencies: none.

### 43. A one-dimensional second radical layer reduces in all Loewy lengths to a signed bilinear form test

Status: proved/agent (FDA23-021 partial, independent audit pending)

Statement: Over an algebraically closed field the quotient-minimal obstructions with one-dimensional second radical layer and nonzero radical cube have a uniform form-and-functional classification. In every characteristic-zero dimension d≥6 there is a three-generator local obstruction with rational structure constants and Loewy length d−2.

Evidence: [Normal forms, all proper quotients and the cosquare obstruction](notes/2026-11-21-020933-stretched-cartan-obstructions.md), [exact checks](notes/2026-11-21-socle-and-web-check.py).

Dependencies: none.

### 44. No four-generator four-output commutative radical-cube-zero algebra is a minimal Cartan basis obstruction in characteristic zero

Status: proved/agent (FDA23-021 partial, independent audit pending)

Statement: Over an algebraically closed field of characteristic zero, every commutative local algebra with Hilbert function (1,4,4) that lacks a multiplicative Cartan basis has a proper quotient that also lacks one.

Evidence: [Complete proof and audit order](notes/2026-11-21-024500-four-input-four-output-theorem.md), [exact colored-table filter](notes/2026-11-21-four-output-table-audit.py), [independent interpolation and trace check](notes/2026-11-21-four-output-independent-check.py).

Dependencies: none.

### 45. Central fibres and a uniform top/socle cut detect strict wildness and endo-wildness

Status: proved/agent (FDA23-011 partial, independent audit pending)

Statement: Over any field, each property descends to a single rational central fibre and to a quotient by the ideal invisible between complementary top and socle supports. A dimension-minimal basic counterexample has scalar centre and a cut in which every nonzero two-sided ideal meets the selected off-diagonal corner. If every module detected by an ideal contains a fixed E and surjects onto a fixed F, either its quotient or the simultaneous Hom-perpendicular to E and F witnesses the entire property.

Evidence: [Finite-product and central-character proof](notes/2026-11-21-030100-endo-wild-central-fibres-and-socle-cuts.md).

Dependencies: none.

### 46. A two-arrow three-dimensional detecting corner cannot give a minimal two-simple counterexample

Status: proved/agent (FDA23-011 partial, independent audit pending)

Statement: For split basic algebras, a one-top one-socle corner of dimension at most two cannot realize all endomorphism rings in that cut. On the split two-simple minimal-counterexample stratum with two forward arrows and three forward path coordinates, one active one-dimensional endpoint radical gives strict wildness. One active two-dimensional endpoint radical or two active endpoints preclude endo-wildness. The statements hold over every field, including finite fields.

Evidence: [Pencil reduction, five-leaf functor and two-sided splitting](notes/2026-11-21-030100-endo-wild-central-fibres-and-socle-cuts.md), [finite-field Hom-equation check](notes/2026-11-21-endo-wild-five-leaves-f2.py).

Dependencies: Claim 45.

### 47. One arrow out of a square-zero local endpoint has an exact strict-wildness threshold

Status: proved/agent (FDA23-011 partial, independent audit pending)

Statement: Over any field, for q loops at a source-side vertex with all two-loop products zero and one free arrow to a sink, endo-wildness and strict wildness both hold exactly when q≥3. Merging the vertices of a fixed top/socle partition preserves its Hom spaces but can create strict wildness even from a representation-finite algebra.

Evidence: [One-arrow proof and gluing obstruction](notes/2026-11-21-032707-one-arrow-and-vertex-identification.md).

Dependencies: Claim 45.

### 48. Large indecomposable modules descend over separable semisimple quotients

Status: proved/agent

Statement: For a finite Galois extension L/k of degree m, restriction of an A_L-module of infinite dimension κ with local endomorphism ring decomposes into at most m indecomposables, each of k-dimension κ. Each resulting isoclass comes from at most m input isoclasses. Thus for a representation-infinite finite-dimensional k-algebra with separable semisimple quotient the split construction yields at least 2^κ distinct indecomposables of dimension κ.

Evidence: [Split construction, Galois argument and inseparable obstruction](notes/2026-11-21-032707-large-modules-separable-descent-and-ideal-diamonds.md).

Dependencies: none.

### 49. A nondistributive ideal lattice gives large indecomposables over every field

Status: proved/agent

Statement: For a finite-dimensional k-algebra with nondistributive two-sided ideal lattice and every infinite κ there are 2^κ pairwise nonisomorphic indecomposables of dimension κ with local endomorphism rings. In the basic quotient C with a pair of isomorphic simple radical ideals, the construction has residue division algebra End_C(P)/rad End_C(P) for the projective P at the common right support, and radical exponent at most the Loewy length of C. The same family size and locality hold for a finite indecomposable P with two disjoint nonzero End(P)-stable submodules isomorphic equivariantly, killed by rad End(P), and with Ext¹(P,U)=0 for one of the two submodules U.

Evidence: [Ideal diamond, morphism equations and module test](notes/2026-11-21-032707-large-modules-separable-descent-and-ideal-diamonds.md).

Dependencies: none.

### 50. Geometric fully faithful Kronecker embeddings give large indecomposables over every ground field

Status: proved/agent

Statement: For a purely inseparable extension L/k of finite degree d and an A_L-module X with finite-dimensional endomorphism algebra, dim_L End_A(Res X) ≤ d dim_L End_{A_L}(X), using postcomposition by L. Vanishing Hom in one direction survives restriction. In particular a fully faithful exact embedding of finite Kronecker modules over the algebraic closure into mod A_bar gives 2^κ nonisomorphic indecomposables of every infinite dimension κ over k.

Evidence: [Purely inseparable Hom bound and finite bimodule descent, §6](notes/2026-11-21-032707-large-modules-separable-descent-and-ideal-diamonds.md).

Dependencies: Claim 48 (finite Galois restriction).

### 51. A derivation on the radical layer of a local algebra

Status: proved/agent

Statement: For a local radical-square-zero quotient with finite purely inseparable residue field D/k and radical of bimodule length two, the top and radical of a module can realize the ordinary k-Kronecker arrows (1⊗α, 1⊗β+δ⊗α) for every spanning pair (α,β) over k, with δ the derivation describing the right action in an adapted basis. On the rigid family of §7 the resulting modules split into finitely many indecomposables and a selected dimension-κ summand occurs for at most [D:k] labels.

Evidence: [Derivation form, finite Kronecker filtrations and summand count, §7](notes/2026-11-21-032707-large-modules-separable-descent-and-ideal-diamonds.md).

Dependencies: none.

### 52. Product-four bimodules and loop-finite algebras have large orthogonal families over every field

Status: proved/agent

Statement: For every infinite cardinal κ, a finite-dimensional product-four bimodule algebra over any field has 2^κ mutually Hom-orthogonal modules of dimension exactly κ, all with one fixed finite-dimensional division endomorphism algebra. The same conclusion holds for every representation-infinite loop-finite finite-dimensional algebra. This includes inseparable residue fields in all three product-four valuations.

Evidence: [Four closed points, ordinary module transfer, embedding and descent](notes/2026-11-21-035559-product-four-large-modules.md).

Dependencies: none.

### 53. Arbitrary residue division rings in representation-infinite radical-square-zero algebras

Status: proved/agent

Statement: If a corner C of a quotient of a finite-dimensional k-algebra A has representation-infinite C/rad²C, then A has 2^κ pairwise nonisomorphic indecomposables of dimension exactly κ for each infinite κ. The resulting endomorphism rings have square-zero radical and finite division quotient. In particular this covers every representation-infinite local finite-dimensional algebra over any field.

Evidence: [Valued hereditary input and projective-cover lifting for arbitrary modules](notes/2026-11-21-040615-nonsplit-radical-square-zero.md).

Dependencies: Claim 52.

### 54. A valued two-sided socle test transfers arbitrary-dimensional hereditary families

Status: proved/agent

Statement: If T is a two-sided ideal in the radical of a finite-dimensional algebra R over any field, JT=TJ=0, and the bipartite hereditary algebra of T over R/J is representation-infinite, then R has at least 2^κ pairwise nonisomorphic indecomposable modules of dimension exactly κ for every infinite κ. The lifts have nilpotent endomorphism radical bounded by the Loewy length of R.

Evidence: [Higher paths and inseparable coefficients, §1](notes/2026-11-21-041617-higher-paths-and-inseparable-coefficients.md).

Dependencies: Claim 53 (hereditary input).

### 55. Restricting extended families to an intermediate coefficient algebra separates all labels

Status: proved/agent

Statement: Let B⊆D⊆B⊗_k E, with E/k finite and B finite-dimensional. Any 2^κ nonisomorphic local-ended B-modules of dimension κ supply 2^κ nonisomorphic indecomposable D-modules of dimension κ, for infinite κ. This gives a path-relation test for species with unequal purely inseparable vertex fields and a representation-infinite ordinary split quotient of the path algebra.

Evidence: [Higher paths and inseparable coefficients, §2](notes/2026-11-21-041617-higher-paths-and-inseparable-coefficients.md).

Dependencies: Claim 48 for the split application.

### 56. Central coefficients or large valuations in characteristic at least five

Status: proved/agent

Statement: Suppose char k≥5 and a finite-dimensional basic algebra has division vertex corners or sections of the semisimple quotient and first radical bimodule. After finite Galois extension and basic reduction each connected component has a common central coefficient field lifting its vertex fields, or a bimodule of valuation product ≥4 occurs between two vertices. The bimodules tested are whole off-diagonal corners in the division case and the separated first radical layer in the section case.

Evidence: [Higher paths and inseparable coefficients, §§3–4](notes/2026-11-21-041617-higher-paths-and-inseparable-coefficients.md).

Dependencies: none.

### 57. A serial source yields an incoming flag in all dimensions, including a minimal inseparable affine E6 example

Status: proved/agent

Statement: For a triangular algebra with local two-sided chain source R and outgoing bimodule killed by rad R, replacing R by its residue division algebra and an incoming flag of length Loewy(R)−1 preserves indecomposable isoclasses on the monic-arm subcategory and exact infinite dimensions. In particular the explicit noncentral-coefficient distributive minimal representation-infinite algebra in §2 has 2^κ nonisomorphic indecomposables of dimension κ over each indicated imperfect ground field. Each of its three minimal ideal quotients is representation-finite.

Evidence: [Serial source flags, minimal example, and replacement, §§1–2](notes/2026-11-21-043233-serial-source-flags-and-minimal-inseparable-example.md).

Dependencies: Claim 53 for the arbitrary-field hereditary input.

### 58. A triangular extension detects only the truncated chain ring through which its bridge acts

Status: proved/agent

Statement: Two local two-sided chain source rings of the same length n, with identified mth radical truncations and the same bridge through that truncation, give triangular algebras with identical indecomposable isoclasses under a dimension-preserving correspondence. This holds on arbitrary modules and permits an arbitrary finite-dimensional target algebra.

Evidence: [Serial source flags, minimal example, and replacement, §3](notes/2026-11-21-043233-serial-source-flags-and-minimal-inseparable-example.md).

Dependencies: Claim 57 for the cyclic decomposition.

### 59. Four left-socle factors of a finite module suffice to encode a large Kronecker family

Status: proved/agent

Statement: Let X be finite indecomposable with E=End_A(X), and W fully invariant in soc X∩rad X. If W has composition length at least four for the joint action of A and E and Ext¹(X,S)=0 for each left simple constituent S of W, each infinite κ supports 2^κ nonisomorphic indecomposables of dimension κ with local endomorphism rings, residue division algebras embedding into E/rad E and radical exponent bounded by the Loewy length of E.

Evidence: [Serial source flags, minimal example, and replacement, §4](notes/2026-11-21-043233-serial-source-flags-and-minimal-inseparable-example.md).

Dependencies: Claim 52 for the four-subspace family.

### 60. Simultaneous split replacement at chain vertices with annihilated off-diagonal radicals

Status: proved/agent

Statement: With a common field F, truncated polynomial graded vertex rings, central off-diagonal bimodules annihilated by both endpoint radicals and the specified socle identifications, replacing the vertex rings by their split truncated polynomials preserves indecomposable isoclasses and exact infinite dimension.

Evidence: [Serial source flags, minimal example, and replacement, §5](notes/2026-11-21-043233-serial-source-flags-and-minimal-inseparable-example.md).

Dependencies: Claims 48, 53, 56 and 57.

### 61. Restriction modulo a finite module over a finite purely inseparable extension

Status: proved/agent

Statement: For finite purely inseparable L/k of degree d, suppose H=End(X)/[L⊗C] is left Noetherian for an A_L-module X and a finite A-module C, where brackets mean factorization through arbitrary sums of copies. Restriction to A is a member of Add C plus finitely many indecomposables. If H is left Artinian the latter have local ends and number at most d times the left length of H.

Evidence: [Proof, §1](notes/2026-11-21-045457-one-large-summand-after-restriction.md).

Dependencies: none.

### 62. Extracting a large summand and a faithful obstruction to naive descent

Status: proved/agent

Statement: Under Claim 61 an ideal annihilating C with sufficiently large image on X detects a large summand. Alternatively, if End(C)ᵒᵖ after extension is representation-finite and X is indecomposable of dimension κ>max(|L|,ℵ₀), a summand has dimension κ. A module over the algebraic closure with such a finite model retains that summand on restriction. Without these controls a faithful module over a distributive minimal representation-infinite algebra can split solely into copies of one finite module on restriction from the closure, even for arbitrarily large indecomposable input.

Evidence: [Proof, §§2–4](notes/2026-11-21-045457-one-large-summand-after-restriction.md).

Dependencies: Claim 61.

### 63. Two-sided radical action on a two-layer distributive corner

Status: proved/agent

Statement: In the distributive chain-ring setting after the finite separable reduction and the finite two-vertex type test, let a nonzero off-diagonal corner be annihilated by the squares of both endpoint radicals, with both radicals acting nontrivially. The corner comes from an isomorphism of the two truncated endpoint rings when the residue fields agree. For nested unequal residues of degree p it comes from an embedding of the smaller truncated ring into the larger, of valuation one on a uniformizer.

Evidence: [Proof, §1](notes/2026-11-21-045950-two-active-corners-and-square-zero-coefficients.md).

Dependencies: Claims 53 and 56.

### 64. Regular square-zero coefficient rings tensored with constant algebras

Status: proved/agent

Statement: Let S be a finite-dimensional local k-algebra with radical J, J²=0, F=S/J a field and J the regular F-bimodule. For a central subfield k₁ of S and a finite-dimensional k₁-algebra B₁ suppose every F⊗_{k₁}B₁-module has a k₁-model. Then S⊗_{k₁}B₁ and (F[ε]/ε²)⊗_{k₁}B₁ have matching indecomposable isoclasses in arbitrary dimensions, preserving k-dimensions and locality of endomorphism rings.

Evidence: [Proof, §§2–3](notes/2026-11-21-045950-two-active-corners-and-square-zero-coefficients.md).

Dependencies: Claim 57.

### 65. A Laurent determinant detects all diagonal simple self-extensions

Status: proved/agent (FDA23-037 partial, independent audit pending)

Statement: For a basic finite-dimensional k-algebra with radical J, primitive e and D=eAe/eJe, put M=e(J/J²)e. If M/[D,M] is nonzero then the simple at e has both infinite projective and infinite injective dimension. This detects exactly the part diagonal over the separable subfield of Z(D). It proves the strong no-loop implication whenever Z(D)/k is purely inseparable, in particular over every separably closed field.

Evidence: [Proof and method boundaries, §§1–2](notes/2026-11-21-052628-no-loop-laurent-determinant.md).

Dependencies: The filtered local resolution method of Igusa–Liu–Paquette and Vaserstein’s semilocal Whitehead determinant theorem.

### 66. Localized tests for Galois-twisted first extensions

Status: proved/agent (FDA23-037 partial, independent audit pending)

Statement: For a simple with residue field F, a group action on A inducing a Galois action on F with purely inseparable fixed field over k reduces strong no-loop to Claim 65. If a supported quotient is F[x;σ]/(xᵐ) for σ of order r<m, an ordinary determinant detects the loop. If F/k is finite separable and the projection eAe→F[x;σ]/x² onto a supported quotient has an algebra section, the induced Hochschild map detects it for every r>1.

Evidence: [Proof and method boundaries, §§3–4](notes/2026-11-21-052628-no-loop-laurent-determinant.md).

Dependencies: Claim 65 and additivity of Hochschild homology on right-perfect bimodules.

### 67. Bounded completion of a separably twisted square-zero loop

Status: proved/agent (FDA23-037 partial, independent audit pending)

Statement: For the two-simple F/k quadratic model with rational exterior vertex f and (fJf)²=0, existence of any finite projective square-zero stabilization is equivalent to the three displayed matrix tests at even rank ≤dimₖ eAf+dimₖ fAe. The universal module correction also works on the appropriate side when its higher complementary Tor with the supported quotient vanishes.

Evidence: [Proof and hypotheses, §§1–2](notes/2026-11-21-054704-separable-loop-completions-and-orbit-test.md).

Dependencies: Claims 65–66.

### 68. Connecting class for the quadratic twisted quotient

Status: proved/agent (FDA23-037 partial, independent audit pending)

Statement: For a supported B=F[x;σ]/x² with F/k separable quadratic, the image on HH₁ from the chosen separable-residue source C is nonzero precisely when (a−σ(a))x₀² lies in [C,ker q] for a∉k. Success excludes finite pd and id. A bridge trace-pairing family separates this from the projective completion, and an absolute-bar calculation checks six instances.

Evidence: [Proof and hypotheses, §§3, 5](notes/2026-11-21-054704-separable-loop-completions-and-orbit-test.md).

Dependencies: Claim 66 and the Hochschild bar complex.

### 69. A graded orbit restriction on finite-projective-dimension simples

Status: proved/agent (FDA23-037 partial, independent audit pending)

Statement: In a radical-graded finite-dimensional algebra after finite separable splitting as in the proof, a descent permutation g whose moved simples all have finite pd has no first-layer arrow from a moved vertex i to g(i). A relative grading with isolated moved blocks in degree zero suffices for the degree-one test. In particular the strong no-loop conjecture holds at a separable quadratic vertex with all others split for every radical-cube-zero algebra.

Evidence: [Proof and hypotheses, §4](notes/2026-11-21-054704-separable-loop-completions-and-orbit-test.md).

Dependencies: Claim 65 for diagonal loops, and graded minimal projective resolutions.

### 70. A filtered semilinear symmetry gives a skew Laurent obstruction

Status: proved/agent (FDA23-037 partial, independent audit pending)

Statement: For a supported quadratic twisted dual-number quotient, a filtration-preserving β-semilinear chain map on the localized horseshoe complex inducing a unit on the augmentation rules out finite injective dimension. The opposite complex tests projective dimension. The detecting unit uses the central square-zero element x s⁻¹ in the skew Laurent algebra.

Evidence: [Proof and hypotheses, §6](notes/2026-11-21-054704-separable-loop-completions-and-orbit-test.md).

Dependencies: Claim 65, Vaserstein’s local K₁ theorem and separability of F/k.

### 71. The filtered Cartan orbit difference need not have a polynomial inverse

Status: proved/agent (FDA23-037 obstruction, independent audit pending)

Statement: A rational algebra of global dimension two with one quadratic residue vertex and three split vertices has split radical-graded Cartan scalar 1−t²+t³ on the conjugate difference.

Evidence: [Proof and scope](notes/2026-11-21-062259-filtered-quadratic-orbit-cartan.md).

Dependencies: Galois descent and the explicitly exhibited projective resolutions.

### 72. A rank bound at a two-loop Frobenius corner

Status: proved/agent (FDA23-045 subclass, independent audit pending)

Statement: For an algebraically closed field, local Frobenius R with layers (1,2,1), and a generator G with r indecomposable summand types, finite global dimension of End(G) is at most r+2. After the common syzygy normalization in the proof it is finite exactly for saturated regular lengths and an adjacent transjective pair or total regular maxima equal to transjective diameter plus two; an all-regular nonprojective part is excluded.

Evidence: [Proof and scope](notes/2026-11-21-062259-two-loop-frobenius-generator-bound.md).

Dependencies: Kronecker canonical form and the generator-cogenerator approximation criterion.

### 73. Global dimension after enlarging an Auslander generator of dimension at most three

Status: proved/agent (FDA23-045 structural reduction, independent audit pending)

Statement: For a generator-cogenerator M with gldim End(M)≤3, B=End(M⊕X) and nonzero C=B/BeB at the M-idempotent, gldim C≤gldim B≤gldim C+4. Every finite-dimensional algebra occurs as C at one fixed three-loop Frobenius corner over an algebraically closed field. The regular-module encoding of Orlov’s two-simple inputs has unbounded symmetrized Euler determinant. For the line-chain subspace arrangements with two forward arrows and m reverse arrows, every three-arrow realization is excluded from giving an unbounded subsequence in one derived class.

Evidence: [Proof and scope](notes/2026-11-21-062855-generator-quotient-and-wild-corner.md).

Dependencies: Right approximations, the split integral Euler form and Orlov’s Theorem 4.11 and Example 4.14.

### 74. Fixed projective summands and explicit alternating tilting mutations

Status: proved/agent, partial for FDA23-045, independent audit pending.

Statement: For d finite, a repeated left mutation with retained W is tilting past d exactly when νW lies in thick(W). Equality ν thick(W)=thick(W) preserves d; proper containment would force unbounded spread and an asymmetric Gorenstein corner. For arbitrary tilting completions with a single omitted projective, either there are at most 2d+1 basic completions or every completion has global dimension d. An explicit five-simple alternating orbit attains exactly 3 and 4. From its 153-dimensional member a different tilting step at I₂ reaches global dimension 5, witnessed by a degree-five simple Ext of dimension 23. A right mutation with approximation C^28→P₂ then reaches 6, by a 23-dimensional sixth Ext. Both regular-vertex branches from the 153-dimensional member have global dimension 4.

Evidence: [Proof, exact mutation triangles and simple Ext test](notes/2026-11-21-065641-fixed-summand-tilting-completions.md).

Dependencies: Claim 73 for the five-simple construction.

### 75. Uniform Serre bounds across all tilting hearts in two classes

Status: proved/agent, partial for FDA23-045, independent audit pending.

Statement: If ν^ℓ=[m]φ* with ℓ>0 and φ in component of geometric order h, every derived representative has global dimension at most mh, over any field. A smooth projective model with N generating sections of ω^(-t) (respectively ω^t) gives the bound stN−N+1 (respectively stN+N−1), for s=dim X≥1 and t≥1. Projective s-space gives s².

Evidence: [Proof and comparison with existing twisted fractionally Calabi–Yau results](notes/2026-11-21-065641-serre-bounds-in-every-tilting-heart.md).

Dependencies: Serre duality and generation by sections, with source comparisons in the evidence.

### 76. Two extremal tilts reach seven and all completions of the common three projectives are bounded

Status: proved/agent, partial for FDA23-045, independent audit pending.

Statement: In the five-simple class of Claim 74, both increasing tilts from its global-dimension-six heart have global dimension seven, with a 23-dimensional seventh Ext. Neither admits an immediately increasing single-vertex tilt. Keeping the three original projectives at 1,4,5 bounds the global dimension of every tilting completion by 25, independently of how it is reached. The proof uses the real-root boundary modules for a three-arrow Kronecker quotient, tested with two successive Serre powers. A unique maximal Ext pair at distinct simples persists under any strictly increasing ordinary single-vertex step, with the same two labels and the same multiplicity.

Evidence: [Proof, exact obstructions, uniform bound and reproduction](notes/2026-11-21-072123-two-extremal-mutations-and-uniform-completion-bound.md).

Dependencies: Claim 74.

### 77. Bounded dimensions from second syzygies on a fixed quiver

Status: proved/agent, partial for FDA23-041, independent audit pending.

Statement: For arbitrary finite-global-dimension quotients a uniform lower bound on the simple Euler entries is equivalent to a uniform dimension bound. A finite list of projective Euler rows for summands in the second syzygies suffices. At global dimension at most 3 one sufficient nonmonomial condition is bounded vertex-deletion dimensions and bounded top length for each indecomposable second-syzygy summand. The unrestricted implication remains open.

Evidence: [Order comparison, vertex induction, effective bound and scope](notes/2026-11-21-074639-fixed-quiver-monomial-global-dimension-three.md).

Dependencies: The projective-resolution comparison in the evidence. The monomial bound is subsumed by Claim 102.

### 78. Tensor products of representation-infinite factors obstruct cluster tilting

Status: proved/agent

Statement: Over an algebraically closed field of infinite transcendence degree over its prime field, a tensor product of d≥2 representation-infinite finite-dimensional algebras admits no d-cluster tilting subcategory of finite modules. The same holds for an algebra with this tensor product as a corner or algebra retract. The tubular tensor square of auslander-questions:80 and its trivial extension have no 2-cluster tilting subcategory over ℂ. On either algebra over any characteristic-zero field, such a subcategory would have unbounded approximation dimensions on a 36-dimensional rational family and therefore infinite type.

Evidence: [Deformation classes, rigid resolutions and the explicit tubular tester](notes/2026-11-26-090208-deformation-classes-obstruct-cluster-tilting-in-tensor-products.md).

Dependencies: Bongartz's polynomial representation embedding and rigid-module descent.

### 79. Higher translates exclude individual localized sl₂ modules

Status: proved/agent

Statement: Over a characteristic-zero field, no subcategory equal to both of its Ext¹-perpendiculars on the three- or four-vertex homogenized sl₂ algebra contains a nonzero module built from a finite sl₂ representation with identity t-arrows. In the three-vertex case the nonsplit extension of τ₂X(V) by X(V) has middle term the restriction of the last four-vertex injective tensored with V.

Evidence: [The translate and the nonsplit extension](notes/2026-11-26-090302-higher-translation-excludes-the-sl2-semibrick.md).

Dependencies: The four-vertex Chevalley–Eilenberg resolution and its regular Ext profile, higher Auslander–Reiten duality.

### 80. Infinite 2-precluster tilting on a symmetric algebra

Status: proved/agent

Statement: Over ℂ and over the algebraic numbers, the symmetric trivial extension of the tubular tensor square of auslander-questions:80 has an infinite 2-precluster tilting subcategory P. P detects all products of ordinary point modules by first extensions and admits further infinite precluster enlargements. Any 2-cluster tilting completion must add infinitely many indecomposable classes beyond P.

Evidence: [Construction, point modules and the completion obstruction](notes/2026-11-26-090416-infinite-tubular-precluster-tilting-and-completions.md).

Dependencies: auslander-questions:80, Iyama–Solberg reduction, the two-term presilting summand bound.

### 81. Moving weight lines exclude infinite sl₂ families from rigid approximation subcategories

Status: proved/agent

Statement: Over a characteristic-zero field, a rigid subcategory with either approximation property contains only finitely many of the specified sl₂ modules on the 21-, 56- or 3249-dimensional algebras. More generally the assertion holds after inflation from the three- or four-vertex algebra along an SL₂-equivariant quotient. Over an uncountable algebraically closed field of characteristic zero it holds for any such quotient.

Evidence: [Weight-line test and equivariance of the all-degree realization](notes/2026-11-26-090902-weight-lines-obstruct-approximations-of-sl2-families.md).

Dependencies: brick-conjectures:8 and enomoto-questions:19 for the specified realizations.

### 82. Endolength Brauer–Thrall and generic existence for Artin algebras

Status: proved/agent

Statement: An Artin algebra A is representation-infinite exactly when it admits a generic module (indecomposable of infinite length and finite length over its endomorphism ring). In infinite type every positive multiple of some positive endolength b occurs for infinitely many finite indecomposables up to isomorphism. If A is finite over a central commutative Artinian local ring O with infinite residue field k, one can fix b and a nonzero composition vector d with exactly |k| classes at simultaneous vector nd and endolength nb for every n≥1.

Evidence: [Every multiple of one endolength](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-042355-every-multiple-of-one-endolength.md) and [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) using Qiyue Tang, [hexagon:2612.00327v2](https://hexagonmath.org/2612.00327v2), with a new subspace theorem replacing the input affected by the [deletion issue](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012548-deletion-and-the-first-family.md). [Earlier v1 audit and CB92](notes/2026-12-04-085536-tang-endolength-brauer-thrall.md).

Dependencies: brauer-thrall-ii-simpler-proof:12 and CB92, Section 9.6.

### 83. Finite global dimension can grow quadratically in algebra dimension

Status: proved/literature

Statement: For h≥0 and N≥2, over every field k with at least N elements there is a split basic bound-quiver algebra of dimension 8h+4N+8 and global dimension N(h+3)−1. Its Gabriel quiver is loopless and its radical has fourth power zero. Over each infinite field the ratio of its global dimension to its dimension is unbounded.

Evidence: Tang, [hexagon:2612.00441v1](https://hexagonmath.org/2612.00441v1), Part VII. [Proof audit](notes/2026-12-04-235711-tang-eight-counterexamples.md#vii-finite-global-dimension-greater-than-algebra-dimension).

Dependencies: none within this catalog.

### 84. A single endomorphism algebra detects strict wildness

Status: proved/literature

Statement: For a finite-dimensional k-algebra over any field k, realizing every finite-dimensional k-algebra as the endomorphism algebra of a finite module is equivalent to realizing T(kK₃)ᵒᵖ alone, where T denotes the trivial extension and K₃ the three-arrow Kronecker quiver. Both are equivalent to strict wildness over k, witnessed by an exact fully faithful tensor functor on finite-dimensional k⟨x,y⟩-modules with a right finite-free bimodule.

Evidence: Tang, [hexagon:2612.00452v1](https://hexagonmath.org/2612.00452v1), Part III. [Proof audit](notes/2026-12-05-144830-tang-endo-wildness-and-fixed-quiver.md).

Dependencies: none within this catalog.

### 85. Embeddings on a fixed quiver with five arrows in each direction

Status: proved/literature

Statement: Let B be split basic over any field k with finite global dimension, n ≥ 3 vertices, a loopless Gabriel quiver and b arrows. It embeds unitally, preserving the vertex idempotents, in a split basic algebra of global dimension at most gldim B + 2b + 5n(n−1) on the loopless quiver with five arrows for each ordered pair of distinct vertices. A monomial B admits a monomial target. For n = 3 the dimensions of admissible monomial quotients of finite global dimension on that fixed quiver are unbounded.

Evidence: Tang, [hexagon:2612.00452v1](https://hexagonmath.org/2612.00452v1), Part IV. [Proof audit](notes/2026-12-05-144830-tang-endo-wildness-and-fixed-quiver.md).

Dependencies: none within this catalog.

### 86. A loop at finite global dimension

Status: proved/literature

Statement: A finite-dimensional F₂-algebra A of finite global dimension admits a three-dimensional simple right module L with End_A(L) ≅ F₈ and Ext¹_A(L,L) ≠ 0. This refutes the universal no-loop and strong no-loop conjectures for Artin algebras, already over F₂.

Evidence: [hexagon:2612.01270v1](https://hexagonmath.org/2612.01270v1), TeX 115–138, 193–884. [Proof audit](notes/2026-12-13-081238-tang-no-loop-audit.md).

Dependencies: none within this catalog.

### 87. Unbounded global dimension in one derived class

Status: proved/literature

Statement: For every field k there exist finite-dimensional k-algebras Bₙ (n ≥ 0), all of finite global dimension and k-linearly derived equivalent to Γ = B₀, and an integer 0 ≤ c ≤ d = gldim Γ such that gldim Bₙ = n+c for every n ≥ d−c. Thus one class realizes every integer ≥ d, refuting FDA23-045.

Evidence: [hexagon:2612.02198v1](https://hexagonmath.org/2612.02198v1), Theorem 1.1, TeX 77–93, 2041–2058. [Proof audit](notes/2026-12-15-210348-tang-unbounded-global-dimension.md).

Dependencies: Claims 88 and 89.

### 88. Completing a marked silting generator to a tilting generator

Status: proved/literature

Statement: In a smooth proper idempotent-complete dg-enhanced k-linear triangulated category over a field, let u ⊕ q be a silting generator with RHom(u ⊕ q,q) concentrated in degree zero, RHom(u,u) in [−a,0] for an integer a ≥ 0, and ΛU ⊆ U for inverse Serre Λ and U = thick(u). After at most `a` steps, each adjoining one exceptional source, the resulting smooth proper category has a tilting generator P ⊕ Q whose endomorphism algebra has finite global dimension. The new inverse Serre functor maps thick(P) into itself. Any object in `{}^⊥U ∖ U^⊥` survives in the corresponding difference, forcing strict inclusion.

Evidence: [hexagon:2612.02198v1](https://hexagonmath.org/2612.02198v1), Theorem 1.2, TeX 121–144, 1575–1863. [Proof audit](notes/2026-12-15-210348-tang-unbounded-global-dimension.md#from-silting-to-one-ordinary-algebra-15751863).

Dependencies: none within this catalog.

### 89. Exact growth under repeated right approximation

Status: proved/literature

Statement: Let Γ = P ⊕ Q be the right regular module of a finite-dimensional k-algebra of finite global dimension d with smooth proper enhanced perfect category and Serre functor S. Suppose S⁻¹ thick(P) ⊊ thick(P). Starting with X₀ = Q, take Xₙ₊₁ to be the fibre of any right add(P)-approximation of Xₙ. Every P ⊕ Xₙ is a tilting generator. If c is the largest r with term in degree −r outside add(P) in the minimal projective resolution of SP, then gldim End(P ⊕ Xₙ) = n+c for n ≥ d−c.

Evidence: [hexagon:2612.02198v1](https://hexagonmath.org/2612.02198v1), Theorem 1.3 and proof, TeX 148–165, 1606–1672, 1865–2036. [Proof audit](notes/2026-12-15-210348-tang-unbounded-global-dimension.md#mutations-and-the-exact-growth-law-18652058).

Dependencies: none within this catalog.

### 90. Simple dimensions for symmetric groups from orbital products

Status: proved/agent

Statement: For all modular symmetric groups, a unitriangular system with the multinomial word counts on the right gives every simple dimension. Its coefficients are obtained one partition at a time by prime-field linear algebra on intersection tables. At tail size at most r and n > 2r the coefficient table depends only on n modulo the smallest p-power greater than r, and the calculation of its entries has size bounded solely in terms of r.

Evidence: [Integral factorization](notes/2026-12-23-140331-factoring-permutation-maps-through-the-larger-shapes.md) and [column completion and formula](notes/2026-12-23-140331-simple-dimensions-by-completing-the-orbital-matrices.md).

Dependencies: none within this catalog.

### 91. All first extensions of symmetric group simples from one column

Status: proved/agent

Statement: For p-regular partitions λ, μ of n, set r = (n−λ₁)+(n−μ₁)+4. The first-extension dimension is the middle dimension minus the two ranks in a three-term complex constructed on the first column of Claim 90. It uses only the partitions and characteristic, with linear systems of size bounded in terms of r. For fixed tails and n ≥ 2r the dimension is periodic with period dividing the least p-power greater than r.

Evidence: [Transposition presentation and exact projection](notes/2026-12-23-140331-first-extensions-from-the-column-for-the-trivial-representation.md).

Dependencies: Claim 90.

### 92. A path rank test for degeneration to a special biserial algebra

Status: proved/agent

Statement: Over an algebraically closed field, a finite-dimensional algebra degenerates to a special biserial algebra exactly when one of the finite list of corner dimension and coefficient rank tests in the proof passes. Only pairs of maximal paths going around one successor cycle with identical arrow counts need be allowed. The test with unrestricted pairs and specified scalars treats each prescribed limit. Both basic limits and arbitrary matrix enlargements are covered.

Evidence: [Rank criterion and path list](notes/2026-12-23-141019-which-algebras-degenerate-to-special-biserial-algebras.md) and [uniform bound on coefficient products](notes/2026-12-23-141019-a-coefficient-rank-test-for-zero-and-nonzero-coordinates.md).

Dependencies: none within this catalog.

### 93. Which algebras arise by varying relations in a fixed finite algebra

Status: proved/agent

Statement: Over an algebraically closed field a family in the sense of Crawley-Boevey's Theorem B, with some fixed finite-dimensional ambient algebra, special quotient B and general quotient A, exists exactly when a quotient B′ of B is an ordinary degeneration of A with the same semisimple quotient as A. Thus for existence with special biserial B one uses only the block-preserving tests of Claim 92. The three-leaf outward star distinguishes the two conventions.

Evidence: [Radical families and a fiber product](notes/2026-12-23-141019-deforming-relations-in-a-fixed-finite-algebra.md).

Dependencies: Claim 92 for the rank test.

### 94. Irredundant recursive classification of minimal Cartan basis obstructions

Status: proved/agent

Statement: In every dimension over an algebraically closed field, all minimal obstructions are matrix enlargements of the one-symbol extensions of smaller hereditarily based tables in the proof. A graph of composable pairs gives the free scalars. Finite rank conditions produce parameter sets in bijection with the isomorphism classes, with reconstruction by splitting a product of linear forms. Every obstruction degenerates along a line to a table all of whose quotients admit the basis.

Evidence: [Extension list and completeness](notes/2026-12-23-141504-minimal-cartan-obstructions-by-adding-one-radical-symbol.md) and [rank filters, removal of repetitions and reconstruction](notes/2026-12-23-141504-irredundant-parameters-for-the-one-symbol-list.md).

Dependencies: [Coefficient bound](notes/2026-12-23-141019-a-coefficient-rank-test-for-zero-and-nonzero-coordinates.md) used in Claim 92.

### 95. Wild monomial algebras have a bounded wild quotient

Status: proved/agent

Statement: Over an algebraically closed field a finite-dimensional basic monomial algebra is wild iff the labelled tree test in the proof succeeds on some branching tree of at most ten vertices. Wildness is detected modulo the ninth radical power. A wild algebra in this class has a wild monomial quotient with at most ten vertices, nine arrows, dimension 55 or less and Loewy length at most nine.

Evidence: [Lifted paths and the quotient on their images](notes/2026-12-23-162942-tame-monomial-algebras-and-labelled-trees-on-ten-vertices.md).

Dependencies: None.

### 96. The Tits implication by quiver, radical layers and girth

Status: proved/agent

Statement: Over an algebraically closed field, uniform validity of the Tits implication for an acyclic quiver, optionally with prescribed corner radical layers, is decided by the finite forbidden monomial tests in the proof. For relations generated in lengths at most m≥2, girth greater than m+8 suffices and is sharp for each m. A triangular algebra monomial modulo the ninth radical power is tame iff that quotient is tame, hence in this class minimal wild algebras satisfy all the bounds of Claim 95.

Evidence: [Uniform tests, minimality and the equality examples](notes/2026-12-23-162942-the-tits-implication-for-presentation-classes-and-sharp-girth.md).

Dependencies: Claim 95.

### 97. Nagase classification for split radical-square-zero algebras

Status: proved/agent

Statement: Over any field the split basic minimal wild algebras with radical square zero are partial source-sink matchings on the thirteen bipartite graphs in the proof. For Nagase minimality require a nonempty matching and nonpositivity of the inverse symmetric form on the Euler functionals of all positive roots of the unmatched subgraph. A failed quadratic test gives a full exact embedding from a wild algebra of rank one less. Even abstract full exact embeddings are covered.

Evidence: [Minimal graphs, field and embedding arguments](notes/2026-12-23-164016-split-minimal-wild-algebras-with-radical-square-zero.md) and [the perpendicular test](notes/2026-12-23-164016-nagase-minimality-from-matchings-and-quadratic-forms.md).

Dependencies: None.

### 98. Counts of the two minimal wild classes with radical square zero

Status: verified-computationally

Statement: In the full scope of Claim 97 there are 6,534 isomorphism classes of split basic minimal wild algebras and 5,409 Nagase-minimal ones. The latter have at most nine simple modules up to isomorphism and exactly 24 classes attain nine.

Evidence: [Counts by rank and graph, reproduction and checks](../../results/fd-atlas-problem-resolution/nagase-graphs.md).

Dependencies: Claim 97.

### 99. Faithful self-extensions and the minimum rank of a wild source

Status: proved/agent

Statement: Over any field every quotient-minimal wild algebra occurs on a faithful indecomposable with three independent self-extensions satisfying the matrix-unit test in the proof. For any wild algebra, the minimum number of simple classes of a wild source of a k-linear full exact embedding equals the minimum semibrick size filtering such an indecomposable for one of its quotients, viewed as a module over the original algebra.

Evidence: [Triple construction, matrix-unit test and finite Loewy truncations](notes/2026-12-23-165339-faithful-self-extensions-and-the-minimum-size-of-a-wild-source.md).

Dependencies: None.

### 100. Parametric classification of Nagase-minimal wild algebras

Status: proved/agent

Statement: Over any field the tables in the matrix list with the two deletions in the proof are exactly the Nagase-minimal wild algebras, with the indicated scalar choices for abstract or linear embeddings. Over algebraically closed fields either convention gives the irredundant parameter sets in Part II, one countable union of constructible tests minus another per dimension and rank. The minimum source rank is the least number of fixed semibrick factors giving positive dimension excess. Indices are unbounded.

Evidence: [Matrix list and geometric parameters](notes/2026-12-23-165339-matrix-and-geometric-lists-of-nagase-minimal-wild-algebras.md).

Dependencies: Claim 99 and [Ringel survey Claim 22](../ringel-combinatorial-survey/notes/2026-12-23-164733-counting-families-by-nilpotent-endomorphisms.md).

### 101. Prescribed global dimension by directed trails and component weights

Status: proved/agent

Statement: Let Q be a loopless finite quiver over any field and d≥2.
A quadratic monomial realization of global dimension d exists iff Q has
a directed trail of length d. For arbitrary ideals there is an exact
criterion through d=4, and in all degrees when the nonsingleton
strongly connected components are ordinary directed cycles or
two-vertex cycles with just one return arrow. In the latter class
every d from two through a weighted longest path in the condensation
occurs and no larger value occurs.

Evidence: [Trails, components and attachment](notes/2026-12-31-212545-prescribed-global-dimension-by-trails-and-component-weights.md)

Dependencies: Claim 19 for trace vanishing over arbitrary fields.

### 102. Uniform monomial dimension bounds on every quiver

Status: proved/agent

Statement: For every finite quiver Q and every d, monomial admissible
quotients with global dimension at most d have a computable common
dimension bound over all fields. Only finitely many normal path lists
occur. Thus the finite global dimensions among Tang's unbounded
monomial family on a three-vertex quiver are unbounded as well.

Evidence: [Repetition inside normal paths](notes/2026-12-31-212750-repetition-in-normal-paths-forces-long-projective-resolutions.md)

Dependencies: Claim 19 for trace vanishing, Claim 18 for the path
syzygy argument, Tang's family only for the final application.

### 103. Bounded lengths with finitely many branching orbits

Status: proved/agent

Statement: In a stable component in Liu's sense over an algebraically
closed field, if only finitely many τ-orbits have at least three
stable predecessors counting multiplicities, then infinitely many
modules of one length force shape ℤA∞. Outside this shape, on each
sufficiently far unbranched tail of a nonperiodic component in the
stated class at most 2^(3d−1) modules have length at most d.

Evidence: [Degree argument and antichains](notes/2026-12-31-213511-bounded-lengths-with-finitely-many-branching-orbits.md)

Dependencies: Liu's same-orbit theorem for finite orbit graph,
as located in the source note for Claim 7.

### 104. Rigid presentations on tubular tensor products and their trivial extensions

Status: proved/agent

Statement: Take the tensor product Λ of two canonical algebras of type
(2,2,2,2) at rational marked points and its trivial extension Γ. Assume
characteristic zero, odd characteristic with positive transcendence
degree, or characteristic three with both sets of marks projectively
equivalent to ∞,0,1,−1. Neither admits a 2-cluster tilting subcategory
of finite right modules. Some finite Λ-module has no presentation
0→U₁→U₀→M→0 with both terms rigid, and its inflation has none over Γ
with rigid direct sum of the terms. In characteristic zero over an
algebraically closed field a dense set of pairs of ordinary points
gives such modules of dimension 36. Over 𝔽₃ a tester has dimension 216.

Evidence: [Rigid complexes and a point on a Kummer surface](notes/2027-01-01-004731-rigid-presentations-and-points-on-kummer-surfaces.md)
and [the sixteen-point blowup](notes/2027-01-01-012151-rigid-presentations-and-the-sixteen-point-blowup-in-odd-characteristic.md) (constructing subagent iyama,
no independent audit or owner check).

Dependencies: K3 cone theorems and graded trivial extension equivalence,
with sources in the proofs.

### 105. Infinite maximal Ext-orthogonal families over every field

Status: proved/agent

Statement: Over every field k and for any n≥2 there is a symmetric
algebra Γ with exactly continuum many subcategories of finite right
modules equal to both their Ext-perpendiculars in degrees 1,…,n−1.
Every such subcategory has countably infinitely many indecomposable
classes. For |k|≥3 use the trivial extension of an n-fold tensor
product of canonical algebras of type (2,2,2,2) with rational marks,
of total dimension 2·16ⁿ. Over 𝔽₂ use the 𝔽₄ construction by
restriction, of dimension 4·16ⁿ. For trdeg at least n over the chosen
field of definition neither approximation property holds. The direct
sum is rigid in the specified degrees, answering FDA23-050 for n=2.

Evidence: [Simultaneous shifts after finite reductions](notes/2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md)
· [Higher perpendiculars and cardinalities](notes/2027-01-01-030542-infinite-families-equal-to-both-higher-perpendiculars-over-every-field.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: graded trivial extension equivalence as located there,
108, 110 and auslander-questions:63,98 for the additional restrictions.

### 106. Individual rigid presentations suffice for simultaneous cluster tilting

Status: proved/agent

Statement: In a Hom-finite Krull–Schmidt triangulated k-category with
D Ext¹(X,Y)≅Ext¹(Y,WX) for a triangle autoequivalence W and at most
countably many indecomposables up to isomorphism, suppose every object
is a cone of a map in some finite W-stable rigid additive subcategory
depending on the object. Then each prescribed finite W-stable rigid
subcategory lies in a 2-cluster tilting subcategory. If W has finite
orbits on indecomposables, existence of a 2-cluster tilting subcategory
implies the individual condition. With finite W-orbits it also suffices
and is necessary that every nonrigid X≅WX admit one nonzero X→X[1]
factoring through P[1] for some finite W-stable rigid subcategory P.
Equivalently every object must be a summand of an extension of two
sums of indecomposables, each individually belonging to a finite
W-stable rigid subcategory. With finite W-orbits, existence of a
finite list of such indecomposables sufficient for every object
characterizes finite 2-cluster tilting, even without countability.
For a self-injective algebra, if W permutes the nonprojective simples
and each such orbit is internally rigid, a finite 2-cluster tilting
object exists over any field. For stable categories of finite-
dimensional self-injective algebras all the individual criteria
above hold without countability. For these algebras over an
algebraically closed field, if rigid indecomposables have finite
W-orbits and a 2-cluster tilting subcategory exists, one can
choose it to work simultaneously over every extension admitting
any such subcategory. The possible transcendence degrees are
all cardinals or precisely 0 through some finite d.

Evidence: [Successive universal extensions](notes/2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md)
· [Separate rigidity and the finite criterion](notes/2027-01-01-013441-separately-rigid-summands-and-finite-cluster-tilting-by-socles.md)
(constructing subagent iyama, no independent audit or owner check)
· [All fields and simultaneous completions](notes/2027-01-01-055738-individual-rigid-presentations-over-arbitrary-fields-and-simultaneous-completions.md)
(Codex /root, no independent audit or owner check).

Dependencies: 116 for removing countability and for simultaneous
completions, 117 only for the additional cardinality assertion.

### 107. Infinite 2-cluster tilting exactly over the algebraic extensions of a prime field

Status: proved/agent

Statement: For each prime field F, including ℚ, there is one finite-dimensional
symmetric F-algebra Γ₀ such that for every extension k/F the category
of finite right (Γ₀⊗k)-modules has a 2-cluster tilting subcategory if and
only if k/F is algebraic. Every such subcategory has infinitely many
indecomposable isomorphism classes. This refutes Iyama's additive
generator assertion for n=2 with both approximations. Over ℚ and 𝔽₇
use the ordinary trivial extension Λ⋉DΛ of the fifth tensor power
of the canonical algebra of type (2,2,2,2) at ∞,0,1,−1. Characteristic
two uses type (3,3,3). The same assertions also hold for the
corresponding two-fold or three-fold trivial extensions.

Evidence: [Periodic complexes, elliptic divisors and rigid kernels](notes/2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md)
(constructing subagent iyama, no independent audit or owner check).
[All algebraic extensions of finite fields](notes/2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md)
(Codex /root, building on that proof, no independent audit or owner check).
[All algebraic extensions of the rationals](notes/2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md)
(constructing subagent iyama, no independent audit or owner check).
[Exclusion after adjoining one parameter](notes/2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md)
(Codex /root, no independent audit or owner check).
[The ordinary symmetric trivial extensions](notes/2027-01-01-023742-symmetric-algebras-with-infinite-two-cluster-tilting-over-precisely-the-algebraic-extensions.md)
(constructing subagent iyama, no independent audit or owner check).
[Iyama’s question](https://arxiv.org/abs/0803.2841v2), iyama.tex
496–517 and 1154–1181.

Dependencies: 106, the graded trivial extension equivalence and
intrinsic formality of the Laurent algebra, Waterhouse Theorem 4.1(5)
for p≡1 modulo four, with locators in the proofs.

### 108. Rigid generation, Oppermann dimension and sizes of approximations

Status: proved/agent

Statement: If Odim(A)≥d and K/F has transcendence degree at least d,
some finite A_K-module needs at least d extensions even allowing
shifts, sums and summands of all rigid bounded complexes. The stable
version holds for self-injective algebras. Hence n-cluster tilting
is impossible for 2≤n≤d. Over fields of infinite transcendence degree
n-cluster tilting implies Odim(A)≤n−1 and Odim(End G)≤n+1 for objects
G in the subcategory. With Odim(A)≥n, n-term rigid resolutions of
all modules require unbounded summand sizes on one input dimension
over infinite fields, and exponentially large total dimension of
distinct summands up to input size over finite fields. This applies
to every 2-cluster tilting subcategory in 107.

Evidence: [Rigidity and parameter thickenings](notes/2027-01-01-023236-rigid-generation-and-the-number-of-independent-parameters.md)
(Codex /root, no independent audit or owner check).

Dependencies: auslander-questions:63,98 and the constructions in 107
for the application.

### 109. Infinite 2-cluster tilting over fields of finite transcendence degree

Status: proved/agent

Statement: For every infinite rational function field F of finite
transcendence degree over the prime field there is a split basic
self-injective F-algebra with a 2-cluster tilting subcategory, and
none of finite type, over every separable algebraic extension of F.
There is no such subcategory over **any other extension**,
including inseparable algebraic ones. Each finite simple field
extension of F occurs as the residue division algebra of a rigid
indecomposable in a suitably chosen 2-cluster tilting subcategory. Thus Iyama's additive-generator
assertion fails over every characteristic-zero field of finite
transcendence degree and, together with 107, over every finitely
generated field including characteristic two.

Evidence: [Marked bases, field operations and graph interpolation](notes/2027-01-01-024349-infinite-two-cluster-tilting-over-rational-function-fields.md)
· [Exact separability condition and prescribed endomorphism fields](notes/2027-01-01-053023-the-exact-separability-condition-for-marked-examples-of-infinite-cluster-tilting.md)
(Codex /root, no independent audit or owner check).

Dependencies: 106, 116 and the periodic equivalence, graph construction
and positive-genus obstruction in the evidence for 107.

### 110. Higher rigidity in finitely many extension layers

Status: proved/agent

Statement: For n≥2 a summand-closed additive subcategory with internal
Ext vanishing in degrees 1 through n−1 and either approximation property
has only finitely many indecomposable types in ⟨T⟩_n for every bounded
complex T. If mod A admits an n-cluster tilting subcategory, finite
type of one, finite type of all, repdim A≤n+1, extension dimension
at most n−1 and containment of all modules in some ⟨T⟩_n are
equivalent. In the self-injective case with every stable object
periodic one may equivalently bound stable dimension by n−1.

Evidence: [One-sided approximations and higher rigidity](notes/2027-01-01-024515-higher-rigidity-and-finite-type-in-bounded-extension-layers.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: none beyond standard homological constructions.

### 111. Generation and representation dimension from one-sided graded coherence

Status: proved/agent

Statement: Let Λ be n-representation infinite, n≥2. If its higher
preprojective algebra is graded coherent on either side, the module
category has dimension n inside the bounded derived category, that
derived category has dimension n, and repdim Λ≥n+2. Existence of
n-cluster tilting forces graded coherence on both sides.

Evidence: [Generation from the higher preprojectives or preinjectives](notes/2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 110 and Herschend–Iyama–Oppermann with locators in the proof.

### 112. Higher representation tame algebras exclude both perpendicular equalities

Status: proved/agent

Statement: Let Λ be n-representation tame over any field, n≥2. No
additive subcategory equals both perpendiculars in degrees 1,…,n−1.
A summand-closed subcategory internally orthogonal in those degrees
and containing the higher preprojectives and preinjectives has
neither approximation property. On a nonempty open set the regular
blocks are nonzero and have no nonzero first-extension rigid module.
Odim Λ=n, with a polynomial family inducing injections on all Ext
between finite-length parameters on a nonempty open in affine n-space.
No indecomposable regular module has a sink or source morphism in
the regular category or HIO's C⁰. For each fixed simple object of
the regular category, indecomposables with that simple top already
have dimension n in the ambient derived category, likewise for
that simple socle.

Evidence: [The generic algebra and point supports](notes/2027-01-01-025245-higher-representation-tame-algebras-exclude-the-two-perpendicular-equalities.md)
· [Lattices on higher regular modules](notes/2027-01-01-030542-polynomial-lattices-of-dimension-n-on-the-higher-regular-modules.md)
· [All regular supports](notes/2027-01-01-031759-every-regular-support-block-in-higher-representation-tame-type.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: the closure under higher translates in the proof of 111,
the geometric results of Herschend–Iyama–Oppermann cited there,
and auslander-questions:98.

### 113. Semiprime Goldie higher preprojective algebras obstruct approximation

Status: proved/agent

Statement: Let Λ be n-representation infinite, n≥2, with semiprime
left and right Goldie higher preprojective algebra Π. This includes
all two-sided noetherian Π. Such Π are products of prime rings
and are prime when Λ is indecomposable. If the field
is algebraically closed and Λ descends to a proper algebraically
closed subfield, mod Λ has no n-cluster tilting subcategory. Over
an uncountable algebraically closed field any summand-closed
subcategory between the higher preprojectives plus preinjectives
and their sum with the regular category, with at most countably
many regular indecomposables, has neither approximation property.
If Π is Auslander-regular the same failure holds over any field
without the countability restriction. If Π is two-sided noetherian,
**mod Λ has no n-cluster tilting subcategory over any field**.
In this case no subcategory between the indicated bounds can
be functorially finite, assuming rigidity of its regular objects
in the linear growth case.

Evidence: [Graded quotients and the approximation obstruction](notes/2027-01-01-032554-a-transcendental-parameter-excludes-cluster-tilting-for-semiprime-goldie-higher-preprojective-algebras.md)
· [Noetherian higher preprojective algebras](notes/2027-01-01-033857-prime-decomposition-and-the-cluster-tilting-obstruction-for-noetherian-higher-preprojective-algebras.md)
· [Opposite twists](notes/2027-01-01-034905-growth-of-opposite-twists-excludes-cluster-tilting-in-even-and-small-higher-dimension.md)
· [Simple objects and small positive growth](notes/2027-01-01-040456-a-simple-object-obstruction-for-odd-higher-dimension.md)
· [All noetherian cases](notes/2027-01-01-041906-no-cluster-tilting-in-higher-representation-infinite-type-with-noetherian-preprojective-algebra.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 111 and the HIO results located there. The general
prime decomposition theorem is due to Liu, hexagon:2612.05309v1.
The second note includes a separate agent proof and comparison
of conventions.

### 114. Polynomial growth of the higher preprojective algebra

Status: proved/agent

Statement: If Λ is n-representation infinite with n≥2 and the
graded pieces of Π are polynomially bounded, mod Λ has no
n-cluster tilting subcategory over any field. More generally
for two-sided graded coherent Π with dim Πₘ ≍ (m+1)ᵈ and d≥2,
a sheaf X in qgr Π without nonzero subobjects of bounded
positive sections satisfies dim Hom(O,X(−m)) = O(m^(d−2)).

Evidence: [All fields and negative sections](notes/2027-01-01-044753-polynomial-growth-excludes-cluster-tilting-over-every-field.md)
· [Low-growth sheaves](notes/2027-01-01-044215-low-growth-sheaves-and-the-prime-goldie-obstruction.md)
· [Polynomial growth and approximation](notes/2027-01-01-043254-polynomial-growth-and-the-cluster-tilting-obstruction.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 111 and the graded homological methods in 113.

### 115. Polynomial growth in one factor and the dimension of tensor regular modules

Status: proved/agent

Statement: For r- and s-representation infinite algebras whose
tensor product has global dimension at most n=r+s, polynomial
growth of either higher preprojective algebra excludes n-cluster
tilting on the tensor product. For tensor products of n
representation-infinite connected acyclic path algebras the
n-regular modules have dimension n inside the derived category
over every field. This dimension assertion allows additional
higher representation tame factors, with n the summed higher
dimension and the global dimension at most n. For the path
algebra products alone, transcendence degree at least the number
of tree factors excludes d-cluster tilting for all 2≤d≤n.
For two path algebra factors with at least one wild, the
higher preprojective algebra is graded coherent on both sides.
Over every field there is also no 2-cluster tilting for the
product of the inward r-leaf star and the once-subdivided
(r−1)-leaf star with middle vertices sinks, r=36 or r=s² with
s≥6 and s≡2 mod 4. The square of every r-leaf star with r≥5
has the same exclusion over every field, allowing independent
orientations. This extends over every field to the two families
of pairs of trees in the branched trees note.
A higher representation infinite factor with
one-sided noetherian preprojective algebra tensored with
any representation-infinite connected acyclic path algebra
gives graded coherence on that side. The classical preprojective
algebra of the path factor remains graded coherent after tensor
product with arbitrary noetherian coefficients on that side,
including the Segre version with the grading hypotheses of
the last note.

Evidence: [One polynomial factor](notes/2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md)
· [Derivations and regular dimension](notes/2027-01-01-050319-derivations-and-the-dimension-of-regular-modules-in-tensor-products.md)
· [Graded coherence with a wild hereditary factor](notes/2027-01-01-051419-graded-coherence-for-tensor-products-with-a-wild-hereditary-factor.md)
· [Periodic regular modules on wild trees](notes/2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md)
· [A noetherian factor](notes/2027-01-01-054055-graded-coherence-after-tensoring-a-noetherian-case-with-a-hereditary-algebra.md)
· [Squares of stars](notes/2027-01-01-054055-periodic-modules-and-their-composition-factors-for-the-square-of-a-wild-star.md)
· [Even stars](notes/2027-01-01-054539-fourier-configurations-for-the-square-of-an-even-star.md)
· [Two-dimensional Fourier configurations](notes/2027-01-01-054539-periodic-configurations-for-the-square-of-every-wild-star-in-characteristic-zero.md)
· [All wild stars over all fields](notes/2027-01-01-073831-the-square-of-every-wild-star-over-every-field.md)
· [Branched trees](notes/2027-01-01-055518-periodic-modules-for-products-of-branched-trees.md)
· [Arbitrary noetherian coefficients](notes/2027-01-01-055808-graded-coherence-with-noetherian-coefficients-and-segre-products.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 108, 111, 112, 114 and 116, with HIO results as located.

### 116. Cluster tilting and arbitrary scalar extensions

Status: proved/agent

Statement: If C is n-cluster tilting over A, n≥2, after any
field extension K/F either approximation property of C_K is
equivalent to the other and to either coherence condition on
C_K. These depend only on the transcendence degree of K/F
and hold automatically when K/F is algebraic or F has infinite
transcendence degree over the prime field. For K/F separable
they suffice for C_K to be n-cluster tilting. Whenever they
hold, existence of any n-cluster tilting over A_K is equivalent
to C_K being n-cluster tilting. Equivalently for a transcendence
basis B and each finite intermediate field of K/F(B), all
modules restricting into C_{F(B)} are rigid. If this test fails
there is no n-cluster tilting over any further extension.

Evidence: [Restriction of self-extensions and rigid presentations](notes/2027-01-01-052902-cluster-tilting-under-algebraic-scalar-extension-and-a-test-for-failure.md)
· [Coherence and the higher obstruction](notes/2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md)
(Codex /root, no independent audit or owner check).

Dependencies: algebraic ascent of approximations and rigid descent
in the linked note on fields of definition, and higher translation
as located.

### 117. Independent changes on infinitely many higher translation cycles

Status: proved/agent

Statement: In an n-cluster tilting subcategory with n≥2 and
infinitely many cyclic τₙ-orbits, one can delete countably
infinitely many cycles to leave an n-precluster tilting
subcategory. All completions correspond to independent choices
in the separate reductions for the deleted cycles. There are
at least n alternatives each and exactly two when n=2. One can
preserve membership and nonmembership on any finite list.
The examples of 107 and 109 have continuum many 2-cluster
tilting subcategories even up to k-linear equivalence and
finite changes.

Evidence: [Infinite simultaneous reduction](notes/2027-01-01-054055-independent-changes-on-infinitely-many-higher-auslander-reiten-orbits.md)
(Codex /root, no independent audit or owner check).

Dependencies: Iyama–Solberg and Iyama–Yoshino as located,
107 and 109 only for the application.

### 118. Keeping both perpendicular equalities over every extension

Status: proved/agent

Statement: For A self-injective over a perfect field with finite
τ₂-orbits on rigid stable indecomposables, if 2-cluster tilting
exists one can choose it to retain both first perpendicular
equalities over every extension simultaneously. Any finite
τ₂-stable rigid reservation is allowed. Without a finite object
there are continuum many such choices even up to k-linear
equivalence and finite changes. In particular one and the same
subcategory from Claim 107 can retain both equalities everywhere
while losing both approximation properties over each
transcendental extension.

Evidence: [Detection after scalar extension](notes/2027-01-01-060326-perpendicular-equalities-persisting-over-every-scalar-extension.md)
(Codex /root, no independent audit or owner check).

Dependencies: 106, 116 and 117, with 107 for the application.

### 119. A composition criterion for three-cluster tilting

Status: proved/agent

Statement: Suppose a Hom-finite Krull–Schmidt triangulated
category with Serre functor W[3] has countably many indecomposable
classes at most, each with finite W-orbit. Suppose for every
nonrigid W-invariant Z some finite W-stable rigid subcategory
has minimal right approximation a:P→Z[1] such that composition
with a on Ext¹(Z,P) is injective into Ext²(Z,Z), and nonzero
on this group or Hom(Z,P). The opposite test may replace it
separately for each Z. Then every finite W-stable rigid
subcategory extends to a 3-cluster tilting subcategory.
In the sixfold periodic setting of the note the test can be
restricted to objects missing one cohomology residue modulo three.

Evidence: [Composition test](notes/2027-01-01-061708-a-composition-test-for-infinite-three-cluster-tilting.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: Serre duality and minimal approximations.

### 120. Vertex restrictions of two-cluster tilting for hereditary products

Status: proved/agent

Statement: For connected acyclic representation-infinite
path algebras H and K over an algebraically closed field, K
oriented from sources to sinks, a 2-cluster tilting subcategory
C of H⊗K induces functorially finite additive vertex images
Fᵢ in mod H. Vertex evaluation identifies the split Grothendieck
group of C with the direct sum of those of the Fᵢ, with inverse
rows sign-coherent separately on sources and sinks. For each
indecomposable H-module M, its multiplicity representations
modulo the radical in C generate a tilting family T_M on the
full subquiver where M belongs to Fᵢ. For nonprojective M,
Hom_K(T_M,T_{τM})=0.
For arbitrary finite acyclic hereditary factors over an
algebraically closed field, let E(M,N) mean M is a summand
of DN⊗_K R for some R∈C and F(M,N) mean N is a summand
of DM⊗_H R. For nonprojective indecomposable M,N at least
one of E(M,N), F(τM,N) holds and exactly one holds if
either indecomposable is exceptional.

Evidence: [Dichotomy on pairs](notes/2027-01-01-063234-a-dichotomy-for-indecomposable-pairs-in-a-hereditary-product.md) · [Vertex evaluation and tilting](notes/2027-01-01-062138-vertex-evaluation-and-tilting-on-bipartite-hereditary-factors.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: hereditary representation theory and approximations in the note.

### 121. Bounded sections in the two-representation infinite case

Status: proved/agent

Statement: Over any field, if a 2-representation infinite Λ
has a 2-cluster tilting subcategory C, the sheaves in qgr Π
with bounded dimensions of sections in high degree form a
Serre subcategory of finite-length 2-regular objects with
C-intersection 2-cluster tilting. For regular members of C
the largest such subobjects and quotients are periodic and
belong to C. Every bounded simple S is periodic, say with
least period l. The sum of dimensions of Ext¹(S,S(j)) over
one period is ≤dim End(S), with nonzero contribution possible
only for odd l at j=(l−1)/2 modulo l. Each orbit generates a
Serre subcategory of Loewy length ≤2, and the Ext¹ graph of
simple orbits has finitely many connected components. For
each bound d, there are only finitely many simple objects in
this Serre subcategory of module dimension at most d.
Over an algebraically closed field there are only finitely many
simple objects in the subcategory in total. Between two of them
in different orbits at least one of the two first Ext spaces
has dimension at most two. For products of representation-infinite
connected acyclic path algebras with one wild factor, a single
nonzero bounded sheaf rules out 2-cluster tilting over any field.

Evidence: [Finiteness without a dimension bound](notes/2027-01-01-080020-finitely-many-bounded-simple-sheaves-in-the-presence-of-two-cluster-tilting.md) ·
[Finiteness of the bounded simples](notes/2027-01-01-075258-equal-integral-squared-radii-exclude-cluster-tilting-for-hereditary-products.md) · [The bounded subcategory](notes/2027-01-01-063235-the-bounded-part-of-a-hypothetical-two-cluster-tilting-subcategory.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 111 and the higher preprojective heart.

### 122. Changing the projective slice in higher representation infinite type

Status: proved/agent

Statement: For n-representation infinite algebras Λ,Γ, n≥2,
let E be a k-linear derived equivalence from Γ to Λ. Assume
all sufficiently high inverse νₙ twists of EΓ and E⁻¹Λ are
modules. Then E identifies the regular categories exactly
and transports all n-cluster tilting subcategories by taking
the regular part across and replacing the preprojective and
preinjective parts. Both perpendicular equalities together
and each approximation property on such subcategories are
preserved and reflected. Each side of graded coherence of
the higher preprojective algebra is preserved, as are the
qgr_l subcategories on the coherent side. This applies to
source and sink reflections on hereditary factors and to
independent higher twists on tensor factors. The tree cases
of Claim 115 thus hold in all orientations.

Evidence: [Changing the slice](notes/2027-01-01-063942-transport-by-changing-the-projective-slice-in-higher-representation-infinite-type.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 111, higher representation infinite structure
theory and hereditary reflections as detailed in the note.

### 123. Different growth rates in higher representation infinite type

Status: proved/agent

Statement: For a d-representation infinite B with d-cluster
tilting, eventual vanishing of Hom(X,Φ_B^m Y) for all regular
pairs as m→∞ implies the same in every degree below d, with
Φ_B=ν_d⁻¹. Suppose Λ=H⊗K with H r-representation infinite and
K a connected wild bipartite path algebra oriented from sources
to sinks. If ρ(Φ_K)>ρ(Φ_H) on the real Grothendieck groups,
(r+1)-cluster tilting for Λ forces the indicated vanishing
on both Λ and H. A nonzero periodic regular of H therefore
excludes it. This yields all-wild hereditary examples in every
dimension ≥3, including three stars with a,a,b leaves for
a≥5, b>(a−2)² over every field (using the star result of 115).
For two connected wild bipartite quivers oriented from
sources to sinks, with integral squares of the adjacency
spectral radii and Coxeter growth rates sharing a
positive power, the product has no 2-cluster tilting over
any field. This persists under changes by source and sink
reflections, in particular for every orientation of the trees.

Evidence: [Equal growth rates](notes/2027-01-01-075258-equal-integral-squared-radii-exclude-cluster-tilting-for-hereditary-products.md) ·
[Commensurable growth rates](notes/2027-01-01-074756-commensurable-but-distinct-growth-rates-in-products-of-wild-hereditary-algebras.md) ·
[Growth rates and vanishing](notes/2027-01-01-070200-different-rates-of-growth-and-asymptotic-ext-vanishing-in-a-hereditary-product.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 111, 115, 121, 122 and the source calculations
in the note.

### 124. Rigidity over a generalized Kronecker factor

Status: proved/agent

Statement: Let K be a generalized Kronecker path algebra on at
least two arrows and H any finite-dimensional algebra over the
same field. Every rigid complex in Dᵇ(H⊗K) restricts to K with
only preprojective and preinjective summands on cohomology.
This also holds for the tuple obtained by applying any
k-linear covariant cohomological functor with finite values
on Dᵇ(H) to the vertices. Consequently for every r-representation
infinite H, r≥1, mod(H⊗K) has no (r+1)-cluster tilting
subcategory.

Evidence: [Derived restriction](notes/2027-01-01-072628-a-rigid-complex-has-transjective-restriction-to-a-generalized-kronecker-factor.md) ·
[Rigidity on restriction](notes/2027-01-01-071918-rigidity-excludes-regular-restriction-to-a-generalized-kronecker-factor.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: higher regularity results and the Kronecker
reflection calculation detailed in the note.

### 125. Eventual maps between regular modules are controlled by bounded sheaves

Status: proved/agent

Statement: Over an algebraically closed field, for Λ
2-representation infinite and Φ=ν₂⁻¹, if regular X,Y have
Hom(X,Φ^mY) nonzero for infinitely many m≥0 then there is
a nonzero regular module with bounded dimensions under all
powers of Φ. Under 2-cluster tilting the converse holds
existentially, and all such Homs for m≫0 identify with
Hom(qX,Φ^m tY) through the largest bounded quotient and
subobject of Claim 121. On a tensor product of two
representation-infinite connected acyclic path algebras
with at least one wild, 2-cluster tilting forces these
Homs and the first Ext groups to vanish eventually for
every regular pair over any field.

Evidence: [Images between hearts and periodic classes](notes/2027-01-01-081822-distant-maps-between-regular-modules-come-from-bounded-sheaves.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 111, 121, 123 and the Frobenius intersection
and specialization arguments in the proof.

### 126. Global dimension on a fixed planar quiver of degree three

Status: proved/agent

Statement: For n≥3 and h≥3 there is a fixed strongly connected
loopless quiver without parallel or opposite arrows, with planar
bipartite underlying simple graph of maximum degree three and
girth at least h. Each split basic algebra B on n vertices and
m arrows without loops embeds after adjoining isolated vertices
into an admissible quotient A there. This preserves Cartan
determinant and finiteness of global dimension, and raises global
dimension by at most O_{n,h}(1+log log(m+3)) in the finite case.
Monomiality is preserved. The same holds on n vertices with five
arrows per ordered pair of distinct vertices. On both quivers
the maximal dimension among monomial quotients of global dimension
≤d grows at least doubly exponentially in d.

Evidence: [Size reduction and planar replacements](notes/2027-01-01-083213-global-dimension-on-a-fixed-planar-quiver-of-maximum-degree-three.md)
(Codex /root, no independent audit or owner check).

Dependencies: 102, Tang's single-arrow and batch constructions
in hexagon:2612.00452v1, Part IV.

### 127. Excluding bounded sheaves and extending rigid orbits

Status: proved/agent

Statement: In 2-representation infinite type over an algebraically
closed field, 2-cluster tilting forces the bounded sheaf category
to vanish. Over perfect fields 2-cluster tilting exists iff
each regular X has finite total first self-extensions over
all τ₂ twists, and every indecomposable is a summand of a
cokernel of an injection between sums of 2-preprojectives,
2-preinjectives and individually orbit-rigid regulars. Whenever
it exists, each finite collection of mutually compatible rigid
regular orbits can be prescribed.

Evidence: [The bounded sheaves obstruction](notes/2027-01-01-091417-bounded-sheaves-cannot-occur-in-two-representation-infinite-type-with-two-cluster-tilting.md) ·
[Universal extensions and separate orbit rigidity](notes/2027-01-01-091417-separate-rigidity-and-two-cluster-tilting-in-two-representation-infinite-type.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 116, 121, 125, the sheaf and rigidity arguments
and sources specified in the proofs.
