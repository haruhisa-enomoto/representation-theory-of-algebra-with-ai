# Related conjectures for the nonreal example

Date: 2026-09-11T19:58:33+09:00
Agent: /root
Status: proved/agent, using the established example of Claim 39

Let A=CQ/J² have arrows 0→1, 0→2, 0→3, 4→0, 4→5, 4→6,
7→6. Use representations in the displayed directions, realized as right
modules as in the [original proof](2026-09-11-162327-finite-wide-rank-polynomials-need-not-be-real-rooted.md).
Write Δ for its support tau-tilting complex, a flag simplicial 7-sphere.
Its h-vector is (1,31,231,689,980,689,231,31,1).

## The neighboring positivity assertions hold

Aoki–Higashitani–Iyama–Kase–Mizuno, *Fans and polytopes in tilting theory I:
Foundations*, arXiv:2203.15213v4, `source/arxiv-source.tex`, lines
1605–1624, ask separately for real-rootedness, log-concavity, and gamma
nonnegativity. Their flag assertion is at lines 1329–1340; the sphere
property is also recalled immediately after the proof of the h-vector
interpretation, at lines 1547–1549.

For this h-vector the seven differences h_i²−h_(i−1)h_(i+1) are

```text
730, 32002, 248341, 485679, 248341, 32002, 730.
```

Thus it is strictly log-concave. Its gamma-vector is (1,23,65,28,4),
as follows directly from the expansion

```text
h(t)=(1+t)^8+23t(1+t)^6+65t²(1+t)^4+28t³(1+t)²+4t⁴.
```

It satisfies Gal's nonnegativity assertion and Charney–Davis:
(-1)^4 h(-1)=4>0. For the latter's precise sphere dimension and sign,
see Gal, *Real Root Conjecture fails for five and higher dimensional
spheres*, arXiv:math/0501046v1, `source/arxiv-source.tex`, lines 359–369.
Gal already refuted the unrestricted flag-sphere real-root conjecture
in that paper; this example supplies an algebraic realization of failure,
not a first refutation of that older assertion. The official arXiv pages
were checked during this investigation; no new publication-priority claim
or general conjecture resolution is made.

The [existing Boolean certificate](2026-09-11-175015-boolean-blocks-and-the-nonreal-wide-polynomial.md)
also proves the wide lattice has a symmetric Boolean decomposition and
is strongly Sperner. These properties concern the wide lattice, whereas
Gal's assertion concerns Δ.

## A balanced flag realization of the gamma-vector

Nevo–Petersen, *On gamma-vectors satisfying the Kruskal–Katona inequalities*,
arXiv:0909.0694v3, `source/arxiv-source.tex`, lines 626–628 and 653–667,
state the stronger balanced-complex prediction and ask for a flag-complex
realization. The following explicit construction satisfies both for Δ.
Here f includes the empty face, so f=(1,f_0,f_1,f_2,f_3).

Take the clique complexes of these graphs:

* G1 is the complete multipartite graph with part sizes (2,2,1,1).
* G2 is the complete multipartite graph with part sizes (2,2,4).
* G3 is K_(6,6) with three disjoint edges removed.

Glue G1 and G2 along one edge joining their first and second parts.
Then attach G3 at a single vertex in the first part of G1, identified
with a vertex in the first part of G3. Add no other identifications or
edges. Call the resulting graph G and its clique complex Γ.

Color each multipartite part by its index, and use colors 1 and 2 on
G3. The identifications respect colors. This is a proper four-coloring,
and G1 contains a 4-clique, so Γ has dimension three and is balanced.
It is flag by construction. Every clique lies in one of the three pieces:
vertices belonging exclusively to different pieces are nonadjacent.

The face polynomials of the pieces are

```text
F1(t)=(1+2t)²(1+t)²=1+6t+13t²+12t³+4t⁴,
F2(t)=(1+2t)²(1+4t)=1+8t+20t²+16t³,
F3(t)=1+12t+33t².
```

Subtract the common edge complex and then the common vertex complex:

```text
FΓ(t)=F1(t)+F2(t)−(1+t)²+F3(t)−(1+t)
     =1+23t+65t²+28t³+4t⁴.
```

This is an elementary construction and proof, independent of search or
module computations. A direct temporary enumeration of cliques through
size five also returned (1,23,65,28,4,0), with every edge properly colored;
the multiplication and gluing identities above are the durable evidence.
No purity condition on Γ is imposed in the cited source definition.

Consequently this example satisfies the Kruskal–Katona and
Frankl–Füredi–Kalai predictions, and even admits a realization that is
simultaneously flag and balanced. No other general conjecture is resolved.

## The convex g-polytope hypothesis fails

Let P_i denote the indecomposable projective at vertex i. The radical
of P_0 is P_1⊕P_2⊕P_3. The inclusion

```text
P_1⊕P_2⊕P_3 → P_0
```

is the minimal right add(⊕_(i≠0) P_i)-approximation of P_0: Hom(P_i,P_0)
is one-dimensional for i=1,2,3 and zero for every other i≠0, by the
path basis and the displayed orientation. Right mutation of A[1] at
P_0[1] therefore gives a two-term silting complex with exchange triangle

```text
X → (P_1⊕P_2⊕P_3)[1] → P_0[1] → X[1],
```

where X is the two-term complex (P_1⊕P_2⊕P_3 → P_0) in degrees −1,0.
The middle term has three indecomposable summands. Aoki et al., the same
source, lines 3073–3098, characterize g-convexity for a g-finite algebra
by requiring at most two summands in every exchange middle term.
It follows that A is not g-convex.

Thus the nonreal h-polynomial cannot be transferred directly through this
g-polytope to assertions about Ehrhart h*-polynomials of convex reflexive
polytopes. This does not rule out some other lattice-polytope realization
of the same polynomial, or polytopality of the abstract complex Δ.

## Canonical implications

Claim 39 is strengthened by strict h-log-concavity, the balanced flag
gamma realization, and nonconvexity of its g-polytope. The counterexample
does not refute the neighboring assertions checked here. The general
Boolean and positivity questions are not resolved by this single example.
No new campaign target is allocated, and no manuscript is edited.
