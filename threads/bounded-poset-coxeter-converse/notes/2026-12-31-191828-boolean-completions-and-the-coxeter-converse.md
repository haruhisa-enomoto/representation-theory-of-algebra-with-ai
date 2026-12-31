Date: 2026-12-31T19:18:28+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent over every field. No independent audit or owner check.

# Boolean MacNeille completions and the Coxeter converse

Suppose the MacNeille completion of a finite bounded poset $P$ is the
Boolean lattice $2^V$. Put $n=|V|$ and identify $P$ with its image,
which contains the bounds and all singletons and co-singletons by
join and meet density. Write $\bar X=V\setminus X$ and use $PU$ for
the Coxeter hypothesis of the [ledger](../LEDGER.md).

The converse holds for all such posets with $n\le6$, including one
32-vertex nonlattice. In arbitrary Boolean rank, under $PU$ the
Auslander regularity of $KP$ is equivalent to perfection of all
simple right modules. A construction by monotone self-dual Boolean
functions below gives positive examples in unbounded order dimension.
All assertions hold over every field.

## An exact Euler condition

Write $m(T)=\mu_P(\varnothing,T)$ for the Möbius function from the
bottom. Then $PU$ is equivalent to closure under complementation
together with
$$
 \sum_{\substack{T\in P\\T\subseteq X\cap Z}}m(T)
       ={\bf1}_{X\cap Z=\varnothing}
       \qquad (X,Z\in P).                                      \tag{1}
$$
In this case every $m(T)$ is $1$ or $-1$, and the pivot of $X$ is
$\bar X$.

Indeed, let $u_X,v_X$ be the principal up-set and down-set indicators.
The coefficient matrix expressing the $u$ basis in the $v$ basis
is minus the Coxeter matrix. Under $PU$, by [claim 3](../CLAIMS.md),
the support in row $X$ is above its pivot $p(X)$ and there is the
dual assertion for the inverse. For $i\in X$ the co-singleton
$\bar{\{i\}}$ occurs with coefficient $-1$ since it is maximal
outside $\uparrow X$. Hence $p(X)\subseteq\bar X$. Using the
singletons outside $p(X)$ in the inverse expansion gives
$\overline{p(X)}\subseteq X$, proving the pivot formula.

In particular $v_{\bar X}$ expands using only $u_T$ with $T\subseteq X$.
On $\downarrow X$ its value is one at the bottom only, giving
coefficients $m(T)$ by Möbius inversion. Evaluation at $Z$ yields
(1). Conversely (1) gives exactly these expansions, triangular after
matching complements. Both bases are integral bases of the whole
function lattice, so the diagonal coefficients $m(X)$ are units.
Complementation interchanges the two bases, giving
$$
 u_X=\sum_{T\in P,\ T\subseteq X}m(T)v_{\bar T},
$$
and hence $PU$.

## The homological condition

Assume $PU$. For $T\in P$ write $h(T)$ for the maximum number
of strict steps from $\varnothing$ to $T$. The following are equivalent.

1. $A=KP$ is Auslander regular.
2. Every simple right $A$-module is perfect.
3. The multiplicity of $I_{\bar T}$ in degree $i$ of the minimal
   injective coresolution of $P_X$ is one if $T\subseteq X$
   and $i=h(T)$, and zero otherwise.

For any complement-closed $P$, [claim 2](../CLAIMS.md) identifies
the multiplicities in positive degree $i$ when $X\cap T\ne\varnothing$
as
$$
 \dim_K\widetilde H^{i-2}(\Delta Q(T,X);K),\qquad
 Q(T,X)=\{Z\in P: Z\subsetneq T,\ Z\cap X\ne\varnothing\}.
 \tag{2}
$$
They vanish when $X\cap T=\varnothing$. In degree zero every row
has just $I_V$. For $T\ne\varnothing$ all $X\supseteq T$ give
the same complex in (2), that of $(\varnothing,T)$.

Suppose 1 holds. Set
$d(T)=\operatorname{id}P_T=\operatorname{pd}I_{\bar T}$,
using field duality and the order-reversing complement.
The label $\bar T$ occurs in the row of $T$ by the nonzero Coxeter
entry. The Auslander inequalities force it to occur only in
degree $d(T)$ there. The terminal term of each such coresolution
is indecomposable by the Auslander–Reiten bijection theorem of
Klász–Kleinau–Marczinzik–Marquardt, arXiv:2608.03856v2, TeX lines
200–204, 216–229 and 438–467, applied on the opposite side.

