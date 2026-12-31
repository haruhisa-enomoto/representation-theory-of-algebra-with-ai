# Transferring universal laws of torsion lattices from Artin algebras

Date: 2026-12-31T21:51:28+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

For [ENO-029](../QUESTIONS.md#eno-029) we give a transfer theorem
and a restriction on what can be transferred. A is any essentially
small abelian length category. For G ∈ A let A_G be the full
subcategory of subquotients of finite sums of G. It is abelian,
closed under subobjects and quotients, though possibly not
extension closed. Order these subcategories by inclusion. They
are directed by direct sum and exhaust A.

**Theorem.** Restriction gives an isomorphism of complete lattices

    tors A ≅ lim_G tors A_G.

All projections preserve arbitrary meets and joins and are onto.
The same holds for torsion-free classes. For each finite system
of tests as below, simultaneous truth and falsity in A are
reproduced in every sufficiently large A_G.

* Compare complete lattice terms by equality, order or the cover
  relation. One can use either side of torsion pairs and pass
  between the sides by perpendiculars. Terms may use set-indexed
  meets and joins.
* Test whether two given torsion terms form a wide interval.
* Test membership of specified objects, their torsion radicals
  or their torsion-free quotients. One may use finite sums,
  subobjects, quotients, kernels and cokernels of specified maps,
  Hom vanishing, being a brick, isomorphism, composition classes,
  and the Hom groups and endomorphism actions on specified objects.

Consequently **all universal first-order laws** of Artin torsion
lattices with order, covers and wide intervals hold whenever every
A_G is an Artin module category. This includes Hom-finite abelian
length categories over commutative Artin rings. The same transfer
holds with the additional tests above, meaning universally
quantified instances of finite Boolean combinations of such tests.
If there are finitely many torsion classes, a single A_G already
recovers the whole torsion lattice and its brick labels, without
any coefficient assumption.

## Proof

A join of torsion classes consists of the objects with a finite
filtration by members of their union, since taking images of
the filtration proves quotient closure. For an object of A_G all
factors stay inside A_G. Meets are intersections. Conversely a
torsion class in A_G extends to its filtration closure in A, with
the same restriction by this same argument. This proves the
projection assertions, also for the transition maps. Compatible
families glue simply by membership. Quotient and extension closure
can be tested in a stage containing the whole sequence. This
proves the inverse limit formula.

For X ∈ A_G, every subobject and quotient belongs to A_G,
so the radical and quotient for a restricted torsion pair are
unchanged. This also proves the compatibility of perpendiculars.
In particular term evaluation commutes with restriction. A failure
of order is witnessed by a single object, hence persists at all
stages containing it. A cover projects to a cover or equality.
Indeed if a < b and c lies between the projections, lift c to z
and take a ∨ (b ∧ z). A strict intermediate element in A remains
strict at all stages witnessing the two strict comparisons.
This proves eventual truth and falsity for the cover relation.

For t ≤ u the category u ∩ t^⊥ restricts to the corresponding
category at each stage. Extension closure is automatic. Kernel
or cokernel failure is witnessed by one morphism, whereas
closure in A implies closure at every stage. This deals with
wide intervals. All the object tests use only full subcategories
with unchanged subobjects, quotients and exact sequences between
their objects. In particular the endomorphism actions on any
specified Hom group are unchanged. For any finite Boolean
combination take one large enough stage for all the tests.
A failing universal law has a particular tuple witnessing its
failure, proving transfer.

If the torsion lattice is finite, take G the sum of all bricks,
one per type, by [Claim 41](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md).
Restriction now also reflects order by brick filtrations.
A label for a cover is the unique brick of its interval heart,
so is preserved.

## Exactly when the stages are Artin module categories

Use the commutative ring

    Z_G = { z ∈ End(G) | z^r H ⊆ H for every H ⊆ G^r, r ≥ 1 },

where the superscript denotes the diagonal action on a direct
sum. It acts naturally on every object of A_G. Indeed each
presentation as a subquotient gives an action. The graph of
any map between two such presentations lifts to a subobject of
a sum of copies of G, so the induced actions respect the graph.
This gives naturality, independence of presentation and
commutativity by testing endomorphisms of G. Conversely every
natural endomorphism of the identity restricts to such an action
and is determined by its value on G.

The stage A_G is equivalent to the finite modules over an Artin
algebra exactly when End(S) has finite length over Z_G for each
simple factor S of G. Necessity follows by restricting scalars
along the natural map from the commutative Artin base to Z_G.
For sufficiency, induction on lengths by the left exact Hom
sequences in both variables gives finite length of each Hom
group over Z_G. In particular Z_G ⊆ End(G) has finite length
over itself, so is Artinian. Apply the
[local lemma after Gabber and Deligne](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md#2-finite-subquotients-and-the-change-of-heart)
(proved/agent there) to G inside A_G. It gives a projective
generator Q. Then Hom(Q,−) gives the asserted equivalence by
finite presentations using Q, with End(Q) finite over Z_G.
The same lemma applies immediately if A is itself Hom-finite
over a commutative Artin ring. No common choice of base for
the different G is required in the criterion.

## A boundary for labelled covers

Consider three brick labels S, T, B, with S and T nonisomorphic
simples and B a nonsplit extension of S by T. Each endomorphism
of B induces endomorphisms of the top S and socle T. The two
maps from End(B) are injective since it is a division ring.
Over an Artin algebra, if the map to End(S) is onto, then

    ℓ_R End(S) ≤ ℓ_R End(T)

for a commutative Artin base R, strictly if the map to End(T)
is not onto. Thus along a cycle of such directed extensions
with top maps onto, every socle map is onto. For a fixed cycle
length this uses only exact-sequence and endomorphism-action
tests on labels. Each brick is a label by the elementary
argument in [the finite case](2026-12-31-215128-a-smooth-newton-polytope-for-a-finite-torsion-lattice.md#strict-separation), which
for this assertion does not require finiteness.

This fails even with **two simple types and finitely many
torsion classes** in a general length category. Let K = ℚ(t),
σ(t) = t² and k = σ(K). Take pairs V,W of finite-dimensional
K-spaces with a σ-semilinear map f:V → W and a K-linear map
g:W → V such that gf = fg = 0. Morphisms are commuting pairs
of K-linear maps. Kernels and cokernels are computed at the
two spaces. The object has length dim V + dim W with simple
types S = (K,0) and T = (0,K), since the two images give a
subobject with zero maps and the quotient has zero maps.

For B = (K,K,σ,0), an endomorphism is multiplication by
(a,σ(a)). Thus End(B) is K, its top map onto End(S) is
surjective, and its socle map has proper image k in End(T).
For the reverse extension (K,K,0,1) both maps are isomorphisms.
This violates the cycle law.

For clarity there are only five brick types. A nonsimple brick
cannot have a simple common to top and socle, since composing
the quotient and inclusion gives a nonzero nonunit. If both
maps are nonzero then both simples occur in the socle. Thus
only one map can be nonzero. With g alone, ordinary rank
decomposition gives the reverse extension as the only nonsimple
brick. With f alone there can be no kernel or unused target
summand, since each would split off a simple. Via σ the source
identifies with a k-subspace U of W spanning it over K.

The space D = U ∩ tU is the largest K-subspace in U since
t² ∈ k. Modulo D the spaces U/D and t(U/D) intersect trivially.
Thus a k-basis of U/D lifts to K-linearly independent vectors
modulo D, forming a K-basis there by spanning. Together with a
K-basis of D this splits the representation into copies of
B and the representation with V = K², W = K and

    f(x,y) = σ(x) + t σ(y).

The latter is a brick because each scalar on W acts on U = K
as a k-linear endomorphism, uniquely determining the source
endomorphism. This gives the five types including S,T. Hence
the torsion lattice is finite by brick filtrations. The
obstruction concerns the indicated maps on the labels and
makes no assertion against Artin realization of the unlabelled
lattice.
