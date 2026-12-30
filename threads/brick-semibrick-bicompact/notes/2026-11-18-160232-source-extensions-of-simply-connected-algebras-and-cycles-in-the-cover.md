# Source extensions of simply connected algebras and cycles in the cover

Date: 2026-11-18T16:02:32+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field. A is basic. A quiver source
has no incoming arrows, including loops. A simply connected algebra is
triangular and has trivial bound-quiver fundamental group for every
presentation. Use vertexwise duality for the statements about sinks.

## A single source over a simply connected base

If deleting a source s leaves an algebra B with simply connected
connected components, then every brick-infinite A has infinitely many
bricks of one ordinary dimension vector stable at one integral weight.
The extension module is arbitrary.

Indeed, a representation-infinite simply connected component of B has
a convex critical subcategory. Here critical means concealed of
Euclidean type. In particular it has a preprojective component and
has infinitely many stable bricks of one dimension vector at one
weight. These are the critical-subcategory criterion in
[Wang, section 2, proposition on the Tits form and section 3, lemma on critical algebras](https://arxiv.org/abs/1910.01937v4)
and [Mousavand–Paquette, Theorem C](https://arxiv.org/abs/2407.20877v2).
A full convex vertex subcategory is the quotient by the omitted
vertex idempotents. Inflation preserves submodules and stability
after extending the weight by zero. The same applies on passing
from B to A.

Otherwise B is representation-finite. Each simply connected finite-type
component is representation-directed, so every indecomposable module
has endomorphism ring k. See
[Assem–Brown, section 1](https://ibrahim-assem.espaceweb.usherbrooke.ca/publications/Strongly_simply_connected_Auslander_algebras.pdf).
For an indecomposable two-term presilting W the source cokernel is a
right-exact functor of H⁰(W). Its endomorphism action is scalar since
H⁰(W) is an indecomposable module or zero. The
[one-source scalar-action theorem](2026-11-18-155354-stable-brick-brauer-thrall-for-one-point-extensions-of-hereditary-algebras.md#finite-type-under-integral-coverage)
applies, in the projective convention there or its dual.

This also gives a criterion for adjoining any number of independent
sources to a base with simply connected components. Form the
bipartite multigraph on the sources and the connected base components,
with one edge for each indecomposable summand of the source radical
restricted to the base, counting multiplicity. Suppose deleting at
most one source in each connected component of the graph leaves a
forest. Add the forest sources successively. At each step the radical
summands of the new source lie in distinct connected components of
the current base, since a path already joining two of these summands'
components would close a cycle. Inflation over the sources added
earlier preserves indecomposability. The one-point-extension theorem
for a separated radical preserves simple connectedness. In its usual
connected statement it applies to each component with its single
summand, and the resulting bound quivers are joined only at the new
source. Their fundamental groups have free product at that vertex,
since parallel paths and their relations lie on one side. See
[Wang, section 2, lemma on a separated one-point extension](https://arxiv.org/abs/1910.01937v4).
The final source in each component is covered by the result just
proved, with its entire original radical.

## Several sources over an old forest

Suppose deleting a set S of sources leaves a bound quiver with
underlying undirected graph T a forest. Relations on the old
vertices are allowed. Use path order from a source to an old vertex.
If a space of paths from one vertex to another modulo relations has
dimension at least two, the two projective terms of multiplicity one
at these vertices have scalar changes of basis. Each orbit of a
nonzero map has dimension one, so the corresponding integral class
is missing. A is triangular, which gives scalar endomorphism rings
at both vertices. A missing vector gives the stable family by
[Mousavand–Paquette](https://arxiv.org/abs/2609.31417v2).
It therefore suffices to discuss schurian A, in which every such
space has dimension at most one.

For s in S, write M_s(b) for the path space from s to b, with maps
given by composition with old arrows. The old vertices where M_s
is a line, joined along the old arrows acting nontrivially, split
into connected subtrees I of T. Call these the pieces at s. Distinct
pieces at the same source have disjoint vertex sets. Within a piece
choose line bases successively along its tree so that each active
old arrow acts by 1. In particular parallel nonzero paths from s to
the same vertex belong to the same piece.

Form an undirected bipartite multigraph G with a vertex for each old
connected component and each s, and an edge for each piece from s to
the old component containing it. Parallel edges are retained. The
fundamental group of each connected component of A is the ordinary
fundamental group of the corresponding component of G.

To see this, for each b in one piece choose a nonzero path p_b from
s to b. For each active old arrow b→c, the walk consisting of p_b
and this arrow is homotopic to p_c. Their nonzero images are
proportional, so distinct such paths occur in a two-term minimal
relation. A single piece thus attaches s to the old tree by just
one walk class. More explicitly, the ordinary arrows from s in
this piece go to exactly its vertices with no incoming active old
arrow. Every such arrow is identified, up to walking in the old
tree, with a chosen representative attachment for the piece.
Distinct pieces have no relation between their attachments.
Indeed a minimal relation with several paths uses only nonzero
paths and they have the same endpoint. All paths from s in such a
relation therefore belong to one piece. Between old vertices the
forest admits at most one directed path. Contracting the old
forest in the walk presentation now gives G. This calculation
works for every presentation. As each irreducible arrow occupies
its whole corner and that corner has zero radical square, changing
arrow representatives only changes them by nonzero scalars after
aligning the primitive idempotents.

Consequently stable brick Brauer–Thrall II holds if deleting at
most one source vertex of G in each connected component makes G
a forest. Apply the preceding fundamental group calculation to the
remaining algebra, and then the single-source result. In particular
there can be arbitrarily many new sources and arbitrarily many
independent cycles through the distinguished source.

## Convex subcategories of the universal cover

For arbitrary G, integral coverage of A forces every finite
connected full convex subcategory of the universal bound-quiver
cover to be simply connected.

The cover can be constructed over the graph-theoretic universal
cover of G. Place a copy of each old tree at every lift of its
component, and for each lifted edge attach the arrows of its piece
at the lifted source, with the original path relations. The stars
of the quiver vertices map bijectively, and the parallel paths of
every nonmonomial minimal relation lift from either endpoint in
the same old copy and the same piece. This is a bound-quiver
covering. The walk calculation above applies to finite walks
there and gives trivial fundamental group, since the graph of
whole old copies and lifted sources is a tree.

Fix a finite full convex subcategory upstairs. Its retained old
components C are connected subtrees of whole old copies. The
intersection of a source piece with such a C is connected when
nonempty. Convexity retains every path between a retained source
and a retained old vertex. The same fundamental group calculation
therefore applies to the graph with an edge for every nonempty
intersection between a retained lifted source piece and C.

If this graph has a cycle, choose a shortest one. There are no
parallel edges since a lifted source attaches to a whole old copy
by at most one piece. Its sources are distinct. Collapse each C on
the cycle to its whole old copy. The resulting closed walk lies in
the tree of whole copies and lifted sources. Every edge of that
tree is crossed equally often in the two directions. Each lifted
source on the walk occurs just once, so both its adjacent C's lie
in the same whole old copy. All the C's of the cycle therefore lie
in a single copy D.

For a C on the cycle, its two neighboring sources have pieces
meeting C and respectively the preceding and following old
subtrees. Those other two subtrees are in one component of
D minus C. For a four-cycle they are the same subtree. In a
longer shortest cycle the complementary arc connects them using
old subtrees and source pieces disjoint from C, since a chord
would otherwise occur. A component of D minus C meets C across
a unique tree edge. Both neighboring pieces contain its endpoint
b_C in C. The vertices b_C are distinct even after projection to A.
Neighboring lifted sources at b_C project to different original
sources. Otherwise two distinct edges incident with D would give
different pieces of the same original source containing b_C.

In A kill the old vertices outside the union of the cycle's
retained C's, and then take the corner on the b_C's and the
distinct projected cycle sources. There are no maps between
different b_C's. Each specified source-to-b_C map survives the
quotient. In fact every nonzero path representing it lifts to the
unique piece at D for that original source and b_C. Its endpoints
belong to the upstairs convex subcategory, so every old vertex on
it lies in the same retained C as b_C. No factorization through
a killed vertex can span the nonzero line.

This corner is a bipartite path algebra. Its incidence graph
contains a cycle even if nonneighboring sources have been
identified. The projected walk has distinct b_C's, each with
two distinct incident sources, so it repeats no edge. At one
projective copy per vertex of a simple cycle, alternating signs
between sources and old vertices, there are at least as many
independent entries as vertices. Simultaneous scalar change acts
trivially. There is no open orbit, contradicting descent of
integral coverage to quotients and corners in Claim 44. Hence
the upstairs convex subcategory has a forest of attachments and
is simply connected. This argument locates the missing integral
vector downstairs without pushing down a brick from the cover.
