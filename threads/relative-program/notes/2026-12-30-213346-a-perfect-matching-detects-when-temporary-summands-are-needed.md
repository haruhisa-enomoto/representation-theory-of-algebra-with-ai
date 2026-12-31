# When can an arrow be subdivided without introducing any new summands?

Date: 2026-12-30T21:33:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Suppose we have an arrow A → B and m of the indecomposables
in A must be replaced. Is it possible to do this in exactly
m single exchanges? This is a different question from counting
the exact sequences attached to the arrow. The answer is a
test on a bipartite graph with m vertices on each side.

## 1. Make the graph from the displayed rows

Use the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
in an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Use full additive summand-closed families,
written as sets of indecomposable types. No finiteness condition
is placed on the component.

Write R = A ∩ B, D = A ∖ R, F = B ∖ R. For each y in F take
its row for the arrow

    y → a₀ → a₁,                 a₀,a₁ in A.

Connect x in D to y in F if some map x → a₁ does not lift
to a₀. Equivalently, for H = H(A,B) this means

    E_H(x,y) ≠ 0.

Indeed the row is an injective copresentation in H. The
extensions in this formula are those of H, which can be
a proper subspace of the ambient extensions. For modules
one can simply test whether

    dim Hom(x,y) − dim Hom(x,a₀) + dim Hom(x,a₁) > 0.

**Theorem.** This bipartite graph always has a perfect matching.
It has a unique perfect matching if and only if there is a
directed path from A to B of exactly m single exchanges. No
shorter path of single exchanges is possible. If the matching
is unique, it prescribes which indecomposable replaces which
one along every such shortest path. All possible orders of
these exchanges are the linear extensions of one partial order.

In particular a new summand y in F can enter at the first
exchange from A precisely when it has just one neighbour x in
D. That x must be the one removed. The full test is to delete
this pair and repeat. Any available choice is allowed. If the
procedure stops before the graph is empty, one cannot get from
A to B in m exchanges.

## 2. The intermediate families using only the two ends