If $T\subsetneq X$, the row of $X$ still contains $I_{\bar T}$ in
degree $d(T)$ by (2), so $d(T)<d(X)$ by the terminal assertion
for $X$. Hence $d(T)\ge h(T)$. On the other hand, (2) bounds the
degree of every occurrence of the label $\bar T$ by $h(T)$,
by dimension. Thus $d(T)=h(T)$ and every occurrence is in that
degree by the Auslander inequalities. This proves 2 by minimality
and top Ext nonvanishing.

Now assume 2. Put $g(T)=\operatorname{pd}S_{\bar T}
=\operatorname{grade}S_{\bar T}$. For the label $\bar T$, all
Ext occurs in degree $g(T)$, so no cancellation is possible.
The expansion of $u_X$ shows that the multiplicity is one when
$T\subseteq X$ and zero otherwise.

In fact $\operatorname{Ext}^{g(T)}_A(S_{\bar T},A)$ is the
indecomposable left injective $D P_T$, with $D$ the field dual.
Its spaces are one-dimensional on $\uparrow T$ as just shown.
For $T\subseteq X\subseteq X'$ the inclusion $P_{X'}\to P_X$
induces an isomorphism on those spaces since both projectives
restrict to the same module on $\uparrow\bar T$. A projective
resolution of $S_{\bar T}$ uses only labels there, which gives
compatible identifications for all these maps.

Apply derived duality by $\mathbf R\operatorname{Hom}_A(-,A)$,
valid by finite global dimension and projective reflexivity.
For $T\subseteq X$ the nonzero morphism $D P_T\to D P_X$ gives
$$
 \operatorname{Ext}^{g(X)-g(T)}_A(S_{\bar X},S_{\bar T})\ne0.
$$
Hence $g$ strictly increases along strict inclusions. As before
(2) bounds $g(T)$ by $h(T)$, so equality follows. This gives 3.
Finally 3 gives a unique terminal label $\bar X$ in every row,
proving 1 by [claim 1](../CLAIMS.md).

## A construction of unbounded order dimension

Partition $V$ into $k\ge2$ nonempty blocks $V_j$. For each block
choose an order-preserving function
$f_j:2^{V_j}\to\{0,1\}$ with
$f_j(V_j\setminus B)=1-f_j(B)$ and $f_j(\{i\})=0$ for every
singleton in the block. One can take strict majority on odd blocks
of size at least three. Let $P$ consist of those $X$ for which all
$f_j(X\cap V_j)$ agree. Denote their common value by $f(X)$.

The singletons and co-singletons give Boolean completion and
require $n$ distinct reversing coordinates in any product of
chains, so the order dimension is $n$. The incidence algebra
is Auslander regular with the multiplicities of 3 above, where
$$
 h(T)=|T|-(k-1)f(T).
$$

We prove this directly without assuming $PU$. Complementation
preserves $P$, so (2) applies. If $f(X)=0$ every subset of $X$
and its complement are present. A minimal injective coresolution
of $P_X$ has in degree $i$ one summand $I_{\bar T}$ for each
$i$-subset $T$ of $X$, with signed restrictions adding one
element. At $Z$ this is the augmented simplex complex on
$X\setminus Z$ if the difference is nonempty, while otherwise
$P_X$ accounts for the lone term. Minimality follows since the
differentials kill the socles.

Suppose $f(X)=1$ and $X\cap T\ne\varnothing$. Write $S=T\setminus X$.
All blocks of $S$ have value zero since $S\subseteq\bar X$.
For $|T|=1$, (2) uses the empty open interval and gives degree
one. Otherwise $\Delta Q(T,X)$ is induced in the order complex
of the nonempty proper subsets of $T$, a sphere of dimension
$|T|-2$. The complementary induced subcomplex has as vertices
the nonempty subsets of $S$ and the proper subsets of $T$
having unequal block values.

If $f(T)=0$ no unequal block values occur. For empty $S$ we
therefore have the whole sphere in (2), and for nonempty $S$
the complementary complex is a cone. In the latter case (2)
has zero reduced cohomology by Alexander duality. We use
the fact that the complement of an induced subcomplex retracts
by deformation to the complementary induced subcomplex, by
normalizing the remaining barycentric coordinates.

