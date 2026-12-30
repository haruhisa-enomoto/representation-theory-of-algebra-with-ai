# Quotients of a doubled line and successive sign choices

Date: 2026-12-23T00:12:29+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check

Here are two sufficient conditions for symmetric Boolean decompositions
(SBDs) in the sense of [Claim 54](2026-12-22-233601-attaching-a-type-a-path-at-a-sink-or-source.md).
The first works with arbitrarily long nonzero paths. The second
uses radical square zero and permits cycles.

## 1. Keeping a directed path

Let G be the algebra on

    1 ↔ 2 ↔ ... ↔ n

with all immediate backtracks killed, over any field. Take any quotient
A of G in which the full directed path from n to 1 survives, or the
one from 1 to n. Then wide(A) has an SBD. In fact one decomposition for
the first direction works simultaneously for **all** such quotients.
If A and A' are two of them and A' is a further quotient of A,
the wides of A having at least one simple object not killed by the
kernel of A→A' also have an SBD at the original center.

By [Claim 52](2026-11-22-081901-gentle-an-o5-refutation-and-three-shadow.md),
G is representation-finite. Its indecomposables are the thin bricks
on intervals [a,b), where 1≤a<b≤n+1, choosing one direction for
each internal edge. Use identity maps in those directions. Any quotient
here preserves all vertices. Between each ordered pair of vertices
there is just one surviving path in G, including the trivial path
at an equal pair. Thus a kernel kills a list of paths. In the first
case it kills only rightward paths.

### Reading the permutations

We specify the convention giving the simple lists. Assign real heights
x_1,...,x_(n+1) up to simultaneous translation, and use weight

    θ_i = x_(i+1) − x_i.

Read the labels in decreasing order of the heights, assuming them
distinct. The semibrick of this chamber has one member [a,b) for
each adjacent descent b,a of the word. At each a<c<b use the arrow
c−1→c if c occurs before the descent, and c−1←c if c occurs after it.

Here are details verifying the rule. Use the identity quotient in
brick-semibrick-bicompact
[Claim 318](../../brick-semibrick-bicompact/notes/2026-12-22-140536-finite-quotients-and-their-faces-labelled-by-nested-semibricks.md)
and [Claim 319](../../brick-semibrick-bicompact/notes/2026-12-22-140719-one-indecomposable-lattice-polytope-per-brick-for-all-finite-torsion-quotients.md),
both proved/agent. Chambers of the normal fan correspond to torsion
classes, their lower labels biject with semibricks, and a weight
exposes the interval between the strict and weak quotient tests.
Its label list consists of the stable bricks. An edge labelled B
points from lower to higher class in a positive multiple of [B].

Away from the braid hyperplanes x_a=x_b there is no semistable
brick. At a point of just one such hyperplane the indicated thin
brick is stable. Indeed for a submodule with vertex indicators e_i,
the weight telescopes to

    sum_(a<c<b) (e_(c−1)−e_c)(x_c−x_a).

For rightward arrows the indicator difference is nonpositive and
x_c>x_a, and for leftward arrows it is nonnegative and x_c<x_a.
A proper nonzero submodule has at least one strict contribution.
The opposite choice at any cut would make a prefix or suffix
submodule have positive weight. This proves the rule on each wall,
and by closure the walls cover all the hyperplanes. Thus the chambers
are the permutation chambers. The higher chamber across this wall
has x_b>x_a, proving the descent convention.

### Restricting the Boolean pieces

