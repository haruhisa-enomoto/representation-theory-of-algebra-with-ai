# Completion at independent nodes and gentle cycles

Date: 2026-09-11T15:26:31+09:00
Agent: /root
Status: proved/agent; authoring-agent proof audit, not owner-checked

## Gluing at several nodes

Let B and C be finite-dimensional bound-quiver algebras over a field k.
Choose sets of vertices on the two sides and a bijection between them.
Each chosen vertex is a sink on one side and a source on the other;
these roles may vary from vertex to vertex. Require that no arrow joins
two chosen vertices on either side. Identify each matched pair, keep all
other vertices and arrows disjoint, and set every length-two path crossing
between the pieces at a shared vertex equal to zero. Denote the resulting
algebra by A and the set of shared vertices by V.

Then A is tau-tilting finite if and only if both B and C are. In this
finite case A has pairwise 2-simple minded completion if and only if both
pieces do. This holds over every field, without gentleness or
representation-finiteness assumptions. It strengthens the
[one-node theorem](2026-09-11-145411-pairwise-completion-at-separating-nodes.md).
The independent-set condition and the zero cross compositions are part
of the theorem; no assertion here removes either hypothesis.

We use right modules and compose paths in traversal order. Write S_v for
the shared simple at v. A signed brick X+ means X and X- means X[1].
Let Delta_D be the complex of completable signed brick sets for an algebra
D. Its facets are the 2-simple minded collections, and pairwise completion
means that Delta_D is flag.

### Torsion classes and facets

At each shared vertex in an A-representation, all incoming images lie
in the common kernel K of the outgoing maps. Split its vector space as
K plus a complement. Assign K to the side on which the vertex is a sink,
and the complement to the side on which it is a source. Since no arrows
join shared vertices, these choices are independent and split the whole
representation as a sum of representations from B and C. All relations
are respected, including the zero cross products.

Every indecomposable therefore belongs to one piece; the only common
indecomposables are the S_v. Inflation is fully faithful. Consequently
the bricks of A are the union of the two brick sets, with these simples
identified. The brick criterion gives the tau-tilting finiteness assertion.

Every cross-side morphism factors through a sum of shared simples: the
morphism equations force its components to kill incoming images and to
land in outgoing kernels. The torsion-pair argument of the one-node proof
then gives the order isomorphism

    tors A = {(T_B,T_C): S_v belongs to T_B iff it belongs to T_C,
                          for every v in V}.                       (1)

For completeness, the additive union of matching torsion classes is
Hom-orthogonal to the additive union of their torsion-free classes.
A nonzero factor to S_v makes S_v a quotient of a torsion object, so
matching membership makes the following factor to a torsion-free object
zero. Indecomposable decomposition and the local torsion pairs show that
each union is the full perpendicular of the other, proving (1).

Call the vector of shared-simple memberships the state of a torsion class.
A cover of torsion classes can change at most one coordinate of this
state: every newly included simple is a brick in the upper class
intersected with the right perpendicular of the lower class, and that
intersection has a unique brick label. A cover retaining its state changes
exactly one coordinate of (1), by a cover in that piece. A cover changing
the membership of S_v consists of an S_v-labelled cover on both sides.
Indeed all other membership coordinates are fixed throughout the interval;
an intermediate class on either side can be paired with the lower or upper
other coordinate according to its S_v-membership. This also proves the
converse assertions about covers. Nonshared cover labels are unchanged,
by the same cross-side Hom argument as above.

It follows that the facet at a matching pair is obtained as follows:

- retain every nonshared signed brick from either local facet;
- retain a shared signed simple precisely when it occurs in both facets.

In particular, restricting a global facet to the signed bricks of either
piece gives a subset of its local facet. This explicit rule will also
show that matching local completions give the desired global completion.

### Changing one membership without changing the others

