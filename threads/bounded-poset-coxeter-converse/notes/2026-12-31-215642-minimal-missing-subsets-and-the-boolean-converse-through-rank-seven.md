Date: 2026-12-31T21:56:42+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent over every field. No independent audit or owner check.

# Minimal missing subsets and the Boolean converse through rank seven

Suppose a finite bounded poset \(P\) has Boolean MacNeille completion
\(2^V\). Thus all singletons and co-singletons belong to \(P\).
Let \(\mathcal H\) be the family of inclusion-minimal subsets of
\(V\) missing from \(P\). Write \(PU\) for the Coxeter condition of
the [ledger](../LEDGER.md).

**Theorem.** If \(\mathcal H\) contains no three pairwise disjoint
members then \(PU\) implies Auslander regularity over every field.
More precisely, under \(PU\) either \(P=2^V\), or there is a
partition \(V=V_1\sqcup V_2\) with monotone self-dual functions
\(f_i:2^{V_i}\to\{0,1\}\) vanishing on singletons such that
\[
             X\in P\quad\Longleftrightarrow\quad
             f_1(X\cap V_1)=f_2(X\cap V_2).
\]
Conversely every such construction satisfies \(PU\), is Auslander
regular and has no three pairwise disjoint minimal missing sets.
The criterion puts no bound on \(|V|\).

**Corollary.** The bounded-poset Coxeter converse holds for Boolean
completions on at most seven atoms. This extends [Claim 5](../CLAIMS.md)
by one rank without a finite search.

## A support restriction on a Boolean polynomial

Assume \(PU\). By [Claim 5](../CLAIMS.md), complementation preserves
\(P\), the numbers \(m(X)=\mu_P(\varnothing,X)\) are signs, and
\[
 F(Y)=\sum_{\substack{X\subseteq Y\\X\in P}}m(X)
\]
vanishes on nonempty intersections of two members of \(P\).
Extend \(m\) by zero and set \(r(X)=(-1)^{|X|}m(X)\).
Write this function on subsets in its multilinear expansion
\[
                r(X)=\sum_{T\subseteq X}b(T).
\]
Boolean inversion gives \(b(T)=(-1)^{|T|}F(T)\). In particular if
\(Y\in P\) and \(\varnothing\ne T\subseteq Y\) with \(b(T)\ne0\),
then \(Y\setminus T\notin P\). Otherwise \(T\) is the intersection of
\(Y\) and the complement of \(Y\setminus T\). In fact
\(V\setminus T\) cannot be a union of two members of \(P\), by the
same complement argument.

Call a subset free if it contains no member of \(\mathcal H\).
Its whole lower Boolean interval belongs to \(P\), so \(r\) is
identically one there. Hence every nonempty \(T\) with \(b(T)\ne0\)
contains a member of \(\mathcal H\), and \(b(E)=-1\) for every
\(E\in\mathcal H\). Each such \(E\) has a disjoint partner, since
its complement is missing too. Each nonfree \(X\in P\) contains two
disjoint members, since \(X\setminus E\) is missing for any member
\(E\subseteq X\).

## Classification with no three disjoint members

Suppose \(\mathcal H\ne\varnothing\) and contains no three pairwise
disjoint members. Then every subset containing a disjoint pair belongs
to \(P\), since its complement is free.

We claim that the relation of intersecting on \(\mathcal H\) is
transitive. Suppose otherwise and choose disjoint \(A,B\in\mathcal H\)
and \(C\in\mathcal H\) meeting both, minimizing the size of
\(Y=A\cup B\cup C\). Then \(Y\in P\). By the support restriction
applied to \(C\), the set \(Y\setminus C\) contains a member \(D\).
It lies in \(A\cup B\), and meets both, since no member can be
strictly contained in another and each of \(A,B\) meets \(C\).
Thus \(A,B,D\) give the same configuration inside \(A\cup B\).
Minimality forces \(Y=A\cup B\).

Every disjoint pair \(E,G\) of members inside \(Y\) has union \(Y\).
Indeed, if one is \(A\) or \(B\), the other must be the remaining
one by minimality under inclusion. Otherwise both meet both \(A\)
and \(B\). The two configurations \(E,G,A\) and \(E,G,B\) give
\(E\cup G\cup A=Y=E\cup G\cup B\) by the choice of \(Y\). Since
\(A,B\) are disjoint, \(E\cup G=Y\).

Now every nonempty \(T\subseteq Y\) with \(b(T)\ne0\) contains a
member \(E\), and \(Y\setminus T\) contains a member \(G\). By the
previous paragraph \(T=E\). Hence
\[
              r(Y)=1-\#\{E\in\mathcal H:E\subseteq Y\}\le-2,
\]
contrary to the sign bound. This proves transitivity.

