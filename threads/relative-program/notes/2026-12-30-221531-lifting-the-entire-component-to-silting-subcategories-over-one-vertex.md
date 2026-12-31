# Lifting a component to silting subcategories over one vertex

Date: 2026-12-30T22:15:31+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Take the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
in an essentially small idempotent complete Hom-finite exact
category C over a commutative Artinian ring, with finite additive
families closed under summands. Start at any vertex T.

**Theorem for exact categories.** There is a connected covering
of the component of T by a directed graph of tilting subcategories
in Kᵇ(T). Every incoming and outgoing arrow at any vertex lifts
uniquely at any chosen lift. Projection just takes the images in
Dᵇ(C), which lie in C. On the covering graph the following hold.

* Reachability is a partial order. Its covers are exactly the
  lifts of the single exchanges.
* For an arrow P → Q the reachability interval is the **entire**
  silting interval [P,Q] in Kᵇ(T), identified by projection with
  the local order of rigid families in the hereditary category
  of the original arrow. Every comparison within it is an arrow.
* All these statements hold without any finiteness assumption
  on neighbourhoods, without acyclicity downstairs and without
  any hypothesis about the closed ends.

The direction of the silting order used here is

    P ≤ Q    iff    Hom(Q,P[j])=0 for every j>0.

For the more general statement suppose C is extriangulated with
the conventions of the graph and realized as a full extension-closed
subcategory of a dg-enhanced triangulated category D, with its
induced structure. In place of Kᵇ(T) take

    K = per 𝒯,     ρ : K → D,

using the full dg subcategory on T truncated to degrees ≤0, and
its realization functor. Take an idempotent completion if necessary.
The same assertions hold with **silting** subcategories in K. The
exact case uses Dᵇ(C) and the vanishing of negative maps between
objects of C. See the [two-term comparison in a dg realization](2026-12-29-141237-matching-by-a-perfect-equivalence-and-the-intersection-of-two-categories-of-presentations.md)
for these constructions and their scope.

There is a small example to keep in mind. Suppose C is a
triangulated category of finite-dimensional graded vector spaces with the split
triangles and cyclic shift of period d>1, over a field k.
For a single simple T the component is a directed d-cycle,
with row T[−1] → 0 → T at T. In the silting category upstairs,
successive shifts of the representable are all distinct.
One sees an integer chain on which projection forgets multiples
of d. The construction below works equally well when a row has
nonzero middle term.

## 2. The vertices and arrows upstairs

A finite silting subcategory P of K is a full additive
summand-closed family with Hom(P,P[j])=0 for j>0 that thickly
generates K. Use the ones with the following properties.

1. A = ρP lies in C.
2. For any p,p′ in P and j ≤ 0, the map

       K(p,p′[j]) → D(ρp,ρp′[j])

   is an isomorphism.