We need a stronger form of the deletion lemma. Suppose S is a simple
projective at a sink of a tau-tilting finite algebra D. If S belongs to T,
the facet F at T contains S+. Every other underlying module in F is zero
at that vertex: use Hom(S,X)=X_v and semibrick-pair orthogonality.
Put D'=D/De_vD. Then the facet at the ambient torsion class

    T' = T intersect mod D'                                       (2)

contains F minus S+, and the membership of every other simple is unchanged.

Here is the additional identification needed for (2). Write the positive
part of F as {S} union P. The torsion class T is generated by S and P.
Erasing the sink component is an exact quotient functor E:mod D->mod D'.
It sends S to zero and fixes P. Applying E to quotient and extension
filtrations shows that T intersect mod D' is exactly the torsion class
of D' generated by P. Conversely this latter class lies in T, since
mod D' is closed under quotients and extensions in mod D.

By wide-embedding reflection of completion, Claim 30, F minus S+ is a
completable set of rank(D') objects in mod D', hence a full collection.
Its corresponding torsion class is the class generated by P, namely T'.
The torsion lattice of D' is a lower interval in tors D; its covers and
labels remain covers and labels in the ambient lattice. Thus its full
collection is contained in the ambient facet at T', proving the claim.
Every other simple is supported on D', so its membership is unchanged.

For a face omitting S+, choose a full completion and apply (2) if needed.
Thus membership of a sink simple can be changed from 1 to 0 while
retaining that face and all other simple memberships. The dual statement
for a simple injective at a source changes membership from 0 to 1 while
retaining a face omitting S-. Duality exchanges torsion and torsion-free
classes and complements simple membership, so it also retains every other
membership coordinate.

### Independent choices of boundary states

Suppose D has pairwise completion, and its chosen boundary vertices form
an independent set of sources and sinks. For a face Z, consider the states
of torsion classes whose facets contain Z. At a sink simple S, state 0
is possible exactly when S+ is absent from Z; state 1 is possible exactly
when Z union {S+} is a face. At a source simple, state 1 is possible exactly
when S- is absent, and state 0 exactly when Z union {S-} is a face.
The automatic appearance of S+ or S- and the preceding deletion lemma
prove these descriptions. Flagness shows that each one-coordinate domain
is the intersection of the domains for the individual vertices of Z.
The empty face has both states available in every coordinate.

The entire state domain is the Cartesian product of these marginal
domains. To prove this, choose any individually allowable state vector.
Adjoin S+ for each sink whose requested state is 1, and S- for each
source whose requested state is 0. Each adjoined vertex is compatible
with Z. The adjoined vertices are mutually compatible as well: the
vertex-deletion quotient on the boundary is semisimple, and its signed
simple sets complete there and hence over D by Claim 30. Flagness now
completes this augmented face. At the remaining boundary vertices use
(2), or its dual, to reach the requested states. Each step preserves the
face and all other memberships. This realizes the chosen vector.

Now let Z be a clique in Delta_A. Its projections Z_B and Z_C are cliques
in the local complexes, by the facet rule, and therefore are faces. At a
shared vertex their nonempty one-coordinate state domains cannot be
disjoint. Otherwise one side would force 0 and the other 1. Since each
domain is the intersection of its individual-vertex domains, one vertex
of each face already forces the respective conflicting state. They cannot
be the same global vertex, whose singleton has a completion. If distinct,
their assumed global pairwise completion would give a matching state by
the facet rule, again a contradiction.

Choose a common allowable state at every shared vertex. The Cartesian
product assertion supplies local completions in exactly these states.
Their matching pair in (1), with the facet rule, completes Z. Hence A
has pairwise completion. Conversely, each piece is a vertex-deletion
quotient of A: the independent-set condition ensures that the other
piece has no arrow left on the shared vertices after deleting its
nonshared vertices. Claim 30 transfers pairwise completion from A to
each piece. This proves the gluing theorem.

## All gentle algebras without oriented two-cycles

Let A be a tau-tilting finite gentle algebra over any field, with no
oriented two-cycles. Let G be its simple undirected quiver graph, deleting
loops. Then A has pairwise 2-simple minded completion if and only if:

1. Every vertex of G has degree at most two.
2. In each connected component with at least four vertices, every
   degree-two neighbour u of every looped degree-two vertex v is loopless,
   has exactly one incoming and one outgoing arrow, and their composition
   is zero.

This criterion has no rank bound. Components of at most three vertices
require no condition beyond the stated finiteness and gentleness.

There are no parallel arrows: deleting other vertices and loops would
otherwise give a Kronecker quotient, contrary to tau-tilting finiteness.
Claim 31 supplies the necessary degree bound. Thus each component is a
path, a cycle, or an isolated vertex. Paths are classified by the
[previous path theorem](2026-09-11-150412-pairwise-completion-for-gentle-paths-with-loops.md),
including its checked endpoint-loop base family and local obstructions.
The complete rank-four catalog, with isolated-vertex padding, handles
all components of rank at most three.

For a cycle of length at least five, a loop v and an offending neighbour
u lie in a four-consecutive-vertex path quotient in which both are
internal. The path obstruction and Claim 30 rule this out. For a cycle
of length four, all 17 presentations up to the catalog identifications
are covered by the saved rank-four certificate; the displayed condition
agrees with their completion outcomes. Field independence is Claim 31.
This proves necessity in every rank.

For sufficiency, a cycle without loops has pairwise completion by the
source's Nakayama-like theorem. In a cycle of length at least four with
a loop at v, its two neighbours u,w must be loopless zero nodes. They
are nonadjacent. Cut at both of them: one piece is the three-vertex path
u-v-w, the other is the path following the rest of the cycle from u to w.
Both are vertex-deletion quotients, hence tau-tilting finite gentle
algebras. Both obey the path criterion: the internal vertices of the
longer piece inherit the required conditions, and the short piece has
only three vertices. Each therefore has pairwise completion. At u and w
one piece is a sink and the other a source, and their cross compositions
are zero. The new gluing theorem proves pairwise completion for the cycle.
Finally, direct-product components have collections given by unions of
their collections, so the assertion follows componentwise.

## Finite verification and sources

The [verification manifest](../../../results/brick-conjectures/gentle-cycle-completion.md)
records the replay of the saved QPA module and Hom data. All eight
admissible two-node cuts satisfy the matching torsion and facet formulas.
All 13,917 applicable boundary-face checks satisfy the Cartesian product
and single-vertex intersection assertions. All 3,178 sink deletions agree
with the exact intersection (2). The displayed classification agrees with
all 127 rank-four presentations without two-cycles: 75 pass and 52 fail.
These finite checks support the audit; the preceding proof supplies the
arbitrary-rank assertions. No new algebra calculation was invoked.

The target is still Hanson–Igusa, *Pairwise Compatibility for 2-Simple
Minded Collections*, arXiv:1904.03166v5, source lines 1522–1528. Its theorem
at 1169–1170 supplies the loopless, two-cycle-free base. Definitions and
conventions are at 168 and 225–241. The exact torsion/brick/collection and
wide-embedding ingredients are those checked in Claims 30–31 and the
one-node proof; the endpoint-loop literature locators are preserved in
the path proof. No new literature-only resolution or pool question is
introduced. No exhaustive priority claim is made for the new arguments.

## Canonical implications

Strengthen Claim 37 to gluing at an independent set of nodes and Claim 38
to all tau-tilting finite gentle algebras without two-cycles. Their older
proof notes remain evidence for the subsumed cases. Allocation 50 remains
open for algebras with oriented two-cycles. The Auslander + ARS + recorded
brick campaign goal is active, with free pivots and every exclusion intact.
There is no new allocation or full resolution. All verification jobs have
finished; output is `data/brick-conjectures/gentle-cycle-completion.verification.json`.