There are consequently exactly two intersection classes. Each has
pairwise intersecting members, and their supports are disjoint. For a
member \(E\) of one class the only members disjoint from it form the
other class. The set \(V\setminus E\) cannot be partitioned into
two free subsets because \(b(E)\ne0\). Thus the support of the other
class cannot be partitioned into two subsets avoiding its members.
It follows that of any complementary pair on that support exactly
one contains a member of the class. This gives the monotone self-dual
function by taking the indicator of containing a member. Assign unused
vertices arbitrarily between the two supports, ignoring them in the
functions. The functions vanish on singletons. The subsets of \(V\)
with both values zero are free and those with both values one contain
a disjoint pair. No subset with unequal values belongs to \(P\),
as it is nonfree but contains no disjoint pair. This proves the
classification and [Claim 5](../CLAIMS.md) gives Auslander regularity.

Conversely, in the two-function construction the minimal missing
sets are exactly the inclusion-minimal sets of value one within
either block. In one block they intersect by monotonicity and
self-duality. The required homological and Coxeter properties are
again those of Claim 5.

## Seven atoms

Let \(|V|=7\) and suppose \(PU\) holds with \(P\ne 2^V\).
There cannot be four disjoint members of \(\mathcal H\) since each
has size at least two. Hence \(P\) is the union of the free subsets
and their complements. Indeed if \(X\) and its complement both belong
and neither is free they give four disjoint members. No pair of
complementary subsets can both be free, since \(V\) cannot be the
union of two free subsets. Every member of \(P\) of size at most
three is free.

We will also use \(m(\bar X)=\epsilon m(X)\), where \(\bar X=V\setminus X\)
and \(\epsilon=m(V)\). For clarity, the expansion of the principal
up-set indicators in [Claim 5](../CLAIMS.md) reads
\(u_X=\sum_{T\subseteq X,\ T\in P}m(T)v_{\bar T}\).
Complementing the argument interchanges \(u_X,v_{\bar X}\), so the
matrix with entries \(1[T\subseteq X]m(T)\) squares to the identity.
This gives \(\mu_P(T,X)=m(T)m(X)\) on every interval. Complementation
then proves the displayed identity.

There is a present triple. Otherwise every five-set \(U\) obtained
by omitting two distinct atoms has
\[
             0=F(U)=1-5+e(U)+\epsilon\,1[U\in P],
\]
where \(e(U)\) counts the present pairs. Summing over all 21 five-sets
gives
\[
                (10+\epsilon)e(V)=84,
\]
impossible for either sign.

For a present triple let \(Y\) be its complementary four-set. Every
three-subset of \(Y\) has \(F=0\), so it has either two present pairs
and is absent or three present pairs and is present. Thus the missing
pairs in \(Y\) form a matching. Zero missing pairs would make \(Y\)
free, impossible as its complement is free. One missing pair would
give \(m(Y)=-(1-4+5-2)=0\), impossible. So there are two missing pairs,
\(m(Y)=-1\), and \(\epsilon=1\) by the present triple.

Let \(A,B\) be the numbers of present pairs and triples, \(a_i,b_i\)
the numbers through \(i\), and \(e_{ij},t_{ij}\) the indicator of a
present pair and the number of present triples through that pair.
For \(U=V\setminus\{i,j\}\), the equation \(F(U)=0\) now reads
\[
 0=-4+(A-a_i-a_j+e_{ij})-(B-b_i-b_j+t_{ij})-t_{ij}+e_{ij}.
\]
The last two terms use complementation for the four- and five-sets.
Summing over pairs gives \(11A-9B=84\), forcing \(A=15,B=9\)
by integrality, \(0\le A\le21\) and \(B\ge0\). Summing over the
six pairs through \(i\) gives \(b_i=3a_i-9\).
Substitution yields
\[
       t_{ij}=4-\delta_i-\delta_j+e_{ij},
       \qquad \delta_i=6-a_i .
\]
In the graph of missing pairs every edge therefore has endpoint
degrees adding to four. Its nontrivial components are three-leaf
stars and cycles. There are six edges and only seven vertices,
so the possibilities are a six-cycle, two triangles, or a
three-leaf star and a triangle, allowing isolated vertices.

A six-cycle is impossible. Delete the endpoints of one edge.
The remaining four cycle vertices form a path and the seventh
vertex is isolated. Partition them into two sets free of missing
pairs, placing the isolated vertex in one of the two parts of the
path bipartition. That triple is present: a pair consisting of
the isolated vertex and a cycle vertex has \(t_{ij}=3\), and there
are exactly three choices of third vertex avoiding missing pairs.
The complement of the deleted edge is now a union of two present
sets, a contradiction.

In the two remaining graphs there are no three disjoint missing
pairs. A matching of size three in \(\mathcal H\) would therefore
consist of two pairs and a triple covering \(V\). The triple is
minimal missing, so it contains no missing pair. The two pairs
must be from different components. In the two-triangle case the
remaining triple contains the isolated vertex and one vertex of each
triangle. As above every triple with an isolated vertex and no
missing pair is present, by the same count \(t_{ij}=3\).
In the star and triangle case the remaining triple consists of two
star leaves and one triangle vertex. A pair of a leaf and a triangle
vertex has \(t_{ij}=2\), and the only possible third vertices are
the other two leaves. Hence the remaining triple is again present.
This excludes three disjoint minimal missing sets and proves the
corollary.
