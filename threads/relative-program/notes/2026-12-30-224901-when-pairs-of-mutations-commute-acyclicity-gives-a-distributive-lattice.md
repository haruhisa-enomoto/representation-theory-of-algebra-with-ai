# When pairs of mutations commute, acyclicity gives a distributive lattice

Date: 2026-12-30T22:49:01+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A condition on pairs of choices

Use the [graph of hereditary categories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
for an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Fix finite size n. Vertices are full
additive replete families closed under summands.

Fix a connected component of the graph with **all** arrows.
Impose the following condition at every vertex A of this component.

    If x and z can each be removed by an outgoing exchange,
    x ≠ z, then every map x → z and z → x factors through
    the family A with both x and z removed.                       (1)

Under this hypothesis the two exchanges can be done in either
order, each one removing and adding the very same two types
regardless of the order. The square is the whole local interval
of their simultaneous mutation.

**Theorem.** In arbitrary representation type (1) gives the
following conclusions in each connected component remaining
after retaining just the single exchanges.

* The graph of single exchanges in this component has a covering
  by the Hasse diagram of a locally finite distributive lattice.
* If the component has no directed cycles, projection is an
  isomorphism. In particular reachability is a distributive lattice
  and **every single exchange is a cover**, even if there is
  neither a source nor a sink.

If all arrows in a component of the full graph factor into
single exchanges, these conclusions apply to its reachability
order under (1). Below we give a case where even factorization
is automatic. Without such a hypothesis we keep the distinction
between the two graphs.

## 2. The squares and the covering

Choose any subset S of the individually removable types at A
and put R = A ∖ S. All maps between different members of S
factor through R. Indeed by (1) they are sums of terms through
R and terms through a third member of S. Expand the latter
terms again. Each expansion of a term still avoiding R adds
a radical factor between members of the finite family S.
Nilpotence of the radical terminates this procedure.

Therefore the quotient A/[R] on the remaining types is a
product of local Artin algebras. Its torsion classes are
exactly the choices of a subset of the factors. A nonzero
torsion class in one factor contains its simple and then
every module there. All these classes are functorially finite.
The [simultaneous mutation theorem](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#4-simultaneous-exchanges-without-a-greatest-outgoing-arrow)
and [its rows](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md#1-what-can-be-done-at-once)
show that its interval is the Boolean lattice on S. Each
approximation by R is already a right approximation by all
other members of A, so the same new types occur as for the
individual exchanges. The [matching description](2026-12-30-213346-a-perfect-matching-detects-when-temporary-summands-are-needed.md#2-the-intermediate-families-using-only-the-two-ends)
or the same Boolean count identifies the family at each
subset. In particular opposite sides of each square exchange
the same objects, and the two directions of the square use
disjoint pairs of types.

The incoming version of (1) follows. Indeed two incoming
exchanges form the top edges of a simultaneous mutation by
the opposite construction. It is also simultaneous out of
its bottom vertex by the symmetric minimal-row characterization.
By hypothesis (1) holds there, since it is in the component
for all arrows. Thus this interval is Boolean. In the
category of this simultaneous mutation, if the two rows are
yᵢ → rᵢ → xᵢ, one has E(xᵢ,yⱼ)=0 for i≠j since
the corresponding quotient Hom is zero. The extension
sequence now shows that every map yᵢ → yⱼ factors through
rᵢ in the unchanged family. This proves (1) in the opposite
category. The theorem also works if one imposes (1)
in **both directions** just on the chosen component for single
exchanges.

Adjoin to the single exchanges all the simultaneous arrows
and identities. The outgoing neighbours at any vertex in
this enlarged graph have the Boolean order on its individually
removable types. The incoming ones have the dual description.
The principal ideal of an outgoing arrow is the same Boolean
interval as the principal filter on the incoming side since both
are the original local interval. All subintervals are again
such intervals, by the subset description, or by the row count.

The [grid and covering construction](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#3-comparing-paths-by-joins)
uses just these facts about finite local orders and common
intervals. For clarity, the order on arrows out of a vertex
is here the inclusion order on subsets. In the ordinary local
order all these arrows lie in the Boolean interval for the
set of **all** available individual mutations, so no further
comparisons occur. One can thus apply §§3–5 of that construction
literally to the enlarged graph. We obtain a locally finite
lattice with the single exchanges as covers. Every newly adjoined
arrow already factors into such covers. At each point of the
lattice any two distinct covers above it have a join forming
a square with them. The dual holds below.

## 3. Distributivity

Here are details for the lattice just obtained. Work in any
finite closed interval. If a point covers two distinct points
their meet forms a square with them, and likewise upwards.
The join of two covers of a point gives a **four-element**
interval above that point.

First the interval is graded. Induct on the sizes of intervals
to compare saturated chains. If their first steps differ,
use the square at those steps and compare tails by induction.
Joining a covering pair with any element gives either equality
or a covering pair. In fact for u covered by v take a saturated
chain from u to u ∨ z and join it pointwise with v. The square
property propagates the cover or equality at each step. Hence
for the rank function h we obtain

    h(a ∨ b) + h(a ∧ b) ≤ h(a) + h(b).

Use a chain from a ∧ b to a and join with b. Duality gives
equality. This implies the modular law since for c ≤ a the
comparable elements c ∨ (a ∧ b) and a ∧ (c ∨ b) have equal
rank by this formula.

Every join-irreducible j is join-prime. Suppose otherwise,
with j ≤ a ∨ b and j below neither a nor b. Replace a and b
by their joins with the unique lower cover of j. They still
do not contain j by modularity. Put c = a ∧ b. Then c ∨ j
covers c by the rank formula. Both a ∨ j and b ∨ j cover
a and b respectively. Now

    d = (a ∨ j) ∧ (b ∨ j)

has rank h(c)+2, and

    a ∧ (b ∨ j),      b ∧ (a ∨ j),      c ∨ j

are three different covers of c below d. The first two
have meet c and the last contains j. This contradicts
the four-element square property. Since in a finite lattice
each element is the join of its join-irreducibles below it,
primality gives distributivity. Every finite set in the
covering lattice lies in some finite interval, proving the
assertion for the whole lattice.

## 4. Why acyclicity is enough here

Let u,v be two lifts of the same vertex. Put a = u ∧ v
and b = u ∨ v. By distributivity,

    [a,b] ≅ [a,u] × [a,v].

Indeed take the two meets with u and v, with inverse join.
Take saturated chains in the two factors. Their product is a
rectangular grid of covering squares. In each square opposite
sides change the same two types, and crossing directions
use disjoint pairs, by §2. Thus the path from a to u and
that from a to v change **disjoint sets of types**. Since
their projected endpoints agree, neither can have a net
change from the projection of a. Both paths therefore
project to closed walks. Under acyclicity both must have
length zero. This proves injectivity, and the lifting of
all arrows gives the claimed isomorphism.

Even with cycles, the proof shows that any two lifts of a
vertex have meet and join over that same vertex. The
argument is specific to the preservation of the two labels
in a square. A quotient of an abstract distributive lattice
by order automorphisms would by itself give no such result.

## 5. When every exchange uses only permanently fixed summands

Suppose in a full component there is a family F contained
in every vertex such that the middle term of every single
exchange is in F. This holds in particular if every single
exchange has projective-injective middle term, since the
projective-injectives present are constant on a component.

Then (1) holds by the right approximation in each exchange.
In fact every arrow A → B is simultaneous, with Boolean
local interval. Here is a proof including the possibly
infinite case. In H(A,B) the members of F are projective
and injective. Any single exchange in this interval has
row y → f → x with f in F, in the structure of H(A,B)
by restriction and uniqueness of the minimal row. Thus
x is injective there and y projective by heredity.
Consequently x belongs to A and y to B.

Start at A and as long as B has not been reached, take
a single exchange toward B inside this interval. Such a
step always exists by the [one-summand criterion](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md).
Only members of A ∖ B leave and only members of B ∖ A
enter. So this process takes exactly |A ∖ B| steps, and
it yields a row through F at every removed x. Since F
is projective-injective, these rows are minimal
copresentations and presentations in H(A,B) itself.
Minimality holds since the end terms are outside F and
the row is a single exchange. Thus the distinct row count
is the number removed, proving simultaneity. Section 2
now gives the Boolean interval and the theorem applies to
the full component.

## Canonical implications

Commuting choices of mutations give a distributive lattice
covering. Acyclicity then suffices for injectivity of the
projection, in arbitrary type. This controls the entire
component when the middle terms of exchanges stay in a
permanently fixed family.
