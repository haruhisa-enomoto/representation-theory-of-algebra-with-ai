# Durable claims: representation theory at infinity

* [1–7 · Translation and regular components](#translation-and-regular-components)
* [8–15 · Faces and categories of tests](#faces-and-categories-of-tests)
* [16–19 · Approximations and homological functors](#approximations-and-homological-functors)
* [20–28 · Syzygy growth and ranks on both sides](#syzygy-growth-and-ranks-on-both-sides)
* [29–39 · Derived profiles and singularity categories](#derived-profiles-and-singularity-categories)
* [40–43 · Positive self-embeddings](#positive-self-embeddings)
* [44–51 · Realizing operations by syzygy](#realizing-operations-by-syzygy)
* [52–56 · Dynamics and homological counterexamples](#dynamics-and-homological-counterexamples)
* [57–64 · Prescribing the exceptions](#prescribing-the-exceptions)
* [65 · Finite windows for tensor operations](#finite-windows-for-tensor-operations)

Unless otherwise specified, A is a finite-dimensional algebra over a field k,
modules are finite left modules, |X| is k-dimension and hom is k-dimension of Hom.
Set h_X(M)=hom(M,X)/|X| for X≠0. Write ∂ for the pointwise limits along
indecomposables escaping every finite list of isoclasses, B for its closed
convex hull and C for the closure of all h_X. At h∈C, D_h is the category
of finitely presented covariant tests modulo those of normalized size zero,
and e(h) is the least cluster value of hom(X,X)/|X|² as h_X→h.
For the quiver results in 1–15, Q is connected, finite and acyclic over
algebraically closed k unless specified otherwise. Arrows act forward,
x denotes the dimension vector of X and ⟨−,−⟩ the Euler form.

For syzygy use outgoing coordinates d_X(M)=hom(X,M), normalized by
|X| when indicated. Put b_n=sup |ΩⁿX|/|X| over nonzero finite X of
finite projective dimension (pd). Write Δ_A=Dᵇ(A-mod)/thick(A⊕DA)
with D the k-dual, and 𝒮_A for the natural dg enhancement of D_sg(A).
A proper complex has finite total cohomology. A connective dg algebra
has no positive cohomology. Infinite grade means
RHom into the regular module vanishes. ARC denotes Auslander–Reiten.
The generalized test (GARC) at cutoff n asks whether vanishing of
self-Ext and regular Ext in all degrees >n forces finite pd. GARC
requires this for all n≥0. CM-free means all finite Gorenstein-projectives
are projective. The weakly Gorenstein condition requires modules with
vanishing positive regular Ext to be Gorenstein-projective.

## Translation and regular components

### 1. Translation and rates at infinity

Status: proved/agent

Statement: For every finite-dimensional algebra over any field, the rule on
unnormalized profiles H_X ↦ H_{τX}, where H_X=|X|h_X and H_0=0, extends by
continuous linear formulas to an automorphism T of the closed cone on ∂. Its
normalization t(h)=Th/(Th)(A) preserves ∂ homeomorphically. For an infinite
nonrepeating forward indecomposable orbit the limsup of the n-th roots of the
dimensions is an eigenvalue on the closed convex hull of its cluster profiles. If ∂
is nonempty the largest eigenvalue with eigenvector in B equals
lim_n(max_{h∈∂}(Tⁿh)(A))^(1/n). Dually for inverse translation.

Evidence: [Translation on Hom limits](notes/2026-12-20-145434-translation-on-limits-of-hom-dimensions.md)

Dependencies: none.

### 2. Euclidean convergence and the two ends of a Kronecker tube

Status: proved/agent

Statement: For Euclidean Q with unit-sum null root δ the boundary is the single
point h given on indecomposable M by max(0,⟨m,δ⟩). For every indecomposable X,
sup_{M≠0}|h_X(M)−h(M)|/|M|≤C_Q/|X|. Along indecomposables of quasi-length n in one
homogeneous tube of the two-arrow Kronecker quiver, dimensions of finitely presented
covariant functors on finite modules are eventually affine in n. Quotienting by
bounded tests gives finite-dimensional vector spaces over k(z). Bounded tests modulo
eventually zero tests form the product of two copies of the category of
finite-length modules over k[z] localized at (z).

Evidence: [Euclidean estimate](notes/2026-12-20-150302-one-euclidean-profile-and-two-ends-of-a-tube.md)

Dependencies: none.

### 3. Uniform Hom estimates and north–south dynamics in wild type

Status: proved/agent

Statement: For wild Q let v₊,v₋ be the positive unit-sum Coxeter eigenvectors at
spectral radius ρ and 1/ρ, respectively. Put α(x)=⟨x,v₊⟩, β(y)=⟨v₋,y⟩ and D=⟨v₋,v₊⟩.
There are C>0 and 0<q<1 depending only on Q such that for all regular X,Y and n≥0,
hom(X,Y)≤Cα(x)β(y) and |ρ^(−n)hom(X,τⁿY)−α(x)β(y)/D|≤Cqⁿ|X||Y|. The projectivized
translation on ∂ and on B has precisely two fixed points h₊,h₋, with
h_±(M)=max(0,⟨m,v_±⟩) on indecomposable tests and size factors ρ,1/ρ respectively.
Outside any neighborhood of h₋ forward iterates converge uniformly exponentially to
h₊ in the distance sup_{M≠0}|h(M)−g(M)|/|M|. The reverse holds backwards.

Evidence: [Balancing regular modules](notes/2026-12-20-145636-north-south-dynamics-for-wild-quivers.md)
· [Passing to infinity](notes/2026-12-20-145636-north-south-dynamics-for-wild-quivers.md#4-passing-to-infinity)

Dependencies: 1.

### 4. The category seen from an expanding orbit

Status: proved/agent

Statement: For wild Q and any indecomposable regular or preinjective Y, the quotient
of finitely presented covariant functors on finite modules by tests eventually zero
on τⁿY equals the quotient by tests of size o(|τⁿY|). It is equivalent to the
opposite of the hereditary heart consisting of sums of preprojectives, regulars and
preinjectives shifted by −1. Its ordered Grothendieck group is the dimension lattice
with cone {0}∪{u:α(u)>0}, using α of 3.

Evidence: [The heart and its order](notes/2026-12-20-145812-the-category-seen-from-an-expanding-orbit.md)

Dependencies: 3.

### 5. The segment of long regular modules and endomorphism density

Status: proved/agent

Statement: For wild Q the limits as regular quasi-length l tends to infinity are
exactly p_s=(1−s)h₋+s h₊ with 0≤s≤1. For every regular indecomposable X of
quasi-length l the uniform distance of 3 from h_X to p_{β(x)/(α(x)+β(x))} is
O_Q(c^l) for some 0<c<1. The limits at fixed l along escaping indecomposables are
homeomorphic to the quasi-simple limits by normalizing 1+T+⋯+T^(l−1). Pointwise
convergence to p_s is uniform in this distance even for decomposables, and
hom(X,X)/|X|²→s(1−s)D. Only the endpoints are escaping brick limits.

Evidence: [Long modules and fixed layers](notes/2026-12-20-153237-the-segment-of-limits-of-long-regular-modules.md)
· [A fixed trace and moving tests](notes/2026-12-20-153552-moving-hom-tests-and-endomorphism-density-on-the-segment.md)

Dependencies: 1, 3, 8.

### 6. The category on the open segment

Status: proved/agent

Statement: For wild Q the segment in 5 is a face of C(kQ). For 0<s<1, D_{p_s} is
opposite to the category of derived arrows U→V and commutative squares, where U
belongs to H₊=add(P,R,I[−1]) and V to H₋=add(P,R[−1],I[−1]) for the preprojective,
regular and preinjective classes P,R,I. Endpoint quotients are projection onto the
two opposite hearts. Size is s⟨[U],v₊⟩+(1−s)⟨[V],v₋⟩. Precomposition by τ acts by
simultaneous inverse derived translation.

Evidence: [Arrows between the two hearts](notes/2026-12-20-153410-the-category-on-the-open-segment-is-a-category-of-arrows.md)

Dependencies: 4, 5.

### 7. The categories below the leading size on regular components

Status: proved/agent

Statement: For wild Q let F be the category of finitely presented tests, and N the
Serre subcategory killed at both endpoints. For every regular component C,
evaluation of G∈N on the intervals X_C[a,b] stabilizes as a→−∞ and b→+∞ to an exact
k-linear functor ω_C:N→vect k, using compatible mesh maps. The common zero category
is fl F, the finite-length tests. N/fl F has no simple objects. For a nonempty
finite set of components the quotient of N by the common kernel of their ω_C is
equivalent to finite-dimensional discrete modules over a complete inverse limit of
finite-dimensional algebras with one simple per component. With at least two
components it contains an exact fully faithful copy of every finite-dimensional
k-algebra’s finite module category.

Evidence: [Finite support](notes/2026-12-20-160705-bounded-tests-detect-finite-support-in-wild-type.md)
· [the global category](notes/2026-12-20-160924-a-complete-algebra-for-any-finite-set-of-components.md#3-the-global-category)
· [finite windows](notes/2026-12-20-160823-finite-windows-and-maps-between-regular-components.md)
· [the algebra](notes/2026-12-20-160924-a-complete-algebra-for-any-finite-set-of-components.md)
· [Translation and higher extensions](notes/2026-12-20-161604-translation-and-higher-extensions-between-components.md)

Dependencies: 3, 5, 6.

## Faces and categories of tests

### 8. Faces from full exact embeddings

Status: proved/agent

Statement: A fully faithful exact k-linear functor L between finite module
categories of finite-dimensional k-algebras induces by h_X ↦ h_{LX} a projective
homeomorphism j onto an exposed face of C cut out by one coherent test. It
identifies B with the intersection with the ambient B. Restriction identifies
D_{j(h)} with D_h and e(j(h))=e(h)/c(h)² where c extends |LX|/|X|. Over infinite k,
e(h)=0 exactly for limits h_X→h admitting submodules J⊂X with Hom(X,J)=0 and
|J|/|X|→1.

Evidence: [Faces and endomorphism dimensions](notes/2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md)

Dependencies: none.

### 9. Quasi-lengths on faces generated by translated embeddings

Status: proved/agent

Statement: For wild Q let K_l denote the escaping limits at quasi-length l. For each
finite-dimensional algebra A there exists a fully faithful exact k-linear L:mod
A→rep Q into the regulars with Hom(τⁿLX,LY)=0 for n>0 and all X,Y. For each nonzero
finite-dimensional k-algebra A there is an affine embedding j of C(A) for which the
closed convex hull F of all normalized translates is a face of C(kQ) contained in
K₁. The two endpoints and the individual translates have unique nonnegative
contributions in the decomposition of a point as a sum in their cones. K_l∩F is
exactly the normalized image of F by 1+T+⋯+T^(l−1), even requiring growing
dimensions. Every point of the segment belongs to every K_l. Elsewhere on F the
possible sets {l:y∈K_l} are precisely the finite nonempty divisor-closed sets, each
attained throughout an affine copy of C(A).

Evidence: [Separated embeddings](notes/2026-12-20-163034-regular-embeddings-separated-by-translation.md)
· [the closed hull](notes/2026-12-20-163129-a-closed-face-with-independent-data-at-every-translate.md)
· [Cuts and gluing](notes/2026-12-20-163223-a-divisibility-test-for-quasi-length.md)
· [Independent module profiles at all translates](notes/2026-12-20-163340-independent-module-profiles-in-quasi-simple-limits.md)

Dependencies: 3, 5, 6, 8, 14.

### 10. Transport through additive quotients

Status: proved/agent

Statement: An additive equivalence (mod A)/[U]≃(mod A′)/[V] for finite modules U,V,
with ideals of maps through their additive closures, identifies the cones on B by a
continuous linear isomorphism commuting with translation and carrying boundary rays
to boundary rays. For k-linear equivalences the normalized map is bi-Lipschitz in
the uniform test distance. At corresponding profiles the subcategories of D given by
tests vanishing on U,V are equivalent, closed under subquotients and give finite
filtrations of all objects. Ordered K₀ and simples with their endomorphism rings
correspond, and sizes agree up to scale.

Evidence: [Transport, sizes and filtrations](notes/2026-12-20-164049-boundary-transport-through-additive-quotients.md)

Dependencies: 1.

### 11. Failures of invariance of the entire test category

Status: proved/agent

Statement: For the radical-square-zero algebra on a⇉v and a loop at v over
algebraically closed k there is a forward translation orbit of extreme points h_j
whose D_{h_j} are pairwise inequivalent even additively. Each has one simple with
field K=k(z), and its n-th self-extension bimodule for n≥1 is the n-fold tensor
power over K of (K⊗_k K)^{r_j}, with r_0=0 and the ranks strictly increasing and
growing exponentially. Tests descending through projectives give vect K at every
point. For each m≥3 the symmetric algebra k[x,y]/(x^m,y²) over algebraically closed
k has an extreme boundary point sent by stable syzygy to another such point, with
maximum Loewy length of the test category changing from m to two.

Evidence: [Separated orbit and extension spaces](notes/2026-12-20-164708-one-translation-orbit-with-infinitely-many-test-categories.md)
· [The cyclic and ideal families](notes/2026-12-20-165245-arbitrarily-large-changes-of-loewy-length-under-syzygy.md)

Dependencies: 2, 3, 8, 10.

### 12. Stable limits on a prescribed ray

Status: proved/agent

Statement: Fix an integral weight θ and a vector d with ⟨d,d⟩<0 admitting a θ-stable
representation of Q. In the closure of the profiles of θ-semistable modules of
vectors nd, the limits of θ-stable modules of vectors nd as n→∞ are exactly the
closed face where incoming and outgoing normalized Hom vanish on every fixed
θ-semistable. This also characterizes limits by escape on the stable ray. Every
neighborhood of such a limit has stable representatives in every sufficiently large
multiple.

Evidence: [Stability by a small change of the arrows](notes/2026-12-20-154338-a-criterion-for-stable-limits-on-negative-square-rays.md)

Dependencies: none.

### 13. Universal faces on each negative-square stable ray

Status: proved/agent

Statement: For wild Q fix any integral weight θ and vector d with negative Euler
square admitting a θ-stable representation. Such pairs exist. For every
finite-dimensional k-algebra A there is an affine homeomorphism of C(A) onto a
closed face of C(kQ) contained in ∂, consisting of limits of θ-stable
representations of vectors nd with n tending to infinity. Each input coordinate is
recoverable by a finite affine formula in output coordinates. The copy stays
embedded after taking the orbit space of the complement of the two fixed points.

Evidence: [Existence and heights](notes/2026-12-20-150052-universality-on-one-stable-ray.md)
· [the generic face](notes/2026-12-20-155401-generic-scalar-extension-gives-a-face.md)
· [Extensions between two varying families](notes/2026-12-20-155054-universal-faces-on-every-negative-square-stable-ray.md)

Dependencies: 3, 12, 14.

### 14. Ring epimorphisms and ranks

Status: proved/agent

Statement: Write M_k(R) for normalized matrix ranks induced by unital actions of a
k-algebra R in k-matrix ultraproducts modulo negligible rank. For finite-dimensional
A, M_k(A)=C(A). Each ring epimorphism A→Mat_l(R) identifies nonempty M_k(R) with a
closed face of C(A) by restriction and normalization, preserving the categories of
finitely presented tests modulo zero size. The natural transcendental extension to
M_k(k(t)⊗R) is greatest on every matrix among extensions of a given rank and embeds
M_k(R) as a closed face.

Evidence: [Ring epimorphisms](notes/2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md)
· [generic scalar extension](notes/2026-12-20-155401-generic-scalar-extension-gives-a-face.md)

Dependencies: none.

### 15. Module categories at one point

Status: proved/agent

Statement: Over algebraically closed k, the category of finite left modules over a
nonzero finite-dimensional algebra over a field extension K/k occurs k-linearly as
D_h at the boundary of some finite-dimensional k-algebra iff K/k is finitely
generated of positive transcendence degree. For finite right spaces over a division
k-algebra D with central k, the criterion is D≠k, finite generation as a division
algebra and embeddability as a unital k-algebra in a normalized rank ultraproduct of
finite k-matrix algebras. In either case occurrence is possible on every stable ray
of 12.

Evidence: [Realization and necessity](notes/2026-12-20-155218-which-module-categories-occur-at-a-stable-limit.md)

Dependencies: 12, 14.

## Approximations and homological functors

### 16. Approximation sizes from a Verdier quotient

Status: proved/agent

Statement: For any finite-dimensional A and thick W in finite left modules
containing projectives and injectives put T=Dᵇ(A-mod)/thick(W), with quotient q and
S=A/rad A. A finite M admits a right W-approximation iff dim Hom_T(qS,qM[j]) is
finite for one j. Otherwise for every j this dimension is the least size of a
generating family for Hom(−,M)|_W. Dually for left approximations. At M=S finiteness
is equivalent to Hom-finiteness of T and to either approximation property on all
finite modules. Put Y=W^{⊥₁} in arbitrary left modules. The minimal left
Y-approximation of M dualizes to the minimal right approximation of DM by arbitrary
right modules in ^⊥₁(DW). Both are finite iff M admits a right W-approximation.
Otherwise their dimensions are a and |k|^a for a=dim Hom_T(qS,qM).

Evidence: [Approximations in the quotient](notes/2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md)
· [Minimal approximations and duality](notes/2026-12-24-002328-how-large-a-minimal-approximation-must-be.md)
· [arXiv:math/0608710v1](https://arxiv.org/abs/math/0608710v1)

Dependencies: none.

### 17. Supports and detection by stable Hom

Status: proved/agent

Statement: Let A be self-injective with nonnegative graded stable Hom finite over a
finitely generated connected even central k-algebra R and classifying projective
support V. This includes group algebras of finite p-groups in characteristic p. For
W as in 16 put Z=⋃_{W∈W} V(W). An indecomposable M admits a right or left
W-approximation iff V(M)⊆Z or V(M) misses Z. Otherwise both counts in 16 equal the
maximum of ℵ₀ and the number of points of V(M)∩Z having no proper generalization
there. Write s_h(X) for normalized stable Hom from X at a limit h. A finite M admits
both W-approximations iff s_h(M)=0 at every escaping indecomposable limit from W
with s_h(W)=0 for all W in W.

Evidence: [Orthogonality after localization and component counts](notes/2026-12-24-003514-where-an-approximation-fails-and-how-many-maps-it-needs.md)
· [Generic lengths from a closed point](notes/2026-12-24-003807-how-a-closed-point-detects-all-its-generalizations.md)
· [Benson–Iyengar–Krause](https://arxiv.org/abs/0810.1339v2)

Dependencies: 16.

### 18. Testing every approximation by one periodic module

Status: proved/agent

Statement: Under 16 there is a pure-injective Z in Def(W)∩W^{⊥₁} isomorphic to its
minimal cosyzygy such that f:M→N has all composites into W factoring through a fixed
M→W₀ in W iff Hom(N,Z)→Hom(M,Z) is zero modulo injectives. Equivalently test all
members of that intersection. Dually use G∈Def(W)∩^⊥₁W with ΩG≅G and maps modulo
projectives. A is not virtually Gorenstein iff Def(thick(A⊕DA)) contains a
nonprojective pure-injective L with ΩL≅L and Ext¹(L,A)=0.

Evidence: [Products, the definable closure and the category of tests](notes/2026-12-24-012150-one-module-tests-every-failure-of-approximation.md)
· [Complete resolutions and a periodic detector](notes/2026-12-24-032636-a-single-periodic-module-detects-failure-even-when-every-size-vanishes.md)

Dependencies: 16.

### 19. Pointwise finite functors and compatible syzygies

Status: proved/agent

Statement: For finite-dimensional A the k-linear covariant homological functors with
finite-dimensional values on Dᵇ(A-mod) form a category equivalent to K(A-proj)ᵒᵖ for
termwise finite complexes. On D_sg(A) of left modules one gets K_ac(proj-A) of
termwise finite right projectives. On T of 16 every such functor is represented by
qG with finite G in ^⊥₁W. They give the opposite of this category modulo
projectives. The representing objects are exactly the qM admitting left
approximation in 16, and dually on the right. Existence of finite right modules M_j
starting at a nonzero projective with ΩM_{j+1}≅M_j is equivalent to a nonzero
functor F of this kind on the left singularity category satisfying F(X[j])=0 for j≪0
for each X. The set of growth classes of |M_j| up to bounds by finite sums of shifts
is a singular invariant on the opposite side.

Evidence: [Complexes, quotients and the representing objects](notes/2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md)
· [Boundedness, growth and the separation of the two examples](notes/2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md)

Dependencies: 16, 18.

## Syzygy growth and ranks on both sides

### 20. Syzygy spectrum and derived equivalence

Status: proved/agent

Statement: For a nonzero finite-dimensional A the assignment d_X↦d_{ΩX} on outgoing
Hom profiles extends to a continuous positive linear map S_A on their closed cone
K_A. A k-linear bounded derived equivalence gives continuous positive linear maps
R,L in the two directions intertwining S_A and S_B with LR=S_A^m and RL=S_B^m for
some m≥1. Positive eigencones at each s>0 and spaces of two-sided orbits therefore
correspond. The set Σ(A) of such s with nonzero eigencone is relatively closed and
bounded, empty exactly in finite global dimension, and otherwise has maximum lim_n
(max_T |ΩⁿT|/|T|)^(1/n) over simples T. For s>0, s∈Σ(A) iff Σ_i sⁱ |Pⁱ|/Σ_i sⁱ |HⁱP|
is unbounded on nonzero bounded minimal complexes P of finite projectives.

Evidence: [Syzygy and shifted equivalences](notes/2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md)
· [Weighted complexes, approximation and gap estimates](notes/2026-12-20-172310-weighted-perfect-complexes-and-the-syzygy-spectrum.md)

Dependencies: 1.

### 21. Syzygy spectrum restricted to finite projective dimension

Status: proved/agent

Statement: For any finite-dimensional A, on the closed cone generated by outgoing
Hom profiles of modules of finite projective dimension the positive syzygy
eigenvalues are exactly (0,r_f], where r_f=lim_n (sup_{0≠X, pd X<∞}
|ΩⁿX|/|X|)^{1/n}. The radius and eigencones are derived invariant. The interval
assertion holds for any nonempty syzygy-closed collection of finite-pd modules
containing a nonzero module, using its own supremum.

Evidence: [Growth and finite projective dimension](notes/2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md)

Dependencies: 20.

### 22. From compatible sizes to an acyclic projective complex

Status: proved/agent

Statement: For any additive syzygy-closed class C of finite modules, every two-sided
syzygy orbit in its closed cone K(C) is realized by one minimal acyclic projective
complex with coefficients in a matrix rank ultraproduct. There is an ordinary such
complex with pure-injective cycles in Def(C) realizing the same coherent zero tests.
For a nonzero positive-rate eigenprofile d one can use a single ordinary period-one
cycle, Gorenstein-projective exactly when the Ext¹ size into A at d is zero. At rate
p/q one can realize d with q copies of the syzygy isomorphic to p copies of the
cycle in the coefficient category. Unbounded projective dimensions in C, allowing
infinity, are equivalent to a nonzero pure-injective L∈Def(C) with ΩL≅L.

Evidence: [The orbit, the zero tests and the ordinary periodic module](notes/2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md)

Dependencies: 14, 20, 21.

### 23. A common cone for left and right syzygy

Status: proved/agent

Statement: On D=Dᵇ(A-mod) the pointwise closed cone of ranks of Hom_D(X,f) on all
arrows equals that using only perfect X, that using Hom_D(f,X) and that using
pointwise finite homological functors in either variance. Vanishing on bounded
injectives identifies the face, with translation, with all two-sided orbits of left
syzygy on ordinary profiles. Vanishing on perfects gives the right orbits with
translation reversed. For thick W containing both, vanishing on W gives the reduced
profiles with Ext¹ into W of size zero. Restriction of the shifted approximants
recovers orbit cones for any additive syzygy-closed class on either side.

Evidence: [The two syzygy actions as faces of a single cone of ranks](notes/2026-12-24-035234-the-two-syzygy-actions-as-faces-of-a-single-cone-of-ranks.md)

Dependencies: 10, 16, 19, 20, 22.

### 24. Four tests for total acyclicity

Status: proved/agent

Statement: Write u_i=dim HⁱP+dim H^{−i}P* for bounded minimal complexes of finite
projectives with P*=Hom_A(P,A). The following properties increase strictly in
strength, are symmetric and are derived invariants. There is a nonprojective
Gorenstein-projective of arbitrary dimension. No uniform inequality dim P⁰≤C
Σ_{|i|≤b} u_i holds. Exact windows u_i=0 for |i|≤b with P⁰≠0 exist for every b.
There is a nonprojective finite Gorenstein-projective. The last three detect
nonvanishing of nested closed cones of derived ranks. The middle two coincide if one
regular injective dimension is finite. For s>0 the face vanishing on projectives and
injectives has an eigenrank at s exactly when Σ sⁱdim Pⁱ / Σ sⁱu_i is unbounded.

Evidence: [Four tests for totally acyclic complexes](notes/2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md)

Dependencies: 19, 20, 23, 38, gorenstein-symmetry-counterexample:296.

### 25. Arbitrary relations over an algebra with three simples

Status: proved/agent

Statement: Every finite presentation of a unital k-algebra R yields a connected
split basic A with three simples, Loewy length ≤6 and all finitistic dimensions ≤2.
The four tests of 24 correspond respectively to R≠0, solutions up to arbitrarily
small relative matrix rank errors, and for each of the last two tests existence of a
nonzero finite-dimensional R-module. The first is also failure of virtual
Gorensteinness. All three decisions are separately undecidable over ℚ or any finite
field with the other answers fixed appropriately.

Evidence: [Three simples, arbitrary relations and a failure of both numerical approximation tests](notes/2026-12-24-042029-three-simples-arbitrary-relations-and-failure-of-both-numerical-approximation-tests.md)

Dependencies: 16, 22, 23, 24.

### 26. Growth on both sides and reciprocal rates

Status: proved/agent

Statement: If id(_A A)<∞, the k-linear left singularity category with shift
determines the two-sided syzygy orbit cones on both sides, including the subcones
using finite-pd approximants, up to linear homeomorphism commuting with time shift.
Then id(A_A)=∞ iff the right finite-pd radius is positive iff a right sequence as in
19 exists. For arbitrary A, if 0≠X∈Dᵇ(A-mod) has RHom_A(X,A)=0 and its minimal
projective resolution has limsup exponential rate γ, the left profile cone has
eigenvalue γ and the right finite-pd cone has eigenvalue 1/γ.

Evidence: [Reconstruction of the orbits](notes/2026-12-24-033514-one-singularity-category-determines-syzygy-growth-on-both-sides.md)
· [The two composition tests and the uniform dimension bound](notes/2026-12-24-033845-reading-the-two-approximation-tests-from-compositions-in-one-category.md)
· [Dualizing in the rank quotient](notes/2026-12-24-033331-projective-duality-of-complete-syzygy-orbits.md)
· [The two tails and the asymmetry application](notes/2026-12-24-034049-an-orthogonal-complex-forces-two-reciprocal-growth-rates.md)

Dependencies: 10, 16, 19, 21, 22, 23, gorenstein-symmetry-proof:2, gorenstein-symmetry-counterexample:259.

### 27. Recovering the entire face of ranks from an enhanced quotient

Status: proved/agent

Statement: For any thick B⊆D=Dᵇ(A-mod) over any field, the face R(D;B) of ranks in
23 vanishing on B is intrinsic to the natural dg quotient 𝒯. Pullback identifies it
homeomorphically and compatibly with shift with the ranks of cohomology maps of
covariant dg modules on 𝒯 over matrix rank ultraproducts, with finitely generated
projective cohomology in each degree on each object. In particular the enhanced left
singularity category determines all two-sided orbits of right syzygy.

Evidence: [The dg module calculation](notes/2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md)
· [The face, finite window correction and passage to a splitting field](notes/2026-12-24-053749-recovering-the-face-of-ranks-from-the-dg-quotient-alone.md)
· [Drinfeld](https://arxiv.org/abs/math/0210114v7)

Dependencies: 22, 23.

### 28. Uniform integral ranks throughout families of windows

Status: proved/agent

Statement: For any thick subcategory in 27 fix a translation-invariant filter on
positions (i,j), j∈ℤ, and integer size bounds n_{ij}>0 with adjacent ratios bounded
above and away from zero. The enhancement determines all arrays of ranks of
Hʲ(Q_i⊗_A f) on all arrows, modulo agreement on a large set for each arrow. Here Q_i
are complexes of finite right projectives of term size O(n_{ij}) on a large set,
with these ranks zero on the discarded objects. One can require minimal complexes
supported on any prescribed large set. In particular the minimum positive middle
dimension for the exact windows of 24, up to constant factors and bounded shifts of
the radius, is intrinsic to enhanced Δ.

Evidence: [Graded matrix coefficients and passage to a family of genuine complexes](notes/2026-12-24-061534-keeping-every-position-of-a-family-of-resolutions-in-a-dg-quotient.md)

Dependencies: 24, 27.

## Derived profiles and singularity categories

### 29. The ordinary module face in derived ranks

Status: proved/agent

Statement: For finite-dimensional A write Cᵈ(A) for the closure of r_Z(P)=Σ_j
hom(P,Z[j])/Σ_j dim HʲZ over nonzero bounded finite complexes Z and perfect tests P.
Derived equivalences over k identify these spaces projectively. Taking total
cohomology gives a continuous affine retraction onto the closed face C(A) of module
profiles. On each perfect test this retraction is greatest at fixed ordinary part.
An actual complex lies in the face iff it splits into its cohomology up to shifts.
At a module profile the category of coherent covariant tests on perfects modulo zero
total size has a functorial exact filtration by degrees, each a Serre copy of the
ordinary D_h.

Evidence: [Module face and degree filtration](notes/2026-12-20-165942-the-face-of-module-profiles-in-derived-rank-space.md)

Dependencies: none.

### 30. Finite complexes and perfect indecomposables on the derived boundary

Status: proved/agent

Statement: Define ∂ᵈ(A) using indecomposables escaping finite lists up to shift in
29. For a finite indecomposable Z, r_Z belongs to ∂ᵈ(A) iff Z has infinite
projective or infinite injective dimension. All other such points are isolated among
indecomposable profiles and their multiplicity tests cut out the closed convex hull
of ∂ᵈ(A). For any finite-dimensional A and indecomposable perfect complex Z, its
derived profile is an escaping limit of perfect indecomposables iff Σ_j
hom(P,Z[j])/Σ_j dim HʲP is unbounded on nonzero perfect P. Such an escaping
approximation necessarily has cohomological amplitude tending to infinity.

Evidence: [Isolated points and shifted evaluation](notes/2026-12-20-170436-which-finite-complexes-occur-at-the-derived-boundary.md)
· [A Hom growth criterion](notes/2026-12-20-171037-a-hom-growth-criterion-for-perfect-approximants.md)

Dependencies: 29.

### 31. A singularity category criterion for perfect approximation

Status: proved/agent

Statement: Suppose A is finite-dimensional Gorenstein and 1∉Σ(A). In Dᵇ(mod A)/per A
put Ω=[−1] and measure objects by the size of their projective-free Gorenstein
projective representatives. For 0≠Z∈Dᵇ(mod A), write W for its image. Let c_n be the
infimum of (‖X‖+‖Y‖)/r over triangles ΩⁿX→(⊕_{0≤i<n} ΩⁱW)^r→Y[1]→ with r≥1. Then r_Z
is approximable by perfect complexes iff c_n is bounded, and otherwise c_n≥ε n for
some ε>0. For indecomposable Z, approximation by escaping perfect indecomposables is
equivalent to boundedness and W≠0.

Evidence: [Cutting, filling and replacing the middle](notes/2026-12-20-173517-a-singularity-category-criterion-for-perfect-approximation.md)

Dependencies: 20, 29, 30.

### 32. Bimodule descriptions and Morita type with level

Status: proved/agent

Statement: For finite-dimensional A,B over k with A/rad A separable, tensor induces
an equivalence from the full subcategory in D_sg(B⊗ₖAᵒᵖ) perfect on each side to
rep(𝒮_A,𝒮_B), the dg quasi-functors with derived maps between the natural dg
singularity categories of finite left modules. Dropping left perfection gives the
quasi-functors from the bounded dg derived category. In either case a finite
bimodule projective on the indicated sides and one shift suffice. On the singularity
categories composition is tensor product. Separability cannot be omitted in general.
If both residue algebras are separable, equivalence of 𝒮_A and 𝒮_B over k is
equivalent to a singular equivalence of Morita type with level by finite bimodules.
Every given enhanced equivalence is induced up to shift by such a bimodule.

Evidence: [Germs of maps, the differential, tensor and descent](notes/2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md)
· [The two diagonal equations and the comparison on modules](notes/2026-12-24-062438-enhanced-singular-equivalences-and-equivalences-of-morita-type-with-level.md)
· [Keller on quasi-functors and dg quotients](https://arxiv.org/abs/math/0601185v5)
· [Wang's definition](https://arxiv.org/abs/1410.3140v1)

Dependencies: none.

### 33. Duality of enhanced singularity categories over every field

Status: proved/agent

Statement: For any translation-invariant filter on I×ℤ let 𝒢 be the dg category of
I-indexed families of complexes of finite k-spaces with maps taken up to agreement
on a large set. Over any field, rep_dg(𝒮_A,𝒢) is quasi-equivalent to the
corresponding category of complexes of finite right projectives exact on a large
set. For one index and the filter of negative tails this is 𝒮_{Aᵒᵖ}.

Evidence: [Projective families, maps on tails and restriction](notes/2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md)

Dependencies: 28, 32.

### 34. Families, finitistic dimension and Hom-finiteness

Status: proved/agent

Statement: For infinite I and T=D_sg(A) on finite left modules, the coordinate
functor π:Dᵇ(∏_I A-mod)/Kᵇ(∏_I A-proj)→∏_I T is full iff fully faithful iff T is
Hom-finite. It has zero object kernel iff the left little finitistic dimension is
finite. The same tests with arbitrary modules give respectively Hom-finiteness of
the original small T and finiteness of the left big finitistic dimension. In
particular Hom-finite T forces finite left big finitistic dimension. Both
singularity categories are Hom-finite iff the left one is Hom-finite and every
object is represented by an unshifted module. In this case the two dg singularity
categories are opposite, all pointwise finite homological and cohomological functors
on either are representable and both admit Serre autoequivalences.

Evidence: [Stable matrices, the kernel, essential image and coproducts](notes/2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md)
· [The two Tor evaluations and the one-sided criterion](notes/2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#4-a-criterion-on-one-side-for-hom-finiteness-on-both)

Dependencies: 19, 33.

### 35. Uniform bounds for resolutions from one singularity category

Status: proved/agent

Statement: Over any field let a k-linear dg quasi-functor between the left
singularity categories of A and B have thickly generating image in the latter. There
are C,h such that every finite right B-module X admits a finite right A-module W
with |Ω_B^{n+h}X| ≤ C |Ω_Aⁿ W| ≤ C² |Ω_Bⁿ X| for all n≥0. Equivalence of these
enhancements preserves on the right the eight tests of 47, the growth laws of b_n
and of minimum dimension at pd n up to bounded shifts and constant factors, and all
two-sided orbits on the cone of Hom profiles together with the subcone using
finite-pd approximants. These invariances hold on both sides under an enhanced
equivalence on one side, or an ordinary k-linear triangle equivalence on one
Hom-finite side.
For a lower triangular A on s blocks with diagonal product D,
pd D_A<∞ iff the right pd of each block over its diagonal source is
finite. With b the largest of the latter, the minimal left projective
multiplicities for A from (s−1)(b+1) on are those of D-resolutions,
and those for D from b on occur over A. In particular bounded Betti
numbers for all diagonal modules imply ARC for A. For such A a quotient
with unchanged diagonal induces a dg singular equivalence if each kernel
block tensored with any projective resolution over its source is homotopy
equivalent over its target to a bounded complex of modules.

Evidence: [Common cutoffs, detection of finite pd, growth bounds and orbits](notes/2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md)
· [Triangular diagrams and removing arrows](notes/2026-12-25-175954-what-is-lost-on-collapsing-a-branch-of-the-cylinder.md)
· [Lifting by full faithfulness for families and matching the Tor arrays](notes/2026-12-24-065540-when-an-ordinary-singular-equivalence-gives-an-equivalence-on-the-opposite-side.md)
· [Kostas](https://arxiv.org/abs/2608.15482v2)

Dependencies: 19, 23, 28, 33, 34, 36, 47.

### 36. Lifting singular functors to stable functors

Status: proved/agent

Statement: For any k-linear dg quasi-functor F:𝒮_A→𝒮_B there is a k-linear left
triangle functor H between the ordinary stable categories modulo projectives with
q_B H≅[−a] H⁰(F) q_A for some a≥0, where q denotes singular projection. The lift has
a linear upper bound on projective-free size. For an inverse pair there are such
lifts with composites isomorphic to Ω^{a+b} compatibly with the loop comparisons,
where a,b are the respective shifts. If the target singularity category is
Hom-finite this lifting holds for every ordinary k-linear triangle functor. An
ordinary k-linear triangle equivalence of Hom-finite singularity categories induces
one on the opposite side without assuming Hom-finiteness there.

Evidence: [All objects, arrows, equations and short exact sequences at common stages](notes/2026-12-24-064406-lifting-enhanced-singular-functors-to-ordinary-stable-categories-over-every-field.md)
· [Right triangles by transpose and the connecting map of the adjoint](notes/2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md)
· [Lifting by full faithfulness for families and matching the Tor arrays](notes/2026-12-24-065540-when-an-ordinary-singular-equivalence-gives-an-equivalence-on-the-opposite-side.md)
· [Gélinas](https://arxiv.org/abs/2004.04828v1)
· [Kostas](https://arxiv.org/abs/2608.15482v2)

Dependencies: 33, 34.

### 37. The formal punctured neighborhood and Hom-finiteness

Status: proved/agent

Statement: Let A/rad A be separable. For 𝒟=Dᵇ(A-mod), 𝒯=𝒮_A and 𝒰=𝒮_{Aᵒᵖ}ᵒᵖ, let ∂
denote Efimov's Perf_top. Then ∂𝒟≃𝒰 by the natural quotient on Yoneda diagrams.
There is an exact sequence of dg categories 𝒰→∂𝒯→𝒯 with first functor fully
faithful, second the completed quotient, and Calkin Yoneda a section. The sequence
is a product iff H⁰𝒯 is Hom-finite iff H⁰𝒰→H⁰∂𝒯 has a right adjoint.

Evidence: [Compactification with two subcategories, restriction and the full category](notes/2026-12-24-092737-the-full-formal-punctured-neighborhood-of-a-singularity-category.md)
· [From one compact module to a uniform cutoff](notes/2026-12-24-093435-hom-finiteness-is-right-admissibility-at-infinity.md)
· [Efimov](https://arxiv.org/abs/1711.00756v1)
· [Fushimi](https://arxiv.org/abs/2409.08842v2)

Dependencies: 33, gorenstein-symmetry-counterexample:267.

### 38. The two conditions on a totally acyclic complex over a square-zero extension

Status: proved/agent

Statement: For R=Γ⋉J finite-dimensional with Γ of finite global dimension put
F=J⊗ᴸ_Γ− and H its left adjoint. The quotient Δ_R=Dᵇ(R-mod)/thick(R⊕DR) is nonzero
iff some nonzero unbounded derived object C of arbitrary left Γ-modules satisfies
C≅FC[1] and the counit HFC→C is invertible. For any finite-dimensional R with Δ_R=0,
every Gorenstein-projective is projective and some b works on both sides for all
modules X in the implication Extⁱ(X,R)=0 on [n−b,n+b], n>b, implies pd X<n.

Evidence: [The reduction, counit, scalar tests and gaps](notes/2026-12-24-013753-the-two-conditions-for-a-totally-acyclic-complex-over-a-square-zero-extension.md)

Dependencies: 16.

### 39. Ordinary comparisons for radical cube zero

Status: proved/agent

Statement: For algebras with radical cube zero, ordinary k-linear triangle
equivalence of left singularity categories implies the invariances of 35 on the
right. Ordinary k-linear triangle equivalence of Δ gives the window comparisons of
28. The one-way resolution bound of 35 holds for a thickly generating k-linear
triangle functor from the left singularity category of such an algebra to that of
any finite-dimensional algebra.

Evidence: [Lifting the differential and the connecting isomorphism over every field](notes/2026-12-24-071341-ordinary-triangles-determine-the-ranks-and-arrays-for-radical-cube-zero.md)

Dependencies: 27, 28, 35.

## Positive self-embeddings

### 40. Splitting at the limit of a positive self-embedding

Status: proved/agent

Statement: Let A be finite-dimensional split basic with at least two vertices and
one simple projective. Let F be a fully faithful exact k-linear self-embedding with
primitive simple multiplicity matrix. The nested profile faces intersect in one
extreme boundary point h. A coherent test H has h[H]>0 exactly when some H∘Fᵐ has a
vertex evaluation as a summand. In the quotient by eventual vanishing on whole
images, h is the unique normalized size and its kernel the unique maximal proper
Serre subcategory. There and in D_h, strict comparison by size implies subquotient
inclusion. D_h has neither indecomposables nor nonzero proper Serre subcategories.

Evidence: [Splitting after substitution](notes/2026-12-20-181113-a-splitting-criterion-for-tests-on-iterated-embeddings.md)

Dependencies: 8.

### 41. Rank completion and the commutation bound

Status: proved/agent

Statement: For a finite quiver algebra with relations at any h∈C(A), morphisms
between sums of vertex evaluations in D_h have commutation defect in rank at most a
fixed multiple of the sum of arrow defects in all matrix realizations. At the points
of 40 the center is k, short exact sequences split up to a direct summand of
arbitrarily small size, and completion of morphisms in rank followed by splitting
idempotents gives the finite projective modules over the algebraic continuous factor
over k.

Evidence: [Finite equations and completion](notes/2026-12-20-181625-rank-completion-and-a-constraint-on-morphisms-before-completion.md)

Dependencies: 14, 40, gorenstein-symmetry-counterexample:278.

### 42. Recovering prescribed extensions before completion

Status: proved/agent

Statement: For each nonzero split basic finite-dimensional k-algebra B there is a
point as in 40 with no nonzero projective or injective in D_h and an exact functor
mod B→D_h inducing split injections on Hom spaces from Dᵇ(mod B) into Dᵇ(D_h) and
from D_sg(B) into Dᵇ(D_h)/thick(U) for the underlying test U. For B=k one can take a
three-vertex acyclic quiver. Over algebraically closed k these categories occur at
extreme limits of bricks on every connected wild acyclic quiver. The versions over
k(t) occur at extreme stable limits on every ray of 12.

Evidence: [Three vertices](notes/2026-12-20-181736-an-extreme-point-with-neither-projectives-nor-injectives.md)
· [Exact functors at a smaller scale](notes/2026-12-20-182140-exact-functors-from-intertwining-at-a-smaller-scale.md)
· [Extension products and the singularity category](notes/2026-12-20-182246-recovering-any-finite-algebras-extensions-at-a-point-without-indecomposables.md)

Dependencies: 8, 13, 14, 40, 41.

### 43. A superdecomposable fixed module

Status: proved/agent

Statement: For F as in 40 with positive multiplicities, there exists a nonzero
pure-injective A-module I with FI≃I≃I⊕I. All nonzero summands are isomorphic to I
and End_A(I) is simple regular with center k. Its vanishing tests are exactly the
h-null tests. If F induces isomorphisms on first extensions on all modules,
Ext¹_A(X,I)=0 for every X with arbitrarily many predecessors.

Evidence: [A fixed injective hull](notes/2026-12-20-182906-a-superdecomposable-pure-injective-fixed-by-the-embedding.md)

Dependencies: 40, 41, gorenstein-symmetry-counterexample:278.

## Realizing operations by syzygy

### 44. Deletion in a finitely presented algebra of isolated cycles

Status: proved/agent

Statement: Over every field a finitely presented Λ with idempotent f has Λ≅fΛf and
Λ≅k×Λ f Λ with Λ f Λ Morita equivalent to Λ. Its category of all modules is
equivalent to k-Vect × Λ-Mod by a vector-space factor and T V=fV with the indicated
action. All finite modules are sums of isolated simple projective injective cycles
C_n, one in each dimension n+1, with T deleting one state.

Evidence: [The two inverse tests, splitting, and deletion](notes/2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md)

Dependencies: none.

### 45. One tensor operation per syzygy and control of all finite resolutions

Status: proved/agent

Statement: Let T be tensor by a k-central bimodule finitely generated projective on
the right over a finitely presented k-algebra. Allow finitely many matrix
invertibility tests preserved by T. A connected split basic algebra with two simples
and radical eighth power zero or three simples and radical fourth power zero admits
an exact functor X with ΩX(V)≃X(TV) and |X(V)| comparable to |TV| on finite
admissible inputs. Both right finitistic dimensions vanish. On terminating inputs
put l(V)=min{j : TʲV=0}. The little and big left finitistic dimensions are infinite
exactly when l is unbounded on finite and arbitrary terminating admissible inputs,
respectively. For c_n=sup |TⁿV|/|V| on
nonzero finite terminating admissible inputs (empty supremum zero), c_n≤K b_n and
b_{n+h}≤K c_n with h=20 or 41 respectively. Two simples are necessary and sufficient
for infinite little dimension, even with ΩL_{j+1}≃L_j, pd L_j=j and |L_j|=Θ(j+1).

Evidence: [The two actions, the identified vertices and the minimal resolution](notes/2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md)
· [Disk tests and the reduction of all resolutions](notes/2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md)
· [Two tests, eliminating earlier-column terms and interleaving the square](notes/2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md)

Dependencies: 44.

### 46. A boundary at hereditary quotients

Status: proved/agent

Statement: If a square-zero ideal has hereditary quotient then both little
finitistic dimensions are finite, without a section. For split extensions G⋉I the
same holds for G derived equivalent to a finite-dimensional hereditary algebra. With
global dimension d and indecomposable homology width bounded by w for G,
findim(G⋉I)<∞ iff the kernels of powers of I⊗ᴸ_G− stabilize on Dᵇ(G-mod). Each bound
gives an explicit bound for the other.

Evidence: [Retracts of the reduced resolution and Fitting on two terms](notes/2026-12-24-175523-uniform-termination-and-the-hereditary-obstruction-for-square-zero-ideals.md)

Dependencies: none.

### 47. Complete implications among eight tests of unbounded resolutions

Status: proved/agent

Statement: Write B,U for infinite big and little finitistic dimensions, O for a
nonzero two-sided orbit on the finite-pd cone, R for r_f>0, E for such an orbit zero
at all positive times, C for actual finite predecessors by successive minimal
syzygies starting at a nonzero projective. Subscript ₑ requires at most exponential
growth backwards. The implications are generated by Cₑ⇒C⇒E⇒O⇒U⇒B, Cₑ⇒Eₑ⇒E and
Eₑ⇒R⇒O. Over every field every consistent assignment occurs on the left of a
connected split basic algebra with both right finitistic dimensions zero, with two
simples and radical eighth power zero or three simples and radical fourth power
zero.

Evidence: [The eight tests and realization by products](notes/2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md)
· [the replacement of four inputs over arbitrary fields](notes/2026-12-24-051101-the-same-leading-size-law-with-four-kinds-of-compatibility.md)
· [Fourth radical power and uniform vertices](notes/2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md#6-consequences-at-the-first-possible-loewy-length)
· [Two and three simples](notes/2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md)
· [Two tests, eliminating earlier-column terms and interleaving the square](notes/2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md)

Dependencies: 19, 21, 22, 45.

### 48. All finite-pd radii and growth laws

Status: proved/agent

Statement: The finite-pd radii over any fixed field are exactly the finite
nonnegative reals s with strict rational upper cut of the form s<q iff ∃i ∀j
P(q,i,j) for a computable predicate. There are noncomputable examples even over
finite fields. Compare sequences by u_{n+h}≤C v_n and v_{n+h}≤C u_n for fixed h,C.
This class of b_n is derived invariant. Over each field the possible laws are
exactly the classes of uniformly lower semicomputable finite nonnegative
submultiplicative sequences with u₀=1. The least dimension at pd n can eventually
exceed any given computable function with every minimum finite.

Evidence: [Descent of finite resolutions and approximation of the upper cut](notes/2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md)
· [Realization over every field](notes/2026-12-24-052803-growth-laws-radii-and-decision-problems-over-every-field.md)
· [Fourth radical power and uniform vertices](notes/2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md#6-consequences-at-the-first-possible-loewy-length)
· [Two and three simples](notes/2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md)
· [Prescribing every admissible law and removing the fixed step](notes/2026-12-24-052142-all-growth-laws-for-the-largest-syzygy-ratios-up-to-bounded-shifts.md)

Dependencies: 20, 21, 45.

### 49. Decision complexity of projective dimensions

Status: proved/agent

Statement: On prime-field input tables interpreted over any fixed field, infinite
left little finitistic dimension is Π⁰₂-complete and positive finite-pd radius is
Σ⁰₃-complete. On a fixed connected split basic algebra, finiteness of pd for
prime-field module inputs is Σ⁰₁-complete even with b_n=O((n+1)²) and r_f=1. This
holds with two simples and radical eighth power zero, or on pairwise Hom-orthogonal
absolute bricks with three simples and radical fourth power zero.

Evidence: [The predicates, fixed families and obstruction to a bound](notes/2026-12-24-052217-exact-decision-complexity-of-the-little-dimension-and-positive-radius.md)
· [The transfer to every field](notes/2026-12-24-052803-growth-laws-radii-and-decision-problems-over-every-field.md)
· [Fourth radical power and uniform vertices](notes/2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md#6-consequences-at-the-first-possible-loewy-length)
· [Two and three simples](notes/2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md)
· [The counter operations, the fixed simulation and the dimension bound](notes/2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md)
· [Two tests, eliminating earlier-column terms and interleaving the square](notes/2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md)

Dependencies: 45, 47, 48.

### 50. Universal dynamics on finite projective resolutions

Status: proved/agent

Statement: Over every field there is a connected split basic algebra with three
simples, radical fourth power zero, right finitistic dimensions zero and left
finite-pd radius one admitting a sequence M₀,M₁,… starting at a nonzero projective
with ΩM_{n+1}≃M_n. The limits of its normalized outgoing profiles contain an
invariant copy of every compact metric homeomorphism for normalized syzygy. Given
nondecreasing g→∞, one can require c(n+1)≤|M_n|≤C(n+1)g(n) eventually. On 93 simples
with radical fourth power zero one can require absolute indecomposability at the
sampled times with Ω¹⁰M_{n+1}≃M_n, pd M_n=10n+a for fixed 0≤a<10 and use the tenth
power of the dynamics.

Evidence: [Central commutators read bits and deletion supplies the finite approximations](notes/2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md)
· [Two and three simples](notes/2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md)
· [Joining all summands at their roots](notes/2026-12-24-120950-universality-among-indecomposable-modules-of-finite-projective-dimension.md)
· [Two tests, eliminating earlier-column terms and interleaving the square](notes/2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md)

Dependencies: 21, 44, 45.

### 51. Forward dynamics in radical cube zero

Status: proved/agent

Statement: For T induced on modules by any unital substitution R→Mat_b(R) on a
finitely generated free associative algebra R with b≥1 there is an exact functor X
on finite R-modules into modules over a connected split basic algebra with two
simples and radical cube zero, with Ω X(V)≃X(TV), size proportional to dim V and Hom
modulo maps through one simple equal to the original Hom, with square-zero kernel.
The embedding extends to normalized ranks. With three simples and radical cube zero
the limits of the successive syzygies of one one-dimensional injective simple can
contain every compact metric homeomorphism under normalized syzygy. These are
modules of infinite pd.

Evidence: [The multiplication table, word elimination and a zero variable](notes/2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md)
· [Polynomial tape operations, prescribed outputs and the uniform rank estimate](notes/2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md)

Dependencies: 50.

## Dynamics and homological counterexamples

### 52. A forward shift with a missing predecessor

Status: proved/agent

Statement: Let u,v:D(S)→D(B) be restrictions of two homological dg localizations of
a finite directed dg algebra B over k at perfect tests. Suppose E_i=uU_i are proper
with vU_i≃E_{i+1} for i≥0, H ⊗ᴸ_B E₀≃k for a perfect right H, and the left adjoint
vᴸ kills a common right orthogonal to perfect tests that contains E₀. Then one can
construct an ordinary finite-dimensional algebra over k with an injective simple as
in auslander-reiten-counterexample:78. Over every field this input exists with self-maps of E₀ in degrees 0 and 3
and dim Ext²(E_n,E₀)=n² for n>0.
For ordinary B and E_i nonzero modules the two localizations and the
annihilation hypothesis alone give, for fixed b,d and X=E₀⊠E₀,
modules H_i,J on one ordinary algebra with pd H_i=b+(d+2)i+pd X,
[H_i,H_i]=[X,X], [H_i,H_j]=0 for i<j and
[H_i,J]=(D[X,X])[−b]⊗(k[−d−1]⊕k[−d−2])^{⊗i}.
The projective-line sequence used in auslander-reiten-counterexample:87 gives these data after imposing
g=t in alternate coordinates, with pd X=10 and top [X,X]=6.

Evidence: [Moving the representations, losing the first one and extracting a line](notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md)
· [A cycle and two ways of visiting its states](notes/2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md)
· [The backward step, the Serre dual and two ordinary matrix tests](notes/2026-12-26-124439-how-a-missing-predecessor-gives-unbounded-finite-projective-dimensions.md)

Dependencies: auslander-reiten-counterexample:78.

### 53. Returned orbits inside a hereditary category

Status: proved/agent

Statement: Within Dᵇ(H-mod) itself for H=kQ with Q finite acyclic, some nonzero
X and finite derived tensor T with [TⁱX,X]=0 for i>0 and T invertible
from [TⁱX,H] to [Tⁱ⁺¹X,TH] for i≥0 exist iff k has an infinite-order
unit and Q contains a full Euclidean subquiver. For T required to be a
derived autoequivalence or an exact symmetry replace Euclidean by an
unoriented cycle, including a double edge. For a given autoequivalence on
connected Q of infinite type remove its shift on projective components
to get F with Fᵖ=τᵃσ for p>0 and vertex-fixing σ. If a≠0 this test
requires Q itself a cycle and σ of infinite order modulo vertex scalings,
which suffice. If a=0 use 54 on an F-stable hereditary section.
Those classes are periodic. For any given T such an X exists iff
there is a cycle of at most |Q₀|/2 Kronecker families of nonsplit
extensions on exceptional pairs (Hom zero both ways, Ext¹ dimensions
2 and 0) on distinct dimension rays. Require generic orthogonality
both ways at independent points of different families, the comparison
at a generic point of each family, and T taking it up to shift into
the next with infinite-order projective transformation after a turn.
Every success gives a scalar brick over k for T. After geometric
splitting, each indecomposable orbit eventually moves by these
fractional linear maps, including on Jordan blocks of any length.

Evidence: [Which orbits can occur inside a hereditary category?](notes/2026-12-25-202448-which-returned-orbits-can-occur-inside-a-hereditary-category.md)
· [A given tensor operation and the Kronecker parameters](notes/2026-12-25-205836-every-successful-hereditary-orbit-eventually-moves-kronecker-parameters.md)

Dependencies: 54.

### 54. Realizing an exact symmetry by syzygies

Status: proved/agent

Statement: Given a k-linear exact autoequivalence σ of C-mod and s≥1,
adjoining s sinks and one square-zero ideal gives R and an exact
embedding M. For pd_C Z≤s, Ω^{s+1} MZ≃M(σZ) and MZ is Gorenstein-projective.
For m≥0, 0≤i≤s and p=m(s+1)+i, Extᵖ_R(MZ,MW) is Extⁱ_C(σ^m Z,W) for all W.
For pd_C W≤s, Tor_p^R(Hom_R(MZ,R),MW) is Ext^{s−i}_C(Z,σ^{m+1} W).
Both regular injective dimensions are ≤s+1 if gl.dim C≤s. For finite
gl.dim C, D_sg(R) is the derived category of twisted periodic complexes
L^{i+s+1}=σ⁻¹Lⁱ. Finite pd means acyclicity. R satisfies ARC.
One may start inside H via an exact k-linear embedding j preserving
all Ext and Hom with pd_H≤s on j(C) and the indicated iterates after j.
For C,H hereditary and s=1 set G=M(C). Both regular injective dimensions
are ≤2, and modulo projectives Ω²U≃M(σ Hom̲_R(G,U)) ⊕ Ω M(σ Ext¹_R(G,U)).
GARC fails iff some Z≠0 has Hom and Ext¹ from σ^m Z to Z zero for all
large m. Every indecomposable summand then has this for every m≠0.
For unipotent motion in characteristic zero a single successful test at
m=1 suffices. For C=kQ let π be the vertex permutation and b its order.
GARC fails exactly when some full unoriented cycle J (including a double
edge) has disjoint distinct π-translates without arrows between them
and σᵇ on J has infinite order modulo vertex scalings. Then Z may have
lines on J and zero elsewhere. For C split up to Morita equivalence by
a finite Galois extension use the same test over the extension, taking
translates under both π and Galois. Over finite fields fixed counts on
indecomposables for linear changes of parallel arrows are preserved by
reorientation using inverse transpose, and at square zero by arbitrary
simple reflections of dimension vectors.
Alternatively put a twisted differential σY→Y on C-mod, or on the
C-corner after Bongartz completion in H. For zero differential MZ
and n≥1, Extⁿ(MZ,MW)=Hom_C(σⁿZ,W)⊕Ext¹_C(σ^{n−1}Z,W).
Stably ΩⁿU≃Ω M(σ^{n−1}H(U)) for homology H(U), n≥1 on C-mod and
n≥3 on the corner. The same ARC and GARC criteria apply.
For a finite poset of height l in strict steps, put a square-zero
differential on a full subposet H commuting with its comparisons
up to a multiplicative cocycle λ. Both regular injective dimensions
are ≤l. Finite pd means zero homology on H. From 2l+2 on, the terms
of each minimal resolution are isomorphic and syzygy dimension vectors
constant. ARC holds. GARC fails iff some closed walk in H has λ-product
of infinite order, inverting on down steps. Otherwise all resolutions
are eventually periodic. For H a crown with such a product, the failures
are exactly the modules with nonzero homology and all homology arrows
invertible. A shortest such walk in general supplies M with a line,
Ext*(M,M)=k⊕k[−1], Ext^{>1}(M,R)=0 and Tor_*^R(Extⁱ_R(M,R),M)=0
for every i over this R.

Evidence: [Successive sinks and the two directions of the orbit](notes/2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md)
· [The hereditary case and classification of all high syzygies](notes/2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md)
· [The algebra of periodic complexes and its singularity category](notes/2026-12-25-145903-the-algebra-of-periodic-complexes-with-specified-injective-terms.md)
· [Extracting the bricks and finite tests for general symmetries](notes/2026-12-25-150237-recovering-the-moving-bricks-from-a-hereditary-category.md)
· [A finite list of full cycles by counting fixed classes](notes/2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md)
· [One twisted differential and Bongartz completion](notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md)
· [Detecting generalized ARC by a cycle in a poset](notes/2026-12-25-165959-a-cycle-in-a-poset-detects-generalized-arc-for-a-twisted-differential.md)

Dependencies: none.

### 55. A missed object and Gorenstein asymmetry

Status: proved/agent

Statement: For an enhanced fully faithful F on perfect right modules over a proper
connective dg B, take the full subcategory of proper left modules X with FB ⊗ᴸ_B
X=0. If nonzero, this category has exactly the cohomology profiles of complexes of
infinite grade on the left over an ordinary A of finite left and infinite right
regular injective dimensions, up to inflation. For any fixed finite cohomology range
and upper bound on map degrees A can preserve these objects and maps in that range.
Such input exists over every field and also suffices for the transfer of auslander-reiten-counterexample:78.

Evidence: [The shifted dual construction, the gluing witness and the widths](notes/2026-12-24-130107-one-missed-representation-for-two-homological-constructions.md)
· [The rigid systems, order of choices and comparison](notes/2026-12-24-111228-a-three-slot-multiplication-table-for-gorenstein-symmetry-over-every-field.md)

Dependencies: auslander-reiten-counterexample:78, gorenstein-symmetry-counterexample:222, gorenstein-symmetry-counterexample:254–255, gorenstein-symmetry-counterexample:260, gorenstein-symmetry-counterexample:340, gorenstein-symmetry-counterexample:346–348.

### 56. All nine two-sided Nakayama possibilities within one connected derived equivalence class

Status: proved/agent

Statement: Over every field and for any r≥1, connected algebras in one derived
equivalence class realize independently on each side every minimum width 1,…,r for
nonzero bounded finite complexes of infinite grade and both possibilities at width
zero, with or without a simple of infinite grade. In particular all nine possible
pairs of fixed-side answers to Strong and Generalized Nakayama occur. Every member
has failures of Auslander–Reiten on both sides.

Evidence: [Opposite widths, a projective link and the tilting modules](notes/2026-12-24-113833-all-nine-left-and-right-nakayama-possibilities-in-one-derived-equivalence-class.md)

Dependencies: auslander-reiten-counterexample:78, 52.

## Prescribing the exceptions

### 57. Uniform Ext asymptotics after adjoining loops

Status: proved/agent

Statement: In a symmetric algebra A take a one-dimensional simple T whose trace-dual
socle element s lies in rad² A and with dim Ext¹(T,T)≥2. Add r≥100(dim A)² loops
supported on T, killing the radical and with x_i x_j=δ_{ij}s. For some λ>r+1, λ^{−n}
dim Extⁿ(M,N) converges to a(M)b(N)/a(T), with a,b the limits for pairs with T in
the second and first slot and a(T)=b(T)>0. A zero factor is equivalent to eventual
vanishing in that defining pair. For a(M)>0 the forward syzygy profiles converge to
a common normalized fixed point with size factor λ, and for b(N)>0 the inverse
syzygy profiles converge to another with forward size factor 1/λ. The error after
division by λⁿ is bounded by K θⁿ dim M dim N with θ<1 independent of both modules.
On the closed cone of projective-free profiles the rescaled positive and negative
syzygy powers have rank-one limits with the same type of bound in the uniform Hom
norm.

Evidence: [Loop maps, an exact recurrence and the leading coefficients](notes/2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md)
· [The uniform estimates and the identification over the old quotient](notes/2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md)

Dependencies: none.

### 58. One symmetric orbit with universal forward dynamics and a single backward limit

Status: proved/agent

Statement: Over every field a connected symmetric algebra has exactly one syzygy
orbit of indecomposable nonprojectives with zero positive self-Ext, represented by a
one-dimensional simple U. Its forward normalized profiles contain every compact
metric homeomorphism among their limits with one syzygy acting, despite convergent
normalized dimension vectors. All nonprojectives have one common inverse syzygy
limit. Outside thick(U) all have a common forward limit too, and the leading
coefficient in 57 against every nonprojective is positive. The forward size factors
on the universal family and at the latter common point can be arbitrarily large and
arbitrarily far apart in ratio.

Evidence: [Isolation and induction through the common-limit construction](notes/2026-12-24-135038-one-orbit-with-universal-forward-limits-and-a-unique-backward-limit.md)

Dependencies: 50, 51, 52, 57.

### 59. Realizing a prescribed category by vanishing of Ext

Status: proved/agent

Statement: For any finite-dimensional C and finite left Y there is a connected B
whose complexes of infinite grade are equivalent to 𝒟_Y={X∈Dᵇ(C-mod) | RHom_C(X,Y)
bounded}, mapping equivalently to the singular subcategory ℰ(B) with bounded regular
dual. On the right ℰ is zero. Modules of infinite grade correspond exactly to
C-modules M with Ext_C^{>0}(M,Y)=0, retaining all extensions. All stable left
modules with zero positive regular Ext correspond to X with H^{<0}(X)=0 and
H^{>0}RHom_C(X,Y)=0, retaining all positive extensions. For Y=C/rad C a connected
symmetric algebra has stable subcategory of eventual self-Ext vanishing equivalent
to per(Cᵒᵖ⋉D(Cᵒᵖ)[1]).

Evidence: [The growth comparison and the equivalences from a single sink](notes/2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md)
· [The homological quotient, the lifting argument and the two dg descriptions](notes/2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md)

Dependencies: 52, 57.

### 60. Selecting by an enumerable list of projective maps

Status: proved/agent

Statement: The ordinary and symmetric realizations of 59 can take as input the
subcategory 𝒟 of Dᵇ(C-mod) given by W⊗ᴸ_C X=0 for a right module W and by inverting
a computably enumerable list of matrices of fixed maps of right projectives on every
cohomology module, as specified in §3 of the evidence. In the ordinary case this
gives the category of complexes of infinite grade equivalent to ℰ and to 𝒟. On the
right ℰ=0. In the symmetric case the stable subcategory a=0 of 57 admits a full
dense functor with square-zero kernel to pairs (X,ξ) with X∈𝒟 and ξ a linear
functional on Hom(X,X[−2]), with maps as in (2) of the second note, and b>0 for
every nonprojective.

Evidence: [One finite resolution giving all the tests simultaneously](notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md)
· [Products, finite support and the trace pairing at the infinite end](notes/2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md)

Dependencies: 51, 57, 59.

### 61. Any proper connective dg algebra as the input to both constructions

Status: proved/agent

Statement: For any proper connective dg E the category per E of perfect right dg
modules is realized as the entire category of complexes of infinite grade and the
entire singular subcategory with bounded regular dual over a connected CM-free
algebra. The right subcategory vanishes. A connected symmetric output has stable
subcategory of eventual self-Ext vanishing equivalent to the category of twists by
the shifted dual of per E as defined in the evidence, with the thick category
generated by the zero twist of E equivalent to per(E⋉DE[1]), equal to the whole
subcategory for amplitude at most one.

Evidence: [Selection by the old simples and the shifted dual of the map complexes](notes/2026-12-24-172904-the-whole-exceptional-category-from-a-proper-connective-dg-algebra.md)

Dependencies: auslander-reiten-counterexample:78, 59, 60.

### 62. Arbitrary tuples of matrices classify every witness above degree one

Status: proved/agent

Statement: For each r≥2 over every field a connected finite-dimensional symmetric
algebra has all nonzero stable objects with zero self-Ext above one exactly the
shifts of a full extension-closed copy of finite modules over the free algebra on r
generators. The copy preserves Ext¹ and generates the entire stable subcategory of
eventual self-Ext vanishing. Every nonzero object of the latter has first self-Ext
dimension at least r. One fixed algebra for r=2 realizes all finite-dimensional
stable endomorphism algebras on the list.

Evidence: [Width and diagonal variations in the twisted differential](notes/2026-12-24-173225-all-tuples-of-matrices-and-no-other-counterexamples-above-degree-one.md)

Dependencies: 61.

### 63. One hundred possibilities for five homological conditions on both sides

Status: proved/agent

Statement: Among connected finite-dimensional algebras CM-free on both sides, all
combinations permitted by weakly Gorenstein ⇒ GARC ⇒ ARC and weakly Gorenstein ⇒
Strong Nakayama ⇒ Generalized Nakayama occur independently on each side, over every
field. The hundred examples have the same two singularity categories and number of
simples. All three combinations for GARC and ARC occur also on symmetric algebras.
In the middle case a simple has exactly one nonzero positive self-Ext, of dimension
one in degree two.

Evidence: [Three tests on small quivers and the two-sided construction](notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md)

Dependencies: 56, 59, 60.

### 64. Decision complexity for algebras and individual modules

Status: proved/agent

Statement: Over every fixed computably presented field the failures of ARC, GARC,
Strong Nakayama, weakly Gorenstein and, on symmetric tables, Tachikawa II and GARC
are Σ⁰₂-complete on finite multiplication tables. No computable upper bound on
finite minimum witness size exists for ARC or Tachikawa II. On computable lists of
pairwise Hom-orthogonal nonprojective rigid bricks over fixed connected algebras,
detecting ARC or Tachikawa II witnesses is Π⁰₁-complete even for symmetric algebras
with self-Ext dimensions in {0,1}.

Evidence: [From a program to the smallest counterexample](notes/2026-12-24-154357-the-smallest-counterexample-can-count-every-output-of-a-program.md)
· [The three tests and a formula for the growth coefficient](notes/2026-12-24-145144-undecidable-counterexample-tests-on-a-fixed-algebra.md)

Dependencies: 52, 59, 60, 63.

## Finite windows for tensor operations

### 65. Iterating complexes of tensor operations over an ordinary algebra

Status: proved/agent

Statement: For an exhaustive multiplicatively filtered R with finite levels
and R₀=k let B_m have blocks R_{j−i} for 0≤i≤j≤m and repeat an R-module V
at each level as V(m). Let L tensor with a finite complex of finite right
free bimodules with filtration-preserving left matrices and differential
bounds b_i. For m=h+Σ b_i a square-zero extension of B_m times another
finite-global-dimension algebra realizes (LV)(m)
by two derived tensors with its ideal on V(m), whenever each cohomology
of LV repeats by derived induction from h to m. For R=U(𝔤) take h=dim 𝔤.
In characteristic zero the contraction complex for 𝔤𝔩_r, r≥2, gives bricks
Y_n from Symⁿ with pd 3n+r²+1. Ext(Y_n,Y₀) has first and last nonzero
degrees 2n and 3n+r². For k with an infinite-order unit the scaling orbit
on the Kronecker algebra gives two-dimensional bricks X_n over one
square-zero extension with Ext(X₀,X_n) one line in degrees n,n+1 only.

Evidence: [Finite windows for tensor operations and their cones](notes/2026-12-26-104633-finite-windows-for-tensor-operations-and-their-cones.md)

Dependencies: none.
