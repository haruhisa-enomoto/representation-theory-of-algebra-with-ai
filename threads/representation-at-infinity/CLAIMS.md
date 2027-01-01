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
* [66 · Growth in tame type](#growth-in-tame-type)
* [67 · Ordinary singularity comparison for tensor constructions](#ordinary-singularity-comparison-for-tensor-constructions)
* [68 · Maximal rates of translation on tame algebras](#maximal-rates-of-translation-on-tame-algebras)
* [69–100 · Ordinary singularity categories and finitistic dimensions](#ordinary-singularity-categories-and-finitistic-dimensions)
* [101–104 · Generation and cogeneration](#generation-and-cogeneration)
* [105–110 · Undecidability of finite global dimension](#undecidability-of-finite-global-dimension)
* [111–115 · Undecidability in homology and resolutions](#undecidability-in-homology-and-resolutions)
* [116–119 · Endomorphism algebras and perpendicular categories](#endomorphism-algebras-and-perpendicular-categories)
* [120–122 · Reversible syzygies and derived equivalence](#reversible-syzygies-and-derived-equivalence)
* [123–125 · Tilting distances and dualities](#tilting-distances-and-dualities)
* [126–127 · Exact structures and the theory of modules](#exact-structures-and-the-theory-of-modules)
* [128–131 · Rigidity and tilting finiteness](#rigidity-and-tilting-finiteness)
* [132–134 · Approximations and prescribed generators](#approximations-and-prescribed-generators)
* [135–137 · Commutative rings and cohomology](#commutative-rings-and-cohomology)
* [138–140 · Stable equivalence and symmetric algebras](#stable-equivalence-and-symmetric-algebras)
* [141–142 · Serre orbits on a directed algebra](#serre-orbits-on-a-directed-algebra)
* [143–145 · Self-extensions and dominant dimension](#self-extensions-and-dominant-dimension)
* [146–147 · Exceptional dimensions and presilting in a thick subcategory](#exceptional-dimensions-and-presilting-in-a-thick-subcategory)
* [148–150 · Derived equivalence in finite global dimension](#derived-equivalence-in-finite-global-dimension)
* [151–152 · The entire exceptional set](#the-entire-exceptional-set)
* [153–155 · Hochschild quotients and operators](#hochschild-quotients-and-operators)
* [156–157 · Endomorphism algebras in special biserial type](#endomorphism-algebras-in-special-biserial-type)
* [158–159 · Equivalence as ordinary categories](#equivalence-as-ordinary-categories)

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

### 47. Complete implications among nine tests of unbounded resolutions

Status: proved/agent

Statement: Write B,U for infinite big and little finitistic dimensions, O for a
nonzero two-sided orbit on the finite-pd cone, R for r_f>0, E for such an orbit zero
at all positive times, C for actual finite predecessors by successive minimal
syzygies starting at a nonzero projective. Subscript ₑ requires at most exponential
growth backwards. V asks for unbounded finite projective dimensions
of finite modules with arbitrary projective coresolutions as in 91.
The implications are generated by Cₑ⇒C⇒E⇒O⇒U⇒B, C⇒V⇒U,
Cₑ⇒Eₑ⇒E and Eₑ⇒R⇒O. Over every field every consistent assignment occurs on the left of a
connected split basic algebra with both right finitistic dimensions zero, with two
simples and radical eighth power zero or three simples and radical fourth power
zero.

Evidence: [The eight tests and realization by products](notes/2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md)
· [the replacement of four inputs over arbitrary fields](notes/2026-12-24-051101-the-same-leading-size-law-with-four-kinds-of-compatibility.md)
· [Fourth radical power and uniform vertices](notes/2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md#6-consequences-at-the-first-possible-loewy-length)
· [Two and three simples](notes/2026-12-24-125528-which-resolution-phenomena-already-occur-on-two-simple-modules.md)
· [Two tests, eliminating earlier-column terms and interleaving the square](notes/2026-12-24-181903-all-finite-resolutions-on-three-simples-at-loewy-length-four.md)
· [Arbitrary projective predecessors](notes/2027-01-01-060431-arbitrary-projective-predecessors-and-the-nine-tests-for-unbounded-resolutions.md)
(constructing subagent singularity, no independent audit or owner check).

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

## Growth in tame type

### 66. Top multiplicities and coherent tests under translation

Status: proved/agent

Statement: For tame A over algebraically closed k and indecomposable X,
hom(X,S)−hom(τ⁻X,S)≤floor(√(4e+1)) for each simple S, where e is the
dimension of the End X action on Hom(X,S). For any X and coherent
F=coker(Hom(−,B)→Hom(−,Y)) given by an epimorphism B→Y, put f=dim F.
Then f(X)−f(τ⁻X)≤2√(e_F(X)(f(Y)+f(τ⁻B))), with e_F(X) the action
dimension on F(X). For self-injective A the nth minimal projective
term, syzygies Ω^(±n)X and translates τ^(±n)X have size ≤C_A(n+1)|X|.
Every positive translation eigenvalue on the boundary cone is one.

Evidence: [All kernels, including decomposable ones](notes/2027-01-01-005426-kernel-bounds-and-linear-resolutions-over-tame-self-injective-algebras.md)

Dependencies: 1 for the boundary consequences.

## Ordinary singularity comparison for tensor constructions

### 67. Finite resolutions from ordinary triangle functors

Status: proved/agent

Statement: For A in the controlled families of 45 with the indicated
tests and B arbitrary, let a k-linear triangle functor of ordinary
right singularity categories from A to B have thickly generating image.
There are C,h such that each finite-pd left B-module X admits a finite-pd
left A-module W with |Ω_B^(n+h)X|≤C|Ω_AⁿW|≤C²|Ω_BⁿX| for all n≥0.
Increasing test multiplicities allows all X of liminf exponential rate
below a prescribed threshold ≥1, allowing infinite pd on both sides.
Within the families ordinary equivalence preserves the eight answers
in 47. Over each field there are infinite antichains for such functors
with all eight true and finite-pd radius one, with two simples and
J⁸=0 or three simples and J⁴=0.

Evidence: [Ordinary comparison and the antichain](notes/2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 21, 35, 44, 45, 47, 48.

## Maximal rates of translation on tame algebras

### 68. The injective cogenerator detects maximal forward growth

Status: proved/agent

Statement: For tame A over algebraically closed k, let I be the sum of
the indecomposable injectives, u_n=|τⁿI| and N_n=sup |τⁿX|/|X| for
nonzero X. Both max(1,u_n) and max(1,N_n) have the same limiting nth
root R. If R>1, ∑_{b≤j<2b} u_j R^(−j) is bounded below by a positive
constant for all large b and some indecomposable injective has limsup
rate R. Also N_n≤C_A(1+n+∑_{j<n}(n−j)u_j^(3/2)). Dually for inverse
translates and projectives.

Evidence: [A filtration of stable Hom into simples](notes/2027-01-01-011515-measuring-all-translate-growth-on-the-injectives.md)

Dependencies: 66, 1 for the boundary interpretation.

## Ordinary singularity categories and finitistic dimensions

### 69. The maximal syzygy rate from sizes of objects

Status: proved/agent

Statement: On the ordinary singularity category of right modules, take
nonzero finite-valued nonnegative functions additive on sums and
subadditive on triangles. The supremum of the s>0 for which such a
function satisfies f(X[−1])=s f(X) is the largest left syzygy rate,
using zero for the empty supremum. Thus a triangle functor from A to B
on these categories with thickly generating image implies r(B)≤r(A)
without any linearity assumption.

Evidence: [The intrinsic size formula](notes/2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md#7-the-largest-rate-for-arbitrary-algebras)

Dependencies: 20 and the size formula modulo injectives linked in the proof.

### 70. Transfer through a hereditary algebra

Status: proved/agent

Statement: Let A=G⋉I be a split square-zero extension with G of finite
global dimension, with some positive derived tensor power of I factoring
through a hereditary algebra by bounded finite bimodule complexes. Then
both little dimensions are finite. For a k-linear triangle functor from
the ordinary right singularity category of A to that of B with thickly
generating image, B has finite little left dimension and its positive
left syzygy spectrum lies in that of A. For some C,h and every m,
n≥N_m, finite left B-module X, some finite left A-module W satisfies
|Ω_B^(n+j+h)X|≤C|Ω_A^jW|≤C²|Ω_B^(n+j)X| for 0≤j≤m.
If pd X≤n+m one can take W of finite pd with the inequalities for all j≥0.
One cutoff works for all windows, with a single W for the entire
resolution of each X, if the positive-step complex K of the proof
splits into shifts of individually left-rigid or right-projective
bimodules, or all right homologies of its tensor powers lie in a fixed
finite additive subcategory.

Evidence: [Finite windows in the ordinary category](notes/2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md)
· [Entire resolutions](notes/2027-01-01-013707-entire-resolutions-from-ordinary-singular-functors-over-a-hereditary-factor.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 20, 46 for the related hereditary obstruction.

### 71. A 16-dimensional separation of the two finitistic dimensions

Status: proved/agent

Statement: Over every field a connected split basic algebra of dimension
16 with two simples and J⁴=0 has both little finitistic dimensions and
the big right finitistic dimension one. It has infinite big left
finitistic dimension with countably generated modules M_i satisfying
Ω M_(i+1)≅M_i and M₀ nonzero projective. For λ=(3+√5)/2 its positive
syzygy spectra are {λ⁻¹,λ} on the left and {λ} on the right. For every
target as in 70 and finite left module X there, b(n)=|ΩⁿX| satisfies
b(n+t)≍λ^(−t)b(n)+λ^(n+t)limsup_i λ^(−i)b(i) for all t≥0 on one
common tail, with uniform comparison constants.

Evidence: [Two-term lifts over three arrows](notes/2027-01-01-012459-a-sixteen-dimensional-algebra-with-little-one-and-infinite-big-dimension.md)
· [The two rates and uniform estimate](notes/2027-01-01-014040-two-isolated-syzygy-rates-and-a-uniform-estimate-for-every-resolution.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 20, 70 for the growth results. None for the example.

### 72. Uniform lower bounds for high syzygies from the ordinary category

Status: proved/agent

Statement: Suppose E:Dᵇ(mod-R)→T_B is a k-linear triangle functor
with thickly generating image from a hereditary algebra into the
ordinary right singularity category. Suppose E(R)≅E(K) respecting
the left actions for a bounded finite bimodule complex K for which
K⊗ᴸ_R− takes finite left modules to homological degrees 1 through d.
Then |ΩⁿX|≤C|Ω^(n+1)X| uniformly on one common tail over all finite
left B-modules X. All targets in 70 qualify. For any k-linear triangle
endofunctor L of the hereditary derived category there is p so for
every q≥p total homology size at L^p Y is bounded by a constant
depending on q times that at L^q Y for all Y.

Evidence: [Quantitative stabilization on cones](notes/2027-01-01-013500-a-lower-bound-on-every-high-syzygy-from-ordinary-singularity-data.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 70 for the application and tail construction.

### 73. Transfer of entire resolutions by cutting a projective generator in two

Status: proved/agent

Statement: Let P be a finite right projective generator over A, U a
submodule, G=(A/rad A) ⊕ U ⊕ (P/U). Assume either submodules or quotients
of finite sums of G have finitely many indecomposables up to isomorphism.
This includes a representation-finite quotient by a square-zero ideal.
For any k-linear triangle functor T_A→T_B of ordinary right singularity
categories with thickly generating image there are constants C,h so
every finite left B-module X has a finite left A-module W satisfying
|Ω_B^(n+h)X|≤C|Ω_A^n W|≤C²|Ω_B^n X| for all n≥0. Finiteness of the
little left dimension passes to B. No separability is required.

Evidence: [Projective presentations of array functors](notes/2027-01-01-014707-ordinary-singular-functors-when-a-quotient-has-finite-representation-type.md)
· [Both variances of the cut](notes/2027-01-01-032025-ordinary-singular-functors-and-a-projective-generator-cut-in-two.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 67 for the array construction.

### 74. Arbitrarily large grade with the injective cogenerator marked

Status: proved/agent

Statement: The existence of nonzero finite right modules of arbitrarily
large grade, allowing infinity, is intrinsic to the ordinary k-linear
singularity category with the image of the injective cogenerator marked
up to shift and additive closure. It pulls back along exact k-linear
functors with thickly generating image which take that object into the
additive closure of a shift of the target's marked object. This forces
infinite little left finitistic dimension at the source. The proof
also gives a sufficient single-degree Tor concentration test on
witnesses of unbounded finite projective dimension.

Evidence: [The marked-object criterion](notes/2027-01-01-021514-arbitrarily-large-grade-from-the-ordinary-singularity-category-with-its-injective-object.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: none beyond the standard homological facts used there.

### 75. Entire resolutions in Loewy length four from the multiplication table

Status: proved/agent

Statement: For split basic A with J⁴=0, the comparison in Claim 73
also holds under the linear surjectivity condition (1) of the proof
on the associated graded multiplication. In particular this covers
all split quiver algebras with J⁴=0 and no quadratic relations,
irrespective of the cubic relations or representation type of A/J².

Evidence: [Adjusting second-layer differentials](notes/2027-01-01-022137-an-ordinary-comparison-in-loewy-length-four-from-the-multiplication-table.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the ordinary category comparison constructions linked
in the note.

### 76. Ordinary singular functors from corners with short resolutions off the corner

Status: proved/agent

Statement: Let A=eΓe where Γ has finite global dimension and every
left simple killed by e has projective dimension ≤3. This includes
c.gldim A≤3, in particular repdim A≤3. Any k-linear triangle
functor between ordinary right singularity categories from A to B
with thickly generating image forces finite little left finitistic
dimension of B. On fixed finite windows, sums of adjacent tensor
homology dimensions are realized by Tor against a module with a
two-term presentation by summands of sums of eΓ.
If repdim A≤3, every ordinary k-linear triangle functor admits
the uniform comparison (1) in the third note on the Auslander
generator, using one finite module on the left of A for each
finite module on the left of B and covering the entire tail.
When the image thickly generates, their whole left resolutions
satisfy the two-sided size inequalities (2) there.
The entire comparison and finiteness conclusion also hold for
any generator-cogenerator G if evaluating projective resolutions
of the right End(G)-simples at A gives fourth short exact sequences
split in the singularity category. This is equivalent to sufficiently
high powers of the left adjoint to syzygy having one-step
Hom(−,G)-exact coresolutions by add G.

Evidence: [Generator case](notes/2027-01-01-023950-ordinary-singular-functors-from-algebras-of-representation-dimension-at-most-three.md)
· [Arbitrary hosts](notes/2027-01-01-025853-a-three-step-test-away-from-an-idempotent.md)
· [Entire resolutions for repdim at most three](notes/2027-01-01-050039-entire-opposite-resolutions-under-ordinary-singular-functors-from-representation-dimension-at-most-three.md)
· [Finite singular triangle tests](notes/2027-01-01-052310-finite-tests-on-singular-triangles-for-comparison-of-entire-opposite-resolutions.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the homological functors into arrays as located in the notes.

### 77. Signed resolutions in arbitrary finite windows

Status: proved/agent

Statement: If an ordinary k-linear triangle functor between right
singularity categories from A to B has thickly generating image and
B has infinite little left finitistic dimension, in every finite
window there exist the exact sequences (1) with terminal Ext
equalities (2) of the proof. At each degree the difference Zₙ−Mₙ
has nonnegative coefficients on any prescribed finite list of
indecomposables, simultaneously for that list.

Evidence: [Exact sequences and terminal dimensions](notes/2027-01-01-030116-signed-finite-resolutions-forced-by-a-terminal-homological-functor.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: terminal functors and rank identities in the linked proof.

### 78. A corner criterion with no finite global dimension hypothesis

Status: proved/agent

Statement: Let A=eΓe. Suppose for some k≥0 the induced right
Γ-module Ω^k(A/rad A)⊗_A eΓ and the right Γ-simples at all
primitive f with left A-pd(eΓf)>k have projective dimension
at most three over Γ. Every ordinary k-linear triangle functor
of right singularity categories from A to B with thickly
generating image forces finite little left finitistic dimension of B.

Evidence: [Selected simples and a syzygy](notes/2027-01-01-033807-a-corner-test-using-one-syzygy-and-selected-right-simples.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the three-step comparison of Claim 76.

### 79. Comparing resolutions in split ordinary singularity categories

Status: proved/agent

Statement: In the right singularity category of A suppose the image U
of A/rad A has U[−1] in add U and End(U) is an increasing countable
union of finite-dimensional separable unital k-subalgebras. These
conditions are intrinsic to the ordinary category. An ordinary
k-linear triangle functor to the right singularity category of B
realizes the high tensor homology dimensions of the image of U
against each left B-module as top dimensions in a single minimal
left A-resolution. With thickly generating image it compares all
syzygy sizes and transfers finite little left finitistic dimension
from A to B. For equivalences both directions hold.

Evidence: [The endomorphisms of the sum of the simples](notes/2027-01-01-035235-a-comparison-from-the-endomorphisms-of-the-sum-of-the-simples-in-the-ordinary-singularity-category.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the array construction and comparisons located in the proof.

### 80. Local separability in the ordinary singularity category

Status: proved/agent

Statement: Each finite subset of each endomorphism ring in the
ordinary singularity category lies in a unital finite-dimensional
separable k-subalgebra on one side iff it does on the other.
Equivalent on either side is the finite syzygy and endomorphism
test in §1 of the proof. Both sides then have finite syzygy type
in high degrees. Every thickly generating ordinary k-linear
triangle functor from the right singularity category to that of
B forces finite big left finitistic dimension of B.

Evidence: [Symmetry and finite syzygy type](notes/2027-01-01-035755-local-separability-in-the-singularity-category-is-left-right-symmetric-and-forces-finite-syzygy-type.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: Claim 79 and the syzygy arguments in the proof.

### 81. The abstract singularity category detects finite syzygy type

Status: proved/agent

Statement: Right syzygy-finiteness over any field is equivalent to
the flat action criterion in §1 of Flat actions on the underlying
k-linear right singularity category. It passes along k-linear functors
preserving weak kernels which are full and dense up to summands or
admit a k-linear section up to isomorphism. In particular it is
invariant under k-linear equivalences without shift or triangles.
For algebras A,B over the same field, if the right singularity
category of B embeds fully faithfully and additively into any
Verdier quotient of that of A or its idempotent completion,
right syzygy-finiteness of A implies that of B. This implication
also holds after tensoring both algebras with the path algebra of
any finite acyclic quiver. No k-linearity is required here.

Evidence: [Subcategories and localizations](notes/2027-01-01-043328-subcategories-and-localizations-of-the-ordinary-singularity-category-of-a-syzygy-finite-algebra.md)
· [Acyclic quiver extensions](notes/2027-01-01-043517-quiver-tensor-products-from-full-subcategories-of-ordinary-localizations.md)
· [Forgetting scalars](notes/2027-01-01-043730-syzygy-finiteness-under-fully-faithful-additive-functors-with-no-linearity-hypothesis.md)
· [Flat actions](notes/2027-01-01-042703-detecting-syzygy-finiteness-in-the-underlying-k-linear-singularity-category.md)
· [Uniform weak kernels](notes/2027-01-01-040400-ordinary-singular-equivalence-preserves-finite-syzygy-type.md)
· [Precedents](notes/2027-01-01-040601-precedents-for-invariance-of-syzygy-finiteness.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the stable descriptions in §3 of the proof of 80 and the
fixed test list in the proof of 83.

### 82. Stable lifts and the opposite side for syzygy-finite sources

Status: proved/agent

Statement: If A is right syzygy-finite, every ordinary k-linear
triangle functor on right singularity categories from A to B has
a stable lift up to shift preserving weak kernels and commuting
with syzygy. It has a left adjoint and a corresponding stable
functor back on left modules with the Tor isomorphisms in (2)
of the proof. For an equivalence the stable composites are
syzygy powers, the opposite singularity categories are additively
equivalent with shift and all syzygy sizes compare on both sides.
These comparisons already hold for additive equivalences with
shift over a common field. The Tor isomorphisms of abelian
groups then compare ranks up to constants, exactly over finite,
algebraically closed or number fields. For a k-linear triangle
equivalence when the extra
hypothesis holds for the single arrow, the stable lifts can preserve
left triangles and the opposite singularity categories are
triangle equivalent.

Evidence: [Twisted scalars](notes/2027-01-01-043902-additive-equivalences-with-shift-and-two-sided-estimates-over-possibly-twisted-field-actions.md)
· [Equivalences with shift, §5](notes/2027-01-01-042703-detecting-syzygy-finiteness-in-the-underlying-k-linear-singularity-category.md)
· [Lifts and adjoints](notes/2027-01-01-040903-stable-lifts-adjoints-and-two-sided-comparison-for-ordinary-singular-equivalences-of-syzygy-finite-algebras.md)
· [Acyclic quivers and triangles](notes/2027-01-01-041544-syzygy-finiteness-after-tensoring-with-a-quiver-and-triangle-equivalence-on-the-opposite-side.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: Claim 81 and the stable arguments located in the notes.

### 83. Ordinary quotients recover ranks and integral windows for syzygy-finite algebras

Status: proved/agent

Statement: For A right syzygy-finite and T the quotient of Dᵇ(mod-A)
by any thick subcategory containing the perfects, nonnegative
additive functions on mod T recover the face of real ranks by
evaluation on images of representable maps and pullback. Ordinary
homological functors with shift into arrays of vector spaces give
exactly the corresponding integral windows, including the prescribed
support and bounds of Theorem 2 in the note.

Evidence: [Rank cones and windows](notes/2027-01-01-042359-ranks-and-integral-windows-from-the-ordinary-quotient-of-a-syzygy-finite-algebra.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the common cone theorem and stable adjunction in the note.

### 84. Six vertices detect a uniform syzygy splitting

Status: proved/agent

Statement: For the linearly oriented quiver L on six vertices,
A⊗kL is syzygy-finite iff some common Ωᵇ makes every stable
map regular (admits an inner inverse), iff A⊗kQ is syzygy-finite
for every Dynkin quiver Q. The conditions imply their opposite
versions. If A has infinite global dimension, no finite acyclic
quiver with non-positive-definite Tits form gives a syzygy-finite
tensor product.

Evidence: [Six vertices](notes/2027-01-01-044320-six-vertices-detect-a-common-syzygy-splitting-every-stable-map.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the criterion for diagrams in the proof of 81 and
the tensor product arguments located in the note.

### 85. Finitistic dimensions and derived dimension

Status: proved/agent

Statement: For each fixed finite T the finite projective dimensions
of summands of extensions between objects of add T are uniformly
bounded. Hence eventual syzygy extension dimension at most one
implies finite little finitistic dimension on that side. The
least derived dimensions admitting infinite little and infinite
big finitistic dimension are three and two respectively, over
every field.

Evidence: [Summands of two-layer extensions](notes/2027-01-01-050314-finite-projective-dimension-of-summands-of-two-layer-extensions.md)
· [Earlier criterion of Zheng–Ma–Huang and the summand issue](notes/2027-01-01-053004-two-layer-summands-and-the-omega-extension-dimension-in-the-literature.md)
(constructing subagent singularity, no independent audit or owner check)
· [Exact thresholds](notes/2027-01-01-050938-the-first-possible-derived-dimensions-for-infinite-finitistic-dimensions.md).

Dependencies: 45, 76, corner-global-dimension:56 and Chen as located.

### 86. Auslander–Reiten for summands of two-layer syzygies

Status: proved/agent

Statement: If the eventual extension dimension of syzygies is at
most one, the Auslander–Reiten conjecture holds on that side.
The alternating tails of the self-extension dimensions of
indecomposable nonprojectives M with Ext^{>0}(M,A)=0 and eventual
self-extension vanishing satisfy (2) of the proof. In particular
at derived dimension at most two, Auslander–Reiten, both Tachikawa
assertions, Wakamatsu tilting and Gorenstein symmetry hold in
their usual scopes on both sides.

Evidence: [Characteristic polynomials on the tail](notes/2027-01-01-050901-the-auslander-reiten-conjecture-for-summands-of-two-layer-syzygies.md)
· [Consequences](notes/2027-01-01-050938-the-first-possible-derived-dimensions-for-infinite-finitistic-dimensions.md).

Dependencies: 85, corner-global-dimension:56 and
homological-implications:2,11. Method credits in the proof.

### 87. The eventual extension dimension of syzygies is left–right symmetric

Status: proved/agent

Statement: Let b≥0 and d≥1. If all b-th syzygies on the right
are summands of d-layer extensions from a fixed T, all
(b+d−1)-st syzygies on the left are summands of d-layer extensions
from one fixed module on the left, with filtered module size at
most a constant times the syzygy size. Thus Ω-extension dimension
is left–right symmetric. A two-layer bound on either side gives
finite little finitistic dimension and Auslander–Reiten on both.

Evidence: [Transpose and universal extensions](notes/2027-01-01-052646-the-eventual-extension-dimension-of-syzygies-is-left-right-symmetric.md)
· [Literature and terminology](notes/2027-01-01-053004-two-layer-summands-and-the-omega-extension-dimension-in-the-literature.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: transpose and syzygy adjunction as located. For
the consequences use 85 and 86.

### 88. Finite opposite finitistic dimension from two-layer syzygies

Status: proved/agent

Statement: Suppose A has Ω-extension dimension at most one,
and F between the right singularity categories of A and B is
additive, commutes with shift, sends consecutive maps of
triangles to weak kernel pairs and has thickly generating
image. Then B has finite little left finitistic dimension.
This includes triangle functors with thickly generating
image and abstract equivalences commuting with shift. The
fields may be unrelated. With a common field and k-linearity,
|ΩʲX|≤c|Ωʲ⁺¹X| for all finite left B-modules X and all j≥N,
with c,N uniform. For this quantitative assertion it suffices
that for some b≥0,h≥1 and finite left A-module T every h-fold
composite of left stable A-maps vanishing in the singularity
category factors after Ωᵇ through a summand of an extension
between objects of add T.

Evidence: [Two-layer comparison](notes/2027-01-01-054213-ordinary-singular-functors-from-algebras-with-two-layer-syzygies.md)
· [Removing linearity](notes/2027-01-01-054539-two-layer-comparison-without-linearity-over-the-fields.md)
· [Quantitative comparison](notes/2027-01-01-054723-a-uniform-lower-bound-on-all-high-syzygies-under-two-layer-comparison.md)
· [An ideal of maps suffices](notes/2027-01-01-054925-two-layers-are-needed-only-for-maps-that-vanish-in-the-singularity-category.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 87 and the singular comparison constructions in the notes.

### 89. Stable adjoints without a shift and representability in one degree

Status: proved/agent

Statement: A k-linear functor on stable finite modules from A to B
sending short exact sequences to weak kernel pairs admits a left
adjoint with a linear bound on projective-free sizes. For the
singular projection q on finite left A-modules, if a k-linear
homological functor K on the singularity category has finite
K(q(A/rad A)), then K(qM[−j])≅Tor_{j+1}(X,M) for every j≥0
and a single finite right X unique stably.

Evidence: [The unshifted adjoint](notes/2027-01-01-055313-half-exact-functors-give-stable-adjoints-with-no-syzygy-shift.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: auslander-reiten-smalo-book-problems:16 and stable
transpose as located.

### 90. Countable acyclic complexes from the ordinary opposite singularity category

Status: proved/agent

Statement: The homotopy category of acyclic complexes of
countably generated left projectives modulo its square-zero
phantom ideal identifies with the countable-dimensional
covariant k-linear homological functors on the ordinary right
singularity category by degree-zero tensor cohomology h.
For Q,R the phantom maps are Ext¹(h_{Q[1]},h_R) in the whole
linear functor category and have dimension zero or |k|^{ℵ₀}.
The singularity category with shift determines the dimensions
of all homotopy Hom spaces for such complexes.

Evidence: [Countable realization and phantoms](notes/2027-01-01-055719-countable-acyclic-complexes-from-the-ordinary-opposite-singularity-category.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 19 and the constructions in the note.

### 91. Finite modules admitting infinite projective coresolutions

Status: proved/agent

Statement: For n≥1 let dₙ(A) be the least size of a finite left
module of projective dimension n admitting an infinite projective
coresolution with arbitrary terms, or ∞ if none. It suffices
to use countably generated terms. A k-linear triangle functor
between right singularity categories from A to B with thickly
generating image implies dₙ(A)≤C d_{n+h}(B) for some C,h
independent of n. Thus unboundedness of the attained projective
dimensions is an ordinary singular equivalence invariant on the
opposite side. Over each fixed finite field this test is
Π⁰₃-complete even with the eight older tests fixed, and
admission of the coresolution is Π⁰₁-complete for modules
of pd 50 over one fixed algebra. Up to constant factors and
bounded shifts the profiles (n+1)(1+μ(n)) all occur, for
μ nondecreasing lower semicomputable with values in ℕ∪{∞}.

Evidence: [Complexity and realizations](notes/2027-01-01-060722-the-complexity-and-cost-of-finite-initial-segments-of-arbitrary-acyclic-complexes.md) ·
[Transferring finite terms](notes/2027-01-01-055842-finite-modules-with-infinite-projective-coresolutions-of-arbitrary-size.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 90 and the generator comparison in the note.

### 92. Certificates and undecidability for big finitistic dimension

Status: proved/agent

Statement: For the right semisimple quotient S, big left
finitistic dimension B≤n iff ΩⁿS is a summand of a finite
filtration by projectives and Ωⁿ⁺¹S. Then all left modules X
satisfy dim ΩʲX ≤ C dim Ωʲ⁺¹X for j>n, in cardinal dimensions
with C independent of X and j. On prime-field tables over
each fixed field, B finite and B≤n for each fixed n≥20 are
Σ⁰₁-complete, already on connected split basic two-simple
algebras with J⁸=0, left little dimension ≤20 and right big
dimension zero. Even there finite B has no computable upper
bound in input length. With three simples and J⁴=0 the same
holds with 41 replacing 20. For deciding B finite and bounding its
finite values, J³=0 and two simples suffice, with left little
dimension exactly one or exactly two and both right dimensions zero. A
deterministic machine halting in h steps gives B=h+3
and nontermination gives B infinite. Under these same
two-simple promises any computably enumerable union
of closed sets over ℤ[t₁,…,t_d] is the B-finite locus
of one affine-linear integral family, simultaneously over
all fields. One integral algebra can realize any computably
enumerable set of finite-big primes with B infinite over ℚ.

In split graded families on fixed vertex and free corner
spaces with jointly surjective degree-one products onto
degree two, J³=0 and no simple left module of finite pd in
any fibre, these are exactly the possible B-finite loci.
The two restricted thresholds in 93 are effectively open
in such families.

Evidence: [The minimum little dimension](notes/2027-01-01-074717-undecidable-big-dimension-with-every-positive-finite-module-pd-equal-to-one.md) ·
[Exact description of loci](notes/2027-01-01-064259-exactly-the-finite-big-loci-with-radical-cube-zero-and-no-finite-pd-simple.md) ·
[Fixed tables and varying fields](notes/2027-01-01-063409-fixed-multiplication-tables-with-prescribed-jumps-of-the-big-finitistic-dimension.md) ·
[Two simples and three layers](notes/2027-01-01-063144-the-big-finitistic-dimension-is-undecidable-on-two-simples-with-radical-cube-zero.md) · [Finite certificates and decision complexity](notes/2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: finite filtration criterion after Šťovíček and
Dey, resolution realizations cited in the note.

### 93. Exact values at radical cube zero

Status: proved/agent

Statement: For each finitely presented algebra H over a field,
a connected split basic algebra with three simples and J³=0
has both right finitistic dimensions zero and both left
values in {1,2}. Left little f=2 iff H has a nonzero finite
module and left big B=2 iff H≠0. On prime-field tables over
any fixed field under these promises f=2 is Σ⁰₁-complete
even if B=2, B=2 is Π⁰₁-complete even if f=1, and f=B is
Σ⁰₁-complete. These are the first undecidable thresholds.

A connected split basic algebra with nine simples and J³=0
has both right finitistic dimensions three and both left
dimensions in {2,3}. Left little f is three iff H has a
nonzero finite module and left big B is three iff H≠0.
On prime-field tables over any fixed field under these
promises f=3 is Σ⁰₁-complete even if B=3, B=3 is Π⁰₁-complete
even if f=2, and f=B is Σ⁰₁-complete. The minimum size in
pd three when f=3 has no computable bound in input length.
For arbitrary algebras on such tables one can decide existence
of a module of prescribed pd n≥1 annihilated by J² in each size
class. At J³=0 these restricted suprema approximate each
unrestricted one from below to within one unit.

Evidence: [The first undecidable thresholds](notes/2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md) · [Deciding the two-layer tests](notes/2027-01-01-062358-computing-both-finitistic-dimensions-within-one-when-the-radical-cube-vanishes.md) · [Projective dimension three](notes/2027-01-01-062035-projective-dimension-three-is-undecidable-with-radical-cube-zero.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: graph presentation and decision problems cited in the note.

### 94. Prescribing both infinite finitistic dimension loci

Status: proved/agent

Statement: Both finitistic dimensions are invariant under
arbitrary field extensions. For finite free algebra tables
over ℤ[t₁,…,t_d] let U,V be the loci of infinite little and
infinite big left dimension respectively. They are exactly
the pairs U⊆V with U a countable intersection of uniformly
computably enumerable unions of constructible tests and
the complement of V a computably enumerable union of such
tests. Realizations can have two simples and J⁸=0 or three
and J⁴=0, with both right values zero and Dᵇ=thick(A⊕DA).
For one integral algebra U on primes can be any Π⁰₂ set,
independently of membership in characteristic zero, even
with V everywhere. Another can have little finite everywhere
and eventually above every computable function on primes.

Evidence: [Classification and examples](notes/2027-01-01-064729-prescribing-both-infinite-finitistic-dimension-loci-over-every-field.md) ·
[Uniform resolution realization](notes/2027-01-01-064530-one-projective-resolution-construction-over-every-specialization.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 92 and the syzygy realization and machine
constructions linked in the notes.

### 95. Open families with infinite big dimension at radical cube zero

Status: proved/agent

Statement: For split basic A with n simples, J³=0, all left
simples of infinite pd and at least one loop, positive left
little dimension is at most n+rank d≤2n−1, where d records
the multiplicities in the second radical layers of the
indecomposable projectives. The two maximal-rank tests (1)
of the note with its positivity assumptions give infinite
big dimension, a countable acyclic projective complex starting
with all short projectives and both right values zero.
Nonempty open families attain 2n−1 for every n≥2 over
every field.

Evidence: [Rank tests and sharp bound](notes/2027-01-01-065416-infinite-big-dimension-on-open-families-and-a-sharp-finite-bound-with-loops.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: radical-layer recurrence and kernel constructions
in the note.

### 96. Quadratic global dimension at radical cube zero

Status: proved/agent

Statement: For m,r≥1 over every field there is a connected
split basic algebra with J³=0, n=m+r+1 simples and finite
global dimension (m+1)(r+2)−2. This gives ⌊(n+2)²/4⌋−2 at
n≥3 and quadratic order of the largest finite global and
little finitistic dimensions at fixed n. Over fields of
size >m the dimension can be 4r+5m, in particular 57 for
global dimension 58. The quadratic order also holds in algebra dimension over
every field at once. Integral tables of ranks 264s+4 and
449s+420 give finite global dimension at least 264s²+19s−2
and s²+4s−3 respectively. The latter have no parallel arrows.

Evidence: [Line construction and comparisons](notes/2027-01-01-070056-quadratic-global-dimension-when-the-radical-cube-vanishes.md) ·
[Integral tables](notes/2027-01-01-070243-finite-global-dimension-quadratic-in-algebra-dimension-over-every-field-at-once.md) ·
[No parallel arrows](notes/2027-01-01-070358-quadratic-global-dimensions-with-no-parallel-arrows-over-all-fields.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: Tang's square-zero extension method and the
Zimmermann-Huisgen bounds cited in the note.

### 97. Large finite global dimension with bounded Loewy length

Status: proved/agent

Statement: For every L≥2 there are integral tables giving
connected split basic algebras of Loewy length L and arbitrarily
large dimension d with finite global dimension g≥c_L d^{L−1}
over every field. With Loewy length O(log d) one can attain
log g≥(log d)²/(2 log 4)−O(log d log log d). Both conclusions
hold without parallel arrows, replacing 4 by 28.

For radical fourth power zero over any field with a unit
of order greater than 2^r one can take d=48r+40 and
g≥(r+2)2^r. For order greater than 2^{r+1} one can exclude
parallel arrows with d=96r+96. There is an integral family
giving exponential growth over all fields with radical
sixth power zero.

Evidence: [Exponential bounds](notes/2027-01-01-071407-exponential-finite-global-dimension-with-radical-fourth-power-zero.md) · [Repeating a Tor group](notes/2027-01-01-070913-no-polynomial-bound-on-finite-global-dimension-in-terms-of-algebra-dimension.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 96 and the square-zero method in its references.

### 98. Finite global dimension beyond every fixed exponential tower

Status: proved/agent

Statement: For n,h≥1 put E₀(n)=n, E_{i+1}(n)=2^{E_i(n)}.
There is an absolute C and one integral table per pair n,h
giving over every field a connected split basic algebra of
dimension at most n C^h and Loewy length at most Ch with no
loops or parallel arrows and E_h(n)≤gl.dim A<∞. Hence no
elementary upper bound exists. More generally the derived
products of the edge bimodules of §2 detect exactly the
compatible paths through the closed correspondences satisfying
(2). The paths also give a tower lower bound for consistency
lengths in the difference Nullstellensatz.

Evidence: [Correspondences, power tests and nesting](notes/2027-01-01-071604-finite-global-dimension-beyond-every-fixed-tower-of-exponentials.md)
(Codex /root, no independent audit or owner check).

Dependencies: the square-zero calculation of 96. See the note
for the concurrent contribution from 97 to uniform power tests.

### 99. Simultaneous exact specialization of all four finitistic dimensions

Status: proved/agent

Statement: On Spec ℤ[t₁,…,t_d] the quadruples of little and big
finitistic dimensions on both sides of one finite free algebra
table are precisely the functions with, separately on each side,
0≤f≤B≤∞, f=0 iff B=0 and {f≥n}, {B<n} uniformly computably
enumerable unions of constructible sets in n. The values on
fields are read at the kernel prime. Realization is effective
on connected algebras with split semisimple quotient, J⁶=0
and bounded derived category thickly generated by projectives
and injectives. With all values positive, twelve simples and
J⁵=0 suffice, reduced to seven and J³=0 for values in {1,2}.
On one side only one can set both opposite values to zero,
using six simples and J⁵=0 for all positive pairs.

Evidence: [Positive pairs](notes/2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md) ·
[Including zero](notes/2027-01-01-073036-exact-specialization-of-both-finitistic-dimensions-including-zero.md) ·
[Two independent sides](notes/2027-01-01-073200-independent-exact-specialization-of-all-four-finitistic-dimensions.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 93, 94 and the cited syzygy constructions.

### 100. Characteristic jumps and adjacent thresholds at radical cube zero

Status: proved/agent

Statement: At J³=0 over the field fibres of one finite free
integral table a function f of nonnegative integers on zero
and the primes occurs as little left finitistic dimension iff
the following holds for m=f(0). For m=0 require f(p)=0
almost everywhere, and otherwise f(p)∈{m,m+1} almost
everywhere with {p:f(p)=m+1} computably enumerable.
The exceptions are arbitrary. One can keep big left dimension
uniformly finite and both right dimensions zero.

Over Spec ℤ[t₁,…,t_d] both pairs in 99 can be prescribed
independently at J³=0 when each function ranges over its own
two adjacent positive integers, or with one side zero. One can
require connected split basic algebras. In particular every
admissible finite constant quadruple occurs. Over ℤ[s] one can
also jump from (0,0) to (N,N) at s=0 with a single free family
of attaining modules killed by J² and both right values zero.

Evidence: [Jumps from zero](notes/2027-01-01-074018-exact-jumps-of-finite-finitistic-dimensions-with-radical-cube-zero.md) ·
[All characteristics](notes/2027-01-01-074202-the-possible-little-finitistic-dimensions-in-all-characteristics-at-radical-cube-zero.md) ·
[Independent thresholds](notes/2027-01-01-074434-exact-independent-finite-thresholds-with-radical-cube-zero.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 92, 93 and the graph realization and joining arguments
in the notes.

## Generation and cogeneration

### 101. Undecidable generation on a fixed three-vertex algebra

Status: proved/agent

Statement: Polynomial families of weak generators over
a varying three-vertex directed algebra of global dimension
two and radical cube zero can have any computably enumerable
union of constructible conditions as their classical generation
locus on Spec ℤ[t₁,…,t_d]. For a constant algebra over a prime
field the possibilities are exactly the computably enumerable
unions of closed sets, allowing the choice of algebra. In the
examples one can use sums of modules of projective dimension
one. Generation, strong generation, both admissibilities,
smoothness of the dg endomorphisms and generation of the
associated ordinary singularity category coincide. On one
fixed rational algebra, these tests for an affine linear
family of differentials evaluated at positive integers are
Σ⁰₁-complete. The generation times of the strong generators
have no computable bound in the input size.

Evidence: [All tests and the two realizations](notes/2027-01-01-080339-prescribing-classical-generation-admissibility-and-smoothness-over-a-fixed-algebra.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the finite presentations used for 92, 99
and the cycle and counter constructions cited in the note.

### 102. Simultaneous undecidability of cogeneration and dual generation on both sides

Status: proved/agent

Statement: Every enumerable locus as in 101 for varying
algebras can simultaneously prescribe smoothness, cogeneration
by the regular dg module and localizing generation by its
linear dual on both sides of a finite dg algebra T in degrees
−1,0,1. The cohomology is in degrees 0,1. Already over a
fixed rational graded algebra of finite ungraded global
dimension with varying differential the tests are Σ⁰₁-complete
on the integer family in the proof.

Evidence: [The orthogonal factor and transfer](notes/2027-01-01-080519-undecidable-cogeneration-and-generation-by-the-dual-of-the-regular-dg-module.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 71, 101, Rickard's product argument as in the note.

### 103. One integral algebra for all generation tests and eventual domination

Status: proved/agent

Statement: A single three-vertex integral table as in 101
suffices simultaneously for all arities and all computably
enumerable unions of closed conditions over ℤ, with modules
of projective dimension one as weak generators and identical
answers on field extensions. Over every finite field the
maximum finite generation time of the parameter-free test
modules of dimension ≤N eventually exceeds every computable
function of N. At bounded integral description length the
same conclusion holds over any field.

Evidence: [Universal enumeration and diagonal argument](notes/2027-01-01-081521-one-three-vertex-algebra-for-every-enumerable-closed-set-generation-test.md)
(Codex /root, no independent audit or owner check).

Dependencies: 101, the cycle labels and counter operations
specified there.

### 104. Undecidable generation on grids, Beilinson products and vector bundles

Status: proved/agent

Statement: For all sufficiently large n the universal generation
loci and description-length lower bound of 103 occur for
modules of projective dimension at most one on the product
of two inward n-leaf stars, the product of four n-element
chains, the Boolean lattice on n letters and the products of
Beilinson algebras for (ℙⁿ)⁴ and (ℙ¹)ⁿ. On these varieties
globally generated vector bundles give the same tests.
Over every infinite field finite generation times are
unbounded at bounded module dimension or bundle rank.

Evidence: [Isomorphism tests and passage to bundles](notes/2027-01-01-081752-undecidable-generation-by-modules-on-grids-and-by-vector-bundles-on-products-of-projective-spaces.md)
(Codex /root, no independent audit or owner check).

Dependencies: 101, 103, self-orthogonal-pathologies Claim 132
with the field and size extensions in the proof.

## Undecidability of finite global dimension

### 105. Finite stack operations and compression of state graphs

Status: proved/agent

Statement: For one integral three-vertex algebra B of global
dimension two with radical cube zero in every field there
exist two ordinary bimodules F_j and two three-term bimodule
complexes U_i with U_i⊗ᴸ_B F_j equal to B⊕B[1] for a match
and zero otherwise. Thus nonzero derived products test
executability on a stack. Independently, graphs of ordinary
bimodules with finitely many node algebra types of finite
global dimension can be tested for unbounded surviving walks
by a square-zero extension with at most four times the sum
of the simple counts over types, independently of the number
of states.

Evidence: [The stack operations](notes/2027-01-01-082716-two-stack-symbols-by-derived-tensors-over-one-algebra-of-global-dimension-two.md)
(constructing subagent singularity) ·
[Compression by state labels](notes/2027-01-01-083036-encoding-all-states-on-a-fixed-number-of-vertices.md)
(Codex /root). No independent audit or owner check.

Dependencies: three-vertex presentation, simultaneous
linearization and middle homology as in the stack proof,
Tang's Kronecker test and the derived path estimate of 98.

### 106. Undecidability of finite global dimension over every field

Status: proved/agent

Statement: A computable integral table per program has finite
global dimension iff that program halts, simultaneously over
every field. The algebras are connected split basic, loopless,
of Loewy length eight, with graded Cartan determinant one and
Hochschild homology concentrated in degree zero of dimension
the number of simples. The test is Σ⁰₁-complete and the
largest finite value in each exact dimension n eventually
exceeds every total computable function of n. These assertions
also hold with no parallel arrows and homogeneous path relations
with Loewy length at most 29, or without the homogeneity and
graded determinant conditions at Loewy length at most 17,
retaining the ungraded determinant.

Evidence: [Machine, ordinary edges, cyclic traces and exact dimensions](notes/2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 98, 105 and the machine construction of Jeandel
specified in the note.

### 107. Finite global dimension versus four infinite finitistic dimensions

Status: proved/agent

Statement: The halting test in 106 still works under the promise
that all four finitistic dimensions are infinite in negative
instances, with all the listed quiver and vanishing conditions.
One may instead use 36 simples with radical tenth power zero,
graded Cartan determinant one and inverse of degree at most 15,
no loops and the same Hochschild homology vanishing. In both
versions the nth Betti number of every finite module of projective
dimension ≥2n is at least cλⁿ for c>0, λ>1 depending only on
the table. Neither singularity category has nonzero periodic
objects.

Evidence: [Reserved symbols and Betti growth](notes/2027-01-01-083838-all-four-finitistic-dimensions-infinite-with-zero-positive-hochschild-homology.md)
(constructing subagent singularity) ·
[Thirty-six simples](notes/2027-01-01-090046-undecidability-on-thirty-six-simples-with-graded-cartan-inverse-of-degree-at-most-fifteen.md)
(Codex /root). No independent audit or owner check.

Dependencies: 105–106, the line calculations of 98 and the usual
syzygy description of morphisms in the singularity category.

### 108. A fixed quiver preserving modules, resolutions and singularity categories

Status: proved/agent

Statement: For every n≥1, h≥3 all split basic algebras B on n
vertices occur as corners of admissible quotients A on one fixed
strongly connected quiver with simple planar bipartite graph,
maximum degree three, girth ≥h and no opposite pairs. On both
sides induction is fully faithful exact preserving minimal projective
resolutions, restriction preserves projectives and the pair induces
inverse singularity and stable Gorenstein-projective equivalences.
Global and each finitistic dimension agree above a computable
threshold. Positive Hochschild homology, eventual Hochschild
cohomology and Cartan determinant agree. One can preserve monomial
relations, and realize any positive grading with degree-zero
vertex ring by path length up to rescaling.

Evidence: [The auxiliary algebra and the comparison](notes/2027-01-01-090515-a-universal-fixed-quiver-for-corners-resolutions-and-singularity-categories.md)
(Codex /root, no independent audit or owner check).

Dependencies: fd-atlas-problem-resolution:126, Tang's constructions
as there, the trace calculation in 106 and the standard syzygy
description of singularity categories.

### 109. Undecidability with homogeneous relations on one sparse quiver

Status: proved/agent

Statement: The halting versus four infinite dimensions dichotomy
of 107 holds for homogeneous integral relations on one fixed
quiver as in 108, with graded Cartan determinant one and zero
positive Hochschild homology. A Gröbner basis and a smooth
comparison with identical normal paths are supplied. Even good
reduction at one specified prime is undecidable assuming good
reduction everywhere else and smoothness over ℚ. Contravariant
finiteness of the finite-pd modules, syzygy finiteness and
Gorensteinness are also undecidable on the promised family.

Evidence: [Homogeneous relations, normal paths and reduction](notes/2027-01-01-091000-undecidability-within-homogeneous-relations-on-one-sparse-quiver.md)
(Codex /root, no independent audit or owner check).

Dependencies: 107–108.

### 110. No pointwise finite cohomological functors and undecidable singular equivalence

Status: proved/agent

Statement: For R=G⋉I with g=gl.dim G finite, if the dth derived
tensor power of I is Y⊕Y[u] as bimodules for some d≥1, then
R⊕DR generates the bounded derived category in ≤8d(g+1) layers.
All Gorenstein-projectives are projective, even infinite ones,
and all pointwise finite-dimensional (co)homological functors on
the ordinary singularity category vanish. The inputs of 109
retain the latter two properties and have no nonzero periodic
singular objects. Singular equivalence to a fixed reference
is undecidable even on connected homogeneous quotients of a
single quiver as in 108 with infinite global dimension, identical
positive Hochschild homology and stable Gorenstein-projective
categories equivalent to the stable category of the dual numbers.

Evidence: [Repeated summands and the counit](notes/2027-01-01-091110-a-singularity-category-invisible-to-pointwise-finite-cohomological-functors.md)
(Codex /root, no independent audit or owner check).

Dependencies: 38, 107–109.

## Undecidability in homology and resolutions

### 111. Choosing indecomposable summands of syzygies

Status: proved/agent

Statement: Over any finite field the problem of repeatedly
choosing a nonzero indecomposable summand of the syzygy of
the preceding choice, starting at a simple, realizes exactly
the Muchnik degrees of effectively closed sets of binary sequences.
On one integral algebra, for every simple of infinite projective
dimension, no infinite chain is computable and even just among
the indecomposable summands of its syzygies the finite-pd test
is Turing-complete among computably enumerable problems.

Evidence: [Effective choices of summands](notes/2027-01-01-084439-infinite-choices-of-indecomposable-syzygy-summands-realize-every-effective-closed-mass-problem.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 105–107 and the computability constructions in the proof.

### 112. The positive Hochschild homology locus

Status: proved/agent

Statement: On Spec ℤ[t₁,…,t_s] the loci of some nonzero
positive Hochschild homology of finite free tables are exactly
the computably enumerable unions of closed sets. Realizations
have zero positive homology off the locus, dimension ≥2^{n/6}
in all sufficiently large degrees n on it, Loewy length nine,
graded Cartan determinant one and all four finitistic dimensions
infinite. Every computably enumerable set of prime characteristics
can occur. Even with identical answers over all fields the test
of vanishing in every positive degree is Π⁰₁-complete at Loewy
length eight.

Evidence: [Accepting computations and twisted arrows](notes/2027-01-01-085222-prescribing-the-nonvanishing-of-positive-hochschild-homology.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 105–107, the marked trace calculation and Jeandel as there.

### 113. Finite total Hochschild homology over ℚ

Status: proved/agent

Statement: All finite positive last degrees of Hochschild
homology occur over ℚ. On Spec ℚ[t₁,…,t_s] the loci of zero,
finite positive and infinite Hochschild homology in positive
degrees are exactly those defined by membership in zero,
finitely many positive and infinitely many occurrences in
a computable enumeration of closed sets. Finite total homology
is Σ⁰₂-complete even on the nonnegative integers of one line.
With finite total homology promised, vanishing in all positive
degrees is Π⁰₁-complete.

Evidence: [Rational trace calculation](notes/2027-01-01-085947-a-rational-construction-for-every-finite-positive-hochschild-homology-dimension.md) ·
[Finiteness and repeated occurrences](notes/2027-01-01-090012-finite-total-hochschild-homology-is-complete-at-the-second-existential-level-in-characteristic-zero.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: 112 and specified parts of Tang, hexagon:2612.09232v1,
a primarily AI-generated preprint with partial human checking.

### 114. All subsequential limits of Betti roots

Status: proved/agent

Statement: For a finite module of infinite projective dimension,
the limit points of the nth root of its nth Betti number form a
closed interval [a,b]⊂[1,∞) with a strict lower cut and b strict
upper cut Σ⁰₂. For any integer m≥2 one three-simple algebra
with radical fifth power zero realizes all such intervals in [1,m]
on pairwise Hom-orthogonal rigid absolute bricks in any field.
Convergence and curvature one are each Π⁰₃-complete. Polynomial
growth is Σ⁰₂-complete even at curvature one. A one-dimensional
injective simple can have a noncomputable root limit.

Evidence: [Prescribed growth intervals](notes/2027-01-01-090354-every-possible-interval-of-betti-root-limits-on-one-algebra.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: tensor simulation of a tape and syzygy realization
as in the note.

### 115. Linearity defect and rationality at radical cube zero

Status: proved/agent

Statement: For pairwise Hom-orthogonal absolute bricks on one
integral three-simple Koszul algebra with radical cube zero,
linearity is Π⁰₁-complete. Finite linearity defect, finite
generation over the Yoneda algebra and rationality, algebraicity
or D-finiteness of the Poincaré series are Σ⁰₂-complete. On
quadratic four-simple or split local algebras with radical
cube zero the corresponding Koszulness, Yoneda generation
and Hilbert series tests have these complexities. On their
quadratic duals of global dimension two or three, dimension two
is Π⁰₁-complete and smoothness is Σ⁰₂-complete. The reductions
work over all fields and over ℚ even on one affine line in
each problem.

Evidence: [Affine families of bricks](notes/2027-01-01-090828-a-fixed-three-simple-koszul-algebra-that-reads-arbitrary-enumerations-in-its-betti-numbers.md) ·
[Yoneda generation and quadratic duals](notes/2027-01-01-091148-undecidable-yoneda-generation-and-rationality-on-quadratic-algebras-with-radical-cube-zero.md)
(constructing subagent singularity, no independent audit or owner check).

Dependencies: the tape and polynomial substitution constructions
specified in the proofs. See there for Anick's precedents.

## Endomorphism algebras and perpendicular categories

### 116. Relative resolutions over small fixed algebras

Status: proved/agent

Statement: For each of the three-arrow Kronecker algebra, the
four-dimensional split local radical-square-zero algebra and
the five-dimensional commutative symmetric algebra with three
radical generators and identity multiplication form, every
finite-dimensional algebra B has a realization preserving
indecomposability, syzygies and positive Ext in the relative
structure of a generator-cogenerator G. Its singularity
category is equivalent to that of End G. With G varying,
finite global dimension of End G and finite relative pd
of one fixed indecomposable are Σ⁰₁-complete. With one G
fixed, finite relative pd of a varying module is Σ⁰₁-complete.

Evidence: [One fixed test module](notes/2027-01-01-090351-finite-relative-projective-dimension-of-one-fixed-module-is-undecidable.md) ·
[Relative realizations](notes/2027-01-01-090551-relative-syzygies-over-one-fixed-algebra-realize-ordinary-syzygies-over-every-algebra.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 107, corner-global-dimension:62 and the syzygy
computations cited in the proofs.

### 117. A decision dichotomy for acyclic and separated quivers

Status: proved/agent

Statement: For H=kQ with Q acyclic, finiteness of gl.dim End_H(G)
on generator-cogenerators G is decidable when all components
are Dynkin or Euclidean and Σ⁰₁-complete otherwise. The same
boundary holds for finite relative pd with one fixed G or
one fixed test X chosen in the hard cases. It also holds
for H=kQ/J² on using the separated quiver instead. On the
decidable side both little dimensions of End_H(G) for any
nonzero finite G are ≤dim G+1 for path algebras, respectively
≤(n+1)(dim G+2)+2 at radical square zero for n vertices.

Evidence: [Acyclic quivers](notes/2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md) ·
[Separated quivers and split extensions](notes/2027-01-01-091035-the-decision-dichotomy-at-radical-square-zero-and-a-finitistic-bound-for-split-extensions.md)
(constructing subagent corners, no independent audit or owner check).

Dependencies: 116 and the reflection and extension calculations in
the notes.

### 118. Intersections of two τ-perpendicular wide subcategories

Status: proved/agent

Statement: Every finite module category of a finitely presented
algebra occurs as the intersection of two functorially finite
τ-perpendicular subcategories, each defined by two exceptional
modules, on a directed five-simple algebra of global dimension
two with J³=0. Existence of a common nonzero semistable in
the corresponding pair of weights is Σ⁰₁-complete even when
the intersection is zero or vector spaces. Finite type and
either or both approximation properties are each Σ⁰₂-complete
on one computable family of semisimple intersections.

Evidence: [Weights and rank tests](notes/2027-01-01-091341-undecidable-intersections-of-two-tau-perpendicular-wide-subcategories.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: the cycle label construction and the presentations
in the proof.

### 119. Maximal rigid semibricks of simples

Status: proved/agent

Statement: Any finite module category of a finitely presented
algebra occurs as the two-sided Hom and Ext¹ perpendicular
of one exceptional simple on four vertices of global dimension
≤4, or of two simples on a directed five-vertex algebra of
global dimension two. Maximality among rigid semibricks is
undecidable in both cases. On a computable family the maximal
extension is unique and its finiteness Σ⁰₂-complete.

Evidence: [A source and a sink or one exceptional simple](notes/2027-01-01-091341-maximality-of-a-rigid-semibrick-is-undecidable.md)
(constructing subagent iyama, no independent audit or owner check).

Dependencies: 118.

## Reversible syzygies and derived equivalence

### 120. Reversibility with adjoints

Status: proved/agent

Statement: A fixed finite directed dg algebra realizes increment,
decrement, zero and positive tests on an infinite sequence of
pairwise orthogonal objects. Left adjoints reverse each move
and vanish off its range, with invertible counit on the
domain. Total reversible counter systems admit instances
with a fixed orbit of undecidable membership and instances
with undecidable periodicity.

Evidence: [Reversible histories](notes/2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md) ·
[Disjoint localizations](notes/2027-01-01-092251-a-finite-directed-category-implementing-both-directions-and-both-tests-of-a-counter.md)
(Codex /root, no independent audit or owner check).

Dependencies: the signed orbit, three-copy lift and class-zero auxiliary of the ARC thread as indicated.

### 121. Undecidable periodicity of Gorenstein-projectives

Status: proved/agent

Statement: Over each field, one fixed split basic algebra supports
a computable family of absolutely indecomposable Gorenstein-projectives
on which periodicity, bounded Betti numbers and infinitely many
positive self-extensions are Σ⁰₁-complete. Complete resolutions
have a common polynomial growth bound up to constants. A second
fixed algebra has an indecomposable whose forward and full syzygy
orbits have Σ⁰₁-complete membership. Inputs use prime-field matrices.

Evidence: [Reversible syzygies](notes/2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claim 120, simultaneous line realization and square-zero calculation from the ARC thread.

### 122. One derived equivalence class

Status: proved/agent

Statement: Over each field there is a fixed connected split basic
finite-dimensional algebra such that testing derived equivalence
to it is undecidable even on a computable sequence of connected
split basic tables with a fixed number of simples and bounded
Loewy length. No computable bound in the dimension of the input
controls the least width of a tilting complex in either direction
on the positive instances.

Evidence: [An additional projective forces the orbit condition](notes/2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claim 121 and Rickard's theorem as indicated.

## Tilting distances and dualities

### 123. All tilting distances along a syzygy orbit

Status: proved/agent

Statement: For a split basic finite-dimensional algebra R, there is a
construction B(M) on indecomposable nonprojective Gorenstein-projectives
with split residue field. Up to common shift and isomorphism the tilting
complexes over B(M) with end algebra B(N) correspond to the integers l
with N≅Ω^l M. Width is |l|. The least width is the distance by irreducible
tilting mutations of algebras. Reachability is undecidable. Over finite
fields distinguishing derived Picard groups virtually ℤ from those
virtually ℤ² is undecidable under that promise.

Evidence: [Recovering the exact orbit and the complexes](notes/2027-01-01-093253-all-tilting-distances-and-derived-automorphisms-along-a-syzygy-orbit.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 121–122 and Rickard's theorem.

### 124. Indistinguishability by all computable derived invariants

Status: proved/agent

Statement: Every computably enumerable equivalence relation is
realizable by derived equivalence on a computable sequence of
connected split basic algebras over each field, using prime-field
tables, fixed simple count and bounded Loewy length. Infinitely
many pairwise inequivalent members can agree on all computable
derived invariants with decidable equality, and in positive
characteristic on the full Hochschild rings with graded dual
homology as modules.

Evidence: [Inseparable classes and finite truncations](notes/2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 120–121 and 123.

### 125. Derived duality

Status: proved/agent

Statement: For connected split basic finite-dimensional algebras
over each field, with a fixed number of simples and bounded Loewy
length, it is undecidable whether the bounded derived category of
finite modules is k-linearly equivalent to its opposite, even if
every positive instance is derived equivalent to a single fixed
algebra with an anti-involution.

Evidence: [Gluing opposite projective categories](notes/2027-01-01-093602-whether-the-bounded-derived-category-admits-a-duality-is-undecidable.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 121 and 123.

## Exact structures and the theory of modules

### 126. Membership in an exact structure generated by one sequence

Status: proved/agent

Statement: On finite modules over any wild finite-dimensional
algebra over an algebraically closed field, and over the three-arrow
Kronecker algebra over every field, there is a Quillen exact structure
generated by one short exact sequence with Σ⁰₁-complete membership.
It contains every ordinary Auslander–Reiten sequence. There is an
interval of proper structures with the same projectives, injectives
and almost split sequences as usual, realizing every computably
enumerable preorder on singly generated structures.

Evidence: [Recognition by lifting against arbitrary modules, §§1–5](notes/2027-01-01-094314-undecidable-exact-structures-containing-every-auslander-reiten-sequence.md)
(Codex /root, no independent audit or owner check).

Dependencies: ringel-combinatorial-survey:24 outside the Kronecker case, the cycle and counter construction and the presentation idea of /root/iyama.

### 127. Inseparability of finite and arbitrary model tests

Status: proved/agent

Statement: On any algebra as in Claim 126, in a fixed finite
scalar vocabulary there is no computable set of sentences containing
all those true on all modules and included in those true on all finite
modules. This holds already for implications between lifting conditions
along finite monomorphisms with fixed antecedent.

Evidence: [A rejecting and an accepting computation, §6](notes/2027-01-01-094314-undecidable-exact-structures-containing-every-auslander-reiten-sequence.md)
(Codex /root, no independent audit or owner check).

Dependencies: the interpretation and counter construction of Claim 126.

## Rigidity and tilting finiteness

### 128. Maximality and size of self-orthogonal families

Status: proved/agent

Statement: In characteristic zero it is undecidable whether the
number of distinct indecomposables in a self-orthogonal family can
exceed the simple count or is bounded, even with fixed simple count.
On directed algebras with fixed simple count maximality of prescribed
self-orthogonal modules, maximality of prescribed pretilting complexes
in the whole perfect category, and existence of finite maximal
enlargements in either setting are undecidable.

Evidence: [Modules and their counts](notes/2027-01-01-094506-undecidable-counts-of-self-orthogonal-modules-and-maximality-in-finite-global-dimension.md) ·
[All amplitudes](notes/2027-01-01-094506-undecidable-maximality-of-a-pretilting-complex-in-the-whole-perfect-category.md)
(constructing subagent /root/iyama, no independent audit or owner check).

Dependencies: truncated Lie cochains and the two shifted source simples in self-orthogonal-pathologies as indicated.

### 129. Rigidity and open orbits on a ray or in one semistable class

Status: proved/agent

Statement: For directed split basic algebras on three vertices with
global dimension two and radical cube zero, existence of a nonzero
rigid module of dimension (n,n,n) for some n, or of a nonzero rigid
semistable module for a specified integral weight, is undecidable
over every field. So is finiteness of the corresponding indecomposable
classes. The same applies to open orbits on reduced varieties over
algebraically closed fields.

Evidence: [Three equal dimensions](notes/2027-01-01-094507-rigid-modules-and-open-orbits-on-a-fixed-dimension-vector-ray.md) ·
[One weight](notes/2027-01-01-094507-rigid-semistable-modules-for-one-integral-weight.md)
(constructing subagent /root/iyama, no independent audit or owner check).

Dependencies: the presentation construction in Claim 118 as indicated.

### 130. Undecidable tilting-discreteness with eight two-term tiltings

Status: proved/agent

Statement: Over every field it is undecidable whether all intervals
between the regular object and its positive shifts in the basic tilting
poset are finite, even for connected split basic algebras of fixed
simple count, bounded Loewy length and exactly eight two-term tilting
complexes. The first infinite interval of this form, if any, has no
computable upper bound on the shift in terms of the input size.

Evidence: [The entire poset versus the first infinite interval](notes/2027-01-01-094507-tilting-discreteness-of-finite-dimensional-algebras-is-undecidable.md)
(constructing subagent /root/iyama, no independent audit or owner check).

Dependencies: Claims 120–122 and the silting reduction indicated there.

### 131. Counting classical tiltings and Morita classes

Status: proved/agent

Statement: Even among tilting-discrete connected split basic algebras
of fixed simple count and bounded Loewy length over any field it is
undecidable whether there are finitely many basic classical tilting
modules, whether their projective dimensions are bounded, whether
there are finitely many tilting complexes up to common shift, or
whether the derived class contains only finitely many Morita classes.
In characteristic zero one integer parameter enters the multiplication
table affinely in fixed dimension.

Evidence: [The whole tilting poset in a strip or in the plane](notes/2027-01-01-094507-finiteness-of-classical-tilting-modules-and-of-the-derived-equivalence-class.md)
(constructing subagent /root/iyama, no independent audit or owner check).

Dependencies: Claims 120–121 and 130 and signed orbits of the ARC thread.

## Approximations and prescribed generators

### 132. Right approximations of the dual regular

Status: proved/agent

Statement: For connected split basic algebras with 36 simples and
radical tenth power zero, existence of a right approximation of
the dual regular by finite-pd modules is undecidable. With a basic
generator-cogenerator G varying over a fixed wild acyclic quiver
algebra, split radical-square-zero algebra with a wild separated
component, or the commutative symmetric algebra of Claim 116,
the relative version on one fixed indecomposable and contravariant
finiteness of the whole finite-relative-pd subcategory are undecidable.

Evidence: [Repeating the edge bimodule](notes/2027-01-01-091402-right-approximations-of-one-fixed-module-by-modules-of-finite-relative-projective-dimension.md)
(constructing subagent /root/corners, no independent audit or owner check).

Dependencies: Claims 107, 116 and 117.

### 133. Prescribing summands of Auslander generators

Status: proved/agent

Statement: For acyclic path algebras, split basic radical-square-zero
algebras and split basic self-injective algebras with radical cube
zero over any field, every finite list fits in a generator-cogenerator
of endomorphism global dimension at most three precisely in Dynkin
and Euclidean types, using separated quivers in the last two cases.
Otherwise one prescribed indecomposable can force arbitrary lower
bounds.

Evidence: [Finite lists and completions](notes/2027-01-01-091558-prescribing-summands-of-auslander-generators-in-finite-and-euclidean-type.md)
(constructing subagent /root/corners, no independent audit or owner check).

Dependencies: Claims 116–117 and corner-global-dimension:62 as indicated.

### 134. Derived Euclidean, tubular and concealed algebras

Status: proved/agent

Statement: For algebras derived equivalent to Dynkin or Euclidean
quivers over any field or to tubular weighted projective lines over
algebraically closed fields, both little finitistic dimensions of
End_A(G) are bounded linearly in the length of nonzero G. The
completion bound three in Claim 133 holds throughout these classes. The
decision dichotomy of Claim 117 extends to concealed algebras from
preprojective or preinjective tilting modules, using the type of
the original connected acyclic quiver.

Evidence: [Bounds and completions](notes/2027-01-01-091953-endomorphism-finitistic-bounds-and-completions-over-derived-euclidean-and-tubular-algebras.md) ·
[Tubular tilting sheaves](notes/2027-01-01-100328-prescribing-all-summands-at-representation-dimension-three-for-tubular-algebras.md) ·
[All derived tubular hearts](notes/2027-01-01-100507-prescribing-summands-for-all-module-hearts-of-derived-tubular-type.md) ·
[Concealed dichotomy](notes/2027-01-01-092034-the-decision-dichotomy-for-concealed-algebras.md)
(constructing subagent /root/corners, no independent audit or owner check).

Dependencies: Claims 116–117 and 132–133 and the derived descriptions cited in the proofs.

## Commutative rings and cohomology

### 135. Syzygies and Betti series over two fixed commutative local rings

Status: proved/agent

Statement: Over C=B⊗B for B=k[x,y]/(x,y)², and over its
trivial extension by DC, testing linearity of indecomposable graded
modules is Π⁰₁-complete and testing finite linearity defect or rational
Betti series is Σ⁰₂-complete on the constructed families. Over C
simple summands of positive syzygies record arbitrary computable
enumerations at prescribed sparse degrees. The two Koszul rings have
length nine and eighteen respectively over every field.

Evidence: [Free kernels over two free factors](notes/2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md) ·
[Simple summands and exact Betti series](notes/2027-01-01-092041-simple-summands-of-syzygies-over-one-commutative-ring-of-length-nine.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: the two-word computation in the proof.

### 136. Short commutative local rings and cubic potentials

Status: proved/agent

Statement: For quadratic commutative local rings with radical cube zero
or Gorenstein ones of Hilbert function (1,h,h,1), Koszulness is
Π⁰₁-complete and finite generation of the Yoneda algebra and rationality
of the residue field Betti series are Σ⁰₂-complete on the constructed
families. The three-dimensional Calabi–Yau property of ordinary cubic
Jacobian algebras of global dimension three is Π⁰₁-complete there,
even varying only the prime of reduction of one potential.

Evidence: [Quadratic duals, generation and smoothness](notes/2027-01-01-092302-undecidability-for-short-commutative-local-rings-and-cubic-jacobian-algebras.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: Claim 135 and the extension identities cited there.

### 137. Auslander’s vanishing condition on a fixed ring of length nine

Status: proved/agent

Statement: For the cyclic C-module B of Claim 135, over every field,
the positive Ext degrees against absolutely indecomposable linear
modules can be just two consecutive degrees arbitrarily late.
There is no computable bound for finite last degree. Eventual
vanishing is Σ⁰₂-complete and positive vanishing Π⁰₁-complete
on the family. For a single integral pair, nonvanishing with
binary degree as the only input is EXPSPACE-complete.

Evidence: [Prescribing Ext, Tor and Hochschild homology](notes/2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: the free-kernel construction in Claim 135.

## Stable equivalence and symmetric algebras

### 138. Fixed symmetric algebras and Auslander–Reiten components

Status: proved/agent

Statement: Over every field one connected split basic symmetric
algebra has Σ⁰₁-complete periodicity on a computable sequence of
absolutely indecomposable modules of uniformly polynomially bounded
growth up to constants. On another, membership of one fixed stable
or full Auslander–Reiten component is undecidable even on nonperiodic
indecomposables of polynomial growth. Over finite fields there is
no computable bound on the vertex dimensions or length needed to
connect two vertices in the same component.

Evidence: [Induction and paths in the orbit graph](notes/2027-01-01-095117-undecidable-periodicity-and-auslander-reiten-components-over-a-fixed-symmetric-algebra.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 120–121 and 124 and the standard almost split sequence properties.

### 139. Stable equivalence to a fixed symmetric algebra

Status: proved/agent

Statement: Over each field membership of one fixed derived equivalence
class, stable equivalence of Morita type to one fixed algebra, and
equivalence of stable categories to its stable category as additive or
triangulated k-linear categories are undecidable. All four tests agree
on the hard family of connected split basic symmetric trivial extensions
of bounded Loewy length and fixed simple count.

Evidence: [Loop estimate, two restrictions and derived equivalence](notes/2027-01-01-095327-derived-equivalence-to-a-fixed-symmetric-algebra-is-undecidable.md) ·
[Recognizing one simple from its almost split sequence](notes/2027-01-01-100204-additive-stable-equivalence-to-a-fixed-symmetric-algebra-is-undecidable.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 121–122, 138, the stable-simple-rank:29 cone argument and Rickard's theorem.

### 140. Universality on symmetric algebras

Status: proved/agent

Statement: Every computably enumerable equivalence relation occurs
simultaneously as derived equivalence on symmetric trivial extensions
and, on a fixed symmetric algebra, membership of the same stable
Auslander–Reiten component, stable triangle autoequivalence orbit,
thick subcategory membership and one-sided domination of Betti
numbers up to a constant. The latter inputs are absolutely
indecomposable with polynomial growth and eventual self-Ext vanishing.

Evidence: [Separating all orbits by Betti growth](notes/2027-01-01-095601-the-universal-equivalence-relation-for-symmetric-algebras-and-betti-growth.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 120–121, 124 and 138–139.

## Serre orbits on a directed algebra

### 141. Undecidable fractional Calabi–Yau objects on a fixed directed algebra

Status: proved/agent

Statement: Over every field there is a fixed split basic finite-dimensional
algebra H with acyclic quiver and fixed h>1 such that asking whether
S^a X≅X[b] for some a>0 and b is Σ⁰₁-complete on a computable
family of indecomposable presilting complexes of class zero with
endomorphism field k. S denotes the Serre functor. One can prescribe
b=ah. The normalized iterates S^n X[−nh] have a common bounded
projective range. Total cohomology dimensions of these iterates are
bounded in the positive cases and grow at least as (n+1)¹⁸ for n≥0
in the negative cases, with a polynomial upper bound in both directions.

Evidence: [The two parallel bimodules and the computation](notes/2027-01-01-101250-a-fixed-directed-algebra-whose-serre-functor-runs-every-reversible-computation.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 120–121 and the nonpositive counter input of Claim 131, §3.

### 142. Every enumerable equivalence relation by Serre and derived autoequivalence orbits

Status: proved/agent

Statement: The algebra and integer in Claim 141 also realize every
computably enumerable equivalence relation on computable families of
nonperiodic indecomposable presilting objects of the indicated kind,
equivalently by S[−h]-orbits, by orbits of all k-linear triangle
autoequivalences, by Auslander–Reiten components up to shift,
by membership in the thick closure of a Serre orbit, or by big-O
comparison of total cohomology dimensions along Serre powers. One can
fix a single target for undecidable membership.

Evidence: [Orbit equivalences and the role of shifts](notes/2027-01-01-101250-a-fixed-directed-algebra-whose-serre-functor-runs-every-reversible-computation.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 138, 140 and 141.

## Self-extensions and dominant dimension

### 143. A fixed linear pair problem over a commutative local Gorenstein ring

Status: proved/agent

Statement: For A the trivial extension of k[x,y]/(x,y)² and R=A⊗A
the cyclic diagonal module has undecidable positive and eventual
Ext vanishing against absolutely indecomposable linear modules
over every field. Both individual Betti series are rational with
the same denominator. Finite generation over Hochschild cohomology
is equivalent to eventual vanishing. Algebraicity of the exponential
growth rate of the Ext dimensions is Σ⁰₂-complete on a computable
family.

Evidence: [The length-36 construction](notes/2027-01-01-094859-undecidable-ext-between-linear-modules-over-one-commutative-gorenstein-ring.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: Claims 135–137 as detailed there.

### 144. All modules of finite projective dimension at one extra vertex

Status: proved/agent

Statement: For symmetric S and an indecomposable M with stable endomorphism
field k, put A=End_S(S⊕M)ᵒᵖ and d=1+inf{i>0 | Ext_S^i(M,M)≠0}.
Then dominant dimension and the little and big finitistic dimensions
on both sides equal d. Besides the old projectives the finite
indecomposables of finite projective dimension are indexed by finite
intervals of step two in [0,d]. Every module of finite projective
dimension is a sum of finite ones. The finite subcategory is
contravariantly finite exactly for finite d.

Evidence: [The interval classification and two free simple extension algebras](notes/2027-01-01-095940-finite-projective-dimensions-and-the-simple-extension-algebra-at-an-extra-vertex.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: the symmetric corner and minimality arguments in the proof.

### 145. Self-orthogonality on one symmetric algebra and both Tachikawa tests

Status: proved/agent

Statement: Over each field, on a computable family of pairwise
Hom-orthogonal rigid bricks over a fixed symmetric algebra, positive
self-Ext vanishing is Π⁰₁-complete and eventual vanishing is
Σ⁰₂-complete. The latter is equivalent to finite generation of the
ordinary or Tate self-extension algebra. For the endomorphism algebras
of Claim 144 the tests of infinite dominant dimension, positive Ext
vanishing from DA to A and infinitude of any finitistic dimension
are Π⁰₁-complete. Positive self-Ext vanishing for a single simple
on symmetric enlargements is Π⁰₁-complete. One can even vary only
the reduction prime in integral versions.

Evidence: [Rigid bricks and the two enlargements](notes/2027-01-01-100306-undecidable-self-orthogonality-for-rigid-bricks-over-one-symmetric-algebra.md) ·
[Values at the new vertex](notes/2027-01-01-095940-finite-projective-dimensions-and-the-simple-extension-algebra-at-an-extra-vertex.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: Claims 137 and 144.

## Exceptional dimensions and presilting in a thick subcategory

### 146. Projected exceptional dimensions on a fixed hereditary tree

Status: proved/agent

Statement: One fixed integral projection of the exceptional dimension
vectors of one fixed bipartite tree of maximum degree three realizes
a universal computably enumerable set on a plane, over every field.
For connected acyclic quivers of edge multiplicities at most two the
first-order theory of the ordered additive integers with this vector
predicate is decidable exactly in Dynkin and Euclidean types. In all
other such types an affine substitution defines squaring. For two
vertices of any multiplicity the theory is decidable.

Evidence: [The tree, the projection and the first-order boundary](notes/2027-01-01-101209-hereditary-exceptional-classes-and-orthogonal-projections.md)
(constructing subagent /root/iyama, no independent audit or owner check).

Dependencies: the Diophantine theorem and hereditary inputs cited in the proof.

### 147. Presilting and weak generation in finite global dimension

Status: proved/agent

Statement: On directed split basic algebras over any field it is undecidable
whether the thick closure of a rigid semibrick contains a nonzero
presilting object, even when a positive answer always gives a unique
exceptional object up to shift and no other indecomposable presilting
objects up to shift. With just a subset of the simples as input in
the algebra, the same holds for algebras of bounded finite global
dimension becoming acyclic on deletion of one vertex. There is a variant
at bounded length with a prescribed class. Weak generation by a given
complex is undecidable even on directed algebras with orthogonal zero
or generated by one exceptional object.

Evidence: [Kernels, directed realizations and the support versions](notes/2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md)
(constructing subagent /root/iyama, no independent audit or owner check).

Dependencies: the counter operations of Claim 120.

## Derived equivalence in finite global dimension

### 148. Serre computation in two cohomological degrees

Status: proved/agent

Statement: Over any field a fixed connected split basic algebra with acyclic
quiver realizes a universal reversible counter by the Serre functor
up to a fixed shift, on complexes of class zero with cohomology in
degrees 0 and 1. On an infinite orbit every strictly positive Serre
power is left orthogonal to the initial object.

Evidence: [One auxiliary and two lines](notes/2027-01-01-102556-reversible-computations-by-serre-orbits-in-two-cohomological-degrees.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 120, 141 and the directed realization in Claim 147, §5.

### 149. Recognition of a new exceptional projective up to Serre and shift

Status: proved/agent

Statement: For complexes P,Q over a fixed split basic algebra H of finite
global dimension with the support and strict positive Serre
orthogonality in Claim 148, assume P,Q are nonzero. In the one-point
dg gluings on H×H by r copies on each factor, r as in the proof,
every derived equivalence identifies the new projectives up to
Serre powers and shift. These gluings have ordinary tilting
generators with a heredity ideal at the new vertex.

Evidence: [Internal weights and Serre powers](notes/2027-01-01-102915-recognizing-a-new-exceptional-object-up-to-serre-powers.md)
(Codex /root, no independent audit or owner check).

Dependencies: the all-field rigidity and grading argument cited in §2.

### 150. Derived equivalence to a fixed quasi-hereditary algebra

Status: proved/agent

Statement: Over each field one quasi-hereditary derived class has undecidable
membership. Every computably enumerable equivalence relation occurs
on a computable family of connected split basic quasi-hereditary
algebras with bounded global dimension and Loewy length, a common
Euler lattice and one fixed directed quotient by a heredity ideal
at a primitive vertex. On a single infinite subfamily pairwise
inequivalence coexists with agreement of all computable derived
invariants with decidable equality.

Evidence: [Reduction, tilting sizes and invariants](notes/2027-01-01-103204-derived-equivalence-is-undecidable-even-for-quasi-hereditary-algebras-with-one-fixed-directed-quotient.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 124, 140 and 148–149.

## The entire exceptional set

### 151. Existence of any exceptional object and the zero class

Status: proved/agent

Statement: For connected split basic finite-dimensional algebras of bounded
Loewy length and fixed simple count over every field it is undecidable
whether the perfect or bounded derived category has an exceptional
object. Even asking whether any nonzero presilting object has zero
Grothendieck class is undecidable. These tests can be made at fixed
projective length, with a finite range available to witnesses in
all positive cases.

Evidence: [Support exclusion by a square-zero extension](notes/2027-01-01-103252-undecidable-existence-of-exceptional-objects-and-recognition-of-whole-presilting-classes.md)
(constructing subagent /root/iyama, no independent audit or owner check).

Dependencies: Claim 147.

### 152. One algebra whose exceptional objects have arbitrary enumerable labels

Status: proved/agent

Statement: For every computably enumerable S⊂ℕ and every field, one split
basic finite-dimensional algebra has exactly the exceptional objects
in its perfect category up to shifts indexed by n∈S, with classes
(1,n,…,n⁶) under a split lattice embedding. Between distinct labels
there is just one k in degree 12. Membership of a whole class as the
class of a presilting, pretilting or exceptional object is undecidable
on an appropriate fixed algebra. Finiteness of the exceptional set up
to shifts is Σ⁰₂-complete on an indexed family.

Evidence: [The classes of the entire exceptional set](notes/2027-01-01-103252-the-whole-exceptional-set-on-one-algebra-and-undecidable-presilting-classes.md)
(constructing subagent /root/iyama, no independent audit or owner check).

Dependencies: Claims 120, 147 and 151 and the signed orbit construction in the ARC thread.

## Hochschild quotients and operators

### 153. Symmetric transfer for three nilpotent ideals in Hochschild cohomology

Status: proved/agent

Statement: For split basic A tensor with the three-arrow Kronecker algebra
then take the trivial extension. Restriction gives the same quotient
of HH^* by the cup ideal generated by homogeneous nilpotents, also
when requiring closure under internal brackets or under brackets
with the full ring. Even the strongest quotient need not be finitely
generated for symmetric algebras over any field.

Evidence: [Restriction and a square-zero augmentation ideal](notes/2027-01-01-101418-the-gerstenhaber-quotient-by-nilpotents-need-not-be-finitely-generated.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: the Hochschild comparisons and source context in the proof.

### 154. Finite generation and detection of a period

Status: proved/agent

Statement: For symmetric algebras with fourteen simples and Loewy length nine,
finite generation of all three quotients in Claim 153 can have any
computably enumerable union of constructible loci over ℤ as its locus.
The same set decides whether a specified cyclic module of period two
and dimension 44 has a period detected by Hochschild cohomology and
whether its self-Ext is finitely generated over that cohomology ring.

Evidence: [The six simultaneous decisions](notes/2027-01-01-102151-the-three-hochschild-quotients-and-detection-of-a-period-are-undecidable.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: Claim 153 and the table constructions indicated there.

### 155. Torsion for one Hochschild operator and a fixed thick subcategory

Status: proved/agent

Statement: One symmetric split local algebra of Loewy length five and a fixed
nonnilpotent degree-two Hochschild class have Σ⁰₁-complete torsion
on absolutely indecomposable modules. This is exactly membership
in the thick closure of a fixed two-dimensional module in either
the bounded derived or the stable category. In characteristic zero
two-dimensional inputs on a line suffice. Every finitely presented
algebra occurs up to opposite as an endomorphism ring of the graded
simple in a graded Verdier quotient of this kind.

Evidence: [One operator and localization at it](notes/2027-01-01-103036-one-hochschild-operator-and-one-two-dimensional-generator-over-a-fixed-symmetric-local-algebra.md)
(constructing subagent /root/singularity, no independent audit or owner check).

Dependencies: Claim 154, §2 of its evidence and the parameter tests cited in the proof.

## Endomorphism algebras in special biserial type

### 156. Prescribing summands in special biserial type

Status: proved/agent

Statement: Over an algebraically closed field every finite list over a special
biserial algebra, or its skew group algebra by a finite group of
invertible order, lies in the additive closure of a generator-cogenerator
with endomorphism global dimension at most three. Thus all endomorphism
algebras have finite little finitistic dimension and adjoining a cubic
variable gives representation dimension at most four. The completion
bound holds also for forms splitting in special biserial type after a
finite separable extension.

Evidence: [Gluing approximations over Euclidean cycles](notes/2027-01-01-102108-prescribing-every-summand-in-an-auslander-generator-over-a-special-biserial-algebra.md) ·
[Separable descent](notes/2027-01-01-102951-third-syzygies-over-endomorphism-algebras-of-sums-of-strings-and-selected-band-families.md)
(constructing subagent /root/corners, no independent audit or owner check).

Dependencies: Claim 133 and corner-global-dimension:62 as in the proof.

### 157. Effective third syzygies for sums of strings

Status: proved/agent

Statement: For a sum G of strings over a special biserial algebra in its
basic presentation over an algebraically closed field, each
third syzygy over End(G) is a summand of a sum of Hom(G,Z) with
Z a string of length at most 2L−1 in positions, where L is the
maximum length in G. Both little finitistic dimensions are bounded
by 2+2d+4d²L for d=dim G. All Ext series have a common denominator
on each side, of degree at most 2d+4d²L.

Evidence: [Approximations and denominators](notes/2027-01-01-102951-third-syzygies-over-endomorphism-algebras-of-sums-of-strings-and-selected-band-families.md)
(constructing subagent /root/corners, no independent audit or owner check).

Dependencies: the string and band map description used in Claim 156.

## Equivalence as ordinary categories

### 158. Ordinary equivalence of categories of complexes suffices

Status: proved/agent

Statement: Let A,B be connected split basic nonsemisimple
finite-dimensional k-algebras with A split basic
over the prime field by scalar extension. An ordinary
equivalence of their perfect, bounded finite derived
or unbounded derived categories implies the existence
of a k-linear derived equivalence. Thus each test
realizes all computably enumerable equivalence
relations, even for the quasi-hereditary family
with fixed directed quotient.

Evidence: [Recovering shifts, tilting and scalars](notes/2027-01-01-104701-what-an-equivalence-of-the-underlying-categories-of-perfect-complexes-forces.md)
(Codex /root, no independent audit or owner check).

Dependencies: Rickard’s theorem, Claims 123, 139 and 150 for the applications.

### 159. Universal realization by ordinary stable categories

Status: proved/agent

Statement: Over every field each computably enumerable
equivalence relation on ℕ is realized by a computable
sequence of connected split basic symmetric trivial
extensions of fixed simple count and bounded Loewy
length, simultaneously by ordinary equivalence of
stable module categories, stable triangle equivalence,
stable equivalence of Morita type and derived equivalence.
The fixed symmetric algebra orbit test in Claim 139
also permits arbitrary ordinary autoequivalences of
its stable category.

Evidence: [Uniform recognition and recovery of Betti growth](notes/2027-01-01-104820-universal-equivalence-relations-for-stable-categories-as-ordinary-categories.md)
(Codex /root, no independent audit or owner check).

Dependencies: Claims 120, 138–140, prime-field choices as there.
