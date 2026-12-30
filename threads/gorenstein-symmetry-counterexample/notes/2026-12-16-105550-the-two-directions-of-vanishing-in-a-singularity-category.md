# The two directions of vanishing in a singularity category

Date: 2026-12-16T10:55:50+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let R be a finite-dimensional algebra over a field k with id(_R R) finite.
Use left modules and write D for k-duality, B for the bounded derived
category of finite left modules, P for perfect complexes, and

    𝒮 = B/P,      𝓘 = Kᵇ(inj R),      N = DR ⊗ᴸ_R −.

Use dg enhancements and all shifts. The finiteness hypothesis gives
P ⊂ 𝓘 and N:B→B. In 𝒮 distinguish the following full subcategories,
using the order of the arguments of Hom.

    𝒯 = {Y | for each X, Hom(X,Y[i])=0 for i≫0},
    𝒜 = {X | for each Y, Hom(X,Y[i])=0 for i≪0}.

They are defined by the triangulated category alone. The answer to the
first test is [known in the project](../../gorenstein-symmetry-proof/notes/2026-12-04-130221-generators-of-the-graded-singularity-category-and-regular-injective-dimension.md#the-ungraded-quotient).
The second test recovers a category of modules over the first.

**Theorem.** There are equivalences

    𝒯 ≃ 𝓘/P ≃ P/λP,            𝒜 ≃ ker(N:B→B) ≃ D_fd(𝒯),        (1)

where λ is the left Serre functor on P. Here D_fd of a small enhanced
category means right dg modules with finite total cohomology on every
object. Explicitly the last equivalence, read directly from 𝒮, is

    X  ↦  (Y ↦ D RHom_𝒮(X,Y))    for Y∈𝒯.                           (2)

In particular every such module is represented in this dual manner by
a unique object of 𝒜 up to isomorphism. The functor to 𝒮 from ker N is
the ordinary projection. For its objects even the maps into arbitrary
bounded complexes are computed before the projection.

The right regular injective dimension is finite exactly when 𝒯=0.
Formula (1) distinguishes the further question whether 𝒯 has a
nonzero finite module. In the [constructions giving Gorenstein asymmetry](2026-12-12-181653-one-omitted-object-gives-strictness-through-passage-to-an-ordinary-algebra.md)
there are many such modules, even though no nonzero object in ker N
for these examples can be a single ordinary module up to shift. The
calculation and this last assertion are given in [the comparison with the tensor algebra](2026-12-16-105550-recovering-the-quotient-by-injectives-from-the-tensor-algebra.md).

## 1. The two tails

Write X* = RHom_R(X,R), a bounded finite right complex for X∈B.
There is an evaluation triangle

    X* ⊗ᴸ_R Y  →  RHom_R(X,Y)  →  RHom_𝒮(X,Y)  → .                (3)

Here is a direct justification, compare [the stable Hom calculation](../../gorenstein-symmetry-proof/notes/2026-12-04-183003-a-single-morphism-space-in-the-right-singularity-category.md#the-fibre-of-the-right-derived-dual).
Take a bounded-above resolution of Y by finite projectives. For its
brutal truncation Y_m in degrees ≥−m, the formula for maps into Y_m is
RHom_R(X,Y_m)≃X* ⊗ᴸ_R Y_m, by perfection of the target. Pass to the
filtered homotopy colimit of the triangles for Y_m→Y→Z_m. The first
terms give X* ⊗ᴸ_R Y. The last terms give maps in the quotient, since
the arrows Y→Z_m invert the perfect Y_m and are cofinal for right
fractions out of Y. Indeed for Y→Z of perfect cone C, all maps from C
and its fixed shifts into Z_m vanish for large m, by the decreasing
upper cohomology bound. Thus the desired factorization exists and
is unique for large m, also for comparisons of fractions. This proves
the comparison on all Hom groups. At the level of complexes the
comparison comes from applying the enhanced quotient, where Y→Z_m is
an equivalence. Equivalently the evaluation term in (3) is the bar
complex of factorizations through R.

All Hom spaces in a fixed degree in 𝒮 are therefore finite-dimensional.
In large positive degrees maps in 𝒮 coincide with ordinary derived maps.
Testing from the sum of the simples detects boundedness of a minimal
injective resolution of Y. Thus 𝒯 is precisely 𝓘/P, fully embedded
since P ⊂ 𝓘. This proves the test quoted above, and also the equivalence
of its vanishing with DR perfect on the left.

In far negative degrees the middle complex in (3) vanishes. Take
Y=R/rad R. The first complex detects all the terms of a minimal
projective resolution of X*, since its differential becomes zero after
this tensor product. Consequently

    X represents an object of 𝒜   ⇔   X* is perfect over right R.    (4)

The reverse direction uses (3) for all Y. If (4) holds, take the fibre
W of X→X**. Then X** is perfect, and the map becomes an isomorphism
after applying the star dual. Indeed precomposing that dual map with
the biduality map of X* is the identity, and the latter is invertible.
Hence W* vanishes and W represents X in 𝒮. Conversely N W≃D(W*),
by termwise duality on finite projective resolutions. Therefore W with
N W=0 satisfies (4), and (3) gives

    RHom_𝒮(W,Y) ≃ RHom_R(W,Y)    for all Y∈B.                       (5)

This proves the first description of 𝒜 and full faithfulness.

## 2. Duality between the tests

The Nakayama equivalence N:P→𝓘 takes λP onto P. In detail
N takes finite projectives equivalently to finite injectives, and
λ is the composite of P⊂𝓘 with its inverse. For U∈P and W∈B one has

    RHom_R(W,NU) ≃ D RHom_R(U,W),
    RHom_R(λU,W) ≃ RHom_R(U,NW).                                 (6)

The first follows by testing a projective U. For the second test U=R,
when λR is the right-projective dual RHom_{Rᵒᵖ}(DR,R) of the perfect
right module DR. This gives the assertion by finite duality, naturally
for endomorphisms of R and hence on P. In particular λ gives the left
Serre pairing on P, and 𝒯≃P/λP.

Right dg modules over P are identified with left R-complexes by
evaluation at R. The module associated with W is U↦RHom_R(U,W).
Restriction along P→P/λP identifies modules over the quotient with
modules killing λP. This is the universal property of enhanced
localization applied to contravariant exact functors to complexes.
One may equally localize the module category at the representables
of λP, whose right orthogonal is the stated vanishing condition.
Being finite on each object before or after descent is equivalent,
since the images generate by finite cones, shifts and summands.
By (6) the vanishing condition is precisely N W=0.

Finally under U↦NU in 𝒯, the module just obtained is
D RHom_𝒮(W,NU) by (5) and (6). This proves (2), including its action
on maps, and finishes the theorem. The dg structure used on the
quotient is the one from B. Adding retracts to 𝒯 does not change its
module category.

## 3. Direct summands and the two quotient maps

In this case 𝒯 is already idempotent complete. To see this, identify
its opposite by k-duality with

    (per right R) / thick(DR_R).

Use the [lifting argument for a presilting quotient](../../gorenstein-symmetry-proof/notes/2026-12-12-093211-lifting-bounded-complexes-through-a-presilting-quotient-and-excluding-degree-one.md#the-case-d1-at-full-count)
with DR_R. The argument for summands there uses only properness of R
and presilting of DR_R, which is perfect and injective. Here are the
details. For T=DR_R adjust a perfect X by triangles with shifted copies
of T, killing all positive maps from T by evaluations and then all
positive maps to T by coevaluations, in descending degrees. The
vanishings already obtained persist by presilting. This leaves X
unchanged in the quotient. For two adjusted objects X,Y the map on
degree-zero Hom to the quotient is onto. Indeed in the unbounded
localization its obstruction is in

    Hom(X, (RHom(T,Y) ⊗ᴸ_{End(T)} T)[1]).

The algebra of derived endomorphisms of T is ordinary by injectivity.
Resolve RHom(T,Y) in nonpositive degrees, and use compactness of X
and its vanishing of positive maps to T. The displayed space is zero.
Adjusted objects are closed under summands, so this surjection sends
each indecomposable to zero or to an object with local endomorphism
ring. Decomposing finite objects proves the lifting of all summands in
the idempotent completion. The compact localization theorem identifies
the quotient used here with the corresponding full subcategory of
that completion.

There are thus two natural functors between the same categories

    𝒮   ⇉   B/𝓘 ≃ (D_sg(right R))ᵒᵖ,

one from the identity and the other from N, which sends P into 𝓘.
Their kernels are 𝒯 and 𝒜 respectively. For the latter use (4),
since N X≃D(X*). Only the first is asserted here to be a Verdier
localization. These descriptions explain the two directions in (1)
without choosing a presentation of R.

## Canonical implications

For finite left regular injective dimension the category of targets
with eventual positive vanishing determines the full category of sources
with eventual negative vanishing by (2). This identifies both pieces
inside the ordinary singularity category. The assertion about the
targets alone is the prior result of the proof thread.
