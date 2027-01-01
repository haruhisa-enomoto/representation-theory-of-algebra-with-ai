Date: 2026-12-31T22:16:59+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent over every field. No independent audit or owner check.

# The bounded-poset Coxeter converse through height four

**Theorem.** The Coxeter condition of the [ledger](../LEDGER.md)
implies Auslander regularity for every finite bounded poset of height
at most four, in arbitrary order dimension. Height counts strict
steps. The completion need not be Boolean.

The proof first describes all projective resolutions needed through
height three in terms of graphs of degree two. The only possible
obstruction there is a disconnected graph. The bound on the whole
poset rules out those graphs.

## Setup and the first two levels

Use the prime cuts from [Claim 3](../CLAIMS.md). Identify \(P\)
with a family of ideals of the finite poset \(M\). Write
\[
 j_i=\downarrow_M i,\qquad m_i=M\setminus\uparrow_M i,\qquad
 p(j_i)=m_i
\]
for \(i\in M\), using \(p\) for the row pivots. As in that claim
write \(u_x,v_x\) for the principal up-set and down-set indicators.
The inverse expansion of \(v_{p(x)}\) uses only \(u_a\) with
\(a\le x\), with coefficient \(\eta_x=\pm1\) at \(u_x\) by integral
triangularity. Also
\[
               p(x)\le m_i \qquad (i\in\operatorname{Max}x),
 \tag{1}
\]
since these \(m_i\) are the maximal vertices outside \(\uparrow x\).
Indeed a vertex fails to contain \(x\) exactly when it omits one
of those coordinates. If \(x\) has at least two maximal coordinates,
the inequalities in (1) are strict since \(p(j_i)=m_i\).

By [Claim 6](../CLAIMS.md) it suffices to resolve each injective
\(I_{p(x)}\) using only the projectives \(P_a\) for \(a\le x\).
An arbitrary projective resolution with these labels suffices by
minimality. The top vertex \(x=1\) poses no restriction. At \(0\)
one has \(I_{p(0)}=P_0\), and the prime vertices \(x=j_i\) are
settled by \(0\to P_{j_i}\to P_0\to I_{m_i}\to0\).

Any remaining \(x\) of height two is a set of at least two minimal
coordinates of \(M\), since every \(j_i\) for \(i\in x\) is strictly
below \(x\). Its inverse expansion is
\[
                  v_{p(x)}=u_0-\sum_{i\in x}u_{j_i}+\eta_x u_x.
\]
Evaluation at \(x\) gives \(\eta_x=|x|-1\), so \(x\) is a pair
and \(\eta_x=1\). In particular for any present two-element subset
\(ij=\{i,j\}\) of minimal coordinates,
\[
                 p(ij)=m_i\cap m_j.                          \tag{2}
\]
The indicator identity gives this equality of ideals by testing the
principal ideals. The resolution is the usual inclusion-exclusion
sequence with terms \(P_0,\ P_{j_i}\oplus P_{j_j},\ P_{ij}\)
in degrees zero through two. It is exact at each vertex by the
simplex complex on the coordinates present there.

## All nonprime vertices of height three

These arguments up to the final section apply with no bound on
the height of the whole poset. Suppose \(x\) has height three
and is neither a prime \(j_i\) nor zero. Its coordinates are minimal
coordinates \(I\) and a set \(J\) of nonminimal maximal coordinates.
Indeed every \(j_i\) for \(i\in x\) has height at most two.
Write \(B=\operatorname{Max}x\), so \(J\subseteq B\), and every
coordinate strictly below \(y\in J\) is in \(I\).
No present pair of minimal coordinates lies below such a \(y\),
by the height of \(j_y\). All nonzero vertices strictly below \(x\)
are the \(j_i\) with \(i\in I\), the \(j_y\) with \(y\in J\), and
the present pairs in \(I\).

Put \(D=\{i\in I:i\notin p(x)\}\). Thus \(I\cap B\subseteq D\).
At a vertex \(a<x\) one reads the coefficient of \(u_a\) by
subtracting the earlier terms. This gives
\[
 v_{p(x)}=
 u_0-\sum_{i\in D}u_{j_i}
   +\sum_{\substack{ij\subseteq D\\ij\in P}}u_{ij}
   +\sum_{y\in J}(|D\cap j_y|-1)u_{j_y}
   +\eta_x u_x.                                              \tag{3}
\]
For a pair in \(I\), membership in \(p(x)\) is exactly the presence
there of both its coordinates. For \(y\in J\), (1) excludes \(y\)
and its only proper nonzero predecessors are its minimal coordinates.

At \(m_y\) for \(y\in J\), (3) differs from its value at \(x\) only
in the terms at \(j_y\) and \(x\). Both evaluations give zero by
(1) and its strictness. Hence
\[
                      |D\cap j_y|=1-\eta_x.                 \tag{4}
\]
If \(\eta_x=1\), no coordinate in \(D\) lies below \(J\), so
\(D=I\cap B\). Evaluating at \(m_i\) for \(i\in D\) and comparing
with \(x\) shows there are no present pairs through \(i\) inside
\(D\). Thus (3) becomes
\[
                v_{p(x)}=u_0-\sum_{b\in B}u_{j_b}+u_x .
\]
At \(x\) this gives \(|B|=2\). Since containing both maximal
coordinates is equivalent to containing \(x\), the same
inclusion-exclusion resolution as before works, with \(P_x\) in
degree two.

