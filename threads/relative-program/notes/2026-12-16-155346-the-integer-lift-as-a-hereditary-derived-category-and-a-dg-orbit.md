# The integer lift is a hereditary derived category on the triangulated part

Date: 2026-12-16T15:53:46+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The cover and its orbit

Use the [finite extriangulated setting](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md).
Take the largest triangulated subcategory T, or more generally
any thick subcategory A of T. For the latter write W_A for the
hereditary category of its [fixed partition](2026-12-16-154246-thick-subcategories-as-fixed-noncrossing-partitions.md).
It is a full wide subcategory of the original separated slice H.
The derived reflection B restricts to an autoequivalence of
D_A = Dᵇ(W_A). Write v_x for the original sink simple at x in A.
Filter A by the powers of the radical of C, including the maps
factoring through objects outside A. Denote its associated
graded by gr_C A.

**Theorem.** There is a labelling without repetitions

    ind D_A = {(x,h) : x in ind A, h in ℤ},
    (x,h) = B^h v_x.

There is a compatible identification of all morphisms

    D_A((x,h),(y,k)) ≅ gr_C^{k−h} A(x,y),                            (1)

zero for k < h. Composition adds these degrees. Thus D_A is the
additive category of the integer cover of this graded category.
Translation by one in the cover is the very change of cut B.
The additive orbit

    D_A / B ≅ add gr_C A                                               (2)

has a triangulated structure for which projection is exact. It is
the triangulated orbit given by the dg action below. These models
for all A are compatible with inclusion as thick subcategories.
For n_x = 1 + LL C(−,x), one has

    (x,h)[−1] ≅ (Ωx,h−n_x).                                          (3)

In particular take **C itself triangulated**. Use the ordinary
AR species with mesh relations. Its integer lift has arrows of
degree one and translation (x,h) ↦ (τx,h−2). Its additive
mesh category is exactly the bounded derived category of the
separated hereditary slice, with the lifted translation as AR
translation. An algebraic triangulation of gr C is obtained by
taking its orbit by the change of height. The assertion is about
gr C. It gives no equivalence identifying the original triangles
of a possibly nonstandard C.

There is a dg form. Write Γ for the dg mesh on **all** of C,
with ordinary arrows in degree zero and weight one and each AR
relation imposed by a generator in degree −1 and weight two.
Let Δ be the full dg subcategory of Γ on A. For a dg category Δ
use per Δ for the thick closure of its right representables.
Write fd for the objects whose cohomology has finite total length
over the vertex division rings. Then

    per Δ / (per Δ ∩ fd) ≃ D_A / B                                   (4)

as triangulated categories, sending the representable at x to
the image of v_x. This statement includes arbitrary valuations.
If the two base actions of the extensions do not agree, allow
dg categories over the integers using the division-ring
identifications on empty meshes.

### Relation to known orbit constructions

