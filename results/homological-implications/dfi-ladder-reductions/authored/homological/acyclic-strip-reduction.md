# Acyclic kernel graphs on the two-row strip: geometric reductions

Constructing author: `/root/homological_candidates`, 2026-09-27.
This is original proof development, not an independent audit of another
agent's argument. It concerns the fork-free integer frontier model only.
The transfer from every D_n boundary configuration remains a separate task.

## Model and previously constructed input

A vertex is `(k,s)`, with `k` an integer and `s` in Z/2. For source
`v=(k,s)`, a nonnegative lattice point `(a,b)` represents
`(k-a+b,s+b)`. The deck translation is `(a,b)->(a+2,b+2)`.
A selected set is a set of vertices; all its lattice lifts are selected.
The minimal selected points in the source's nonnegative quadrant form a
finite antichain (the frontier). Consecutive points `(a_i,b_i)`,
`(a_(i+1),b_(i+1))`, ordered by increasing first coordinate, contribute
kernel vertex represented by `(a_(i+1),b_i)`. Selected kernel vertices are
removed from the relative kernel graph K.

We assume enclosing fully selected columns. Then every source between the
columns has a closed finite quadrant diagram, and the frontier meets both
axes. The previous constructing proof of this frontier formula and its
relation to the integer recurrence is in `interior.md`.

An unselected vertex is called an image vertex when an edge of K ends
there. The empty-rectangle criterion in `interior.md` says that, after
normalizing an image vertex to `(0,0)`, there exist positive integers A,B
such that `(-A,0)` and `(0,-B)` are selected and the half-open rectangle
`[-A,0) x [-B,0)` contains no selected lift. Conversely this configuration
is an adjacent-frontier join for a suitable source.

## 1. The central join in an empty interval

Consider a maximal interval of empty columns between occupied columns
0 and d. The empty columns are 1,...,d-1. A boundary column is either
single (one row selected) or full (both rows selected).

Fix an interior source `(k,s)`. If the left boundary is single, with
selected row l, let e=(l-s mod 2), chosen in {0,1}, and put a=k+e.
If it is full, put e=0 and a=k. On the right, for a single boundary with
selected row r, put f=(r-s-d+k mod 2) in {0,1} and b=d-k+f.
For a full right boundary put f=0 and b=d-k.

Whenever a,b>=2, the frontier has two consecutive points whose join is
`(a,b)`. Here is why external selections cannot change this join. The
left boundary contributes `(a,e)`. Any selected lift coming from a
column strictly to its left has first coordinate at least k+1. If e=0,
`(k,0)` dominates all such points. If e=1, the only possible domination
of `(k+1,1)` by a point with no larger first coordinate replaces it by
`(k+1,0)`. Thus the frontier contains a distinguished left point with
first coordinate a and second coordinate at most 1; any further left
frontier point has larger first coordinate. The right-hand argument is
the coordinate transpose: its distinguished point has second coordinate
b and first coordinate at most 1; any further right frontier point has
larger second coordinate. Because a,b>=2 and all intervening columns are
empty, the distinguished right and left points are incomparable and
consecutive. Their join is `(a,b)`.

## 2. Two consecutive empty columns force a cycle

Assume d>=3. First suppose the right boundary is single, with row r,
and the left boundary is single with row l. Set c=(l-r mod 2) in {0,1}.
For every

    k in I = {1<=k<=d-1 : k=c mod 2},

use the source `(k,r)`. Its central-join coordinates are

    a=k+c,  b=d-k+(d-k mod 2).

They are both at least 2: when c=0, k is positive even; when c=1,
k+c>=2. The central join therefore supplies the edge

    (k,r) -> (F(k),r),
    F(k)=d-k+(d-c mod 2)-c.

The set I is nonempty for d>=3. Its least element is 2-c, and the formula
for F exchanges its least and greatest elements and reverses its order.
Consequently F is an involution of I. Every vertex in I lies on a directed
cycle of length 1 or 2. All these vertices are unselected.

If the left boundary is full and the right boundary is single, the same
proof uses c=0, with the even interior indices. If the right boundary is
full and the left is single, transpose the lattice coordinates. This
transposition preserves frontier joins and interchanges left and right
boundary types (in vertex coordinates it is `(k,s)->(-k,s+k mod 2)`,
followed if desired by translation).

If both boundaries are full, the frontier of `(k,s)` is precisely
`(0,d-k),(k,0)`. Its kernel is `(d-k,s+d-k)`. Two applications return to
column k and change the row by d mod 2, so four applications return to
the original vertex. In fact this final argument already applies for
d=2.

Thus, in any acyclic K, no two consecutive columns can be empty.

## 3. An isolated empty column with opposite single neighbors

If a single empty column has single selected neighbors in opposite rows,
normalize their columns to 0,2 and their rows to l,r. Then c=1 and source
`(1,r)` has central-join coordinates `(2,2)`. This is a self-edge, because
`(2,2)` is a deck translate of the source. Therefore this configuration
also cannot occur in an acyclic K. This argument is independent of all
selections outside these three columns.

## 4. Every image vertex has a unit-square empty rectangle

Let K be acyclic, let v be an image vertex, and choose its empty rectangle
with side lengths A,B as above.