Let L(A,B) denote the poset of size-n rigid families X in H,
where n = |A|, ordered by X ≤ Y when E_H(Y,X)=0.
Recall the [agreement on subintervals](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories)
and the [arrow criterion](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md#1-the-characterization).
In particular a size-n family X contained in A ∪ B belongs to
L(A,B) as soon as A → X, or as soon as X → B. Indeed its
members are already in H and either arrow implies rigidity
for the restricted extensions in H.

For S ⊆ F let N(S) ⊆ D be its set of neighbours. Then

    X(S) = (A ∖ N(S)) ∪ S

is rigid. The only possible nonzero extensions are from the
remaining injectives to the added projectives, and our choice
excludes these. The rigid bound |X(S)| ≤ n says exactly

    |N(S)| ≥ |S|.                                                (1)

Thus a perfect matching exists by the marriage theorem.
Alternatively, take a maximum matching. If a vertex on the F
side is missed, follow edges outside the matching to D and
matched edges back to F. One cannot reach an unmatched vertex
in D, since reversing along the path would increase the matching.
The reached vertices in F therefore violate (1).

**The families in L(A,B) contained in A ∪ B are exactly X(S)
for the subsets with equality in (1).** Indeed such a family
with added part S must avoid N(S), and the rigid bound forces
it to contain all the remaining summands. The order is inclusion
of S. One direction follows by the same extension test. For the
other, a projective of H present at X stays at every larger
family Y. It is compatible with Y by E_H(Y,X)=0 and projectivity,
so belongs to Y by the rigid bound. Dually a removed injective
cannot reappear in this interval.

Fix any perfect matching, writing xᵢ for the matched partner
of yᵢ. Impose the relations

    j ≼ i    when E_H(xⱼ,yᵢ) ≠ 0

and close under transitivity. Equality in (1) says exactly
that the indices in S form a lower set for ≼. Thus these
intermediate families form a **distributive lattice**. It is
the lattice of lower sets of the partial order obtained by
identifying i and j whenever both i ≼ j and j ≼ i.

Their joins and meets agree with those in the entire L(A,B),
even when we do not assume L(A,B) is a lattice. Indeed the
union and intersection of the lower sets give the two
candidates. Each candidate uses only summands in the union of
the two families being compared. Hence every common upper
bound lies above the union candidate by extension vanishing,
and dually for the intersection.

A cover in this smaller lattice exchanges all matched pairs
in one equivalence class at once. These classes of pairs are
independent of the matching in the following sense. Each step
between lower sets removes a specific set of old summands and
adds a specific set of new ones. Every matching pairs them
within that step since equality in (1) forces the matching
on any such lower set to take values in its neighbourhood and
to exhaust it.

## 3. Proof of the path assertion

A path of exactly m single exchanges must remove the m types
of D and insert the m types of F, each exactly once. It lies
in L(A,B), even when the ambient component contains cycles.
Indeed if the current family X is in that interval, the next
one uses only X ∪ B. Apply the first observation of §2 to the
arrow X → B. The next family lies in L(X,B) and we can repeat.

Consequently the desired paths are exactly the chains from
the empty set to the full set of indices adding one index at
a time. They exist just when all equivalence classes are
singletons. This is the same as uniqueness of the matching.
A directed cycle on distinct indices allows a cyclic permutation
of the matched partners along those edges. Conversely a second
matching induces a nonidentity permutation, and any of its
nontrivial cycles gives such a cycle of relations. The possible
orders when the matching is unique are precisely the linear
extensions, as stated. They are related by interchanging
consecutive incomparable indices, hence by squares. Indeed
the first desired index can be moved left across all those
preceding it in the other order. Continue with the remaining
indices.

Taking S to be a singleton proves the first-move rule.
Deleting a pair forced by a degree-one vertex gives a bijection
on perfect matchings by restriction. When the matching is unique
there is a minimal index in the partial order as long as any
indices remain, giving the next degree-one vertex. This proves
the deletion test in §1.

For a [simultaneous mutation](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md)
the rule takes a particularly simple form. Use the rows
yᵢ → rᵢ → xᵢ with rᵢ in R. By right approximation,

    E_H(xⱼ,yᵢ) ≅ (A/[R])(xⱼ,xᵢ).

Thus the pairing by these rows is always a matching. It is
unique precisely when the nonzero maps in this additive
quotient between different indecomposable types have no
directed cycle.

## 4. Three different integers in linear A₄

Take 1 → 2 → 3 → 4 with right modules over any field. Write ij
for the interval from i to j and i for a simple. Consider

    A = {2,12,13,14},           B = {3,34,24,14}.

Here m = 3. The minimal rows at the three new types, followed
by those at the three removed types, are

    3  → 13      → 12,         34 → 24      → 2,
    34 → 14      → 12,         34 → 14      → 12,
    24 → 2 ⊕ 14  → 12,         34 → 3 ⊕ 14  → 13.

There are five distinct rows. Here and below the maps are the
interval inclusions and projections, with a minus sign in the
second map on one component when necessary. For verification
use that Hom(ij,pq) has dimension one if p ≤ i ≤ q ≤ j and is
zero otherwise. Subtracting the middle Hom dimension from the
sum for the two end terms gives zero on applying Hom(−,a)
for every a in A and Hom(b,−) for every b in B. These are the
two arrow tests. Minimality on the listed side follows because
no identity summand can split off. Using §1 on the first column
now gives the matrix of dimensions

           3  34  24
     2     1   1   0
    12     1   1   1
    13     0   1   1

No column has just one nonzero entry. There is no way to
insert any of the three desired summands by the first mutation.

Four exchanges suffice. Keep 14 throughout and use

    {2,12,13} → {2,23,13} → {2,23,24} → {3,23,24} → {3,34,24}.

Their rows in order are

    23 → 2 ⊕ 13  → 12,         24 → 23 ⊕ 14 → 13,
     3 → 23      → 2,          34 → 3 ⊕ 24  → 23.

The same Hom rule checks the two tests at each step. All
four arrows lie between A and B in the reachability lattice,
since this category is [representation-directed](2026-12-30-211940-two-limits-on-the-order-in-components-without-closed-vertices.md#2-an-acyclic-component-can-fail-semidistributivity).
The temporary summand here is 23.

Thus the number of changed types, the minimum number of
exchanges and the number of distinct minimal rows are
respectively 3, 4 and 5. The last two quantities can also
occur in the other order. For the category of maps of
projectives over the radical-square-zero two-cycle the arrow
from injectives to projectives is a simultaneous mutation with
two rows. Its quotient on the two changing summands has maps
in both directions, so more than two exchanges are necessary.
A path exists by finite type. See [the realization by exact
categories](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md#5-every-representation-finite-algebra-occurs-in-this-way).

## Canonical implications

The rigid bound is a marriage inequality for the two lists
of changed summands. It identifies a distributive sublattice
on the original two families and yields an exact criterion for
paths using the minimum possible m exchanges. Even in directed
type the three counts attached to a single arrow can differ.
