Date: 2026-12-31T22:08:01+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent over every field. No independent audit or owner check.

# The Boolean Coxeter converse on eight atoms

**Theorem.** If a bounded poset with Boolean MacNeille completion
on eight atoms satisfies the Coxeter condition then its incidence
algebra is Auslander regular over every field.

Write \(P\subseteq 2^V\), \(|V|=8\), and use
[Claim 8](../CLAIMS.md) with its notation
\[
 m(X)=\mu_P(\varnothing,X),\quad
 \epsilon=m(V),\quad F(X)=\sum_{T\subseteq X}m(T),\quad
 r(X)=(-1)^{|X|}m(X)=\sum_{T\subseteq X}b(T)
\]
with \(m\) zero outside \(P\). Assume the Coxeter condition and
exclude the whole Boolean lattice. In particular complementation
preserves \(P\), \(m(\bar X)=\epsilon m(X)\), and \(F\) vanishes
on nonempty intersections of two members of \(P\). The family of
free subsets, those with all their subsets present in \(P\), is
a simplicial complex \(\mathcal K\). It cannot cover \(V\) by two
faces, by the support restriction in Claim 8. Each nonfree present
subset contains two disjoint minimal missing sets. In particular all
present pairs and triples are free. The graph \(G\) has the missing
pairs as edges.

For a present four-set \(Y\), each three-subset has \(F=0\) by
intersecting with a co-singleton. Thus it has either two present
pairs and is absent or three present pairs and is present. The
missing pairs inside \(Y\) form a matching. One missing pair gives
\(m(Y)=-(1-4+5-2)=0\), impossible. Therefore \(Y\) is free with
\(m(Y)=1\), or has two disjoint missing pairs with \(m(Y)=-1\).

Write \(A,B\) for the numbers of present pairs and triples and
\(C=\sum_{|Y|=4}m(Y)\). Summing first on \(V\), then over the
28 sets \(V\setminus\{i,j\}\), gives
\[
 C=(1+\epsilon)(7-A+B),\qquad
 -140+(15+\epsilon)A-(10+3\epsilon)B+6C=0 .
 \tag{1}
\]
We treat the signs separately.

## Negative sign

Let \(\epsilon=-1\). Complementary present four-sets have opposite
types. Every present set of size at least five has free complement.
Consequently
\[
 P=\mathcal K\sqcup\overline{\mathcal K},\qquad B=2A-20 .
\]
Use the [deleted join criterion](2026-12-31-220617-deleted-joins-in-the-boolean-coxeter-converse.md)
with \(s=1\) and its functions \(a,g\). In particular
\[
          a(V\setminus(X\cup Y))=g(X\cup Y)
                   \qquad (X,Y\in\mathcal K).
 \tag{2}
\]
Put \(u=a(V)/2\). Taking \(X=Y=\{i\}\) in (2) gives \(g(i)=u\),
so \(u\) is integral.

### Degree constraints

Let \(M=28-A\) be the number of edges of \(G\), \(t\) its number
of triangles, \(\delta_i\) its vertex degrees, and \(t^0_{ij}\)
the number of triangles disjoint from \(\{i,j\}\). Then
\[
 M=6+\tfrac12ut,\qquad
 \delta_i+\delta_j=4+\tfrac12u t^0_{ij}\quad(ij\in G).
 \tag{3}
\]

