Date: 2026-12-31T22:06:17+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check.

# Deleted joins in the Boolean Coxeter converse

Let \(\mathcal K\) be a simplicial complex on \(V\), containing every
singleton. Assume \(V\) is not the union of two faces. Write
\[
       P=\mathcal K\ \sqcup\ \{\bar X:X\in\mathcal K\},
       \qquad \bar X=V\setminus X
\]
in inclusion order. It has Boolean MacNeille completion. In particular
this form applies to every proper Boolean-completion example satisfying
the Coxeter condition with no four disjoint minimal missing sets, by
[Claim 8](../CLAIMS.md) and its support restriction. Here one takes
\(\mathcal K\) to be the complex of free subsets. Both halves are
disjoint since a union of two free sets covering \(V\) would also cover
the complement of any minimal missing set by two free subsets there.

Consider the deleted join \(D=\mathcal K*_\Delta\mathcal K\).
Its faces are pairs of disjoint faces \((X,Y)\) of \(\mathcal K\).
Use signs \(+\) and \(-\) to distinguish the two copies. We include
the empty face in alternating sums and use the convention that the
complex consisting only of the empty face is a sphere of dimension
\(-1\).

**Theorem.**

1. The Coxeter condition holds if and only if there is a sign \(s\)
   such that for every face \(\sigma\) of \(D\), including the empty
   face,
   \[
                    \sum_{\tau\supseteq\sigma}(-1)^{|\tau|}=s .
                    \tag{1}
   \]
   The sign is \(-\mu_P(\varnothing,V)\). In particular every facet
   has the same cardinality parity.
2. Equivalently, the integral matrix
   \(C_{X,Y}=(-1)^{|Y|}{\bf1}_{X\cap Y=\varnothing}\) on
   \(\mathcal K\) satisfies \(C^3=sI\).
3. Over a field \(k\), the incidence algebra is Auslander regular if
   and only if \(D\) and every face link have the reduced \(k\)-homology
   of a sphere in their own dimension.

No purity assumption is imposed in (1). The general implication
from (1) to the third condition is not asserted.

## The Euler calculation

Put
\[
 a(W)=\sum_{Z\in\mathcal K,\ Z\subseteq W}(-1)^{|Z|},
 \qquad g(W)=\sum_{Z\in\mathcal K,\ Z\supseteq W}(-1)^{|Z|}.
\]
By [Claims 5 and 8](../CLAIMS.md), under the Coxeter condition the
bottom Möbius values are \((-1)^{|Z|}\) on a face \(Z\) and
\(-s(-1)^{|Z|}\) on its complement. The Euler test on intersections
of two complementary faces becomes
\[
                a(\overline{X\cup Y})=s\,g(X\cup Y)
                \qquad (X,Y\in\mathcal K).                  \tag{2}
\]
Such intersections are always nonempty. Conversely, prescribing these
Möbius values and imposing (2) gives exactly the required test.
Intersections involving a face are faces and already satisfy the test
by the Boolean sum. Testing every element against itself gives the
Möbius recurrence, so the prescribed values are indeed correct.

For \(X,Y\in\mathcal K\) disjoint, sum the left side of (1) at
\((X,Y)\) by first fixing the positive face \(U\supseteq X\),
disjoint from \(Y\). By inclusion-exclusion and (2) the inner sum is
\[
 \begin{aligned}
 \sum_{W\in\mathcal K,\ Y\subseteq W\subseteq\bar U}(-1)^{|W|}
 &=\sum_{J\subseteq Y}(-1)^{|J|}a(\overline{U\cup J})\\
 &=s\sum_{Z\in\mathcal K,\ Z\supseteq U,\ Z\cap Y=\varnothing}
                (-1)^{|Z|}.
 \end{aligned}
\]
Multiplying by \((-1)^{|U|}\) and summing over \(U\) leaves only
\(Z=X\), giving \(s\). Conversely, from (1), inclusion-exclusion
over the vertices \(X^+\cup Y^-\), now allowing overlapping \(X,Y\),
gives
\[
 \sum_{\substack{(U,W)\in D\\ U\cap X=W\cap Y=\varnothing}}
 (-1)^{|U|+|W|}
 =s(-1)^{|Y|}{\bf1}_{X=Y}.
\]
Indeed in the signed sum over subfaces of \(X^+\cup Y^-\) every
coordinate in the symmetric difference contributes zero, and each
coordinate of \(X\cap Y\) contributes \(1-1-1=-1\).
Multiplication by \((-1)^{|Y|}\) gives \(C^3=sI\).

