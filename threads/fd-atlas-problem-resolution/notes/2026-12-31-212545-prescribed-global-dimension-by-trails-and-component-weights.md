Date: 2026-12-31T21:25:45+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent in the indicated classes, without independent audit
or owner check. FDA23-040 remains open in general.

# Prescribing global dimension by directed trails and component weights

This concerns [FDA23-040](../status/FDA23-040.md). Let \(Q\) be a
finite quiver and \(K\) any field. Use admissible ideals in \(KQ\),
read paths in traversal order and use right modules. Let \(T(Q)\) be
the greatest length of a directed trail. Vertices may repeat, arrows
may not. The empty trail has length zero.

A loop precludes finite global dimension. Indeed it survives in the
radical modulo its square and commutators, contradicting
[trace vanishing](2026-09-13-203059-trace-bounds-for-cycles-with-limited-branching.md#trace-vanishing-and-the-base-field)
for split algebras of finite global dimension. Global dimension one
occurs precisely for acyclic quivers with at least one arrow, by
taking the path algebra and using the necessity of having no relations.
For the necessity, a shortest nonzero initial relation gives a nonzero
class in \(I/(JI+IJ)\), with \(J\) the arrow ideal, hence a second
extension of simples. Equivalently, if all radicals of indecomposable
projectives are projective then the projective covers given by the
outgoing arrows are isomorphisms, which recursively forces every path
to survive independently.

In the rest of the note \(Q\) is loopless and \(d\ge2\).

1. A **quadratic monomial** quotient of global dimension \(d\) exists
   if and only if \(T(Q)\ge d\). The ideal may be zero.
2. Suppose each nonsingleton strongly connected component is either
   an ordinary directed \(n\)-cycle, or a two-vertex cycle with
   \(p\ge2\) arrows one way and one arrow back. Arbitrary arrows
   between components are permitted. Give a singleton weight zero,
   an ordinary cycle weight \(2n-2\), and a multiple two-vertex cycle
   weight three. Let
   \[
       D(Q)=\max_{C_0\to\cdots\to C_l}
       \left(l+\sum_{i=0}^l c(C_i)\right)
   \]
   where \(c\) denotes these weights and paths in the condensation
   include single vertices. With **arbitrary admissible ideals**, the
   criterion for global dimension \(d\) is exactly \(d\le D(Q)\).
   Monomial ideals realize every such dimension.
3. For **arbitrary quivers and arbitrary ideals**, global dimension
   three occurs exactly when \(T(Q)\ge3\). For global dimension four,
   the answer is yes if \(T(Q)\ge4\). Otherwise the component rule in
   part 2 always applies, so the criterion is \(D(Q)\ge4\).
   In particular this settles the prescribed-dimension question through
   four, including the known degree-two case.

## Directed trails

In a quadratic monomial algebra form the graph on arrows, with an
edge \(a\to b\) precisely for composable arrows with \(ab=0\). The
kernel of the projective cover of \(aA\), given by multiplication
by \(a\), is the direct sum of the \(bA\) over these edges. This
follows immediately from the basis of surviving paths. The first
syzygies of simples are sums of the \(aA\) for outgoing arrows.
Hence in finite global dimension the graph is acyclic, and its longest
path counted in vertices gives the global dimension when there are
arrows. Such a path is a directed trail in \(Q\).

Conversely choose a trail \(a_1,\ldots,a_d\) and totally order the
arrows with \(a_1>\cdots>a_d\), placing all unused arrows between
\(a_1\) and \(a_2\). To order these unused arrows, take a vertex order
with the junction \(v=t(a_1)=s(a_2)\) greatest. Put all ascending
arrows above all descending arrows. Among ascending arrows, a larger
source means a larger arrow. Among descending arrows, a smaller source
means a larger arrow. Break ties arbitrarily.

Kill precisely the decreasing composable pairs in the total arrow
order. Surviving paths are strictly increasing, so the ideal is
admissible. In a decreasing run the unused arrows form a consecutive
block of length at most two, since two consecutive arrows ascending in
the vertex order are increasing in the arrow order, and so are two
consecutive descending arrows. A block of length two goes up then down
in the vertex order, so can neither begin nor end at \(v\). In a
decreasing run using the entire chosen trail except possibly \(a_1\)
and \(a_2\), the length-two block therefore excludes both \(a_1\)
and \(a_2\). The same exclusion applies even if further trail arrows
are omitted, by the position of the block in the order. A block of
length one excludes at least one of them since there are no loops.
Thus the longest decreasing run has exactly \(d\) arrows.

## Internal values and attaching arrows

We first compute the largest finite global dimension \(c\) for each
component in part 2. The constructions will also have the following
property for any specified vertices \(v,w\) of one component \(C\).

* At its maximum \(c\), there is a quotient \(B\) of \(KC\) and
  modules \(M,N\), respectively a quotient of \(e_vB\) and of \(Be_w\),
  with \(\operatorname{Tor}^B_c(M,N)\ne0\).
* For a cyclic component and each \(2\le h\le c\) one can realize
  global dimension \(h\) with a quotient \(M\) of \(e_vB\) of
  projective dimension \(h\), without specifying \(N\).

A singleton presents no issue. For an ordinary cycle each corner
consists of paths of a single length modulo \(n\). A relation with
nonzero shortest term forces that path to vanish, by factoring off a
unit modulo a sufficiently high arrow power. Thus every admissible
ideal is monomial. Number vertices cyclically and write \(c_i\) for
the length of \(P_i=e_iB\), extended periodically to integer indices.
Put \(f(i)=i+c_i\), a nondecreasing map commuting with translation by
\(n\). In the resolution of \(S_i\) the successive top indices lifted
to the integers are
\[
  x_{2j}=f^j(i),\qquad x_{2j+1}=f^j(i+1).
\]
Indeed the syzygy at step \(r\), starting with the simple at zero,
is the uniserial interval \([x_r,x_{r+1})\), and its projective
cover extends to \(x_{r+2}=f(x_r)\). Projective dimension \(h\) means
that \(x_{h+1}=x_{h+2}\) is the first equality. The image of
\(f^{n-1}\) modulo \(n\) is already stable and \(f\) acts bijectively
there. Hence \(f\) is injective on the integer lifts of this image,
by the translation rule. If two integer orbits eventually coincide
they do so by time \(n-1\). Apply this to \(i,i+1\) for an odd
projective dimension and \(i+1,f(i)\) for an even one. This gives
the bound \(2n-2\).

For equality choose the lengths \(c_0=n\) and \(c_i=n+1\) otherwise.
These lengths and the ones below satisfy \(c_i\le1+c_{i+1}\), so
are realized by killing the paths of the specified lengths starting
at each vertex. For \(S_0\), the even syzygy in degree \(2r\) has
top zero and length \(r+1\) up to \(r=n-1\). For \(1\le i<n-1\)
one has \(\Omega^2 S_i=S_{i+1}\) and \(S_{n-1}\) has projective dimension
one. Thus \(S_0\) attains the
maximum. Rotate the cycle so \(v=0\) and set \(M=S_0\). Its last
projective is \(P_0\) mapping into \(P_{n-1}\) via the last arrow
\(\beta:n-1\to0\). For the shortest path \(b:0\to w\), put
\(N=Be_w/B\beta b\). Then \(b\ne0\) in \(e_0N\) and \(\beta b=0\).
This proves the required Tor nonvanishing, also for \(w=0\).

For odd \(2n-3\) with \(n\ge3\), take \(c_0=n\) and \(c_i=n-1\)
otherwise. Now \(S_0\) has projective dimension one and
\(\Omega^2 S_i=S_{i-1}\) for \(1\le i\le n-2\). For \(S_{n-1}\)
the degree \(2r\) syzygy has length \(r+1\) and top \(n-1-r\) up
to \(r=n-2\), when it is \(P_1\). Thus \(S_{n-2}\) attains
\(2n-3\).

These constructions on shorter cycles give every intermediate
dimension after subdivision. Subdivide one arrow \(i\to j\) by \(z\)
and replace the arrow in each monomial relation by the two-step path.
For the resulting algebra \(B'\) and the sum \(e\) of old vertices,
\(eB'e=B\) and \(eB'\) as a left \(B\)-module is \(B\oplus Be_i\),
by the path basis. All paths through \(z\) extend or restrict to old
paths apart from possible initial or final half edges, so the new
algebra is finite dimensional. Induction along \(eB'\) is exact and
preserves minimal projective resolutions. The simple \(S_z\) has
projective dimension one since no defining relation starts at \(z\).
Induced old simples are the corresponding simples except at \(i\),
where the induced module has kernel \(S_z\) over the new \(S_i\).
The exact sequence bounds the new projective dimension at \(i\)
by the maximum of two and its old value, with equality to the old
value if that value is at least two. Indeed the induced module has
projective dimension bounded by the maximum of one and the new value.
This preserves any given global dimension at least two. Rotate a
simple of maximal projective dimension to \(v\).

## Two vertices with a single return arrow

Write \(V\) for the span of the \(p\) arrows \(u\to v'\), and
\(b:v'\to u\) for the return. In any finite-global-dimension quotient
\(B\) let \(r=\operatorname{rad}B\) and put
\[
 R=\{a\in V:ab\in r^3\},\qquad S=\{a\in V:ba\in r^3\}.
\]
The degree-two trace quotient of \(B/r^3\) is \(V/(R+S)\) by cyclic
rotation. Trace vanishing as above gives \(R+S=V\). Thus every \(bab\)
belongs to \(r^4\). Every length-four path contains this pattern, so
\(r^4=r^5=0\) by nilpotence. Admissibility and parity now make all
relations homogeneous, and \(R,S\) are the actual quadratic kernels.

If \(0\ne a\in R\cap S\), alternating tensors of \(a,b\) give
nonzero Tor of simples in every degree. In the normalized bar complex
over the vertex subalgebra all adjacent products vanish on these
tensors, and no boundary in degree \(m\) has internal degree \(m\).
Hence \(V=R\oplus S\). Choose bases \(q_j\) of \(R\) and \(p_i\)
of \(S\), with respective sizes \(y,x\). Only paths \(p_i b q_j\)
can survive in length three. If their span has dimension \(t\), the
matrix of corner dimensions is
\[
  \begin{pmatrix}1+x & x+y+t\\1 & 1+y\end{pmatrix}.
\]
Its determinant \(1+xy-t\) must be a unit in the integers because
simples have finite projective resolutions. As \(t\le xy\), equality
\(t=xy\) follows. Thus after a change of arrow basis these algebras
have precisely the monomial relations
\[
           q_j b=0,\qquad b p_i=0 .
\]
The relation graph gives global dimension two if either set is
empty, and three otherwise. In dimension two use all arrows \(q_j\)
or all \(p_i\) to arrange that \(S_v\) has projective dimension two
at either specified \(v\).

For the maximum three choose just one \(q\) and at least one \(p_i\).
If \(v=u\), take \(M=S_u\). If \(v=v'\), take
\(M=P_{v'}/bqB\). The kernel \(bqB\) is simple at \(v'\). In either
case the second syzygy of \(M\) is isomorphic to \(bB\), covered by
\(P_u\) with kernel \(\bigoplus_i p_iB\cong P_{v'}^x\). For \(w=v'\)
take \(N=S_{v'}\) on the left. For \(w=u\) take
\(N=Be_u/\sum_i Bp_i b\). In both cases \(e_{v'}N\) has a nonzero
element killed on the left by every \(p_i\), as required for the last
Tor. This proves both attachment properties.

At a terminal component one can also use \(h=0\) by taking \(M=P_v\).
For \(h=1\) on a cycle, choose a global-dimension-two core with
\(S_v\) of projective dimension one. For an ordinary cycle kill a
single length-\(n\) path starting away from \(v\). Its proper tails
generate projective path ideals since the arrows are distinct, so
the global dimension is two and only the relation's starting vertex
has simple of projective dimension two. For multiple arrows use the
two choices in the preceding paragraph.

## Assembling components

Let \(A\) be an arbitrary quotient of finite global dimension. Put
\(B_C=e_C A e_C\), summing vertex idempotents over the component.
All paths between vertices of \(C\) stay inside \(C\). Thus \(B_C\)
is an admissible quotient on that component, and Tor between its
simples agrees with Tor in \(A\), by the normalized bar complex over
the vertex subalgebra. In particular each \(B_C\) has finite global
dimension.

For arbitrary endpoints, filter that same bar complex increasingly
by the number of tensor factors crossing between distinct components.
The differential cannot increase this number. In the associated
graded, a chain of components \(C_0,\ldots,C_l\) contributes the
two-sided bar constructions over the \(B_{C_i}\) with the crossing
bimodules \(e_{C_{i-1}}Ae_{C_i}\) in between, shifted by \(l\).
Indeed multiplication of two adjacent crossing factors is discarded
and all other bar products remain. Filter each crossing bimodule
by simple bimodules. This gives filtrations of complexes, exact in
each variable since the tensors in the bars are over the split
vertex algebras. Each simple bimodule is a tensor product over \(K\)
of a left and a right simple, since the component algebras are split
basic. Thus each resulting factor is a tensor product over the field
of ordinary two-sided bar complexes, one for each component. Its
homology vanishes above \(l+\sum c(C_i)\) by Künneth. The same
bound holds before filtering the bimodules. Every nonzero crossing
bimodule requires reachability in the condensation, and refining that
chain to consecutive arrows can only increase this bound. This proves
the upper bound \(D(Q)\), since the filtrations are finite.

Conversely choose a path attaining \(D(Q)\) and stop at the first
component for which the prefix weight, counting arrows as well, is
at least \(d\). Use full internal values at all earlier components.
At the final component let \(h\) be the remaining contribution, so
\(0\le h\le c(C_l)\). For a single component use its realization of
dimension \(d\). Otherwise retain one arrow for each transition,
writing \(w_i\) for the tail in \(C_i\) and \(v_{i+1}\) for the head
in \(C_{i+1}\).

Choose the modules above on each intermediate component, so that
\(\operatorname{Tor}_{c(C_i)}(M_i,N_i)\ne0\). At the initial
component take \(N_0\) of left projective dimension \(c(C_0)\)
generated at \(w_0\), and replace \(M_0\) by a right simple detecting
this value. At the terminal component take \(M_l\) of right projective
dimension \(h\) generated at \(v_l\), and \(N_l\) a left simple
detecting it. These detecting simples exist by minimal resolutions.
For \(h=0,1\) the internal global dimension at a cyclic terminal is
two, still at most \(d\).

Take the direct product of the component algebras, using internal
dimension at most two also at unused components. Extend by the
bimodules \(N_i\otimes_K M_{i+1}\), making their pairwise products
zero. Each adds precisely one prescribed arrow, since its left and
right top factors are the prescribed simples. Equivalently map that
arrow to the tensor of the two chosen generators. This is an admissible
presentation, since the algebra is finite dimensional, generated by
the given arrows and vertices, with independent arrows modulo the
radical square.

Now the bar differential preserves the crossing count. For each
contiguous subpath with a crossing, Künneth computes the homology
using the prescribed modules, with arbitrary endpoint simples.
Its degree is bounded by the corresponding sum of internal maxima
plus the number of crossings, using \(h\) in place of the terminal
maximum whenever the terminal occurs. Indeed it enters as the
projective dimension of \(M_l\). All these bounds are at most \(d\).
No-crossing chains have the same upper bound by construction. For
the full chosen path the tensor product of the indicated nonzero Tor
groups is nonzero in degree exactly \(d\).

Finally add every missing intercomponent arrow freely. If the algebra
so far is \(E\), this gives the tensor algebra \(F=T_E(U)\), where
\(U\) is the direct sum of \(Ee_i\otimes_K e_jE\) over these arrows
\(i\to j\). It is finite dimensional by acyclicity between components.
It is projective over \(E\) on both sides. For any right \(F\)-module
\(X\), the sequence
\[
 0\longrightarrow X\otimes_E U\otimes_E F
 \longrightarrow X\otimes_E F\longrightarrow X\longrightarrow 0
\]
is exact, with first map \(x\otimes u\otimes f\mapsto
xu\otimes f-x\otimes uf\). Injectivity follows by the highest tensor
degree and the displayed relations reduce every tensor modulo the
image to degree zero. The first term is projective and the middle
term has projective dimension at most \(d\). Restriction of inflated
\(E\)-modules along the inclusion gives the reverse bound, since
restriction preserves projectives. Thus \(F\) still has global
dimension \(d\). All chosen presentations are monomial, as the
modules used for crossing arrows were generated by single vertices
with monomial annihilating relations.

## Why this covers arbitrary quivers through dimension four

If \(T(Q)\le3\), a simple directed cycle has length at most three.
A three-cycle cannot have any additional incident arrow, since this
could be concatenated with one lap to give a four-arrow trail.
In a remaining nonsingleton strongly connected component each arrow
has a reverse arrow by taking a shortest path back. A connected
bidirected graph with at least three vertices has two adjacent
bidirected edges and hence a four-arrow trail. On two vertices two
arrows each way would also give such a trail. Thus the component
criterion applies. If \(T(Q)\le2\), even a two-cycle must be isolated
and ordinary. The acyclic remainder has path length at most two,
so \(D(Q)\le2\). Together with the trail construction this proves
part 3.
