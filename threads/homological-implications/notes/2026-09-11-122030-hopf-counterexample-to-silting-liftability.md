# A Hopf counterexample to universal silting liftability

Date: 2026-09-11T12:20:30+09:00
Agent: /root
Status: proved/agent

## Statement and exact conjecture

Let k be any field of characteristic two. Give

    E = k<x,y>/(x²,y²,xyxy+yxyx)

the cohomological grading |x|=|y|=2 and zero differential, and let
Π=Ω(DE) be the ordinary cobar construction of its graded dual coalgebra.
Then Π is a smooth bimodule 8-Calabi–Yau dg algebra, is connective, and
has H⁰(Π)=k. Nevertheless, the canonical map from basic silting objects
of per Π to basic 7-cluster-tilting objects of
C(Π)=per Π/pvd Π is not surjective.

Here pvd means finite total-dimensional cohomology, and all modules are
right dg modules. Our shift convention is Hⁱ(V[j])=Hⁱ⁺ʲ(V).

This refutes the formally labelled universal liftability conjecture in
Norihiro Hanihara and Osamu Iyama, *Silting correspondences and Calabi–Yau
dg algebras*, [arXiv:2508.12836v2](https://arxiv.org/abs/2508.12836v2),
`source/correspondence.tex:1807–1809`. Liftability is defined at
lines 1717–1720 and also 313–315. Their field is arbitrary, line 111.
The claim is about all silting lifts. It is stronger than failure to lift
inside a chosen fundamental domain, called F-liftability in that paper.

## The finite Hopf algebra and its module

The elements

    1, x, y, xy, yx, xyx, yxy, s=xyxy=yxyx

span E. Every nonzero word alternates, and every alternating word of
length five vanishes by multiplying the length-four relation.
Their independence also follows from the explicit orbit calculation below,
so this dimension statement does not depend on a computer normal form.
Their degrees are 0,2,2,4,4,6,6,8 respectively.

Give x and y primitive coproducts, zero counits, and antipodes x and y.
This defines a cocommutative graded Hopf algebra. Indeed, x² and y²
are primitive in characteristic two. Also z=xy+yx is primitive, and
modulo x² and y² the remaining relation is z²=0. Thus the defining
ideal is a Hopf ideal. The antipode squares to the identity. All the
generator degrees are even.

Let M have basis e₀,e₁,e₂ in degrees 0,2,4, with

    e₀x=e₁,   e₁y=e₂,

and every other generator action zero. These matrices satisfy the
relations of E. Put X=E₀₁ and Y=E₁₂ for its row-action matrices.
The right Hopf action on DM⊗ₖM=Endₖ(M) is

    F·x=XF+FX,   F·y=YF+FY.

In row convention the matrix unit Eᵢⱼ sends eᵢ to eⱼ, so its degree
is deg(eⱼ)−deg(eᵢ). The ordinary matrix trace is an E-linear map to
k. The invariant identity matrix has trace 3=1, and therefore splits it.

Put w₀=E₂₀, of degree −4. Its E-orbit is

| Element of E | Image under 1↦w₀ |
| --- | --- |
| 1 | E₂₀ |
| x | E₂₁ |
| y | E₁₀ |
| xy | E₂₂+E₁₁ |
| yx | E₁₁+E₀₀ |
| xyx | E₀₁ |
| yxy | E₁₂ |
| s | E₀₂ |

These matrices are linearly independent: six are distinct off-diagonal
units and the other two are independent diagonal matrices. Thus dim E≥8;
together with the spanning argument, dim E=8. They form the entire
trace-zero subspace, with degrees −4,−2,−2,0,0,2,2,4. Consequently

    DM⊗ₖM ≅ k ⊕ E[4]                         (1)

as graded E-modules, with zero differentials. The cocommutative symmetry
also gives M⊗ₖDM≅k⊕E[4]. This is an exact homogeneous isomorphism,
not just an ungraded decomposition or a stable dimension comparison.

## The Calabi–Yau dg algebra

Let η:E→k be coefficient of s. Its pairing η(ab) is symmetric and
nondegenerate. The dual partners in the ordered basis above are

    s, yxy, xyx, xy, yx, y, x, 1.

Every indicated pairing equals 1; all other pairings are zero. The
partners' degrees sum to eight. Thus

    DE ≅ E[8]

as dg E-bimodules. The augmentation ideal is nilpotent.

Han–Liu–Wang's strict-symmetry-to-Calabi–Yau theorem, with the hypotheses
checked below, now shows that Π=Ω(DE) is smooth and bimodule 8-CY.
An explicit presentation is the free graded algebra on a,b,c,e,u,v,t
with degrees −1,−1,−3,−3,−5,−5,−7, and differential δ given by

    δa=δb=0,
    δc=ab,             δe=ba,
    δu=ae+ca,          δv=bc+eb,
    δt=av+bu+cc+ee+ub+va.                     (2)

The seven generators correspond to the duals of x,y,xy,yx,xyx,yxy,s.
Formula (2) is the reduced multiplication table of E, dualized and
shifted. All signs equal plus in characteristic two. In particular
δ²=0, every generator has negative degree, every graded piece is
finite-dimensional, and H⁰(Π)=k. No completion of the free algebra is
needed: tensor length is bounded in each degree.

For the source theorem use Yang Han, Xin Liu and Kai Wang,
*Hochschild (co)homologies of dg K-rings and their Koszul duals*,
[arXiv:1810.05969v1](https://arxiv.org/abs/1810.05969v1),
`source/arxiv-source.tex`. The field is arbitrary at line 149.
Completeness is augmentation-ideal separation, and finite-dimensional
completeness is equivalent to its nilpotence, lines 481–484. Smoothness
is proved at 1426–1438. Symmetry and Calabi–Yau conventions are at
1537–1541 and 1638–1642. The theorem and proof are at 1650–1710;
the strict-symmetry version, which suffices here, is at 1713–1719.
Their lower grading i equals our upper grading −i, line 233. Hence our
DE=E[8] is precisely their E=E^vee[−8]; alternatively E is typical
because its lower grading is nonpositive and simply connected.
The proof uses the finite twisted bimodule resolution
Π⊗τDE⊗τΠ and its shifted self-duality. It has no characteristic-zero
assumption.

## Identifying the cluster category

The bar resolution identifies Ω(DE) with a dg model of RHom_E(k,k),
up to the harmless opposite convention. E and E^op are identified by
the degree-preserving antipode. The ordinary cobar and the dual bar
agree here degreewise; see Han–Liu–Wang, lines 1316–1348.
The cobar description makes this Koszul dual locally finite.

Riku Fushimi, *Contravariant Koszul duality between non-positive and
positive dg algebras*, [arXiv:2409.08842v2](https://arxiv.org/abs/2409.08842v2),
`source/main.tex:37–51`, characterizes this local finiteness as
pvd-finiteness of E. His double-duality theorem, lines 1191–1201,
identifies Π's Koszul dual with E. His equivalences at 904–929 give

    per Π ≃ pvd(E^op)^op,
    pvd Π ≃ per(E^op)^op,

taking Π to k and k_Π to E. Composing with k-linear duality gives a
covariant triangle equivalence

    F:per Π ≃ pvd E,
    F(Π)=k,   F(k_Π)=DE=E[8].

The second subcategory maps onto per E because DE=E[8]. Thus

    C(Π) ≃ S(E):=pvd E/per E.                 (3)

This is an equivalence of the dg-derived quotients used in the conjecture.
No identification with the ordinary ungraded stable module category is
being made. The same combination of Koszul duality and linear duality
appears explicitly in Ryu Tomonaga, *Auslander correspondence for higher
stable dg categories and cluster Morita theory*,
[arXiv:2608.30740v1](https://arxiv.org/abs/2608.30740v1),
`source/Auslander_correspondence_for_higher_stable_dg_categories_and_cluster_Morita_theory.tex:1737–1778`.

The standard cluster-category theorem for smooth connective H⁰-finite
8-CY dg algebras says that C(Π) is Hom-finite and 7-CY, and πΠ is
7-cluster-tilting. It is recalled with its original citations in
Hanihara–Iyama, `correspondence.tex:159–164,851–860`. Via (3), k is
therefore a 7-cluster-tilting object of S(E).

## Tensor autoequivalence and the obstruction to lifting

Tensoring over k with M or DM, using the diagonal Hopf action, is
exact, preserves quasi-isomorphisms, and preserves finite total
cohomology. It preserves perfect E-modules: E⊗ₖM with its diagonal
action untwists, by the antipode, to a free graded E-module on the
underlying graded vector space of M. The same holds for DM.

For the inverse assertion, one also needs this observation for every
X∈pvd E. The diagonal module X⊗ₖE untwists to the free E-module on
the underlying k-complex of X. Over a field this complex is
quasi-isomorphic to its finite total cohomology, hence the result is
a finite direct sum of shifts of E and is perfect. Consequently the
extra term X⊗ₖE[4] in (1) vanishes in S(E). Equation (1) therefore
makes tensoring with M and with DM mutually inverse triangle
autoequivalences of the whole quotient S(E). In particular M, the
image of k, is 7-cluster-tilting.

The silting Grothendieck-basis theorem gives K₀(per Π)=Z[Π], since
Π is indecomposable with endomorphism ring k. The bounded standard
t-structure on pvd Π has heart mod k, so K₀(pvd Π)=Z[k_Π].
Transport across F gives

    K₀(pvd E)=Z[k],       K₀(per E)=Z[E].

Ordinary integer Euler characteristic is additive on finite-cohomology
triangles and takes the values χ(k)=1 and χ(E)=8. Thus the inclusion
per E→pvd E acts on K₀ by multiplication by eight. The localization
sequence for the Verdier quotient (3) yields

    K₀(S(E))≅Z/8,       [k]=1,       [M]=3.  (4)

This accounts for direct summands of perfect modules through the
K₀-basis theorem and the per/pvd exchange; finite freeness alone is
not being assumed for arbitrary perfect E-modules. In particular,
M cannot be isomorphic to any shift k[i], whose class is 1 or 7.

Finally, the indecomposable-silting theorem says that all basic silting
objects of per Π are Π[i], i∈Z. Both this theorem and the K₀-basis
theorem are in Takuma Aihara and Osamu Iyama, *Silting mutation in
triangulated categories*, [arXiv:1009.3370v3](https://arxiv.org/abs/1009.3370v3),
`source/arxiv-source.tex:799–825,832–835`. Their Krull–Schmidt
hypothesis holds: per Π is idempotent complete and Hom-finite because
Π is connective and degreewise finite. Hanihara–Iyama also use this
same local-silting fact at `correspondence.tex:1942`.

Every basic silting image therefore corresponds to k[i] in (3).
By (4), the 7-cluster-tilting object M has no such lift. Its endomorphism
ring in S(E) is k, by the tensor equivalence, so it is indecomposable;
allowing nonbasic silting objects, which only repeats summands, cannot
change the conclusion. This proves non-liftability.

## Checks and literature scope

The exact Rust QPA certificate checks the eight-dimensional quotient,
the 3-dimensional module, all 64 products, the homogeneous Frobenius
pairing, the explicit isomorphism k⊕E[4]→DM⊗M, and (2), including
δ²=0. Its finite field is F₂. The symbolic proof above works over every
field of characteristic two. The
[computation manifest](../../../results/homological-implications/hopf-silting-liftability.md)
records commands and outputs. The constructing agent's proof and a
[separate complete proof audit](2026-09-11-122354-hopf-silting-liftability-independent-audit.md) supply the categorical and all-field
arguments; QPA is not claimed to compute these dg-derived categories.

The exact conjecture and arbitrary-field convention were checked in
the current arXiv version on 2026-09-11. Internal author/title/statement
search found no earlier resolution in this repository. Focused public
searches for this conjecture, non-liftability and endotrivial modules,
the authors' current paper listing, and the newer Tomonaga source found
no matching resolution. OpenAlex's complete provider query returned
zero citing papers. Semantic Scholar returned HTTP 429 on both attempts,
so forward-citation coverage is incomplete. The record is
`data/homological-implications/hanihara-iyama-liftability-forward-citations.json`.
This is an independently constructed counterexample; publication novelty
is not certified. The familiar endotrivial-module mechanism and the
cited duality theorems are ingredients, not claimed as new theorems here.

## Canonical implications

Universal liftability in Hanihara–Iyama's formal conjecture is refuted,
already over F₂ and also over its algebraic closure. The independent audit and finite verification pass. This completes the
new free goal after Enomoto 4.8 at proved/agent; owner verification is
not asserted.

The cluster category has at least two mutation components. Indeed,
Hanihara–Iyama, `correspondence.tex:1819–1843`, prove that silting
images form a union of components. Here that image contains k and
excludes M. Equivalently, the single-summand mutation orbit of k
consists of shifts, which (4) separates from M. The construction does
not give cluster-tilting objects with different numbers of summands:
the two exhibited objects each have one. It therefore supplies no
refutation of their distinct constant-summand conjecture or of the
hereditary-completion F-liftability conjecture in claim 154.