The connection with derived orbit categories has important
precedents. [Amiot](https://arxiv.org/abs/math/0612141v2),
lines 1088–1102,
gives a triangle equivalence for a connected finite algebraic
standard category in the setting there, using a Dynkin derived
category. [Keller](https://arxiv.org/abs/math/0503240v4),
lines 391–431, 473–506 and 559–608,
constructs the dg orbit and proves triangulatedness under
hereditary and finiteness assumptions. We use that dg construction
and include the density argument for the present setting, which
also allows empty AR rotations that change the base action.
The extra statement in (1) is the identification with the
**radical grading of a specified ambient category**, using
the distinguished slice from equidistribution. This also specifies
which orbit functor acts on the bimodules.

## 2. The positive powers compute complexes of paths

Use all labels V of C, with sources and sinks as in
[§4 of the sign-change theorem](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md#4-reflection-as-a-partially-defined-functor).
Denote this larger hereditary category by H̃. A representation
has right vertex spaces p,q and arrow maps

    p_v ⊗_{D_v} Irr_C(u,v) → q_u.

A bounded complex of these gives a complex at every vertex.
On all such complexes use the functor

    p′ = q,    q′_u = cone(p_{σu} → M(q)_u),
    M(q)_u = ⨁_v q_v ⊗_{D_v} Irr_C(u,v),                              (5)

with zero input at an absent σu. Forget the old projective
source coordinates before reflecting. This formula is a dg
functor, using the usual cone convention, and preserves
quasi-isomorphisms. Its values are bounded complexes of
projectives: forgetting the differential they are freely generated
by q at the new sources and by the shifted inputs at the new
sinks. Restrict to the full dg category R of bounded projective
complexes representing D_A inside Dᵇ(H̃). Full faithfulness of
the derived inclusions follows from heredity and agreement on
Hom and Ext¹. Formula (5) restricts to a dg functor R → R
inducing B and a quasi-equivalence, by invariance and because
shifted maps compute cohomology of the Hom complexes.

Let Γ_j(u,y) be the complex of paths of weight j, zero for
negative j. Use the usual free graded category over the vertex
rings, with differential of the dashed arrow the mesh tensor.
It uses the rank-one bimodule across each pair, including the
zero differential on an empty mesh. For j ≥ 0,

    B^j v_y = (Γ_{j−1}(−,y), Γ_j(−,y)),
    Hom_R^•(v_x,B^j v_y) = Γ_j(x,y).                                 (6)

We use B also for the chosen dg functor. Indeed the first term
starts at j = 0 with a single sink. To pass from j to j+1,
decompose a path by its first generator. An ordinary first arrow
gives M of the preceding sink spaces. A dashed generator from u
to σu gives the shifted input of (5) and its differential gives
the indicated map. With composition g f meaning f first, identify
a suffix g of degree h on this shifted summand with (−1)^h gρ_u,
where ρ_u is the dashed arrow. This gives exactly the cone
differential. The second identity is evaluation at a projective
sink. This is also the computation of
[the projected dg reflection](2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md#2-the-reflection-with-some-coordinates-forgotten),
here with all mesh generators and with no projection.

The identities respect composition. Given a suffix of weight l
represented by f : v_y → B^l v_z, postcomposition of paths of
weight j is the map B^j f. This follows by induction in the
decomposition by first generator. On the shifted input the sign
of a map of degree d is (−1)^d, precisely the ratio of the two
signs for the suffix. Consequently (6) identifies Δ with the
positive-power dg orbit on these generators, including power zero.

## 3. All objects and all degrees

By the sign-change theorem every indecomposable of W_A is one
of the positive segments B^j v_y, 0 ≤ j < n_y, for y in A,
and B^{n_y}v_y ≅ v_{Ωy}[1]. Every shift is thus another point
of one of the indicated integer orbits. Within a segment only
the first term is a sink simple. Each passage to the next
segment strictly increases the cohomological shift. This proves
the asserted labelling and (3).

For j < 0 the object B^j v_y is a **negative** shift of a module.
Since v_x is projective, Hom(v_x,B^j v_y[i]) = 0 for i ≤ 0.
For j ≥ 0, H⁰ in (6) is the space of paths modulo the mesh
relations only. As y is a zero-middle cycle, this is exactly
gr_C^j C(x,y) by [the path isomorphism](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md#5-why-a-first-sign-change-forces-an-object-at-zero)
through weight n_y−1. Longer paths vanish since the spaces at
n_y−1 vanish. Taking B^{−h} on both arguments proves (1),
and (6) gives the composition assertion. In particular (2) follows
by summing over heights.

For C triangulated, these paths give the lifted AR quiver itself.
All nonidentity radical maps are generated by weight-one arrows.
At (x,h) the sum over last arrows gives a minimal sink. The
relations modulo relations on the prefixes are generated by
the mesh ending there, so its weak kernel comes from (τx,h−2)
and is minimal when the middle is nonzero. This can also be
seen by composing paths into the sink: after relations on their
prefixes, only multiples of that last mesh can remain in the
kernel. In this finite hereditary derived setting AR triangles
exist, for example by Serre duality on each hereditary component,
obtained by derived Nakayama on projective complexes. Thus this
identifies the start of the AR triangle. For an empty mesh the
start is the inverse shift, which is (τx,h−2) by (3).

## 4. The dg orbit needs no more objects

Use the dg orbit O of R by B, in the sense of Keller cited above.
Its morphisms are the direct limit over p ≥ 0 of

    ⨁_{n≥0} Hom_R^•(B^n X,B^p Y)

with transition given by B. To compose, apply powers until
the two middle exponents agree. Its cohomology in degree i is

    ⨁_{j∈ℤ} D_A(X,B^j Y[i]),                                       (7)

since the maps along each fixed difference j = p−n are
quasi-isomorphisms. In particular the ordinary orbit embeds in
per O via the projection π. The composite D_A → per O is exact.
Indeed shifted complexes and cone diagrams are carried to shifts
and cones of representables, as is also seen by testing their
dg modules on each orbit object using the displayed direct limit.

We prove that every object Y of per O is a sum of πv_x. Pull
back its restricted Yoneda functor

    F(Z) = Hom_{per O}(π Z,Y)                  (Z in D_A).

This is cohomological. It has finite length at each indecomposable
over its endomorphism division ring: this holds for orbit
representables by (7) and heredity, and passes through shifts,
cones and summands. F is invariant under B using the canonical
identifications in the orbit.

The radical of D_A is uniformly nilpotent. In a nonzero composite
through indecomposables the shifts of modules can stay constant
or increase by one, with total increase at most one. On a fixed
shift the category is of finite type with nilpotent radical.
Choose bases for the top of F at the finitely many v_x. Here
the radical subfunctor is generated by values along radical maps.
Lift the bases and propagate them equivariantly to all B-translates.
There are no stabilizers of individual labels in this action.
We get a surjection from a possibly infinite sum of representables
onto F, an isomorphism on tops. Surjectivity follows by radical
nilpotence.

This surjection is injective. A relation uses a finite sum Z₀
of the chosen generators and a map f : Z → Z₀ taking their tuple
to zero. Complete f to a triangle Z → Z₀ → Z₁ → Z[1]. The tuple
lifts from F(Z₁) by the cohomological property. Lift further
through the surjection and project back to the originally selected
summands. The resulting composite Z₀ → Z₁ → Z₀ induces the identity
modulo the radical since the presentation is an isomorphism on
tops. It is a unit, so f = 0.

The map from the finite sum of πv_x to Y defined by the initial
lifts induces exactly this isomorphism after pullback, by (7).
Its cone is zero because the representables and their shifts
detect zero. This proves density, hence the triangulated assertion
of (2). The dg orbit inclusions for different A are fully faithful
on the indicated objects by (7). The same argument identifies their
perfect categories with thick subcategories in the larger orbit.

## 5. Recovering the orbit from the ordinary dg mesh

Equations (6) and (7) give a dg functor Δ → O on the distinguished
objects. It induces isomorphisms on cohomology in **every degree
at most zero** by §3. Denote extension of scalars on perfect
objects by F and write Q_x for the right representables on Δ.
The comparison

    Hom(Q_x,Y[i]) → Hom(πv_x,FY[i])                                  (8)

is an isomorphism for all sufficiently negative i, uniformly in
the finitely many x, for each perfect Y. This is true on generators
and is preserved under shifts, finite cones and summands.

There is a map

    r_y : Q_{Ωy}[1] → Q_y

lifting the isomorphism from the first sign change in the orbit.
Indeed its degree is −1, so it lifts by (6)–(7), in weight n_y.
Its cone is in fd by (8) and boundedness above with locally finite
cohomology of the representables. The latter follows from (6):
in any given cohomological degree at most one positive segment
of powers contributes, because the sink simples are projective.
Conversely F kills every perfect object of fd. Its maps from
πv_x in sufficiently negative degrees vanish by (8), and shift
permutes these test objects, so all maps vanish.

In the Verdier quotient by per Δ ∩ fd we may compute maps from
Q_x by precomposing with the iterates

    Q_{Ω^j x}[j] → Q_x

of the r's. In fact for any denominator Z → Q_x with cone L in
fd the displayed arrows lift through it for large j, since
Hom(Q_{Ω^j x}[j],L) vanishes. The same argument with L[−1]
or with a further denominator proves independence after increasing
j. Thus Hom to Y is the colimit of Hom(Q_{Ω^j x}[j],Y).
For large j these groups identify by (8) with the orbit Hom,
with transition maps isomorphisms. This proves full faithfulness
out of the representables and their shifts, hence everywhere
by generation. Density follows from §4. This proves (4).

## Canonical implications

The change of cut gives a dg orbit presentation for the category
graded in the original radical filtration. For finite triangulated
input the ordinary integer lift is its hereditary derived cover
with all composition laws. The triangulation on the graded category
is also described by the quotient (4), independently of constructing
an algebra with the given stable mesh.
