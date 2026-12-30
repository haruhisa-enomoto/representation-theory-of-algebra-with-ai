# Finite presilting type on residual trees with separated branches

Date: 2026-11-18T14:34:12+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Use the [residual graph on a compatible first-layer list](2026-11-18-142409-stable-brick-brauer-thrall-for-three-simples-and-radical-cube-zero.md)
of an ordinary sign orthant with semisimple cross radical. Assume every
integral vector of the orthant belongs to the original two-term fan.

**Theorem.** Each of the following components has only finitely many
indecomposable presilting lifts over all its multiplicities.

1. A tree admitting a root such that every effective comparison at a
   vertex compares two of its children. In particular this holds for
   any tree oriented toward a root, or away from a root.
2. A tree with no edge joining two vertices of degree at least three.
   Here the orientation and the effective comparisons are arbitrary.
3. A triangle with one pendant edge. More generally, on a cycle of
   length different from four with one pendant path, any effective
   comparison of the two cycle arrows at the vertex carrying the path
   gives finite type even for all lifts on that list.

Consequently a cube-zero, four-simple, E-finite counterexample needs
an unbounded compatible list of four objects whose residual graph
is K₄ or K₄ with one edge deleted.

## An operation at a vertex of degree two

If such a vertex v of a tree supports a nonzero comparison, dualize
to place its two arrows at a common source, A:V→W and C:V→Y with
the operation C↦C+uA. There is only one common neighbor of W,Y,
so this operation does not change any other arrow. Choose
V=ker A⊕I, with I mapped isomorphically onto im A, and remove
the values of C on I. Removing v disconnects the two branches of
the tree. Consequently this representative is the direct sum of
one ordinary quiver representation on each branch with v reattached.
Its v-space is I on one branch and ker A on the other. This is
already a direct sum of lifts. Each indecomposable therefore comes
from one of two proper induced subtrees, with zero multiplicities
on the excluded side. The same holds for presilting objects.

## Attaching several pieces at a new vertex

Take disjoint induced subtrees with distinguished attachment vertices
c_i. Join every c_i by one edge to a new vertex p. We may also
join p to a fresh leaf t whose space is an arbitrary vector space.
Assume the added edges occur in comparisons only at p. Suppose that
on each old piece there are only finitely many indecomposable
open-orbit objects, and for each of those objects its automorphisms
act by scalars on its c_i-space. The latter assertion includes the
zero space. Then the enlarged tree has only finitely many indecomposable
open-orbit objects. On each such object the action at p and, when
present, at t, is scalar.

To prove this, project the matrices onto the old pieces. Operations
at p leave that projection fixed, and every old change can be used
independently. A total open orbit therefore projects onto open
orbits of the pieces. For each piece choose the indecomposable types
in the resulting direct sum. There are finitely many lists. The
open orbit tangent cokernel is the cokernel of a commutator and splits
into blocks for the ordered pairs of summands. Thus every multiplicity
on a chosen list, including a single copy of any one type, has open
orbit on its piece. The linear stabilizer algebra has smooth unit
locus, justifying this tangent test in every characteristic.

For any such single type F on piece i, set dim p=1 and all the other
pieces and t equal to zero. The fibre over F is the vector space of
maps between k and F(c_i), in the direction of their edge. Only
scalars act at either end. All original sizes are covered and the
orbit of F is open, so dim F(c_i)≤1. This step also applies when the
root-space sizes on earlier pieces were allowed to be arbitrarily large.

Fix any multiplicities on the chosen lists. At each c_i the visible
types now give lines. The image of the automorphism group of the
piece on their sum is the incidence group of a poset of types,
with the usual multiplicity blocks. The vertex-space map on morphisms
used here takes the diagonal block at the original label c_i. This is
a functor: every composite through a distinct first-layer label back to
c_i is a radical endomorphism of a Schur object and hence zero.
Composing two nonzero maps between visible lines proves transitivity.
A nonzero composite in both directions between distinct types would
give a non-nilpotent radical endomorphism of an indecomposable.
Conversely every allowed multiplicity block lifts independently, and
invertible diagonal blocks give an invertible lift on the sum.

The available operations at p between distinct c_i,c_j with the
appropriate common orientation have arbitrary parameter matrices.
On the sums of visible types these include every elementary addition
between the indicated pair of constituent lines. Thus on each of
the two orientations at p the neighbor order has been enlarged by
replacing each c_i by its own incidence order, dualizing the order
for dual columns. Every type of a predecessor piece precedes every
type of a successor piece. The fresh leaf t has a single generator
type. Invisible old summands have zero added maps and split off.

