# Optional one-sided ordinary-source height lemma

Constructing author: `/root/homological_candidates`, 2026-09-27.
This is a disjoint geometric lemma. The lead's later ordinary-cap
realization supplies the stronger augmented-graph interface directly;
this lemma is retained as supporting construction, not as a substitute
for that interface or an independent check of it.

Let S be a selected strip pattern with rightmost occupied column h,
where a_h is selected and b_h is unselected. Use
`theta(a_i)=a_(i-1)+b_(i+1)` and its row dual. Assume its ordinary
adjacent-frontier-join graph is acyclic. Put v=b_(h+1).

If there is no selected b-row vertex to the left, the frontier of v is
singleton and its kernel is empty. Otherwise let j<h be the largest
index with b_j selected. The selected a_h has lift (2,1) relative to v;
b_j has lift (h+1-j,0). All other selected lifts are dominated by one
of these. If j=h-1 the latter dominates the former and there is no
unselected kernel. Otherwise the unique possible unselected kernel is

    kappa=a_(j+1).

The same formula with selected outputs discarded covers both cases.

Suppose kappa is unselected. Column j+1 is empty, since there is no
selected b-row vertex to its right. Since j+1<h, the adjacent-empty
obstruction in the acyclic selected hull forces a_(j+2) selected. If
a_j were unselected, the empty column j+1 would lie between the opposite
single selections b_j and a_(j+2), giving the isolated-gap self-loop.
Thus a_j is selected too.

Relative to kappa, selected a_j supplies the frontier point (1,0).
Every other possible frontier point must lie on the vertical axis.
Such a point, if it exists, is (0,b) for an even positive b, because all
selected vertices to the right of column j are in the a-row. Its join
with (1,0) is the a-row vertex in column j+b.

This join is selected. For b=2, otherwise it and column j+1 would be
adjacent empty columns. For b>=4, if the join column j+b were empty,
its preceding column j+b-1 would have to contain a selected a-vertex.
That vertex would be an earlier vertical intercept, at b-2, contrary to
the choice of b. If there is no vertical intercept, the frontier has
one point and there is no join.

Consequently kappa has no unselected ordinary kernel, and v has height
at most2. The argument allows a bi-infinite pattern to the left and an
empty outgoing tail to the right; it only uses the selected convex hull.

If an extra vertex D is assigned the unselected kernel of v, and arbitrary
extra edges into D are added to ordinary vertices, acyclicity still forces
D to have height at most2: either its kernel is empty, or it is kappa;
the only possible new successor of kappa is D itself, which would give
a 2-cycle. This last observation controls D only. It does not by itself
bound ordinary paths followed by a new D edge. The lead's separate cap
realization supplies that stronger global augmented-graph assertion.
