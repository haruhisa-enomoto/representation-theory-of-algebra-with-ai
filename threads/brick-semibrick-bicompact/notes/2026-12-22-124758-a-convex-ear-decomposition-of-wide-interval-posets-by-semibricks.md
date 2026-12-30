# A convex ear decomposition of open intervals in the wide poset

Date: 2026-12-22T12:47:58+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the finite lattice ℒ_D and hypotheses of
[Claim 299](2026-12-22-123830-finite-lattices-of-wide-subcategories-under-a-section-bound.md). In particular one can use all
wides for a brick-finite algebra or any length bound on their
simple objects for an E-finite algebra, over any field.
Write S_X for the simple list of X and r(X) for its size.
Use [Claim 300](2026-12-22-123937-a-recursive-atom-ordering-for-wide-subcategories-and-sincere-semibricks.md) for the two kinds of covers and
the shellings. Fix W<V and d=r(V)−r(W)≥2.

## The theorem

The order complex of (W,V) has a **convex ear decomposition**
with one piece per semibrick

    S_W ⊆ T ⊆ D∩V,               T sincere in V.                (1)

Sincere means every V-simple occurs among the V-factors of
the members. The first piece is the boundary of a simplicial
polytope. Every later piece is a shellable ball of the same
dimension d−2, isomorphic to a subcomplex of such a boundary.
Its intersection with all earlier pieces is its entire
boundary.