Take essential images throughout. The initial family of
representables T qualifies. For any such P we can use P as
our new initial family in the same construction. Indeed the
connective truncation of the full dg category on P includes
by quasi-equivalence into the untruncated one, by silting.
Realization on the truncation gives a quasi-equivalence onto
the connective category on its images by 2. Taking perfect
categories therefore identifies K with the construction for A
over D. This is the change of generators in [§3 of the two-term
comparison](2026-12-29-141237-matching-by-a-perfect-equivalence-and-the-intersection-of-two-categories-of-presentations.md#3-passing-between-the-two-families).
In an exact category condition 2 makes every such P tilting.

Use ∗ for extension in the triangulated category. For
P,Q as above draw P → Q exactly when

    Q ⊆ P[−1] ∗ P,           K(Q,P) → D(ρQ,ρP) is onto.           (1)

Take the connected component of T. This is the claimed graph.

Here are the two-term facts used in the proof. For the first
test in (1) one can equivalently use P ⊆ Q ∗ Q[1], or
P ≤ Q ≤ P[−1]. Indeed

    Z in P[−1] ∗ P    iff    K(Z,P[j])=0 for j>0
                             and K(P,Z[j])=0 for j>1,

and there is the shifted version. When Z,W are in P[−1] ∗ P,
take a triangle

    Z → p₀ → p₁ → Z[1].

Realization on maps from Z to W is an isomorphism in negative
degrees and injective in degree zero, with image the maps
whose composite to the middle P-term for W factors through the
displayed ρZ → ρp₀. See [the calculation with two-term objects](2026-12-29-141237-matching-by-a-perfect-equivalence-and-the-intersection-of-two-categories-of-presentations.md#2-two-term-objects-and-maps),
formulas (4) and (6). These facts apply at every P by 2.

In particular in (1) the map on Hom is an isomorphism.
Triangles Q → p₀ → p₁ and q₁ → q₀ → P realize to
conflations since their three objects belong to C. Every map
from the first term to A extends, and every map from B = ρQ
to the last term lifts. Indeed these maps lift to K by (1)
and 2, and then one uses positive vanishing for P and Q.
Thus (1) projects to an arrow A → B.

Conversely given A → B and a lift P of A, take its rows
b → a₀ → a₁. Lift each second map to P and take the first
object in the triangle. By [the two-term comparison, §3](2026-12-29-141237-matching-by-a-perfect-equivalence-and-the-intersection-of-two-categories-of-presentations.md#3-passing-between-the-two-families)
with J the **whole** Hom from B to A, these objects give a
silting Q. This application uses only the two sets of rows
and their lifting tests. It needs no closure of either family.
The map comparison just recalled gives 2 at Q and (1).
Uniqueness follows since the first map in each realized row is
a left A-approximation and may be minimized. Equivalently the
two-term formula lifts an isomorphism and its inverse between
any two such choices. Dually there is a unique lift of each
incoming arrow. In particular the projection is onto the
whole component of T.

The silting order is transitive and antisymmetric here. To
recall why, in a category thickly generated by P any object
is a summand of a finite successive extension of shifts of P.
Order the shifts increasingly, since adjacent inversions split.
Then K(Z,P[j])=0 for j>0 puts Z in the summand closure of
extensions of shifts with indices ≤0, by factoring the inclusion
of Z to such a presentation through that part. This proves
transitivity by inclusion of these classes. The dual test
uses shifts ≥0. Both tests together give P, by first retaining
shifts ≤0 and then factoring the projection onto Z through
shift zero. This gives antisymmetry. All directed paths respect
this order by (1), proving acyclicity upstairs.

## 3. The whole interval of a lifted arrow

Fix P → Q over A → B. For

    G = (P[−1] ∗ P) ∩ (Q ∗ Q[1])

we claim that realization gives an equivalence onto H(A,B),
including the extensions. The following argument checks fullness
for the **whole intersection**, even though ρ need not be full
on K.

Take Z in G with triangles

    Z → p₀ → p₁,             q₁ → q₀ → Z.                        (2)

First, ρZ belongs to C. All B-maps to ρp₁ lift through ρp₀
by (1) and K(Q,Z[1])=0. In particular a deflation onto ρp₁
from B lifts, so ρp₀ → ρp₁ is a deflation by cancellation.
Its first term is isomorphic to ρZ by the triangle in D.

Every map ρZ → A lifts to a map Z → P. In fact first lift
its composite from ρq₀ by (1). The composite from q₁ is
zero, by injectivity on K(Q,P). Hence the lift factors
through Z. The remaining difference downstairs vanishes on
ρq₀, so factors through ρq₁[1]. This factor lifts too by
the negative-degree comparison for Q,P. It follows from the
first triangle that every map ρZ → A extends along ρZ → ρp₀.
This proves membership in H(A,B), and the degree-zero comparison
in §2 now gives full faithfulness on all of G.

Conversely take z in H(A,B) and lift the differential of its
first row to P. The first object Z in the triangle belongs to
P[−1] ∗ P. We have K(Q,Z[1])=0 by the B-lifting test and
(1). In higher degrees this vanishing is automatic from the
triangle, and K(Z,Q[j])=0 for j>1 by the two-term ranges.
Thus Z belongs to G.

The family G is extension-closed by the vanishing descriptions.
For W,Z in G, the first triangle in (2) identifies K(W,Z[1])
with the cokernel of K(W,p₀) → K(W,p₁). By full faithfulness
and the row just proved this is exactly E_H(ρW,ρZ). The
identification is the one induced by realization, proving
the claim.

Now the silting subcategories S between P,Q belong to G
by the two-term ranges. Realization is fully faithful there
and the negative-degree test holds too, so all these S qualify
as vertices. They project to rigid families in H(A,B) of
size n. For the size, each S has the same number of types as
P by the two-term basis theorem, or use the following direct
argument. Since P is in S ∗ S[1], the classes of members of S
span the classes of the n members of P in the triangulated
Grothendieck group. The latter are independent by extension
of scalars to H⁰ of the connective category, sending them to
the split basis of Kᵇ(A). The rigid bound in H(A,B) gives the
reverse inequality.

Conversely every such rigid family X gives A → X and thus
a silting lift from P. Use its rows inside H(A,B). The
construction proving density of G shows its lift belongs
to G, hence to [P,Q]. All higher shifts beyond degree one
vanish for pairs of objects of G, so the order corresponds
exactly to E_H(Y,X)=0. If P ≤ S ≤ S′ ≤ Q, then S′ ≤ S[−1],
and fullness on G gives the second test in (1). Thus every
comparison in this interval is an arrow. This proves §1,
since every reachability cover has to be an arrow and its
interval has two elements precisely for [one exchange](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md).

## 4. What projection can forget

Subdivision of an arrow inside its hereditary interval preserves
both lifted ends by §3. A path bypassing a single exchange
downstairs must arrive at a **different** lift of the target
when both start at the same lift of the source.

For example if the component is acyclic and no two distinct
lifts of a family are possible, the cover criterion descends.
For a general acyclic component, acyclicity alone only rules
out *comparable* distinct lifts for reachability. In particular
the argument does not infer that the covering projection is
injective from acyclicity. Nor is generation by finite paths
of covers asserted upstairs.

## Canonical implications

Every exact category under the graph hypotheses and every
extriangulated category with the indicated dg realization
has a covering by a poset of silting subcategories over any
one vertex. This applies with infinite neighbourhoods. All
single-arrow intervals are the entire corresponding silting
intervals, and the lifted covers are the individual mutations.
