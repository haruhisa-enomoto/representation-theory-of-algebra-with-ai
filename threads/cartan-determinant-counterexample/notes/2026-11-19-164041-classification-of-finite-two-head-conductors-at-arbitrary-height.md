# Classification of finite two-head conductor algebras at arbitrary height

Date: 2026-11-19T16:40:41+09:00
Agent: /root/transport
Status: proved/agent, without independent audit or owner check.

Let A be the split two-vertex ordered monomial algebra over a field k.
Each nonempty arrow level has just one orientation, the orientations
alternate, and a composable word survives exactly when its levels
strictly increase. Arrow multiplicities can be arbitrary. Consecutive
levels with the same orientation can first be merged since arrows
between them cannot be directly composed and no intermediate level
has the opposite orientation. Write E=k e_1⊕k e_2 and J=rad A.
For every two-sided ideal I⊆J, with no hypotheses of monomiality or
homogeneity, put B=E+I. Then B has finite global dimension exactly
in the following cases:

1. I=J, so B=A;
2. I is supported in a single off-diagonal Peirce block, including I=0.

In the second case the radical is square zero, the arrow space has
only one direction, and the global dimension is at most one. In
particular every finite B has Cartan determinant one. The statement
includes hosts with just one orientation; in that case every I is
already in the second class.

## Proof

Use the exact transition graph in [the ordered-host transition calculation](2026-11-19-161549-path-ideal-transitions-for-arbitrary-conductors-in-ordered-hosts.md).
Its states are the restricted principal path ideals pA, indexed by
the last level of p and its endpoint. The initial rows are the right
modules e_i I, which are direct sums of states over A. A finite reachable
graph without a directed cycle has a sink as soon as one initial row
is nonzero. Assume first that both rows are nonzero. At a reachable
sink s take a path p ending at j in level s. Its B-syzygy is zero.
Its old projective cover is e_jA→pA given by left multiplication
by p. Formula (1) of [the proper-conductor cover formula](2026-11-19-154111-projective-covers-after-a-proper-radical-cut.md) implies

    e_j I ∩ ann_r(p) = 0,     and     pI = pJ.                     (1)

Indeed every redundant projective-cover contribution would supply a
nonzero root at its own vertex, so both redundancy multiplicities
vanish. The B-top of pA is then just its one-dimensional old top,
which gives the second equality.

Call outgoing arrows from j low if their level is ≤s and high
otherwise. A nonzero normal continuation of p starts high. Its kernel
on e_jJ is exactly the span of normal paths starting low. Suppose
both a low arrow a and a high arrow c exist. Their common source is
j, so they have the same orientation and an opposite arrow b occurs
in a level strictly between them. Hence abc is nonzero. The equality
pI=pJ gives z∈e_j I with pz=pc. Its coefficient on c is one, and its
other terms all start low. Since I is a left ideal as well, abz∈e_j I.
Its coefficient on abc is one: concatenation by the fixed ab cannot
identify c with another normal path. But abz starts with the low a,
so p(abz)=0. This contradicts the first part of (1).

If every outgoing arrow is low (including the case of no outgoing
arrows), p annihilates e_jJ and injectivity in (1) forces e_jI=0.
This contradicts the two nonzero roots. The only remaining case is
that every outgoing arrow is high. Here p is injective on all e_j J
and pI=pJ forces e_j I=e_j J.

In the two-head quiver any path of length at least two visits j as
a source before finishing. Its suffix beginning at that visit is in
e_j I=e_j J; consequently J²⊆I. The only possible deficit from J is
a subspace of tangent arrows going from the other vertex h to j.
If ν is its codimension inside the whole such tangent space, then

    det C_B = det C_A + ν C_A(j,h) = 1 + ν C_A(j,h).

The host's finite minimal resolutions follow from the strictly
decreasing chains of forbidden next arrows. Its grading by path
length gives determinant one. The full nonzero row e_jJ guarantees
C_A(j,h)>0. A finite B must have unimodular Cartan matrix, so the
display forces ν=0 and I=J.

Finally, if e_j I=0 at some vertex, the j-row of C_B is the j-th
unit row. Its determinant is 1+dim e_h I e_h. Finite global dimension
forces this positive integer to be one, leaving only the block e_h I e_j.
The converse for that block follows from its square zero and the
projectivity of the target simple. This proves the classification.
In every other case the reachable graph has an actual directed cycle;
a path module recurs as a summand of higher syzygies of some simple,
with period at most the number of arrow levels.

For pure vertex-subfield restrictions B'=K_1e_1⊕K_2e_2⊕I, where the
K_j have finite index in the split coefficient field k, first apply
the common-radical criterion to B'⊂E+I. Finite global dimension for
B' requires finite global dimension for E+I, hence I must again be
one of the two classes above. The single-block case is still hereditary.
For I=J one applies the positive-Ext graph criterion at the restricted
vertices of A. In every finite case the determinant is one.

## A cyclic version of the projective-sink step

More generally let the arrow levels follow successive edges of a
single oriented q-cycle, q≥2 (any positive level multiplicities).
Suppose every e_i I is nonzero. An acyclic finite transition graph
again gives (1) at a sink. If a low and a high arrow with source j
coexist, the intermediate levels contain the remaining q−1 arrows
of one full turn. Insert them after the low arrow and before the
high lift z. The resulting normal path has nonzero coefficient,
belongs to e_j I, and starts low. The same contradiction gives
e_j I=e_j J at some vertex. Consequently J^q⊆I. All paths of length
less than q between fixed endpoints have a single possible length.
As I contains all longer paths, I is homogeneous for path length on
every Peirce block. Hence finite global dimension implies determinant
one also in this case. The multi-head assertion here assumes every
root is nonzero.
