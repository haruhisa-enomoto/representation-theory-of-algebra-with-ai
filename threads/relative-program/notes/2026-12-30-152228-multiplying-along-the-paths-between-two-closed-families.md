# Multiplying along the paths between two closed families

Date: 2026-12-30T15:22:28+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use [the two approximation operations](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md) on an essentially
small idempotent complete extriangulated category C, Hom-finite
over a commutative Artinian ring with bilinear extensions. A
collection there has two extremes T and U, closed respectively
under deflation targets and inflation sources, of finite size n.
Write [A] for the two-sided ideal through an additive family A,
and write products in composition order.

## 1. Ordinary factorizations

The collection is indexed by a product of finite chains, from
the all-zero coordinate at T to the all-maximum coordinate at U.
Take **any** path from T to U increasing one coordinate by one
at a time, and denote its families in order by

    T = A₀, A₁, …, A_d = U.

One such path simply repeats s from T. When factoring a map
one traverses the path backwards.

**Theorem.** The product

    J = [A₀][A₁]⋯[A_d]                                            (1)

is independent of the path. It is the greatest [admissible
ideal](2026-12-29-195200-closed-subcategories-from-one-ideal-of-the-ambient-category.md#1-read-one-ideal-in-two-directions)
with deflation targets T, equivalently with inflation sources U.
The least such ideal I is

    I = [N_*] J = J [P_*],                                         (2)

where N_* is the final marked family of T in
[the splitting tests](2026-12-30-150518-a-descending-list-from-deflations-in-one-family.md#1-the-construction)
and P_* its dual for U. In particular (2) replaces the first
or last factor in (1) by the corresponding marked family.
Neither an ideal iteration nor any chosen map belongs to the
input of (1)–(2).

Between u in U and t in T there is also a statement about
**formal** paths. Take the spaces of all maps between each
pair of successive families in reverse order. Their ordinary
tensor product balanced over the intermediate families maps
by composition **isomorphically** onto J(u,t). Thus all linear
relations between these paths follow from bilinearity and moving
an ordinary map across a tensor sign.

In an exact category the derived tensor product is concentrated
in degree zero as well. Section 6 treats every segment of the
path in this case.

## 2. A single step

It suffices to use binary strings as in the orbit theorem. A
step changes a single 0 to 1 in any position. Every path in
the product of chains has such a lift, by choosing zeros in
the requisite blocks.

For an edge from A to B in the direction 0→1, the **entire**
space C(b,a) between b in B and a in A satisfies the [two
systems of conflations](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#1-two-systems-of-conflations).
In detail there are conflations

    b → a₀ → a₁,                b₁ → b₀ → a                         (3)

with the a-terms in A and b-terms in B. Maps b→A extend along
the first inflation, and maps B→a lift through the second
deflation. Maps B→a₁ also lift in the first row and maps b₁→A
also extend in the second.

First consider a change at the initial letter. In the current
hull W let L,R be the costable projection and the stable
projection followed by AR translation to V as in the orbit
theorem. Then A=L⁻¹E, B=R⁻¹E for the family E of the common
suffix. Keep the extensions in W killed by pushing forward to
A. By AR duality these are precisely the extensions killed by
pullback from B, since both conditions are dual to removing
maps through E. This structure has enough injectives A and
projectives B. Indeed append approximations to ordinary
inflations into injectives and deflations from projectives.
The approximation conditions of [the orbit
lemma](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md#3-a-symmetry-of-the-tests) place the third term
of an injective copresentation in A and dually the first term
of a projective presentation in B. This proves (3).

For a later change lift (3) through the initial letters common
to the two strings. A hull inclusion just retains the same
conflations and maps. For an inverse image through L or R, lift
the relative conflations with the specified first or last term.
The other terms lie in the full inverse images. Approximation and
lifting properties survive. In fact the error in each lifted
factorization passes through a deleted object, projective-injective
in the relative structure, so extends or lifts as needed. This
also proves the assertion when the endpoints have neither of
the ordinary closure properties.

## 3. A square commutes

We show that changing any two letters in either order gives the
same product. First handle the first letter and some later one.
In V let A′→B′ be the edge changing the later letter. Write
A₀=L⁻¹ A′, B₀=L⁻¹ B′, A₁=R⁻¹ A′ and B₁=R⁻¹ B′. The desired
identity is

    [A₀][A₁][B₁] = [A₀][B₀][B₁].                                 (4)

For x in B₁ and y in A₀ we must show that a map f:x→y
factors through A₁ exactly when it factors through B₀.
The two tests are

    Rf factors through A′,        Lf factors through B′.             (5)

Indeed the errors after lifting these factorizations are through
projectives or injectives, included in the respective inverse
images.

The [interchange pairing](2026-12-16-200853-matched-families-generate-the-same-paths-of-every-length.md#2-restricting-and-interchanging-the-arrows)
is

    W(x,y) / [proj W, inj W](x,y) ≅ D𝔼_V(Ly,Rx).                   (6)

Here the denominator means factorization through the additive
union. Via R this is costable Hom in V and via L it is stable
Hom in V. The two AR descriptions agree by the induced
translation. In (5) it suffices to test modulo the respective
boundaries. In fact Rx belongs to B′ and inflates into A′ by
(3), so maps from it through V-injectives factor through A′.
Likewise Ly belongs to A′ and receives a deflation from B′,
so maps to it through V-projectives factor through B′.

Consequently the orthogonals to the two spaces in (5) consist
respectively of extensions in 𝔼_V(Ly,Rx) killed by pushing
forward to A′ and by pulling back from B′. These spaces agree.
Indeed a class satisfying the first test is the pullback of
the first conflation of (3) at Rx along a map from Ly to its
third term. It is killed by pullback from B′ by the additional
lifting property of (3). The reverse follows from the second
conflation of (3). This proves (4) by duality.

For two changes after common initial letters use induction.
Extending ideals by generation from a full subcategory preserves
products by absorbing the connecting maps. Taking full inverse
images of a product of object ideals through L or R gives the
product of the inverse images. Indeed lift the intermediate
objects and maps by density and fullness. The error factors
through a deleted object, which is in every inverse image,
so its identity can be repeated along the path. This proves
(4) with any common prefix. Adjacent interchanges of the order
of the changes give path independence. The argument also gives
independence for every segment.

## 4. The two extremal ideals

Use the path labelled by 1ʲ0ᵈ⁻ʲ, so its successive families
are T,s(T),…,sᵈ(T)=U. The [order isomorphism for
deletion](2026-12-29-204326-deleting-a-boundary-from-a-two-sided-ideal.md#1-the-rule-for-a-map)
takes the greatest ideal J′ at the next step to

    J = [T] R⁻¹J′

in the hull and then extends by generation. At a full family
the greatest ideal in the hull is all maps. Since inverse image
of a product of object ideals is the product of the inverse
images, induction gives (1). Taking opposites, or using the
opposite path with (4), gives greatestness for U as well.

For the least ideal continue the deletion even at a full
family until there are no injectives or projectives. This
adds repeated copies of U to our path upstairs and leaves (1)
unchanged. At the new end take the zero ideal, which is the
ideal through the zero object. Now the same order isomorphism
and the same product argument give (1) with one extra factor,
the ideal through the successive full inverse images of zero
along the R projections. These inverse images collect precisely
the successive projectives, namely P_* by the dual of [the
calculation of the marks](2026-12-30-150518-a-descending-list-from-deflations-in-one-family.md#3-what-the-marks-record).
This proves the right-hand formula of (2). The least ideal for
T is also the least for U by [the two readings of the canonical
ideal](2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md#2-one-symmetric-operation).
Taking opposites gives the other formula.

Two consequences are useful. For every admissible choice K with
these families,

    [N_*] K = I = K [P_*].

Indeed the object ideals in this display are idempotent and
I⊆K⊆J. Also, if G is the intersection of [A] over the entire
collection then

    G^(d+1) ⊆ J ⊆ G.

Every member occurs in a path by changing its ones first, so
the second inclusion follows from path independence. The first
uses just one path. In particular G itself has the two readings
U and T, by the inclusions in [U] and [T] and the fact that J
already realizes them.

## 5. Formal composites

For clarity, the tensor product in §1 is taken in traversal
order. At an edge from A to B, use the bimodule C(b,a). A
single vertex gives its ordinary Hom by convention.

Here is the elementary argument for two factors. Suppose a
bimodule K(u,b) contained in C(u,b) on Uᵒᵖ × B has presentations

    u → b₀ → b₁,        b₀,b₁ in B,

with K(u,−) the image of C(b₀,−) on B. Since the last map
is a weak cokernel, tensoring with C(−,a) over B gives

    K(u,−) ⊗_B C(−,a)
       ≅ coker(C(b₁,a) → C(b₀,a))
       ≅ im(C(b₀,a) → C(u,a)).                                   (7)

The last arrow in the presentation of K used here is onto K,
so this is precisely the image of the formal composites.
When C is exact the presentation is a projective resolution
and the first map in this cokernel is injective. Thus higher
Tor vanishes. This applies in particular to a path of two
edges by (3).

For the path in §4, **each suffix** starting at sʲ(T) and
ending at U has the left presentations required by (7).
Indeed its product is the lift, by j consecutive R-preimages,
of the greatest admissible ideal at depth j. This follows by
factoring the common j initial ones out of the path. At depth
j use its minimal left approximation conflations. They have
the stated terms by [the minimal approximation
argument](2026-12-29-195200-closed-subcategories-from-one-ideal-of-the-ambient-category.md#2-the-easy-direction-and-size).
Along each lift the specified image of maps out of u is
preserved. Lifting an expression modulo the deleted objects
is enough, because the error extends along the first map by
relative injectivity. In passing out of a full hull the same
expressions still generate the extended ideal on those sources
and targets by fullness. This proves the assertion on suffixes.
The assertions concern actual conflations upstairs even when
a quotient fails to be exact.

Apply (7) successively starting at U. This proves the tensor
claim for this path, also in the derived sense for exact C.
For another path use the squares in §3. For each interchange
the two tensor products of the adjacent edge bimodules are
canonically identified by (7) with the same image (4) on
the endpoints of that square. In the exact case these are
quasi-isomorphisms for the derived products by the same argument.
Tensoring the identification with the preceding and succeeding
factors preserves compatibility with composition. This proves
the result for every complete path.

## 6. Every segment in the exact case

Assume C exact. For a segment from Aᵢ to Aⱼ the derived
tensor of its edge bimodules is concentrated in degree zero.
Composition identifies this degree with the product ideal on
Aⱼᵒᵖ × Aᵢ. This bimodule again satisfies both systems of
conflations as in (3), with the allowed maps now the product.
In particular it is a classical tilting bimodule of projective
dimension at most one on both sides.

Here is the degree argument. Use cohomological conventions. By
(3) and the [two resolutions for a tilting
bimodule](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#2-in-an-exact-category-the-bimodule-is-tilting)
each edge induces an equivalence of the bounded homotopy categories
of the successive additive families. It sends objects of the first
to complexes in degrees −1,0 of the second, and the inverse
uses degrees 0,1. Each equivalence is compatible with realization
in the bounded derived category of the common hull, even on
an intermediate edge where neither endpoint need be closed.
See [compatibility for arbitrary
families](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md#1-a-symmetric-condition-without-closure-assumptions).
The comparisons there use the inclusions of bimodules into Hom.

Complete the segment to a path from T to U. In Kᵇ(U) write
Pᵢ for the image of Aᵢ under the tail equivalence. By §5 the
image P₀ of T lies in degrees −1,0, by the right approximation
conflations for J. Starting at P_d=U and going backwards, every
Pᵢ is concentrated in degrees at most zero since each step
uses degrees −1,0. Starting at P₀ and going forwards, every
Pᵢ is concentrated in degrees at least −1 since the inverse
step uses degrees 0,1. These statements hold simultaneously
by taking minimal complexes. Indeed split off contractible
summands until the differentials are radical. A homotopy
equivalence between such complexes is an isomorphism by reduction
modulo the radical.

Now send a in Aᵢ to a minimal complex in Kᵇ(Aⱼ) along the
segment. It is in degrees at most zero. If h is its lowest
nonzero degree, projection onto that term gives a nonzero map
to an object of Aⱼ shifted by −h. This map cannot be null
homotopic since the differential is radical. It gives a
nonzero map from Pᵢ to Pⱼ[−h], so h≥−1. The inverse uses
degrees 0,1 by the dual argument.

By compatibility, a two-term representative b₁→b₀ realizes
a, giving a conflation b₁→b₀→a. Consequently the complex
of representables has no cohomology in degree −1 by monicity.
Its degree zero injects into C(−,a) by the same conflation.
The map is ordinary composition, since each comparison with
realization came from evaluation of maps on an edge. Equivalently
apply the composed comparison to a chain of maps between
successive stalks. Such chains span degree zero by right
exactness of tensor. The image is therefore the product ideal
on the two endpoints. The [converse via the two-term
representatives](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#3-an-intrinsic-derived-characterization)
gives both systems of conflations. That argument for the systems
uses no closure condition on the endpoints.

## 7. Why a single factorization ideal need not give the common maps

Already on the two endpoint families, the resulting space need
not consist of all maps factoring through any one additive family.

For representations of 1→2→3→4→5 use interval notation, writing
a simple as a single vertex. Take the following path, specified
by the two indecomposables omitted from each family.

    family        omitted
      T            45,5
      A₁           34,4
      A₂           23,3
      U            12,2

To check it, identify the relative costable reduction on a line
of length r with the line of length r−1, renumbering from 1.
Then L kills intervals starting at 1 and subtracts one from
both endpoints of the others. R kills intervals ending at r
and keeps the other interval labels, by the almost split
sequences in the [orbit example](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md#7-a-square-of-ordinary-families).
Thus T is the threefold L-preimage of add 1 in the two-vertex
line. The first two reductions have full next hull since their
families contain all injectives. The third gives a proper split
hull add 1. Replacing initial letters by R gives the displayed
path. At the split hull the least and greatest ideals agree,
so I=J by deletion.

The map f:34→3 is in (1). It goes through 34 in A₂ and 3
in A₁. Both 34 and 3 lie in U and in T, but neither identity
is in J, since 34 is omitted from A₁ and 3 from A₂. On the
other hand any factorization of f through an additive family
must use a summand 34 or 3. Indeed an interval [i,j] admitting
nonzero maps from 34 and to 3 must have i=3 and 3≤j≤4.
At least one component of a nonzero composite through a sum
must be nonzero. Either possible summand would put its identity
in the factorization ideal, even on Uᵒᵖ × T.

This is an obstruction specifically to using the maps through
one object. It is compatible with the parametrization by
[ordinary objects](2026-12-29-213030-a-symmetric-construction-from-one-ungraded-object.md),
where a further operation on the input is essential.

## Canonical implications

Each complete path in the product of chains gives the same ideal
and the same formal tensor product on the two endpoints. Keeping
the final marked objects at just one end gives the least ideal.
In exact categories every segment also gives two-term equivalences
and the derived composites have no higher Tor.
