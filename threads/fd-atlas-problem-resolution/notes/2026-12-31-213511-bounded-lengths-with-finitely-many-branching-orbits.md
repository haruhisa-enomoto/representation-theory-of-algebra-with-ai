Date: 2026-12-31T21:35:11+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent in the stated class, without independent audit
or owner check. FDA23-064 remains open in general.

# Bounded lengths on stable components with finitely many branching orbits

For [Liu's question](../status/FDA23-064.md) use finite modules over a
finite-dimensional algebra over an algebraically closed field. Write
\(\Gamma\) for a stable component, in Liu's sense of first deleting
the translates of projectives and injectives. The component need not be
a whole regular component. Count an arrow with its multiplicity, the
dimension of the space of irreducible maps modulo the radical square.

**Theorem.** Suppose only finitely many \(\tau\)-orbits of \(\Gamma\)
have at least three incoming arrows in \(\Gamma\) at a vertex. If
\(\Gamma\) contains infinitely many modules of one length, then
\(\Gamma\simeq\mathbb Z A_\infty\).

In particular arbitrary finite parts with finitely many unbranched
infinite rays cannot give a counterexample. The result applies in the
presence of outside summands in the almost split sequences. On each
sufficiently far tail of a nonperiodic component in the theorem other
than \(\mathbb Z A_\infty\), at most \(2^{3d-1}\) vertices have length
at most \(d\), for every \(d\ge1\).

The [earlier source note](2026-09-10-114925-liu-allocation-and-a-branching-mesh-obstruction.md)
records Liu's same-orbit theorem, the Marmolejo–Ringel result for
specified regular components and a numerical obstruction with infinitely
many branching orbits. The proof uses Liu's degree method, in particular
the arguments of Lemma 1.4, Corollary 1.5, Proposition 1.10 and
Lemma 3.5 of *Shapes of connected components of the Auslander-Reiten
quivers of Artin algebras*, CMS Conf. Proc. 19 (1996), 109–137.
The steps needed here are included below.

## The graph of orbits

Take one vertex for each orbit, joining two distinct vertices whenever
there is an arrow between representatives. This simple graph is
connected and locally finite. Multiplicities and loops will still be
counted in the actual stable meshes. In particular each adjacent orbit
contributes at least one predecessor at every representative, by
translation and the pairing of \(U\to V\) with \(\tau V\to U\).
The stable incoming count is constant on an orbit and equals its stable
outgoing count. If any vertex is periodic then all are, since a
translation power fixing a vertex permutes its finite neighbor sets.

If there are only finitely many orbits, the theorem follows directly
from Liu's Theorem 5.3, printed p. 130, checked in the source note.
Otherwise, outside a finite part there are finitely many disjoint rays
of distinct orbits, with exactly one incoming arrow from each of the
two neighboring orbits at their internal vertices. Indeed take a
finite connected part containing the exceptional orbits and a base
vertex. Its complement has finitely many components and graph degree
at most two. Absorb all finite components and any initial vertices
needed to obtain the stated tails.

In the periodic case a tail is covered by finitely many sectional
paths, starting from the finitely many representatives on its first
orbit and following the arrows away from the finite part. Every vertex
is reached by tracing predecessors back to that orbit. Sectionality
follows from the distinct orbit labels. Each path has at most \(2^d\)
vertices of length at most \(d\), by Harada–Sai and the nonvanishing
of sectional composites as in the earlier source note.

Suppose henceforth there are no periodic vertices. If there is no
branching orbit, the infinite graph is either a two-sided line or a
ray. In the latter case the endpoint cannot have a loop, since an arrow
inside a nonperiodic orbit supplies two distinct incoming arrows there
by the pairing rule. Nor can the one edge at the endpoint have higher
multiplicity or several translates meeting a given endpoint, by the
incoming count at the next orbit and the pairing rule. Hence this is
exactly \(\mathbb Z A_\infty\), by successively choosing representatives
along the ray. For a two-sided line one has \(\mathbb Z A_\infty^\infty\).
In the other cases follow each tail inward until the first orbit with
at least three stable incoming arrows. One must reach such an orbit if
one exists, since at ordinary internal orbits the two edges already
exhaust the degree. Thus every tail considered below continues inward
either indefinitely on a line or as far as a branching orbit.

Only finitely many stable orbits can have an outside predecessor in
any almost split sequence. For an outside predecessor \(U\to V\)
with \(V\) stable, move \(U\) by translation or inverse translation
to a projective or injective endpoint. The arrow translates at every
step, by two applications of the almost split pairing, and \(V\)
stays in its orbit. There are finitely many such endpoints and
incident arrows. Trim the tails further to avoid all these orbits.
Their mesh equalities now involve just the two displayed stable
neighbors.

## Infinite left degree along a tail

Here are details that also explain why the branching orbit at the
inward end matters. Let \(\mathcal R\) denote the categorical radical
of the full module category. An irreducible map \(f:X\to Y\) has
finite left degree if for some \(n\ge1\) there is
\(h:M\to X\) in \(\mathcal R^n\setminus\mathcal R^{n+1}\)
with \(fh\in\mathcal R^{n+2}\). Take the least such \(n\).
The definition also applies to a sum of independent irreducible
components, meaning a summand of a minimal right or left almost split
map as appropriate.

For \(Y\) indecomposable stable and \(f\) a summand of the sink map,
complete it to an almost split sequence
\[
 0\to\tau Y\xrightarrow{(a,b)^t}X\oplus X'
        \xrightarrow{(f,f')} Y\to0.
\]
Write \(fh=fu+f'u'\) with \(u,u'\in\mathcal R^{n+1}\), by factoring
the final radical factor through the sink map. Thus
\((h-u,-u')^t=(a,b)^t z\) for some \(z:M\to\tau Y\)
with \(z\notin\mathcal R^n\). If \(X'\ne0\), then \(bz\) is in
\(\mathcal R^{n+1}\), so \(z\) belongs to \(\mathcal R\).
Indeed a retraction would force the irreducible components of \(b\)
into \(\mathcal R^2\). Thus \(b\), and any nonempty selection of
its components, has strictly smaller left degree. Every irreducible
between indecomposables can be chosen as the indicated summand, by
completing its class to a basis in the sink map. This is the usual
radical argument of Liu.

Consequently a finite left degree cannot propagate down an infinite
path of distinct predecessor orbits avoiding the already used incoming
summand. More explicitly, pick any unused predecessor \(Z\) of \(Y\).
The preceding step gives finite smaller degree for \(\tau Y\to Z\),
and the next step can use any predecessor of \(Z\) distinct from
\(\tau Y\). The same descent shows that an arrow of multiplicity at
least two between stable modules has infinite left degree. At every
step of the alternating sequence through translates of the same two
vertices, another copy is available. Multiplicities agree on paired
arrows over the algebraically closed field.

Now take a tail arrow pointing outward. At its target one can continue
along predecessor orbits outward forever, so the arrow has infinite
left degree. For an inward arrow the same works on a two-sided line.
If instead there is a first branching orbit, a finite left degree
would propagate up to an arrow \(X\to Y\) ending on that orbit,
with \(X\) on the infinite arm. Choose two more stable incoming
summands \(Z_1,Z_2\) at \(Y\). The preceding argument gives an
irreducible pair \(g=(g_1,g_2)^t:\tau Y\to Z_1\oplus Z_2\)
of finite left degree. Both components have finite left degree, so
\(Z_1,Z_2\) are distinct by the multiplicity observation, and distinct
from \(X\).

For clarity, the two-component step of Liu's Proposition 1.10 gives
a map of finite left degree
\[
                     \tau Z_1\oplus\tau Z_2\to\tau Y.
\]
Indeed let \(h\) witness degree \(n\) for the pair. Complete each
\(g_i\) to a sink map for \(Z_i\) and apply the same factorization
as above. This gives \(a_i:\tau Z_i\to\tau Y\) irreducible and
\(z_i:M\to\tau Z_i\) outside \(\mathcal R^n\) with
\(a_i z_i\equiv h\bmod\mathcal R^{n+1}\). The map
\((a_1,a_2)\) is part of a sink map by the distinct sources. It kills
\((z_1,-z_2)^t\) modulo \(\mathcal R^{n+1}\). This column is radical,
since a nonradical component would, on a corresponding indecomposable
summand of \(M\), leave a nonzero irreducible class in the difference.
The degree is therefore finite. But now the unused predecessor
\(\tau X\to\tau Y\) starts an infinite outward continuation, impossible
by descent. Thus both orientations of every tail arrow have infinite
left degree.

It follows directly from the definition that the composite along
**any** directed path in a tail lies outside the next radical power,
by induction starting with the first irreducible map. In particular
it is nonzero. Such a path contains at most \(2^d\) vertices of length
at most \(d\), by applying Harada–Sai to the nonisomorphisms between
successive selected vertices.

## A bound using rows and antichains

Choose coordinates \((i,j)\) in a trimmed tail with \(i-j\ge r\)
such that translation subtracts one from both coordinates, and arrows
increase one coordinate by one. Choose a representative on the first
orbit, follow outward arrows to choose the next representatives, and
use translates to obtain these coordinates. The ordering by directed
paths is the coordinatewise order, since one may increase \(i\) first
and then \(j\). For the length \(L\), internal mesh equalities read
\[
 L(i,j)+L(i-1,j-1)=L(i-1,j)+L(i,j-1).
\]
On every rectangle contained in this half-plane the opposite corner
sums agree, by telescoping. Only meshes with \(i-j>r\) are needed.

In the set of vertices with \(L\le d\), every chain has at most
\(2^d\) members by the preceding paragraph. In a finite antichain
list the members \((i_a,j_a)\) by increasing \(i_a\), so \(j_a\)
strictly decreases. Each rectangle determined by the first member
and a later one is wholly in the half-plane. Consequently
\[
 L(i_a,j_1)+L(i_1,j_a)=L(i_1,j_1)+L(i_a,j_a)\le2d.
\]
The vertices \((i_a,j_1)\) form a chain of length values at most
\(2d-1\). Thus the antichain has size at most \(2^{2d-1}\).
Partition by the greatest chain size ending at a member, which gives
at most \(2^d\) antichains. This proves the claimed tail bound.

Finally, bounded length at infinitely many vertices of a fixed
remaining orbit implies Liu's conclusion by his same-orbit theorem.
Alternatively transport these vertices along a fixed finite path of
orbits to a trimmed tail. Lengths stay bounded because along an arrow
\(U\to V\) the inequalities
\(\ell(U)\le\ell(V)+\ell(\tau V)\) and
\(\ell(V)\le\ell(U)+\ell(\tau^{-1}U)\) hold, and both translations
are bounded by a fixed multiple of length via their projective or
injective presentations. Distinct translates stay distinct in the
nonperiodic case, contradicting the tail bound.