The remaining problem is the [ordinary one-peak star problem](2026-11-18-142833-missing-null-root-directions-and-posets-at-branching-vertices.md).
Its form is weakly positive since every multiplicity on these lists
has an open orbit above its open base. It has finitely many indecomposables.
Its decompositions lift by realizing the allowed incidence bases
independently on the old summands. At nonzero p the resulting
indecomposable subspace representation is Schur by the one-peak
criterion, so its action at p is scalar. At t all redundant generator
vectors split off. For the remaining generators the column map from
t, or the dual column, injects into the corresponding flag modulo
the sum of its strict predecessor flags. The diagonal action at t
is therefore scalar as well. An isolated redundant simple satisfies
both scalar assertions. This proves the attachment result.

## Building the tree

Under the first condition, build upward toward the root. At each
step the edge joining a child to the new parent participates in
comparisons only at the parent. Use the preceding result with the
root of each completed child subtree as its attachment vertex.
Single vertices start the induction. Edges toward the root and away
from the root have opposite orientations at any non-root center
from the edges to its children in the two stated directed cases,
so the condition on comparisons is automatic there.

For the second condition, first cut at any effective degree-two
vertex as above and use induction on the resulting proper subtrees.
The absence of adjacent branching vertices is inherited. We may thus
assume no degree-two vertex has an effective comparison. For a path
ordinary Dynkin representations already suffice. Otherwise root at
a branching vertex. When constructing any other branching vertex b,
include its first neighbor t toward the root as the fresh leaf of
the construction. This t has degree two in the original tree and hence
no effective comparison. It is the attachment vertex of the completed
piece for the next step toward the root. All comparisons at b, including
those involving its rootward edge, have now been included. Consecutive
branching vertices at distance two use their single intervening vertex
as t for the lower branch. Any intervening path vertices left over
are added one at a time using the center assertion of the construction.
Pendant paths below a branching vertex are built in the same way.
The pieces are disjoint and cover the tree at the final root. This
proves the second assertion, including trees with arbitrarily many
branching vertices and arbitrarily long arms.

## A cycle with a pendant path

Write b for the cycle vertex carrying the path. An effective operation
between its two cycle arrows has a unique common neighbor if the cycle
has length three or at least five. It affects no arrow of the pendant
path. Use just this operation and the ordinary vertex bases. After
duality if necessary the cycle maps at b are A:V→W and C:V→Y, with
C↦C+uA. The path starting at b contributes one flag in V and finitely
many detached interval types. Indeed each ordinary interval meeting
the endpoint b is one-dimensional there. The intervals beginning at
b and ending at distinct positions are totally ordered by whether a
nonzero map acts on b: for two prefixes, the orientation of the edge
exiting the shorter one determines the unique direction. Transitivity
follows by composition at b. Thus the image of the path automorphisms
on V is the full parabolic for the resulting flag. Fixing the path is
equivalently fixing its interval multiplicities and that flag in V.

In V take K=ker A and choose a complement I adapted to the path flag.
Such a choice follows by extending a basis of K adapted to its
intersection flag to a basis of V adapted to the whole flag. Identify
I with im A⊆W. Remove C on I. What remains is K→Y, I↪W, the other
cycle edges along the path from W to Y, and a flag at each of K and I.
Independent changes preserving the two flags lift to V, and the shear
again removes any discrepancy on I. Encode the flags by chains of
subspace inclusions at the two ends. Together with the W-to-Y path
this is one ordinary Dynkin path of bounded length. Its decompositions
preserve the indicated injections and lift by V=K⊕I, reconstructing
the attached intervals from the flag. Thus even this subgroup gives
finite indecomposable type when the comparison is at b.

On a triangle with one pendant edge, coverage on the triangle forces
at least one effective comparison there by the multiplicity-one orbit
test. If the comparison is at the branching vertex the preceding
argument applies. If it is at a vertex of degree two, replace that
vertex by ker A and im A as in the [isolated-cycle reduction](2026-11-18-142445-reducing-cycles-in-the-residual-graph-of-a-projective-differential.md).
The retained edge between W and Y and the two new pendant arrows form
a path, with the original pendant edge attached to W or Y. Its graph is
Dynkin D₅. All its decompositions lift, which gives finite indecomposable
type here as well. The connected simple graphs on at most four vertices
are now exhausted except for the two graphs in the stated consequence.
The first-layer list bound by the number of simples is the hereditary
tilting-completion bound in the three-simple proof.