For the definition originating with Chari see
[Woodroofe, lines 339–375](https://arxiv.org/abs/0709.2793v3).
Compare [Nyman–Swartz, lines 547 onwards](https://arxiv.org/abs/math/0405535v2)
for geometric lattices and Woodroofe's method of shelling
individual ears. Here the individual pieces have a direct
description in terms of simple factors and the times one
can adjoin a new brick.

## The record of a chain

On a saturated chain from W to V start with S_W. At a cover
of adjunction type record the brick being adjoined. Record
nothing at a refinement cover. The union T of all recorded
types including S_W satisfies (1). In fact at any intermediate
X the record so far belongs to X and is sincere there, by
transitivity of composition series. Every later adjunction
is Hom-orthogonal to X, since at that step it is orthogonal
to all simples of the preceding wide. In particular there
are no repetitions.

Fix T as in (1) and put R=T∖S_W. The piece Δ_T is the order
complex of the proper part of the following subposet P_T
of [W,V], including W and V in the subposet:

    X belongs if T∩X is sincere in X and every member
    of T∖X is Hom-orthogonal to X in both directions.           (2)

In particular membership in the piece is tested separately
at each vertex. Its facets are exactly the saturated chains
with record T, with endpoints omitted. We prove this next.

## Embedding a piece in a polytopal sphere

Use the refinement face lattice Q=ℱ(Filt T,V) in which
Filt T is sincere in every member. For F∈Q let L(F) be
the subset of R consisting of the B that fail at least
one of the following two tests.

* B is simple in F.
* No other member of T uses B in its F-composition series.

Then L is increasing on Q. Indeed an F-simple surviving as
a simple in a larger category retains every occurrence,
and a nonsimple cannot become simple. At the bottom L is
empty. There is an order isomorphism

    P_T  ≅  { (F,I)∈Q × 2^R : L(F)⊆I }.                         (3)

For (2), take I=R∩X and F=Filt(S_X∪(R∖I)). The unused bricks
are simple in F and by (2) the old X is Serre in F. Conversely
from (F,I) delete the simples R∖I from F, taking the Serre
subcategory on those remaining. This X contains W, since
the deleted types do not occur in S_W. The other members of
T lie in X apart from precisely the deleted types, and use
every remaining simple. The two constructions are inverse.
Order preservation forwards follows because enlarging X
absorbs the extra members of T that cease to be outside.
Backwards, X is the Serre support of S_W∪I in F. Each
of its simple generators occurs in those objects and
therefore belongs to any larger X′ obtained from a larger
pair by taking sections inside F′.

By (3) a partial chain can be filled in each gap by increasing
the Boolean coordinate first, then the Q-coordinate. Its rank
is the sum of those two ranks, measured from W. Increasing the
Boolean coordinate by one adjoins that brick to X. A step in
Q with I unchanged refines X, since the common list S_W∪I
is sincere at both ends. This proves the assertion about
facets and records.

The full product Q × 2^R is the face lattice of a convex
polytope, using successive pyramids, with a simplex if Q
is the singleton. Its proper part gives the barycentric
subdivision of the boundary, again polytopal by successive
stellar subdivisions at faces in decreasing dimension.
Such a subdivision is realized by placing a new vertex just
beyond the supporting facets through an interior point of
the chosen face and beneath the others. Thus Δ_T embeds in
a simplicial polytopal sphere of the same dimension.

## Spheres and balls

The whole product occurs precisely when L(V)=∅. Equivalently
R is the list of V-simples missing from the support of W in
V. Indeed the two tests for R and sincerity leave exactly
this possibility. Call it the canonical record for the gap
W<V. A missing simple is orthogonal to W, so this record
always exists.

For any T the complex Δ_T is shellable. Use a lexicographic
chain order on the full product. Take all Boolean steps
before the Q-steps in the label order, order the Boolean
steps by a fixed order of R, and on Q use the rooted
polytope labeling from [Claim 300](2026-12-22-123937-a-recursive-atom-ordering-for-wide-subcategories-and-sincere-semibricks.md).
Ignore the Boolean steps in determining the root in Q.
This is a CL-labeling of the product, since in each rooted
interval the unique rising chain fills the Boolean gap
first in order, then takes the rising chain of Q.

In (3) this rising chain is always allowed. In particular
any descent on a permitted facet can be changed to the
two-step rising path within (3). The comparison of two
chains at their first divergence and reunion now gives the
same shelling argument as in Claim 300. When L(V) is
nonempty, (3) is a proper subposet and at least one facet
of the full product is missing. Thus Δ_T is a ball by
the Danaraj–Klee criterion for a pure shellable proper
subcomplex of a sphere of the same dimension, recalled in
[Woodroofe, lines 400–403](https://arxiv.org/abs/0709.2793v3).
For dimension zero this just says one of two points.

## Boundary intersections

Order the records by their sets R, comparing at the **largest**
brick where they differ, with the set containing that brick
later. Use the fixed order by increasing length from Claim 300.
For any gap X<Y the earliest possible record is the canonical
one. Indeed every missing Y-simple must occur in at least
one added brick. If that simple is not itself added, it
occurs as a proper section of a later type that is absent
from the canonical list.

For a face with endpoints inserted write its chain as
W=X₀<⋯<X_l=V. Its extensions to facets are found by filling
the gaps independently. The added bricks for the j-th gap
are in X_j and outside X_{j−1}, so different gaps even have
disjoint sets of possible added bricks. Inside Δ_T each
gap has a prescribed local record

    T_j = S_{X_{j−1}} ∪ ( (T∩X_j) ∖ X_{j−1} ).

The link of the face in Δ_T is the join of the corresponding
local pieces. This follows directly by filling the gaps,
since the record of any refinement of the face to a facet
is obtained by taking the union of the additions with S_W.
A gap of rank one has a unique choice and gives the
empty-sphere factor, neutral for this join.

Consequently the link is a sphere precisely when every gap
has the canonical record, and is a ball otherwise. This is
exactly the test that T is the first record among all
facets extending the face, by independent comparison on the
disjoint lists. The interior faces are therefore the new
faces. All boundary faces have occurred earlier. This proves
the intersection condition and hence the theorem.

## Consequences

Each such interval complex is doubly Cohen–Macaulay. Deleting
one vertex leaves a Cohen–Macaulay complex of the same
dimension. For its ordinary h-vector (h₀,…,h_q), q=d−1,
one has

    h₀ ≤ ⋯ ≤ h_{⌊q/2⌋},           h_i ≤ h_{q−i} for 2i≤q.

The first differences starting with 1 up to index ⌊q/2⌋
form an M-vector. These are applications of Chari and
Swartz, see [Swartz, lines 364–380 and 392–397](https://arxiv.org/abs/math/0512086v1)
and [Woodroofe, lines 356–380](https://arxiv.org/abs/0709.2793v3).
The h-vector here counts flags by descents in the interval
shelling. Its entries are not the numbers of wide subcategories
at the various ranks.

For the full E-finite poset choose the order by ambient
length. Each T gives a finite piece by (3) and finiteness of
the refinement lattice. Indeed for every T all terms of
every saturated chain with that record have their simple
lists among sections of members of T. Thus these pieces are
unchanged under later length cutoffs. Every complex at a
sufficiently large cutoff is exactly an initial union of
the pieces, giving a finite or countably infinite ordered
decomposition with the same boundary description.
