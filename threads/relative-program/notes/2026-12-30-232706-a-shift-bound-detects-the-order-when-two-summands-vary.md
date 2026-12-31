# A shift bound detects the order when two summands vary

Date: 2026-12-30T23:27:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a test for the order in an acyclic component of
pairs in a triangulated category. Higher extensions can be
nonzero at the two objects and the component can be infinite.

## 1. The statement

Let C be an essentially small idempotent complete triangulated
category, Hom-finite over a commutative Artinian ring, with
bilinear extensions. Take a connected component of the
[hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
at size two. Families are full, replete, additive and closed
under summands. Write A for a vertex and also for the sum of
its two indecomposables. The thick subcategory K generated
by A is independent of A since the two sides of each arrow
generate each other by triangles. Write Ω for [−1].

**Theorem.** Suppose the component is acyclic. If for some A

    Hom(A,A[j]) = 0         for all sufficiently large positive j,   (1)

then the component is a lattice in the reachability order.
Every interval of an arrow is the local silting order of its
hereditary category. The covers are precisely the exchanges
of a single indecomposable.

More generally it suffices to have a proper full additive
summand-closed subcategory U of K which contains A and is
closed under extensions and [1]. The dual hypothesis with
[−1] works as well. In particular **if projection from the
lattice of lifts fails to be injective**, then every vertex
generates K by extensions, summands and positive shifts alone,
and also by extensions, summands and negative shifts alone.

Indeed (1) gives such a U by taking the objects z in K with
Hom(A,z[j])=0 for j>N for a sufficiently large N. This
excludes A[−N−1]. One can just as well use any cohomological
functor nonzero on some shift of A and zero on all sufficiently
high shifts of A, with the analogous definition of U.

We prove injectivity under the hypothesis on U. The
[lattice of lifts](2026-12-30-231705-a-lattice-of-lifts-without-finite-neighbourhoods.md) exists for pairs even
when the local orders are infinite. Recall that projection
is bijective on incoming and outgoing arrows at each point,
and the entire interval of a lifted arrow is the specified
local interval. A lift is a morphism from a fixed base in the
groupoid of fractions. Order means postcomposing with a directed
path. We write lower-case letters for lifts and upper-case
letters for their projections.

## 2. A height with at most one horizontal direction

Define an integer at each lift by

    h(a) = min {j in ℤ | A[j] belongs to U}.

The set is upward closed and nonempty. Indeed the union of
the shifts of U is thick and contains the chosen generator.
If the set were all of ℤ then U would contain all shifts
of a thick generator, hence be K. This proves existence of
the minimum. For any arrow a → b,

    h(a) ≤ h(b) ≤ h(a) + 1.                                         (2)

For the first inequality use the rows b₁ → b₀ → x at x in A.
For the second rotate the rows y → a₀ → a₁ at y in B to
a₀ → a₁ → y[1]. Here U is closed under cones by the two
closure properties. In particular h is order-preserving.

There cannot be two different outgoing single exchanges at
a with both targets at height h(a). Otherwise shift by h(a)
and work inside U. The two shifted types x,r now have triangles

    z → rᵖ → x,                 w → xᑫ → r

with all three terms in U by the exchange rule. The two
last maps are deflations in the inherited extriangulated
structure on U. Compose the deflations alternately, using
sums. Eventually the entries are zero by nilpotence of
the radical on the pair. The first term for a zero map
onto x contains Ωx as a summand, and dually in the same
calculation we get Ωr. Thus both belong to U, contradicting
minimality of the shift.

Consequently **two points above a of height h(a) must be
comparable**. Otherwise their meet has that same height.
Starting from the meet, paths to the two points can be
chosen to begin with single exchanges. The exchanges must
differ by the meet property, a contradiction. This use
of the first exchange requires no finite factorization of
an entire path.

## 3. Paths between rigid pairs

Call a pair rigid if Hom(A,A[1])=0. At a rigid lift a
there is a greatest outgoing neighbour σa projecting to ΩA.
In fact both summands can be replaced simultaneously through
zero by rigidity. The [simultaneous mutation](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#4-simultaneous-exchanges-without-a-greatest-outgoing-arrow)
is greatest because H(A,ΩA)=H⁺(A),
since every ΩA-map to a member of A vanishes. In particular

    h(σa) = h(a)+1.

Dually the least incoming neighbour at a rigid point is
its [1] shift, and these two operations on rigid lifts
are inverse. Indeed the extremal incoming arrow at ΩA
comes from A by the zero-middle rows, and the two lifts
agree by uniqueness. A point with two distinct outgoing
single exchanges is rigid by their simultaneous rows.
The same holds with two incoming exchanges.

For **any** rigid a ≤ b there is a path through rigid points
obtained by repeating

    a₀ = a,            aᵢ₊₁ = (σaᵢ) ∧ b,           until b.          (3)

Indeed the meet is above the first step of any nontrivial
path to b, since that step is at most σaᵢ. If the meet is
neither σaᵢ nor b, there are two different outgoing single
exchanges at the meet, as in §2. Thus the next point is
rigid in all cases. The procedure terminates. Given a path
of length l to b, after its first arrow the new point lies
on the remaining path up to the local subdivision relations,
in the sense of the prefix order. The suffix from the new
point therefore has a representative of length at most l−1.
Indeed the forward grid removes the prefix from the path of
length l−1 and its bottom side has that length including
identities. This is the [grid cancellation formula](2026-12-30-231705-a-lattice-of-lifts-without-finite-neighbourhoods.md#2-products-of-paths-and-the-two-grids).

For rigid neighbours a → c one has c → σa by the local
interval, so σa ≤ σc. Thus σ preserves order on rigid
points by (3), and it reflects order by the dual argument.
A rigid endpoint reached in l steps through rigid points
is consequently at most σˡ of the initial point.

## 4. Why two lifts cannot project to the same pair

Assume otherwise. There is a nonidentity automorphism g of
the lattice over the graph, given by prepending a loop.
It acts freely, preserves height and commutes with σ on
rigid points. For every a, the points a and ga must be
incomparable, since a strict comparison projects to a
nontrivial directed cycle. By the [branching observation](2026-12-30-232315-two-free-summands-and-the-triangulated-part-of-the-category.md#2-branching-above-and-below-every-vertex)
there is a rigid point a. The join of a and ga is rigid too,
since it has two incoming exchanges. By §3 the join is
bounded above by σᵈga for some d. Choose the least d≥0 with

    a ≤ b = σᵈga.

Then d>0. Also σa is not at most b, by order reflection
and minimality. Take the path (3) from a to b.

Every step aᵢ → aᵢ₊₁ is strictly short of σaᵢ since
σa ≤ σaᵢ and σa is not at most b. For each consecutive
pair of steps the two points

    σaᵢ,              aᵢ₊₂

are incomparable. Indeed one is not at most b and the other
is strictly above the meet of σaᵢ with b. Both are reached
by an arrow from aᵢ₊₁. If the step aᵢ → aᵢ₊₁ increases
height, (2) gives h(aᵢ₊₁)=h(σaᵢ). Therefore aᵢ₊₁ → aᵢ₊₂
also increases height by the comparability conclusion of §2.

It follows that all steps of height zero come first and all
steps increasing height come last. There are exactly d steps
of the latter kind. Let v be the point just before them.
Then

    a ≤ v,         h(v)=h(a),          σᵈga = b ≤ σᵈv.

Order reflection gives ga ≤ v. But then v and gv are both
above ga and of its height. They must be comparable by §2,
contradicting acyclicity and freeness. This proves the theorem.

## 5. Consequences in extriangulated and exact categories

In the induced graph with a fixed finite family F and two
free places, take the [relative quotient and its triangulated
part](2026-12-30-232315-two-free-summands-and-the-triangulated-part-of-the-category.md). Unless every vertex belongs to this
part, the lattice of lifts already projects isomorphically
in an acyclic component. Otherwise apply the theorem there.
In particular a possible detour losing just one common type
requires nonvanishing in arbitrarily high positive degrees
at every pair in this triangulated category.

In an exact category put Γ=End(f) for the basic sum f of F
when F is nonempty. For the two variable objects X take
M=C(f,X), with X also denoting their sum. In the exceptional
case of the preceding paragraph the groups in (1) are
Extʲ_Γ(M,M) for j>0. Indeed the [complete resolutions](2026-12-30-232315-two-free-summands-and-the-triangulated-part-of-the-category.md#4-the-exact-case)
identify these first extensions and the successive syzygies.
Apply dimension shifting and Hom(Ωʲ⁻¹X,X[1])=Hom(X,X[j])
in the quotient. Thus eventual vanishing for even one such
module pair rules out the obstruction. For F empty the exact
case is immediate since only zero admits a deflation from zero.

## Canonical implications

In an acyclic component with two free places, eventual vanishing
of positive self-extensions in the triangulated part suffices
for the full lattice and cover theorem. More generally a proper
subcategory closed under extensions, summands and positive
shifts and containing a vertex suffices. The proof works
without any finiteness assumption on the arrow intervals.
