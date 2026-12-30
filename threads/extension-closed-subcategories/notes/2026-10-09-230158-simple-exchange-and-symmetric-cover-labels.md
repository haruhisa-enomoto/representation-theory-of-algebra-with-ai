# Simple exchange and an unavoidable pair of cover labels

Date: 2026-10-09T23:01:58+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
The separate implementation checks have only their stated finite scope.
Question: mutation-simple-update

## 1. Update only cuts incident to the added block

Let C⊊D be full additive, isomorphism-, summand- and extension-closed
subcategories of finite modules over an Artin algebra. Put

    K=ind D\ind C,       B=simp(C)∪K.

Here simp means the intrinsic simple objects of the inherited exact category,
up to isomorphism. Define R to consist of those X∈B for which there is a
short exact sequence

    0→U→X→V→0

with U,V nonzero indecomposables in D and at least one of U,V in K.
Then the exact update is

    simp(D)=B\R.                                             (1)

Indeed an old nonsimple remains nonsimple in D, using its original exact
decomposition. Claim 26 tests the remaining candidates B by binary cuts.
If such a cut had both endpoints in C, extension closure would put a new
middle X in C, a contradiction; if X is old-simple, it would contradict
its simplicity in C. Thus only cuts meeting K can remove a candidate.
Conversely every displayed cut makes its middle nonsimple in D. This proves
(1). In particular, the lost old simples are R∩simp(C), and the added
upper simples are K\R.

The cut table must describe **actual** sequences with middle exactly X.
The support implication table is not a substitute. Once the actual binary
cuts are indexed by their endpoints, only those incident to K are needed;
old nonsimples need no new test. In finite-type strings, claim 20 instead
allows direct arrow-cut tests on the candidate words B, again retaining
only cuts with at least one new piece. This also handles repeated arrows.

Thus support mutation is available from claim 28's AR implication graph,
while a general AR-only update of the entire simple family still encounters
the actual-cut problem recorded in binary-ar-simplicity. Equation (1) does
not silently resolve that problem or recognize a proposed simple family
without a known closed support.

## 2. Universally available simple label sets