If $f(T)=1$ cover the complementary complex by $k$ subcomplexes.
The $j$th is induced by the nonempty subsets of $S$ together
with the vertices having some block of value one and block $j$
of value zero. This covers simplices because the largest vertex
of a chain with unequal values has a zero block shared by the
earlier vertices. In an intersection indexed by a nonempty
proper set $J$ of blocks, enlarge every vertex by setting the
coordinates outside $J$ to those of $T$. This order-preserving
map above the identity stays in the intersection. Its image
has a minimum with empty blocks in $J$, giving contractibility
by the order homotopy with the identity. The intersection of
all $k$ subcomplexes consists of the chains of nonempty subsets
of $S$.

The nerve lemma therefore gives a contractible complementary
complex for nonempty $S$ and the homotopy type of the boundary
of a $(k-1)$-simplex otherwise. By Alexander duality the complex
in (2) has zero reduced cohomology in the first case and one copy
of $K$ in degree $|T|-k-1$ in the second. This proves the stated
multiplicities. The degree function strictly increases under strict
inclusions, since changing the common value requires adding at
least one element in every block. Thus the terminal labels are
the complements and terminal coverage proves Auslander regularity.
The degree formula for $h$ follows as well, either by the preceding
equivalence or by passing through a minimal set of value one
in each block.

## Classification when the Boolean completion has at most six atoms

Suppose $PU$ holds. If $P$ is not the whole Boolean lattice,
let $R$ be a smallest missing set and $r=|R|\ge2$. Since every
proper subset is present,
$\sum_{T\in P,\ T\subseteq R}m(T)=-(-1)^r\ne0$.
For $X\in P$ containing $R$, the set $X\setminus R$ is absent.
Otherwise $R$ would be the intersection of $X$ with the
complement of $X\setminus R$, contrary to (1). Thus $|X|\ge2r$.
Taking $X$ to be a co-singleton containing $R$ gives $n\ge2r+1$.
In particular for $n\le6$ a hole forces $r=2$ and $n=5$ or $6$.

Call a pair present or missing according to its membership in $P$.
When $n=5$, the three vertices outside a missing pair must have
all pairs missing. The complement of any present pair among
them would contain a missing pair in size three. Once a triangle
of missing pairs exists, no pair can be present, since a present
pair could use at most one of those three vertices and its
complement would contain a missing pair. But then the intersection
of two distinct co-singletons has only the bottom and three
singletons below it, contrary to (1).

Suppose $n=6$. There must be some present pair by the same argument
using the intersection of two distinct co-singletons, since no
triple containing a missing pair can be present. For a present
pair take its four-element complement $T$. Every triple in $T$
is present exactly when all its pairs are present. Indeed, a triple
with all pairs present cannot be absent, since it is the intersection
of $T$ with a co-singleton and a missing triple with full proper
boundary violates (1).

If the graph of present pairs on $T$ is incomplete, it must be
a four-cycle. Deleting any vertex leaves a triple with Euler sum
zero by (1). For a noncomplete triple this sum is $1-3+e$,
where $e$ is the number of present pairs, so $e=2$. Thus no
two missing pairs on $T$ share a vertex. If exactly one pair
were missing, there would be two present triples and five
present pairs, forcing $m(T)=-(1-4+5-2)=0$. This is impossible,
so the missing pairs on $T$ form a matching of size two.

Consider the graph of missing pairs on all six vertices. If it
contains two edges on three vertices, the remaining three form
a clique in this graph. Otherwise a present pair there would
have a four-element complement with adjacent missing pairs.
Applying the same reasoning back shows that the original
three also form a clique. Thus the graph is a disjoint union of
cliques. If it contains a triangle it consists of two triangles,
since there is some present pair. If it has no triangle it is
a matching. For an edge of this matching one can partition the
remaining four vertices into two present pairs by avoiding their
matching edges. The complement of one of these pairs contains
exactly one missing pair, a contradiction.

The only non-Boolean possibility is therefore two missing
triangles. All triples are absent, and the present pairs run
between the two triangles. The remaining levels follow by
complementation. This is exactly the construction above with
two blocks of size three and strict majority on each. It has
32 vertices. For the full Boolean lattice the same signed simplex
coresolutions apply in every row.

## Canonical implications

The bounded-poset converse holds for Boolean MacNeille completion
on at most six atoms. The construction gives higher-dimensional
positive cases without a rank bound. Under $PU$ with Boolean
completion, the possible obstruction to Auslander regularity is
precisely failure of simple perfection. The unrestricted converse
remains open.
