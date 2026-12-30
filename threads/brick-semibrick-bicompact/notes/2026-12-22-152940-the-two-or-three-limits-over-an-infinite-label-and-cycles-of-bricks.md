# The two or three limits over an infinite label and cycles of bricks

Date: 2026-12-22T15:29:40+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent for the criteria and consequences. Existence open.

Let A be E-finite over any field. Use the space X of
[all IE tests on bricks](2026-12-22-141934-the-compact-space-of-bricks-seen-by-image-and-extension-closed-subcategories.md), with its map to
pairs of torsion classes. Fix a maximal interval I=[u,s]
avoiding functorially finite points. Put W=s∩u^⊥, let S be
its simple list, and use the [lattice of occurrences](2026-12-22-152244-the-lattice-and-pair-filtrations-after-fixing-an-arbitrary-semibrick.md)
C=C(S) in tors A. Write x∈C for I itself.

Choose increasing functorially finite torsion classes a_i
with union u and decreasing functorially finite b_i with
intersection s, by [cofinal approximation](2026-12-22-031814-cofinal-completion-of-finite-simples-in-both-tilted-degrees.md).
In [a_i,b_i] take all occurrences of W, an interval C_i in
C about x. These are clopen by the compact and cocompact
endpoint tests. They shrink to x since inside I the only
occurrence of W is the whole interval. Hence they form a
neighborhood basis by compactness. Set

    E_i=b_i∩a_i^⊥∩{}^⊥W∩W^⊥.

These are the label categories for C_i. Call a brick
of E_i positive here if in u, negative if in s^⊥ and
mixed otherwise. These terms are about the side only.
No relative simplicity is required. On E_i the tests for
u and s agree, as do the tests for u^⊥ and s^⊥.

## A criterion at one label

Over (u,s) there are two maximal points I⁺ and I⁻ of ∂X.
There is at most one further point I⁰, with both s and u^⊥
false. The following conditions are equivalent.

1. I⁰ exists.
2. The element x is left modular in **none** of the C_i.
3. In every E_i there is a Hom-orthogonal pair of a positive
   brick P and a negative brick N such that

       Ext¹_{Filt(S,P,N)/W}(QN,QP) ≠ 0,                           (1)

   with Q the Serre quotient. Equivalently one can take a
   sequence with P→I⁺ and N→I⁻ in X.
4. For every i the directed graph on bricks of E_i with
   arrows given by nonzero maps between distinct bricks
   has a strongly connected component containing both
   a positive and a negative vertex.

When I⁰ exists, **all** mixed vertices in each E_i lie
in one component as in 4. This component contains an
infinite sequence of mixed bricks with nonzero Hom
in both directions between any two. It contains sequences
of all three types tending to their three respective
points, and each mixed vertex can be joined to any other
mixed vertex in at most two directed steps. Members of
the infinite sequence may be chosen as sections (2) of
the [splitting test](2026-12-22-152440-splitting-tested-in-two-simple-serre-quotients.md) for pairs as in (1).

Conversely if I⁰ is absent then in some E_i all vertices
are positive or negative. There are infinitely many
of both types, and no path from a positive to a negative
vertex. This is a separation of entire neighborhoods of
the label in the graph after imposing the tests E_i.

## Proof

The clopen tests E_i cut out precisely the fiber in their
intersection in X. Indeed a brick sequence escaping through
these tests has eventual Hom vanishing from u and to s^⊥.
Use ⋃ b_i^⊥=s^⊥ by continuity of perpendiculars, or test
each finite submodule type of a fixed target. Orthogonality
to W extends the vanishings to inputs from s and outputs
to u^⊥, by the decompositions s=u∗W and u^⊥=W∗s^⊥
with first term the subobject. The same implication holds
at any point passing all tests, by imposing the finitely
many tests for each decomposition. There is no such finite
brick. The pair interval of a boundary point passing the
tests therefore contains I, so is I by maximality and
[Claim 322](2026-12-22-141934-the-compact-space-of-bricks-seen-by-image-and-extension-closed-subcategories.md). Conversely the finite Hom tests
hold throughout the fiber, and each E_i is defined by
finitely many such tests, using functorial finiteness
and the finite list S.

Thus E_i form a neighborhood basis of the fiber, by
compactness. Taking one brick at each i gives lengths
tending to infinity, and within one type convergence to
the unique point of that type. This proves the equivalence
of 1 with occurrence of a mixed brick at every i. Now
use the [criterion in two-simple quotients](2026-12-22-152440-splitting-tested-in-two-simple-serre-quotients.md)
at the point x in C_i for 2 and 3. In the sequence
form of 3 take P,N in the two indicated sides and
orthogonal to W, so they eventually belong to each E_i.

For a fixed mixed brick B in E_i and any sequence of
mixed bricks M_j∈E_j, both Hom(B,M_j) and Hom(M_j,B)
are eventually nonzero by the two finite Hom tests on
the fiber. In fact by [the finite estimates](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md#finite-estimates)
their dimensions are bounded below by positive multiples
of dim M_j for all large j. This gives the distance assertion
and allows thinning to an infinite sequence as stated.
Choose M_j from (1) with nonzero maps P_j→M_j→N_j.
For fixed j the maps M_l→P_j and N_j→M_l exist for all
sufficiently large l by the same tests. Thus all three
vertices are in that component for j≥i. If there is no
mixed vertex, there is no edge from the positive to the
negative side by the torsion pair. This proves 4 and the
last assertion. Infinitude on each side follows also
from the sequences realizing I⁺ and I⁻.

## Comparable non-functorially finite points

Look in C at the subspace Z consisting of all maximal
intervals K avoiding functorially finite points with
W_K **equal** to W. If S has largest size among semibricks
with infinitely many orthogonal brick partners, this is
the entire non-functorially finite part of C. Indeed
[Claim 189](2026-12-22-032507-infinite-cores-and-maximal-intervals-after-fixing-a-semibrick.md#maximal-intervals-in-the-completion-lattice)
gives S⊆W_K at such an occurrence. A larger rank of W_K
would contradict the choice by [Claim 184](2026-12-22-030824-finite-hom-conditions-on-bricks-and-completion-of-semibricks.md).
Equality of ranks implies equality of wides by strict
rank increase. Thus the indicated intersection in C is
a single point.

If I⁰ is absent, x is comparable to **every** point of Z
sufficiently close to it. Indeed take C_i with no mixed
vertex. Its two outer tests are clopen, so it is a
neighborhood of x. Given K=[v,w] in Z∩C_i, the approximating
bricks for K⁺ eventually lie in E_i by the finite Hom tests
and W_K=W. If K is incomparable with I then v⊈s and u⊈w,
by the endpoint formulas with W fixed. Thus these bricks
eventually fail both s and u^⊥ by the signed table,
a contradiction.

Consequently the points of Z with just two limits lie
in a countable union of chains. Indeed C is second
countable. Group those points by a basic neighborhood
on which each is comparable to every point of Z. In
particular every antichain in Z has at most countably
many points with just two limits. None of these statements
assumes existence of an E-finite brick-infinite algebra.