Let m be the minimum ambient composition length of the objects in K.
The earlier
[cover note, section 3](2026-10-06-230434-simple-families-covers-and-lattice-obstructions.md#3-covers-and-what-a-mutation-must-change)
already proves that every new object of length m is intrinsically simple
in D. We use that existing lemma, rather than claiming it anew: a proper
exact decomposition would have shorter endpoints, both in C, forcing its
middle into C.

There is also a useful protection bound for the update. If an old simple
is lost, (1) gives a cut with a new endpoint of length at least m and
another nonzero endpoint. Therefore its length is strictly greater than m.
Every old intrinsic simple of length at most m survives.

For a cover C⋖D, define

    L(C,D)={X∈ind D\ind C : length X=m}.                      (2)

This is a canonical nonempty **set** of added upper intrinsic simples.
Every member generates D over C. Distinct upper covers at a fixed C have
disjoint added supports: a common new X would generate both. Thus their
label sets (2) are disjoint and distinguish the outgoing covers.

Combining (2) with claim 28 gives a label set for every upper cover from
AR data alone. In the normalized Hom matrix H, the length of X is
Σ_P H(P,X), summing over the indecomposable projective rows. These rows
give its ambient composition multiplicities. The procedure therefore needs
no actual-middle realization to find at least these intrinsic simples,
even though finding all upper simples remains harder.

This is a label attached to an already computed mutation block. It is not
claimed to recognize a cover directly from a proposed label and the old
simple family alone.

## 3. A symmetric D₄ cover over an algebraically closed field

Let k be algebraically closed and take the quiver with outer vertices
a,b,c and central vertex 0, with arrows a→0, b→0, c→0. Write S_a,S_b,S_c
for the outer simples and S₀ for the central simple. Let E_i be the thin
module on edge i→0, T_ij the thin module on the center and leaves i,j,
and T_abc the thin module on all four vertices. All included arrows in
these thin modules are identities. Let H have center k² and one-dimensional
outer spaces, with arrow images

    a↦(0,1),       b↦(1,1),       c↦(1,0).

Set

    C=add{S_b,S_c,E_b,E_c,T_bc},
    D=add(C∪{T_ab,T_ac,T_abc,H}).                             (3)

These are extension-closed. Intrinsically, C is the class with a-space
zero and with the combined b,c arrow surjective onto the center. D is
the class where the a-arrow is injective and the combined b,c arrow is
surjective. Injectivity and surjectivity of these maps are preserved in
short exact sequences by the vertexwise exact diagrams, and under summands.
The elementary classification in section 4 identifies these classes with
the displayed additive supports.

The following four sequences give a cycle through all added modules:

    0→T_ab→T_abc→S_c→0,
    0→E_c→T_bc⊕T_ac→T_abc→0,
    0→E_b→H→T_ac→0,
    0→H→T_bc⊕T_ab→S_b→0.                                   (4)

The first is the evident submodule. In the second, use diagonal maps at
c and at the center, then difference maps for the quotient; the quotient
has nonzero arrows from all three leaves and is T_abc. In the third,
E_b is the line (1,1) at the center of H and its b-space; the quotient
has nonzero a and c arrows and is T_ac. For the fourth, identify the
center of T_bc⊕T_ab with k². The injection is the identity there, the
evident inclusions at a,c, and z↦(z,z) at b. The quotient is S_b.
These descriptions verify exactness and work in every characteristic.

Adjoining T_ab forces T_abc; adjoining T_abc forces T_ac; adjoining T_ac
forces H; adjoining H forces T_ab, with all other endpoints or summands
in C. Thus every new indecomposable generates all of D over C. Since
there are no other added indecomposables, C⋖D.

The minimum new length is three, attained exactly by T_ab and T_ac.
They are intrinsic simples by the existing minimum-length lemma. T_abc
and H are nonsimple by (4). In C, the simples are S_b,S_c,E_b,E_c;
T_bc has the cut E_b,S_c. All four old simples have length at most two
and remain simple by the protection bound. Hence

    simp(D)\C = L(C,D) = {T_ab,T_ac}.                         (5)

The quiver automorphism interchanging b and c preserves both C and D
and exchanges T_ab,T_ac. Therefore there is no choice of one added upper
intrinsic simple at every cover that is equivariant under algebra
automorphisms. In particular a minimum-length rule cannot always be made
single-valued without an extra choice.

This does not exclude a single label of a different kind, or a module
label that is not an added intrinsic simple: T_abc and H, for example,
are fixed up to isomorphism under this symmetry. The asserted obstruction
concerns the natural added-simple label proposal.

## 4. Elementary completeness of the D₄ module list

For any representation of this inward quiver, split off the kernels of
the three arrow maps as outer simples, and split off the complement of
their images as central simples. The remaining representation is a triple
of subspaces U_a,U_b,U_c of the central space, spanning that space.

First split off the common triple intersection using any projection onto
it. Next split off each pairwise intersection using a projection whose
kernel contains the third subspace; this is possible after the triple
intersection is removed. Every such projection preserves all three
subspaces. Then split off a complement in each U_i to its intersection
with the sum of the other two; choose the projection to kill that sum.

What remains has pairwise disjoint U_i, each contained in the sum of
the other two. The center is U_a⊕U_c, and U_b is the graph of an
isomorphism between these two spaces. A basis decomposes it into copies
of H. The pieces already split off are the one-dimensional central
spaces with any specified subset of leaves present. Thus the complete
indecomposable list consists of the three outer simples, the eight thin
modules indexed by subsets of leaves (including S₀), and H: twelve
objects in total. Applying the two map conditions before (4) gives
exactly the supports in (3). This proves the witness in the main case
without extrapolating from finite-field data.

## Canonical implications

Record the incident-cut update as a consequence of claim 26 and attach
the universal shortest-simple label sets to claim 28. Strengthen claim 22
with the hereditary D₄ symmetry obstruction to equivariant single-simple
labels. Retire mutation-simple-update as answered with its explicit
actual-cut proviso. Open simple-input-mutation: the remaining issue is
recognizing and updating a cover from the old simple generators and
proposed new labels without first reconstructing the full support.

The [finite implementation report](../../../results/extension-closed-subcategories/cover-simple-exchange.md)
checks (1) and the label bounds on the preserved covers and supplies a
small F₂ verifier for the witness that motivated section 3. The symbolic
proof above supplies its algebraically closed-field scope.