Suppose now \(\eta_x=-1\). Then \(|D|\ge2\) by (4) or, when \(J\)
is empty, by \(D=I=B\). Make a multigraph with vertex set \(D\).
Give each present pair in \(D\) an edge labelled by that pair, and
for each \(y\in J\) put an edge between the two vertices of
\(D\cap j_y\), labelled by \(j_y\). Parallel edges are possible.
There are no loops. For any \(z\in P\), let \(G(z)\) use the
vertices in \(D\cap z\) and the edges whose labels lie below \(z\).
Equation (3) now reads
\[
 v_{p(x)}(z)=1-|V(G(z))|+|E(G(z))|-u_x(z).                  \tag{5}
\]

For \(i\in I\), \(m_i\) contains at least one element of \(D\)
and omits \(i\). Hence (5) vanishes there. Comparison with \(x\)
gives
\[
 \#\{\text{edge labels containing }i\}=1+{\bf1}_{i\in D}.
 \tag{6}
\]
Thus each graph vertex has degree two. Each \(i\in I\setminus D\)
is below exactly one \(y\in J\). Moreover **every** present pair in
\(I\) has both ends in \(D\). Indeed, for a present pair \(ij\)
evaluate (5) at \(p(ij)=m_i\cap m_j\). The right side is
\(-1\) plus the number of edge labels containing both \(i,j\),
by (6) and (5) at \(x\). It must be nonnegative. No \(j_y\)
contains a present pair, so the pair itself must occur as an edge.

If the graph is connected it is a cycle, allowing a two-edge cycle.
The following resolution has the required labels:
\[
 0\longrightarrow P_x\longrightarrow
 \bigoplus_{\text{edge labels }a}P_a\longrightarrow
 \bigoplus_{i\in D}P_{j_i}\longrightarrow P_0
 \longrightarrow I_{p(x)}\longrightarrow0 .
\]
Orient the cycle consistently. The maps are its fundamental cycle,
oriented incidence, augmentation and restriction, using the natural
inclusions of projectives. At \(z\ge x\) this is the augmented
cycle complex with its cycle filled. At \(z\ngeq x\) with some
graph vertex present, \(v_{p(x)}(z)=0\) and (5) gives Euler
characteristic one. The subgraph is proper by (5), hence a forest,
so it is a tree. If no graph vertex is present, (5) says the last
restriction is an isomorphism there. This proves exactness.

## Disconnected cycles cannot occur through height four

Assume the whole poset has height at most four and \(x\ne1\).
Then a vertex \(x\) of height three is a coatom. Thus
\(x=M\setminus\{\ell\}\) for a maximal coordinate \(\ell\):
a minimal omitted coordinate gives some \(m_\ell\ge x\), and
coatomicity forces equality and maximality of \(\ell\).

Suppose the graph in (5) has at least two components. Assign each
coordinate of \(x\) to one component. A vertex in \(D\) goes to
its own component, a coordinate \(y\in J\) goes to the component
of its edge, and a coordinate in \(I\setminus D\) goes with its
unique upper neighbor in \(J\) by (6). Comparabilities inside \(x\)
stay in a single component. Each component has at least two edge
labels, both of height two. It also contains at least two members
of \(B\). Indeed if it had just one maximal coordinate, that
coordinate would either be a lone minimal coordinate or a \(y\)
above all the others. The first cannot carry a cycle and the
second admits no present pair below it, leaving just its one edge.

The coordinate \(\ell\) must be isolated in \(M\). If \(i<\ell\),
then \(m_i<x\) and contains the whole of a component different
from the component of \(i\). That would put two distinct height-two
vertices below or equal to \(m_i\), although \(m_i\) has height
at most two.

Fix any component and choose \(b\in B\) from a different one.
The coatom \(m_b=M\setminus\{b\}\) still contains the chosen
component and the isolated coordinate \(\ell\). It has height
three since it strictly contains its component's height-two
labels. It has at least three maximal coordinates, so it must
have the negative sign in (3) and its own degree-two graph.
The chosen component persists unchanged in that graph, as follows.

* Every old graph vertex in that component is still a graph vertex.
  If it occurs on a present pair this follows from the statement
  after (6) for \(m_b\). Otherwise it lies below two distinct
  nonminimal maximal coordinates retained in \(m_b\), so (6)
  forces the same conclusion.
* Every old edge remains. For nonminimal maximal coordinates the
  same two old endpoints already exhaust (4). In particular the
  formerly unassigned minimal coordinates in that component, those
  outside \(D\), remain outside the new graph since each still
  lies below its old nonminimal maximal coordinate.

The degrees of all retained graph vertices are therefore saturated.
No pair joining \(\ell\) to a minimal coordinate of that component
can be present, by the statement after (6) applied to \(m_b\).
The component was arbitrary, so \(\ell\) participates in no
present pair at all. Yet in \(m_b\) it is a minimal maximal
coordinate and must be a graph vertex of degree two. It cannot
be below a nonminimal coordinate, giving a contradiction.

This proves the required resolutions for every \(x\ne1\) and
completes the theorem.