To verify these identities, \(b(T)=(-1)^{|T|}F(T)\) vanishes for
\(|T|\ge6\) and for five-sets whose complement is not a triangle
of \(G\), since those complements are unions of two free sets.
For a triangle \(L\) of \(G\), the five-set \(\bar L\) contains
no complementary face of \(\mathcal K\). Thus
\[
 b(\bar L)=-a(\bar L)=-a(V)+\sum_{i\in L}g(i)=u,
\]
as no face contains two vertices of \(L\). Comparing coefficients
in \(r(\bar X)=-r(X)\) gives, for every even-sized \(T\),
\[
                2b(T)=-\sum_{U\supsetneq T}b(U).
\]
In particular the sum of the degree-four coefficients is
\(-5ut/2\). For a fixed pair \(ij\) the sum of degree-four
coefficients containing it is \(-3ut^0_{ij}/2\), so
\[
              \sum_{k\ne i,j} b(ijk)
               =2\,{\bf1}_{ij\in G}+\tfrac12u t^0_{ij}.
 \tag{4}
\]
For \(ij\in G\) the left side is \(\delta_i+\delta_j-2\), since
on a missing triple \(b\) equals the number of missing pairs minus
one. This gives the edge identity. For the sum \(\beta\) of the
degree-three coefficients, summing (4) gives
\(3\beta=2M+5ut\). Also
\(-1=r(V)=1-M+\beta-3ut/2\), giving (3).

### If there is a triangle

Fix a triangle \(L\) of \(G\), and put \(E=V\setminus L\).
We show every facet \(Y\) of \(\mathcal K[E]\) can be extended
by each \(i\in L\).

First, either all three extensions exist or none does.
Otherwise choose \(i\in L\) such that exactly one of the other two
vertices extends \(Y\). Choose \(X\subseteq E\setminus Y\) maximal
with \(X\cup\{i\}\) free. In the deleted join the face
\((X\cup\{i\},Y)\) now has precisely one possible one-vertex
extension. Its signed coface sum is zero, contradicting (1) of the
deleted join criterion.

If none extends \(Y\), it is a facet of \(\mathcal K\) itself.
The link of \((Y,\varnothing)\) in the deleted join is then
\(\mathcal K[V\setminus Y]\). Write \(f=|Y|\), \(N=8-f\).
All facets of this link have cardinality of parity \(N\) by the
signed coface identity. They have size at most \(N-2\), since
\(L\) is independent in its one-skeleton. All \(N\) vertices occur.

If \(f=1\), then \(g(i)=-1\) for the lone vertex \(i\in Y\)
and \(\delta_i=7\), contradicting (3) with \(u=-1\).
For \(N=3\) a discrete complex on three vertices has the wrong
alternating sum. For \(N=4\) the link is a graph with all degrees
two by the signed coface identity, impossible with an independent
triple. For \(N=5\) any three-element facet uses one vertex of
\(L\) and both remaining vertices. Its edge formed by that vertex
of \(L\) and one of the remaining vertices would have a unique
extension, impossible. A discrete complex on five vertices also
has the wrong alternating sum. The case \(N=6\) likewise excludes
a four-element facet, by deleting one vertex outside \(L\) from
it. Thus the graph is again two-regular, now with an independent
triple. It must be a six-cycle, with \(L\) alternating around it.

In this last case \(f=2\), and no free four-set is possible. Such a
set could use at most two vertices of the six-cycle by the link
description, and would contain the facet \(Y\). Hence
\[
        u=(1-8+A-B)/2=(M-15)/2 .
\]
All vertices outside \(Y\) have missing degree at least three, so
(3) forces \(u>0\). Since \(B=2A-20\ge0\) gives \(M\le18\),
integrality forces \(M=17,u=1\). Equation (3) now requires 22
triangles of \(G\). The complement of a six-cycle has two triangles
and nine edges. Each vertex in \(Y\) adds at most nine triangles
and they are nonadjacent in \(G\), a contradiction. This proves the
extension assertion.

It follows that \(\mathcal K\) is the join of the discrete triple
on \(L\) with \(\mathcal K_0=\mathcal K[E]\). The latter cannot
cover \(E\) by two faces, since otherwise the complement of an
edge in \(L\) is the union of two free sets, impossible by Claim 8.
Equation (2) holds on \(\mathcal K_0\) with \(V\) replaced by \(E\),
since both sides acquire the same factor \(1-3=-2\) on adjoining
the discrete triple.