If A>=3 and B>=2, the four absent lattice points

    (-2,-2), (-1,-1), (-3,-2), (-2,-1)

represent both rows of column 0 and both rows of column 1. This contradicts
Section 2. The transpose excludes A>=2,B>=3.

If A=B=2, the empty rectangle contains both rows of column 0, row 1 of
column 1, and row 0 of column -1. Section 2 forces the other row in each
neighboring column to be selected. Those neighboring single selections
are in opposite rows. Section 3 gives a cycle, again a contradiction.

It remains that A=1 or B=1. Suppose A=1. Replace the selected corner
`(0,-B)` by the nearest selected point on that negative axis. The smaller
rectangle remains empty, and every `(0,-j)` with 0<j<B is now unselected.
If B>=2, the points

    v=(0,0), (-1,-1), (-1,-2), (0,-1)

are unselected and represent both rows of columns 0 and -1. Section 2
excludes this. Hence B=1. The case B=1 is the coordinate transpose.

We have proved: every image vertex in an acyclic closed strip kernel
graph admits selected west and south unit neighbors, with the southwest
unit-square lift unselected.

## 5. Interface with the disjoint unit-square construction

The disjoint constructing author `/root/fresh_candidates` has supplied
the complete unit-square image lemma: under global acyclicity, an image
vertex with the unit-square configuration has kernel height at most 2.
Its proof is frozen at `../fresh/unit-square-image-height.md`, SHA256
`43e6bb171a4e9c90e0de65c88a745e4d8ace3995a696d927757a4abc6134accf`.
This file uses that authored ingredient without independently verifying
it, in accordance with the owner's direction.

Combining that authored lemma with Section 4 gives height at most 2 for
every image vertex. Every unselected vertex has height at most 3, since
all its unselected kernel successors are image vertices. This proves the closed-strip height bound using the two constructing
authors' arguments. It does not yet prove the D_n conjecture, whose fork
transfer remains separate.

## Diagnostic route, not proof inputs

Before this argument, exhaustive frontier calculations for words of
length at most 9 between full selected columns suggested the following
whole-word acyclicity criterion: no adjacent empty columns, matching-row
single neighbors around each internal empty column, except that the
entire word `.a.a....a.` (and its row dual) remains cyclic. Sections 1--4
prove only the parts they explicitly state, and do not use that finite
observation. The stronger complete language characterization is not
needed for the height bound.

## 6. Generalization to open frontiers and empty outgoing tails

The enclosed-strip convention in the initial model can be dropped. Let S
be any set of selected strip vertices, finite or infinite. At every source
use its minimal nonnegative selected lifts and their adjacent joins. This
frontier has at most four points by the previously established strip
frontier lemma; it may miss one or both axes. An empty or singleton
frontier has no joins. Define K by its unselected adjacent-join targets.
Suppose K is acyclic.

Let I be the integer convex hull of the occupied selected columns. Only
empty gaps inside I need to be excluded. Any two consecutive empty columns
inside I belong to a finite maximal empty interval with occupied endpoints,
so Section 2 produces a cycle. Hence no such pair occurs inside I. Infinite
empty rays outside I are permitted.

Every join vertex lies strictly between the columns of its two selected
frontier corners. Indeed, for consecutive frontier points `(a_1,b_1)`,
`(a_2,b_2)` with a_1<a_2 and b_1>b_2, their join is `(a_2,b_1)`. Relative
to that join, the two selected corners have columns `a_2-a_1>0` and
`b_2-b_1<0`. Thus every image vertex lies inside I, and the empty-rectangle
necessity holds even when the parent source's frontier is open.

All forbidden adjacent-empty pairs used in Section 4 lie between its two
selected rectangle corners, so are inside I. The A=B=2 reduction also
uses only columns between those corners. Consequently every image vertex
still has a unit-square empty rectangle.

The constructing author of the unit-square lemma has supplied the
corresponding open-frontier extension. After the two immediate cycles are
excluded, exactly one positive-axis unit neighbor is selected, say `(1,0)`.
If the positive vertical axis has no selected intercept, the frontier is
just `(1,0)`, so there is no kernel. If that intercept exists, the previous
argument applies; all its uses of the no-adjacent-empty obstruction are
between two selected columns, and its later horizontal intercept is
ensured by a full column derived within the proof. This is an authored
extension by `/root/fresh_candidates`, used without independent recheck.

We therefore have the following full combinatorial theorem.

**Strip height theorem.** For any selected subset of the bi-infinite
2-row strip, if its adjacent-frontier-join graph K is acyclic, then every
image vertex has height at most 2 and every vertex has height at most 3.
Here height means one plus the greatest number of edges in a directed
path starting at the vertex; a vertex with no successor has height 1.
In particular this definition may overestimate a module's projective
dimension when its actual approximation kernel is zero. The theorem
bounds the entire directed graph, including the possibility of infinite
paths, by the stated finite bound.

The theorem permits empty semi-infinite tails and fully infinite periodic
selected patterns. It is therefore an available ingredient for both
transparent-boundary and reflective-periodic unfoldings. Those transfers
are independently authored construction tasks and are not proved here.