Finally, for the inclusion matrix \(R_{X,Y}={\bf1}_{X\subseteq Y}\)
and sign diagonal \(S_{X,X}=(-1)^{|X|}\), one has
\(R^{-1}=SRS\) and \(C=R^T R^{-1}\).
Consequently \(C^2\) and \(C^{-1}=RSR^TS\) have entries
\((-1)^{|Y|}a(\overline{X\cup Y})\) and
\((-1)^{|Y|}g(X\cup Y)\), respectively. Hence the cube condition
is just (2).

## The homological calculation

The link at \((X,Y)\) in \(D\) is homeomorphic to the order
complex of the open interval \((X,\bar Y)_P\). Indeed subdivide
each simplex by taking the join of the barycentric subdivisions
of its positive and negative parts. This is compatible on overlaps.
Positive vertices are the strict enlargements of \(X\) inside
\(\mathcal K\) disjoint from \(Y\), and negative vertices are the
complements of the strict enlargements of \(Y\) disjoint from \(X\).
The two chains concatenate in the interval exactly when their
enlargements are disjoint.

Under Auslander regularity [Claim 5](../CLAIMS.md) and its proof give
\(\mathbf R\operatorname{Hom}(S_{\bar T},kP)
 \simeq D_kP_T[-h(T)]\), where \(D_k\) is field duality and
\(h(T)\) is the maximum chain length from the bottom. Derived duality
then gives for any strict inclusion \(A\subsetneq B\) just one copy
of \(k\) in \(\operatorname{Ext}^d(S_A,S_B)\), in degree
\(d=h(\bar A)-h(\bar B)\), and zero in all other degrees. Here
\(\operatorname{Hom}(D_kP_{\bar B},D_kP_{\bar A})\) has dimension
one and the target is injective. The usual chain resolution computes
these Ext groups as reduced interval cohomology shifted by two:
its terms for \(S_A\) are sums of \(P_Z\) on chains
\(A=Z_0<\cdots<Z_i=Z\), with the alternating face maps omitting
vertices after \(A\). At each larger label this is the augmented
complex of a cone, and applying \(\operatorname{Hom}(-,S_B)\)
retains exactly the chains ending at \(B\).
In particular every cover has degree difference one by the empty
interval. Thus all maximal chains have the corresponding length, and
the interval cohomology is spherical in top dimension. This proves
the link condition.

Conversely suppose the link condition holds. The only nontrivial
acyclicity tests of [Claim 7](../CLAIMS.md) are on the complexes
\(\mathcal K[\overline{X\cup Y}]\) for faces \(X,Y\) with
\(X\cup Y\notin\mathcal K\), up to barycentric subdivision.
Indeed a complementary face below this intersection would imply
\(X\cup Y\in\mathcal K\). If the union is a face there is already
a cone point. We may replace \(Y\) by \(Y\setminus X\) and assume
\(X,Y\) disjoint.

Work in the link of \(X^+\) in \(D\), a homology sphere all of whose
links are homology spheres. The induced subcomplex on the negative
vertices outside \(X\cup Y\) is the complex to be tested. The
complementary induced subcomplex consists of the pairs
\[
         (U,W),\qquad U\in\operatorname{lk}_{\mathcal K} X,\quad
         W\subseteq Y,\quad U\cap W=\varnothing .
\]
It is contractible. To see this, start with the simplex on \(Y^-\)
and add the nonempty positive faces \(U\) in increasing size, each
time adding the full simplex on \(U^+\cup(Y\setminus U)^-\).
Its intersection with what was constructed earlier is the join of
the boundary on \(U^+\) with the simplex on \((Y\setminus U)^-\).
The latter is nonempty because \(X\cup Y\notin\mathcal K\).
This is a union along a contractible subcomplex.

The complement of an induced subcomplex deformation retracts onto
the complementary induced subcomplex by normalizing barycentric
coordinates there. Alexander duality in the homology sphere therefore
gives acyclicity of the tested complex. Here the sphere is a finite
homology manifold by the link hypothesis, so ordinary Alexander
duality over \(k\) applies. Purity follows inductively since vertex
links are pure and, in positive dimension, connectedness propagates
the dimension along edges. This proves Auslander regularity.