For a present pair \(ij\) on \(E\) there are no free four-sets on
\(E\), and (2) says that the number of free triples on \(E\)
containing \(ij\) equals the number of missing pairs in
\(E\setminus\{i,j\}\). Indeed the two sides are one minus these
counts, with the possible free complementary triple excluded by
noncovering. The complements of the free triples are missing pairs,
so every missing pair in that three-set has free complement. For
any missing pair \(ab\) on \(E\), (2) at its two singletons gives
\(a(E\setminus\{a,b\})=0\). Thus its complementary triple is free
or contains exactly two present pairs. In either case one such
present pair \(ij\) exists, so the preceding argument makes the
complement of \(ab\) free. Conversely the complement of a free
pair is missing. Including the singletons and bounds,
\(\mathcal K_0\) contains exactly one of each complementary pair.
This gives the two-block construction of Claim 5.

### If there is no triangle

Equations (3) give six edges, with endpoint degrees summing to four.
Thus \(G\) consists of two three-leaf stars or a six-cycle, allowing
isolated vertices. The polynomial \(r\) has degree at most three,
so every minimal missing set has size at most three by Claim 8.
For a present pair, (4) says that the number of minimal missing
triples through it equals the number of its common neighbors in
\(G\). Indeed the other nonzero summands in (4) are precisely
the triples with two missing pairs.

For a six-cycle the only possible minimal missing triples are its
two alternating triples, since their three pairs must each have
a common neighbor. Deleting the endpoints of an edge removes both
and leaves a path and isolated vertices. Its bipartition covers
the complement of the edge by two free sets, impossible. For the
two stars the only possible minimal missing triples are the leaf
triples of the separate stars, and both are forced by the pair
counts. Within either star the minimal missing sets intersect.
Claim 8 applies, completing the negative sign.

## Positive sign

Let \(\epsilon=1\). Every present four-set must have two disjoint
missing pairs. Otherwise it and its complement are both free.
Let \(D=-C\) count the present four-sets, and \(D_{ij}\) those
through \(ij\). By (1),
\[
                   B=4A-56,\qquad D=98-6A.
\]
Thus \(14\le A\le16\). Write \(d_i,b_i\) for the numbers of
present pairs and triples through \(i\), and \(e_{ij},t_{ij}\) for
the present-pair indicator and number of present triples through
\(ij\). Counting on \(V\setminus\{i,j\}\) gives
\[
 0=-5+A-B-d_i-d_j+b_i+b_j+2e_{ij}-2t_{ij}-D_{ij}.
\]
Here complementation identifies the four-sets avoiding \(ij\)
with the four-sets containing it. Sum over \(j\ne i\), using
\(\sum_j D_{ij}=3D/2\), then substitute back to obtain
\[
 b_i=2d_i+A-21,\qquad
 D_{ij}=9-A+d_i+d_j+2e_{ij}-2t_{ij}.                        \tag{5}
\]

The case \(A=14\) gives \(B=0\) and \(2d_i=7\), impossible.
For \(A=16\) we have \(D=2\), a single partition into two
four-sets. Across this partition (5) forces opposite degree
parities. In each block the missing pairs have degree sum eight
and every vertex has degree at least three by (5). Thus one block
has all degrees four, the other has degrees three and five in
each missing pair. A degree-five vertex must be adjacent in the
present graph to all four vertices of the other block, since a
missing cross-pair has degree sum seven. Together with two
neighbors in its own block this is impossible.

### The four partitions

So \(A=15,B=4,D=8\). Write \(q_i=d_i-3\), so \(b_i=2q_i\)
and \(\sum_i q_i=6\). There are four partitions into complementary
present four-sets. Their blocks induce four-cycles in the present
graph. The number of partitions putting \(i,j\) together is
\[
                    D_{ij}=q_i+q_j+2e_{ij}-2t_{ij}.
 \tag{6}
\]
Each \(q_i\) is zero, one or two. Two vertices with \(q_i=2\)
would occur in all four triples, forcing their third vertices
to occur just once, impossible.

