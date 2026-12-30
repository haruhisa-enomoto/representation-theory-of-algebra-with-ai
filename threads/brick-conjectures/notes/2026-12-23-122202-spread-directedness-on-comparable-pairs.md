# Spread-directed posets are detected on comparable pairs

Date: 2026-12-23T12:22:02+09:00
Agent: Codex
Status: proved/agent

We answer the spread-directedness question in [Mousavand’s research
statement](https://kaveh-mousavand.github.io/assets/docs/research-statement.pdf),
p. 6 ([source record](../SOURCES.md#mousavand-public)), for arbitrary
posets and fields. We use the connected spreads in the question, which
are bricks. A support I is a nonempty order-convex subset connected by
finite zigzags of comparable points. The module k[I] takes the value k on
I, zero elsewhere, with identity maps between comparable points of I.
We use covariant representations. Reversing all maps gives the same
cycle question.

## The criterion

On the comparable pairs (a,b), **including** a=b, form the directed graph

    (a,b) → (c,d)     iff     c ≤ b   and   a ≰ d.                       (1)

A poset is spread-directed iff this graph has no directed cycle.

Equivalently, the exact forbidden patterns are finite cyclic lists of pairs
(a_i,b_i), with indices modulo m≥3, satisfying

    a_i ≤ b_i,        a_{i+1} ≤ b_i,        a_i ≰ b_{i+1}.

One may require different pairs and, for nonconsecutive indices i,j, also
require a_i≤b_j iff a_j≤b_i. Indeed a shortest directed cycle has no
chord by (1), and loops and two-cycles are impossible. Other comparabilities
need not be specified.

This holds whether all connected convex sets are used or only connected
spreads specified by finite sets of lower and upper endpoints. In fact
a failure has a cycle using just ordinary closed intervals and connected
spreads with at most two lower and two upper endpoints. For the variant
using only **finite support**, keep only vertices with [a,b] finite
and arrows with [c,b] finite. This makes no difference on locally finite
posets.

Consequences include the following.

* The property for unrestricted spreads is inherited by arbitrary induced
  subposets, with no convexity assumption. It holds iff it holds on every
  finite induced subposet.
* On n points with the order table given, the test uses at most n²
  vertices, takes O(n⁴) time, and can exhibit an actual cycle of maps.
  There is no enumeration of spreads.
* A nonempty product of chains is spread-directed precisely when, after
  deleting singleton factors, there is at most one factor or there are
  two and at least one has size two. This includes infinite chains.

## From pairs to modules

For an arrow in (1) put X=[a,b], Y=[c,d]. They are disjoint and
no element of X is below an element of Y. Their convex hull is

    H = X ∪ [c,b] ∪ Y.

This is connected, X is an upset in H, and Y is a downset in H.
For example if x∈X and x≤z∈H, then z≤d is impossible, so z≤b
and z∈X. Thus there are two nonzero noninvertible maps

    k[X] ↪ k[H] ↠ k[Y].

They compose to zero. Concatenation gives the required cycle, with
the asserted restrictions on endpoints and finiteness.

## From modules to pairs

The only endomorphisms of k[I] are scalars, by connectivity. A map
k[I]→k[J] is constant on each connected component of I∩J. Any component
on which the scalar is nonzero is a **downset of I** and an **upset of J**.
This follows by naturality on each comparison entering that component
in I and each one leaving it in J. Such components are convex. This is
the part of the standard spread Hom formula we need. Compare
[Blanchette–Brüstle–Hanson, arXiv:2112.07632v3](https://arxiv.org/abs/2112.07632v3),
source,
lines 192–251 and 790–807, for the finite convention and Hom calculation.

Take a shortest cycle of nonzero noninvertible maps. Two consecutive
maps must have zero composite. Otherwise one can shorten, since an
invertible composite would split the maps and make them isomorphisms
between indecomposables. For each map choose one component on which
it is nonzero. Inside each intermediate support I, the incoming
component C is an upset and the outgoing component D is a downset.
They are disjoint by the zero composite.

We now have a cyclic list of connected convex pieces, with each
consecutive pair C,D as above inside some I. Refine the list in two
steps.

**Between pieces.** By connectivity of I take a shortest zigzag of the
following shape, allowing equalities so that the end directions are fixed.

    b₀ ≥ a₁ ≤ b₁ ≥ a₂ ≤ ⋯ ≤ b_{r−1} ≥ a_r,      b₀∈C, a_r∈D.

Minimize r, with both endpoints allowed to vary in their pieces.
Insert the intervals [a_j,b_j] for 1≤j<r in order between C and D.
Every consecutive pair U,V in the refined list has a chosen comparison

    v ≤ u     with v∈V, u∈U,

and **there is no comparison from U up to V**. Indeed when r=1 this is
disjointness and the upset condition. For r>1, any c∈C below b₁ puts b₁
in C, shortening the zigzag. Dually a_{r−1} cannot lie below a member of D.
Between consecutive inserted intervals a comparison in the forbidden
direction would give a_j≤b_{j+1}, again a shortcut. All the intervals
and the intervals of the chosen comparisons are inside I by convexity.

**Inside a piece.** In every piece U of this refined cyclic list let p
be the chosen point on entering and q the chosen point on leaving.
Within U take a shortest zigzag

    p = x₁ ≤ y₁ ≥ x₂ ≤ y₂ ≥ ⋯ ≥ x_s ≤ y_s = q.

Again equalities are allowed. The pairs (x_i,y_i) give a directed walk
by (1), since x_i≤y_{i+1} would shorten it. The last pair of one piece
has an arrow to the first of the next by the two conditions established
between pieces. This gives a finite directed closed walk of positive
length, and hence a directed cycle. Convexity gives the claimed
finite-support variant as well.

## Products of chains

In a chain each arrow strictly decreases both endpoints. Three
nontrivial factors contain the inclusion poset of the subsets of a
three-element set, using two coordinate values in each and fixing all
other factors. The pairs ({i},{i,i+1}) cyclically give a forbidden triple.
For two factors of size at least three take a 3 by 3 subgrid. Here is
a cycle, writing a pair as a box with the specified coordinate intervals.

    {3} × {1}  →  {2} × [1,3]  →  {1} × {3}  →  [1,3] × {2}  →  {3} × {1}.

Finally take a chain times {0,1}. A step from one box to the next
must strictly decrease in at least one coordinate, meaning the new
upper endpoint is below the old lower endpoint there. Mark each step
decreasing in the chain coordinate. An unmarked step goes from the
singleton {1} to {0} in the second coordinate. Such steps cannot be
consecutive, so a cycle would have a nonempty set of marked steps.
The first-coordinate upper endpoints immediately after successive
marked steps strictly decrease, even with an intervening unmarked step.
Indeed the lower endpoint after that intervening step is at most the
preceding upper endpoint by (1). This is impossible around a cycle.

## No fixed size bound on the forbidden subposets

The height-two crown on m minima a_i and m maxima b_i, m≥3, with
a_i,a_{i+1} below b_i and no further strict comparisons, fails the test.
Every proper induced subposet has comparability graph a forest. In a
height-two forest any vertex (x,x) in (1) has either no incoming or
no outgoing arrows, since x is minimal or maximal. A cycle on strict
pairs would trace an alternating closed walk in the forest with no
immediate reversal. Indeed the inequality a_i≰b_{i+1} forces both
consecutive lower and consecutive upper endpoints to differ. Hence
the crowns are minimal obstructions of unbounded size.

The literature check on 2026-12-23 included the research statement,
the forward citations of the spread Hom formula, and the adjacent
[interval endomorphism](https://arxiv.org/abs/2609.15927v1) and
[spread-global dimension](https://arxiv.org/abs/2506.01828v2) papers.
No priority assessment is made.
