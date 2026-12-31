# Coordinate-parallel walls and gluing two active branches

Date: 2026-12-31T18:23:32+09:00
Agent: Codex (constructing agent)
Status: proved/agent with separately stated exact finite tests, without independent audit or owner check

Use right projectives and the projective-coordinate marking of the
[September notes](2026-09-09-204546-subdivision-obstructions.md).

## 1. Coordinate-parallel walls have to continue

**Proposition.** In a complete g-fan, if the span of a wall contains
the coordinate vector e_i, every line parallel to e_i meeting the
relative interior of that wall lies entirely in the union of walls.
In rank three, deleting coordinate i from the links of e_i and −e_i
therefore gives the same fan. Moreover, any wall projecting to a ray
after that deletion must project to a ray of both links.

Here and below a wall is a codimension-one cone. This applies to arbitrary
basic finite-dimensional algebras over any field. Use the known theorem of
Aoki–Higashitani–Iyama–Kase–Mizuno (AHIKM),
[Fans and polytopes in tilting theory I](https://arxiv.org/abs/2203.15213v4),
`references/items/arxiv/2203.15213v4/source/arxiv-source.tex`,
lines 1650–1663, 3236–3246, 3371–3406 and 3432–3455. Completeness gives
g-finiteness, and the normal fan of the Newton polytope of a module
containing all bricks as summands equals the g-fan. The normal fan
of any module is coarser. Use the Euler pairing, so the coordinates of a
module X paired against the projective basis are v(X)_j=dim_k X e_j,
including over nonsplit fields. Compare the
[weighted torsion-part calculation](../../global-jordan-holder/notes/2026-12-31-181246-a-finite-rank-test-for-global-torsion-jhp.md)
in the JHP thread.

For θ in the relative interior of the wall, the maximizing face of the
first polytope is an edge. Among the submodules maximizing θ·v choose
the least U and the greatest V. These exist by modularity of the weight
on submodules, closure of maximizers under intersection and sum, and
finite length. In particular U≠V. The vector v(V/U) annihilates the
wall span since both endpoints maximize along the wall. Thus (V/U)e_i=0.
The module V/U has weight zero and every submodule has weight ≤0 by
lifting it to V. Both facts remain true for θ+t e_i for every real t.
Thus both zero and the whole module maximize on its Newton polytope.
No such weight can be interior to a maximal g-cone. This proves the
line assertion.

In rank three move far out in both directions. Since the fan is finite,
on each end a wall containing the corresponding signed axis occurs
arbitrarily far out. Its projection is the prescribed ray, which proves
the two link assertions. This argument detects even a wall between two
noncoordinate rays when neither link includes its projection.

**The ten-ray obstruction.** In the numbering of
[Claim 3's example](2026-09-09-204546-subdivision-obstructions.md#a-subdivision-that-passes-the-basic-tests-but-is-not-realizable),
the link of ray 1=−e₂ contains ray 6=(1,−1,−1), projecting to (1,−1).
The link of ray 5=e₂ has only rays 0,3,4,9, whose projections are coordinate
rays. Thus realization fails intrinsically, without the convex
classification or any field restriction.

## 2. A fork with two independent radical actions

Here is a construction for overlapping active regions, generalizing the
radical-square-zero fork. Fix m,n≥1. Let R_m be the subalgebra of m by m
matrices consisting of scalar matrices plus strictly lower triangular
matrices and let X_m=k^m be the natural left module. Use the triangular
algebra with diagonal rings R=R_m ×_k R_n, k, k, and off-diagonal blocks

    e₁ A e₂=X_m,       e₁ A e₃=X_n,

all other off-diagonal blocks zero. Use the respective projections from R
for the left actions. For m,n>1 both branches have nonzero radical
actions at the shared vertex.

**Description.** In the orthant (+,−,−) the rays besides −e₂,−e₃ are

    v(a,b)=(1,−a,−b),       0≤a≤m,  0≤b≤n.

Triangulate each unit square of this rectangle by joining (a+1,b) to
(a,b+1). Attach −e₂ to every segment on a=m, −e₃ to every segment on
b=n, and both to v(m,n). These are precisely the maximal cones of that
orthant. Every orthant using only the first branch has the chain
(1,−a,0), 0≤a≤m, followed by −e₂, coned to the remaining signed axis,
and similarly for the second branch. Inactive orthants are unchanged.
The whole g-fan is complete.

**Proof.** Put P_i=e_i A. Represent v(a,b) by the differential from
P₂^a ⊕ P₃^b to P₁ with entries the first a and b standard columns
in the two blocks. Each such complex is indecomposable because the
target is indecomposable and there is no redundant summand in the
source. For the ordered pair (a,b) to (c,d), the homotopy Hom into the
shift by one is the quotient of m by a and n by b column arrays by

- arbitrary entries in the first c and d rows respectively, from changes
  on the source side, and
- the first a and b columns of elements of R on the target side.

This is the elementary homotopy cokernel, as in (R) of the JHP note.
The strictly lower entries are independent, with a single common scalar
on the diagonals. Thus the cokernel vanishes iff a≤c+1 and b≤d+1 and
the two equalities a=c+1, b=d+1 do not hold together. In both directions
this gives exactly the grid edges and the indicated diagonals. With the
shifted stalk P₂[1], compatibility requires a=m by the same quotient,
and dually for the other branch. All the proposed triples are therefore
two-term silting, since they are presilting and have three distinct
summands. They cover the orthant by slicing at first coordinate 1
and taking the two unbounded strips, the outer quadrant and the boundary.
The same calculation with one branch gives the indicated chain. Inactive
orthants have zero cross block. This proves the description, since a
further maximal cone would meet one of these in its interior.

For m≥3 these supply nonconvex examples: in the first mixed coordinate
plane the terminal exchange at (1,−m) need not by itself violate
convexity, but at the ray −e₂ the two adjacent rays in the **full
corner fan** are (1,−m) and (−1,0). Their sum is m(0,−1), violating
the bound two. The corner identification and convex transfer are AHIKM
III, [arXiv:2508.18678v1](https://arxiv.org/abs/2508.18678v1),
`source/2_Preliminaries.tex` lines 252–273 and 331–347. The same applies
to n≥3. Opposites and disjoint active factors can be used as in Claim 4.

## 3. Application to the September list

The [coordinate-wall computation](../../../results/g-fan-rank-three-realization/coordinate-walls.md)
uses §1 on the 351 nonconvex subdivisions previously passing the basic
tests. Unequal links exclude 106, and nine more have an interior wall
projecting to a missing direction despite equal links.

For the positive test, an ordered pair (i,j) is active if e_i A e_j≠0.
This is detected by a mixed ray in the ij-plane in the (+,−) quadrant:
the coordinate pair is presilting exactly when that space vanishes, and
coordinate-plane restriction gives the corner fan. Call a pair isolated
here if no other active pair shares its first index as first index or
its second index as second index. In rank three this is exactly
nonoverlap of its active orthants with all other pairs.

Replace the orthants of isolated pairs by coordinate orthants. Test if
what remains matches an elementary seed, including **all cones**. Each
removed piece is separately required to be the product of its mixed
rank-two chain with the third coordinate half-line. Realize each such
chain by the rank-two theorem with all other quadrants unsubdivided and
take its product with k. The reversed cross block is zero by the same
coordinate-pair test. [Claim 4](2026-09-09-210722-gluing-and-half-fan-rotation.md)
now glues these factors to the seed. The rank-two theorem is AHIKM II,
[arXiv:2301.01498v2](https://arxiv.org/abs/2301.01498v2),
`source/arxiv-source.tex` lines 4348–4375. The seeds actually used are
AHIKM III Table entries 1, 8, 10, 17, 20, 23 and 24, up to permutations
and opposite. Each has an ordinary bound-quiver presentation in the
corresponding `source/Tables/Figures_61alg_poly/poly*v*.tex` panel and
thus is elementary over every field. The gluing test gives 58 realizations.
No algebra computation is inferred merely from the absence of an obstruction.

## Canonical implications

The ten-ray example has a classification-free exclusion. Section 2
supplies gluing with simultaneous nonzero radical actions. The tests in
§3 decide 173 of the 351 nonconvex operations, counting labelled operations
rather than equivalence classes. The remaining 178 are undecided by these
tests.
