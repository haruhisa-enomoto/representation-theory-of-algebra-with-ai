# Simultaneous zero-node compatibility can fail

Date: 2026-09-11T18:29:30.913552+09:00
Agent: /root
Status: proved/agent over every field; QPA certificates over Q, F2 and F5

## Statement

Let A=kQ/J² for the quiver 1 ⇄ 0 ⇄ 2, over any field k. Its wide lattice
has rank three and 20 elements, and admits a symmetric Boolean decomposition.
For each leaf v=1,2 separately, a decomposition can be chosen so that both
quotient images from Claim 40 are unions of whole Boolean blocks. No
symmetric Boolean decomposition has this property for both leaves at once.
The same simultaneous obstruction persists for A times k^r, for every r≥0.

Here the images are those of wide(A/(arrows entering v)) and
wide(A/(arrows leaving v)), embedded by W ↦ Filt_A(W), as in
[Claim 40](../CLAIMS.md#40-wide-lattices-glue-at-zero-nodes).
The compatibility condition is an auxiliary induction requirement. It is
not Enomoto's conjecture, and its failure is not a new pool resolution.

## The nine indecomposables

Write S_i for the simples, E_ij for the length-two module on the arrow
i→j, X for the outward fork 1←0→2, and Y for the inward fork 1→0←2.
Their nonzero vertex spaces are k and their indicated arrow maps are 1.
Every other arrow acts by zero. The complete list is

    S_0, S_1, S_2, E_01, E_10, E_02, E_20, X, Y.

To see completeness over any field, choose vector-space complements to
the radical and socle at every vertex of a J²-zero representation. The
resulting separated representation is supported on the two disjoint
forks 1−←0+→2− and 1+→0−←2+. Each is of type A3. The elementary
classification of two maps with common source or common target gives
only the simple, edge and full-fork modules, with identity maps after
basis change. Identifying the duplicate simple descriptions leaves the
nine modules displayed above. In particular A is representation-finite
and tau-tilting finite, and all nine indecomposables are bricks.

This argument can also be read directly: split off the vertex spaces
between the radical and socle as simple summands, then split the remaining
space into the two fork representations. Simultaneous bases for the
kernels of two maps classify each fork. No algebraic-closure assumption
is involved.

## The incomparable pair forcing failure

Call a wide subcategory outward-only at a leaf if its simple semibrick
is annihilated by the arrow leaving that leaf but not by the arrow
entering it. This is exactly membership in one exclusive quotient image
in Claim 40. Consider the region outward-only at both leaves.

Its rank-one part consists of the single atom Filt(X). Its rank-two part
consists of the single wide category

    W = add(E_01 ⊕ E_02).

Here is a direct check. All simple bricks of a category in this region
belong to the outward-fork quotient, whose bricks are
S_0,S_1,S_2,E_01,E_02,X. A semibrick in this region must have a nonzero
entering map at each leaf. The brick X is Hom-nonorthogonal to every
other brick in this list: it surjects to S_0,E_01,E_02 and receives maps
from S_1,S_2. Hence its only semibrick is the singleton. Without X, the
only two-element semibrick covering both leaf arrows is {E_01,E_02}.
These two modules are Hom-orthogonal and have no extensions in either
direction. In any extension between them, the arrows entering both leaves are
surjective, since this holds in the two end terms. The zero-path relations
then force the arrows leaving the leaves to vanish. Thus every such
extension belongs to the hereditary outward-fork quotient, where the
Hom calculation and the Euler form give Ext¹=0 in both directions.
Thus its filtration category is the stated additive category W.

The atom Filt(X) is not below W. Indeed every module of W has dimension
vector (a+b,a,b), whereas X has dimension (1,1,1). These cannot agree.

A symmetric Boolean decomposition of a rank-three lattice consists of
one B3 spanning ranks 0–3 and B1 blocks spanning ranks 1–2. If it respects
both quotient splits, every block lies in a single membership region.
The B3 contains the zero category, which belongs to both images at each
leaf, so it cannot contain Filt(X). A B1 containing Filt(X) would have
to end at W, the only rank-two element in its region. The missing
comparability makes this impossible.

For A times k^r, wide categories form the product of wide A with B_r.
The region above becomes {Filt(X),W} times B_r, with no comparison
between its two components. Its unique rank-one element is
(Filt(X),0), and its unique rank-(r+2) element is (W,1). The first cannot
lie in the full B_(r+3), whose bottom has common membership. Its symmetric
block must therefore be B_(r+1), ending at the second element, which is
incomparable. This proves the asserted extension to every rank at least
three.

## Verification and search provenance

The [certificate manifest](../../../results/brick-conjectures/simultaneous-zero-node-obstruction.md)
records the nine modules, complete Hom table, 20 wide categories, the
incomparable pair, and positive decompositions for the full lattice and
for each leaf separately. QPA checks over Q, F2 and F5 agree. All Hom
equations between these thin representations are scalar equalities or
scalar zero equations, so their dimensions are field-independent. The
finite order and its positive certificates therefore work over every field.
The negative proof above does not depend on a SAT solver.

Discovery first tested simultaneous compatibility on the saved rank-four
gentle catalog. All 202 cases with a nontrivial loopless zero node passed
necessary region-rank conditions. The exact partition search stopped at
case 32: 20 earlier cases passed, then that case failed with the Serre
Boolean block. All six permissible full blocks failed on retry. Each of
its two node conditions passed separately. This larger scratch witness
was reduced to the three-vertex proof above and is not separately promoted.

The earlier D4–D5 example passed the single-node relative partition test:
a QF_FD diagnostic found a certificate in 22.3 seconds including encoding,
within its explicit 45-second limit. This positive scratch result concerns
one example and does not remove the simultaneous obstruction. All these
scratch jobs have finished; no computation is running.

## Canonical implications

Record the obstruction as Claim 41. Claim 40 remains correct, including
its conditional gluing assertion. Its compatibility hypothesis cannot be
maintained automatically across several node splits. A one-node-at-a-time
existence theorem is still open; the simultaneous failure alone does not
refute it. Allocation 54 remains open, with no new resolution counted.
The next attack returns to the already recorded configuration-space
question, allocation 53, under the same active free-choice goal.
