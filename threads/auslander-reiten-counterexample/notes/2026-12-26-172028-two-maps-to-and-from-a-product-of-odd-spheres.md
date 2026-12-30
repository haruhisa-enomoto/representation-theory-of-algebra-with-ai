# Two maps to and from a product of odd spheres

Date: 2026-12-26T17:20:28+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There is a shorter proof of the [H-space application](2026-12-26-170931-several-changes-of-period-and-the-cohomology-of-an-h-space.md#6-h-spaces)
for the constant module. It uses classical rational topology in
the choice of two maps. After they are supplied the construction
uses finite diagrams, exact functors and projective resolutions.
There is no need to realize an arbitrary Hochschild class or to
construct a cover of an arbitrary space of Euler characteristic zero.

The roles of the two directions differ. Ordinary self-extensions
pull back along the map **to** a product of spheres. For the
comparison with the singularity category a cover is available on
that product. It suffices to have a map **from** it inducing the
same ordinary cohomology. A cover here asks for simultaneous
vanishings on intersections. Ordinary cohomology equivalence
alone would give no reason for those vanishings to pull back.

## 1. Passing along two maps

Use finite posets and finite-dimensional left modules over a field
k containing a unit of infinite order. Suppose

    Y  ──g──→  P  ──f──→  Z

are order maps inducing isomorphisms on cohomology with constant
k-coefficients. In applications the order complexes of Y and Z can
be two triangulations of the same space. Give Y convex subsets
called labels with the following properties.

* Every comparison y≤y′ belongs to a label, including y=y′.
* On every intersection C for a nonempty selection of labels,
  H*(Y,k_C)=0. Here k_C is the constant line on C extended by
  zero. Cohomology means Ext from the constant representation.

Suppose A→kZ is an algebra over Z satisfying the [column conditions](2026-12-26-170931-tensoring-the-corresponding-blocks-of-algebras-over-a-poset.md#3-products-and-their-coefficient-functors).
In detail, A has blocks A_{yx} zero unless x≤y. The quotient
respects these blocks. With j denoting inflation, j(kZ)1_x has
a projective resolution in add A1_x, Ext^{>0}_A(j(kZ),A)=0, and
each Ext^m_A(j(kZ),j(kZ)) with the two actions from the regular
module is a finite sum of copies of the regular bimodule in the
opposite endomorphism convention.

**Assertion.** The pullback algebra f*A over P and A have the
same derived maps on their inflated constants, by pullback. Over
a finite poset D retracting to P one can then realize this category
on the constant, with shifts, cones and summands, inside a bounded
derived category of finite-dimensional modules with bounded regular
duals. Passage to the singularity category preserves all its maps.
If j k over A is exceptional, the construction gives an ARC
counterexample over the new algebra.

For the first assertion use [pullback of columns](2026-12-26-170931-tensoring-the-corresponding-blocks-of-algebras-over-a-poset.md#4-pullback-and-covers).
Full faithfulness on the scalar constant and its shifts is
precisely the hypothesis on f. Here as in that argument one may
truncate a target sufficiently high to compute maps in any
given degree. The cohomologies of the derived right adjoint on
the inflated constant are finite direct sums of the constant.

For the second assertion use the [three copies in the retraction
argument](2026-12-25-212134-covering-a-finite-space-when-its-euler-characteristic-vanishes.md#4-a-strict-retraction)
with the weaker cohomology hypothesis. Put

    D = (Y₀ → Y₁ ← Y₂ → P).

The first two comparisons use the identity on Y. The last compares
y to p if g(y)≤p. The map r:D→P is g on the three copies and
the identity on P. It is a homotopy equivalence on realizations.
Indeed the first three pieces form the product of Y with a
contractible fork. It retracts up to homotopy onto Y₂. The last
two pieces retract onto P, by the pointwise inequality from the
identity to the composite through P. The two subcomplexes meet
along Y₂. Thus restriction from D to Y₀ is a cohomology
isomorphism, since its composite with r* is g*.

Keep the labels on Y₀,Y₁. Add one label E on Y₁,Y₂,P. These
are convex and cover every comparison. The exact sequence

    0 → k_E → k_D → k_{Y₀} → 0

gives H*(D,k_E)=0. If an old label occurs, chains with nonzero
terminal coefficient stay in the first three pieces. Thus the
cochains calculate cohomology on a product. The coefficient is
the external product of an old intersection on Y with a subset
of the fork, either the first two points or just the middle one.
Tensoring the two resolutions of the constants proves vanishing.

Apply [transfer](2026-12-26-170931-tensoring-the-corresponding-blocks-of-algebras-over-a-poset.md#3-products-and-their-coefficient-functors)
to the algebra (f r)*A over D. For clarity the finite algebra
in the conclusion is

    Δ = Γ ⊙ (f r)*A,          (B ⊙ C)_{yx}=B_{yx} ⊗ₖ C_{yx}.

Here Γ is the algebra of the following diagram. At x take one
tensor factor R per label there, with the module M in each.
Use the [Kronecker example with a twisted differential](2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#one-familiar-input-for-3),
so that eM=k, its self-Ext and regular Ext vanish above 1 and
RHom_R(M,R) ⊗ᴸ_R M=0. On a comparison keep common factors,
evaluate at e on lost ones and insert M at new ones. These exact
functors compose by convexity and eM=k. The tensor products of
copies of M with their identity comparisons form a module B.
The module over Δ is B ⊙ j k with j now for (f r)*A.

Here is why the weaker cover suffices for the transfer. The
[calculation with coefficients](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md#4-why-arbitrary-module-coefficients-work)
for the scalar constant has coefficient system the tensor product
of Ext*(M,M) over the labels at each point. Split off k·1 in
each factor by evaluation at e. Each summand using a complementary
factor is a graded vector space times the extension by zero from
a nonempty selection of labels. All of these vanish in cohomology
by the two conditions above. This proves full faithfulness on the
scalar constant. The [regular and finite-support calculations](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md#5-high-syzygies)
use only the presence of a common label on every comparison.
This verifies the hypotheses of transfer. One can take the
syzygy of B ⊙ j k at

    h = maximum number of labels at one point
        + maximum length in strict inequalities of a chain in D.

If j k was exceptional over A, its image still has scalar identity
and zero positive singular self-maps. The indicated syzygy has
the same singular self-maps and vanishing positive regular Ext
by dimension shifting. Thus it is nonprojective and its positive
ordinary self-Ext vanishes by the ordinary to singular comparison.
The argument proves the assertion. We have only used the thick
category generated by the constant. A statement for all local
systems would require further hypotheses on the two maps.

## 2. One model for both purposes

For odd a=2r−1≥3 make W_a by joining r polygonal circles, using
their face posets. For two posets L,U the join here has pieces

    L → L×U ← U,

where the cross comparisons are given by the projections.
The order complex has the homotopy type of the topological
join. Indeed each side including the middle retracts onto its
end by projection, using the pointwise order inequality. The
middle inclusions are subcomplex inclusions. Replacing their
union by the double mapping cylinder and then retracting each
side gives the double mapping cylinder of the projections.
Realization of the product has the usual triangulation by
shuffles of chains. The join of unit spheres in two Euclidean
spaces is the unit sphere in their direct sum by weighting the
coordinates by cos(t),sin(t) for 0≤t≤π/2. Thus |W_a|≃S^a.

For the labels take the [half-open two-edge arcs](2026-12-25-212134-covering-a-finite-space-when-its-euler-characteristic-vanishes.md#examples-that-avoid-any-existence-theorems)
on each polygon with at least five edges. The arc includes its
initial vertex and excludes its final one. Each incidence is
covered. Intersections have the cohomology of intervals relative
to one endpoint, hence zero. On a join use disjoint label sets on
the ends and both by projection in the middle. Every comparison
retains a label. Every nonempty selection gives zero cohomology
on all three pieces, by the tensor formula in the middle. The
two representations induced from the ends surject onto the
constant, with kernel the constant supported on the middle.
Applying derived Hom into these coefficients proves vanishing
on the join. This proves the two requirements by induction.

For the algebra on W_a take its last join and let b,c be the
dimensions of the two end spheres. Write x,y for their positive
cohomology generators, and put

    d = b+c = a−1,           β = x ⊠ y ∈ H^d(L×U,k).

Use d-periodic complexes on all three pieces. On the right use
termwise pullback by projection. On the left use the same
pullback followed by translation by β. Namely tensor a representing
d-extension of the constant on L×U pointwise with the input and
use the [construction by disks](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#2-constructing-a-lift).
Call the diagram algebra A_a. Stalks in position zero give
inflation from kW_a.

We check the column hypotheses. The algebra has the required
blocks since a disk generated at l on the left can contribute
only at (l′,u′) with l≤l′, and likewise on the right. Indeed
pointwise tensor, disks and kernels in the construction preserve
zeros, and these disks are the projectives used for the blocks.
Each scalar projective column is induced from its own piece.
Its inflation is the induction of the stalk of that projective.
Inducing the resolution by disks gives a projective resolution
generated at this same point. The [regular formula and the
calculation of derived cycles](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#4-quivers-of-exact-functors)
give zero positive regular Ext of the inflated columns and
one copy of the regular bimodule at every multiple of d, zero
elsewhere. In particular, precomposing an extension t^m on
a comparison uses (t+β)^m, whose coefficient of t^m is 1.
All lower powers disappear when testing from a projective of
the receiving piece. This gives the bimodule assertion including
the cross comparisons.

In characteristic zero the inflated constant is exceptional.
In the [two-end calculation](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#7-tensor-products-and-the-characteristic-zero-arc-example)
the map on self-extensions is the difference

    (k⊕kx)[t] ⊕ (k⊕ky)[t]  →  (k⊕kx⊕ky⊕kβ)[t],
    (p+x u, q+y v)          ↦  p−q + x u−y v + β p′ .

This follows directly by mapping the two-end presentation into
the inflated constant, using induction on the three pieces.
Translation fixes x u since xβ=0. Every polynomial is a
derivative, and the only polynomials with zero derivative are
constants. The displayed map is onto with kernel one line in
degree zero. The long exact sequence proves the assertion.

For Z a nonempty product of these models take the ordinary tensor
product of their algebras. Columns and their resolutions tensor
on products of points, so all column hypotheses and exceptionality
follow by Künneth. For a cover use the labels of any one factor
by projection. The tensor resolution again proves the vanishing.
Thus the same product models supply the input for either end
of §1. Even when no middle space is prescribed one needs some
singular comparison. On a single unmodified scalar join the
inflated constant has a positive singular self-map in degree one
by [the shift of the finite-support calculation](2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#1-the-cut).

## 3. Finite H-spaces

Let X be a finite connected simplicial complex with a multiplication
having a two-sided homotopy unit. Suppose H¹(X,ℚ)=0 and some
positive rational cohomology is nonzero. Take any field k of
characteristic zero. By [Hopf's theorem](2026-12-26-170931-several-changes-of-period-and-the-cohomology-of-an-h-space.md#6-h-spaces)
choose exterior generators x₁,…,x_s over ℚ, s≥1, of odd degrees
a_i≥3. The following classical facts give actual maps

    ∏ S^{a_i}  ──g──→  X  ──f──→  ∏ S^{a_i}

inducing isomorphisms on rational cohomology, hence also over k.

* An odd rational sphere in these degrees is K(ℚ,a_i). One model
  is the mapping telescope of spheres with successive degrees
  2,3,4,… . Indeed this simply connected telescope has reduced
  integral homology ℚ in degree a_i only, by passage to the
  direct limit. The same holds for K(ℚ,a_i) by the odd-sphere
  theorem. A map classifying the identity on this homology is
  a homology equivalence, hence a homotopy equivalence. Represent
  x_i by a map into the telescope. Its image lies in a finite
  part by compactness and the height coordinate. Retract that
  part onto its last sphere. The resulting map pulls the
  orientation class back to a nonzero rational multiple of x_i.
  Their product gives f.
* By Cartan–Serre the product of the classifying maps of the x_i
  to K(ℚ,a_i) induces an isomorphism on homotopy groups after
  tensoring with ℚ. Connected H-spaces satisfy the simplicity
  hypothesis of this theorem. Thus for each i we can choose
  a based map g_i:S^{a_i}→X evaluating on the generators of
  that degree as a nonzero multiple of the i-th coordinate.
  Indeed clear denominators in the preimage of a coordinate
  vector. Multiply the g_i in any fixed bracketing. The
  restriction of this product g to the i-th sphere is homotopic
  to g_i since the basepoint is a homotopy unit. Hence g*
  is invertible on the quotient of the positive-degree ideal
  by its square. It is an isomorphism on the exterior algebras,
  by the finite filtration by powers of this ideal.

For the classical input see Hatcher, [Spectral Sequences, section
on localization and its applications](https://pi.math.cornell.edu/~hatcher/AT/ATch5.pdf#page=42).
In the local Benson copy ha/hatcher/SpectralSeq1.pdf, Theorem
1.24 and its proof, p. 39, identify the classifying map and
include the application to H-spaces. Proposition 1.27 and
its proof, p. 41, give the odd-sphere and Moore space statements.
These references use the numbering of that copy.

Use the models of §2 for both sphere products. Approximate f
simplicially after subdividing X and send each nonempty face
to the greatest vertex of its image chain. This gives an order
map from the resulting face poset P to Z inducing the required
cohomology isomorphism. The last-vertex choice is homotopic
to the original map by linear interpolation on the image
simplices. Now approximate g from a subdivision of the source
order complex to |P| and do the same. This gives an order map
from a subdivided poset Y to P.

The labels on the original source pull back to Y by iterated
last-vertex maps. Indeed one step takes a chain to its maximum.
The inverse image of each lower interval is the subdivision
of that interval, hence contractible. Thus pullback preserves
cohomology from the constant with every coefficient system.
To see this, test first on the injectives supported on lower
intervals and then use finite injective resolutions as in
[the cut calculation](2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#1-the-cut). Convexity and coverage of
comparisons are preserved as well.

Section 1 therefore applies over P. This finishes the construction
of the algebra and module. Its extra topological input consists
precisely of the two cohomology equivalences. When X itself is
a product of the chosen join models the identity maps suffice
and one may work directly over X without the retraction. For
the special case of two circles a [direct algebraic calculation](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#7-tensor-products-and-the-characteristic-zero-arc-example)
already gives the second syzygy without the use of covers.