Use Petersen's valley hopping
([arXiv:1108.5761v2](https://arxiv.org/abs/1108.5761v2),
arxiv-source.tex, lines 1862–1878). Put infinity at both ends.
Letters with both neighbors larger are valleys, those with both
neighbors smaller are peaks. The other letters are free. A free
letter j on an ascent moves to the left, across the maximal
consecutive block of smaller letters directly before it. Thus

    ... k l ... u j v ...    becomes    ... k j l ... u v ...

with k>j>l, all letters from l through u smaller than j, and v>j.
The operation on a free letter on a descent is the inverse.

For clarity, in the decreasing binary tree of the word (maximum
at the root, same rule on the parts before and after it), a free
letter has exactly one child. Its move exchanges its occupied and
empty child positions. Thus all free choices commute and give
Boolean pieces, with the occupied right positions counting the
free descents. If there are r peaks, there are r+1 valleys. A
piece has n−2r free letters and rank range r through n−r.

For finite k the indicated move replaces the brick [l,k) by
[l,j) and [j,k), with the old directions restricted on both.
Cutting the module at j gives these two as a submodule and
quotient in one order. All other descent bricks stay the same.
Indeed j moves only across letters smaller than itself, so it
cannot affect the interior choices of a descent inside that block.
No other descent straddles either boundary of the moved block.
For k infinite one simply adds [l,j), with every internal arrow
leftward. Consequently each upward move preserves annihilation of
all the bricks by the given kernel. The two operations give wide
inclusions by filtration. Conversely a free letter on a descent
occurs as an endpoint of a descent, and the same free letter on an
ascent occurs as no such endpoint. A filtration of a thin interval
by thin intervals forces a tiling of its support. This preserves
both extreme endpoints among those of the factors. Hence an
inclusion inside the piece can only increase the set of free
descents.

In the inverse move through finite k the restored brick has a
leftward arrow at j, since j is then after the descent k,l. Every
rightward path acting nontrivially on that brick already acts on
one of the two old bricks. The inverse move with infinite k only
deletes a brick. Thus the admissible lists form a union of entire
pieces. Alternatively, upward closure alone suffices by rank
symmetry of wide(A). The injection from rank i to rank n−i in
each Boolean piece restricts to the upward set when i<n/2. A
nonempty proper upward set in a piece has strict inequality at
the two extreme ranks of the piece. There can be none.

Inflation identifies the lists for A with exactly these lists
for G, preserving and reflecting order since filtrations of an
inflated module use only inflated modules. This proves the claim,
including the difference of two lists of pieces. Reversing the
vertex numbering treats the other direction.

## 2. Choosing signs successively

Work over C with a representation-finite radical-square-zero quiver
algebra. Assume every induced quiver obtained by choosing just one
copy of each vertex in the separated quiver is a union of paths. Use the notation and reduction to induced
paths of [Claim 55](2026-12-22-235013-two-marked-vertices-and-a-sign-choice.md).
At each stage choose a vertex still without a sign and a default sign
there, both as functions of the previously assigned signs only. If
a nonsimple member of the semibrick uses the vertex, assign its
required sign. Otherwise assign the default. Mark a vertex exactly
when the sign assigned differs from the default chosen at that step.

For each final sign choice σ the same product argument applies. One
recovers the order of assignment and the marks by replaying the rule
on σ. Hence the semibricks assigned there are precisely those on the
induced quiver H_σ using all the marked vertices in nonsimple members.
As before it suffices that each component has at most one mark of
each sign, for every σ.

In particular, erase loops and merge opposite arrows to form a simple
undirected graph. If each component of this graph has at most one
cycle then wide(A) has an SBD. This includes all doubled paths with
radical square zero. For a tree, process vertices from a root with
parents preceding children. At a child default to the sign opposite
its parent's assigned sign. Each surviving edge of H_σ has an
unmarked child. So only the first vertex of any connected piece
can be marked. A loop never survives and parallel arrows in a
single direction are excluded for distinct endpoints by
the induced path hypothesis.

On a cycle at least one edge has just one arrow, since otherwise
both copies of each of its vertices have degree at least two.
Following the alternating choices around the cycle gives a cycle
there (of twice the length for an odd cycle), impossible in finite
representation type. For the latter fact one can put one-dimensional
spaces along a separated cycle, with nonzero arrow maps there and
zero elsewhere. Inflating by direct sums at paired vertices gives
modules whose tops and radicals recover the separated representations.
The alternating ratio of the scalars around the cycle is invariant
under base changes and takes infinitely many values in fixed dimension.
Finite representation type precludes this. Set this edge aside
and root the remaining tree at one of its endpoints. At the root
default to the sign used by the set-aside arrow there. If that
arrow survives then the root component has no mark. Joining it
to another component leaves at most one mark, and restoring an
edge inside the root component adds none. This proves the assertion.

## Canonical implications

Record the compatible quotient decompositions and the successive
version of the sign criterion. The full positive campaign remains
open.