Suppose first there is no vertex with \(q_i=2\). The six vertices
with \(q_i=1\) define the edges of a cubic multigraph on the four
triples, each edge joining the two triples containing its vertex.
There are no loops or triple edges. If it is simple, every such
vertex has four distinct neighbors already forced by its two triples.
This leaves no way for the two vertices of \(q_i=0\) to have degree
three. Otherwise there are two disjoint doubled edges and two
single edges between their ends, by cubicity. The two vertices
representing single edges already have four neighbors. Each of the
four vertices representing doubled edges has three forced neighbors.
The two vertices \(h,k\) of \(q_i=0\) must therefore be adjacent
and use exactly these four remaining neighbor slots. In particular
there are no present pairs between the two doubled groups.
By (6) the two vertices of each doubled group always lie in
opposite blocks, since their pair occurs in two triples. But
\(D_{hk}=2\), so some block contains \(h,k\) and one vertex
from each doubled group. A four-cycle with \(h,k\) adjacent
requires the other two adjacent too, impossible.

There is consequently a common vertex \(c\) of all four triples.
Deleting it gives a simple graph with four edges and every
nonzero degree two, so a four-cycle on a set \(Q\). The other
vertices \(x,y,z\) have \(q_i=0\). Exactly one of them, say \(x\),
is adjacent to \(c\) in the present graph. By (6), \(c,x\) are
always together and each vertex of \(Q\) occurs with them exactly
once. Since \(D_{xu}=1\) for \(u\in Q\), \(x\) misses all of \(Q\)
and must be adjacent to \(y,z\). Each block through \(c,x\)
contains one of \(y,z\) and one vertex of \(Q\), since the edge
\(cx\) belongs to an induced four-cycle. Thus \(y,z\) never occur
together and are nonadjacent. Their four remaining neighbor slots
use the four free slots of \(Q\), so \(Q\) has no diagonal.
In the block complementary to \(\{c,x,y,u\}\), the vertex \(z\)
must join the ends of the path on \(Q\setminus\{u\}\).
Consequently \(y\) joins one opposite pair \(U\) in \(Q\),
and \(z\) joins the other opposite pair \(W\).

This determines all of \(P\). We verify acyclicity directly for
this last possibility.

### Filling the induced cycles

By Claim 7 it suffices to test \(S\notin P\) which are nonempty
intersections of two present subsets. Then \(|S|\le6\), so only
present subsets of size at most five occur inside \(S\). The
order complex of the nonempty ones is the barycentric subdivision
of the following two-dimensional cell complex, restricted to cells
whose vertex sets lie in \(S\). Start with the graph of present
pairs and fill each of these polygons by a disk.

* The four triangles are \(cuw\) for \(u\in U,w\in W\).
* The eight squares are the blocks through \(c,x\) described above
  and their complementary blocks.
* The four pentagons are \(x,y,u,w,z\) in that cyclic order for
  \(u\in U,w\in W\), the complements of the four triangles.

Indeed each polygon induces just its boundary edges and contains
no other filled polygon, so the nonempty face poset is precisely
the one claimed.

Every induced cycle of the graph is listed except the four-cycle
on \(Q\). For a cycle through \(c\), all its interior vertices on
the path between the two neighbors of \(c\) must lie among \(y,z\)
if the cycle is not a triangle. They are nonadjacent, leaving
just the squares through \(c,x\). After deleting \(c\) the graph
is the pentagon with two adjacent vertices replaced by independent
pairs \(U,W\), retaining all edges between consecutive parts.
An induced cycle using both vertices of a pair uses just two
common neighbors and has length four. These give the complementary
squares and \(Q\). A cycle using at most one vertex from each part
is a listed pentagon.

If \(Q\subseteq S\), then \(S\) cannot equal \(Q\) by the Euler
test. Nor can it equal \(Q\cup\{x\}\), whose complement
\(\{c,y,z\}\) cannot be the union of two present subsets since
all three pairs are missing. Thus one of \(c,y,z\) is present
in \(S\). With \(c\) the four triangles fill the cycle on \(Q\).
With \(y\) or \(z\) the two corresponding complementary squares
fill it.

Since graph cycles are generated by induced cycles by splitting
along chords, this proves \(H_1=0\) over every field on every test.
The Euler characteristic is one, and the dimension is at most two,
so the remaining reduced homology vanishes too. This proves the
theorem.
