# Gamma positivity for radical-square-zero algebras

Date: 2026-09-11T20:21:24+09:00
Agent: /root
Status: proved/agent; finite checks and a rational QPA certificate as specified below

The owner authorized a directed attack on h-log-concavity and gamma
nonnegativity after discussing the eight-vertex real-rootedness counterexample.
The attack gives a positive theorem ruling out radical-square-zero algebras
for the second target, and an obstruction to one possible log-concavity proof.
Neither general target is resolved.

## Theorem

Let k be algebraically closed and A a tau-tilting finite finite-dimensional
k-algebra with rad(A)²=0. The gamma-polynomial of its support tau-tilting
complex has nonnegative integer coefficients. In a basic presentation
A=kQ/J², its gamma-polynomial is coefficientwise nondecreasing under
adding arrows or vertices, provided the larger algebra is tau-tilting
finite. Equivalently, deleting arrows or vertices cannot increase any
gamma coefficient. Missing coefficients are interpreted as zero.

The quiver need not be a tree or acyclic, and A need not be representation
finite. Loops are allowed. The theorem does not assert h-log-concavity or
a Boolean decomposition of the wide lattice.

On the other hand, even a representation-finite radical-square-zero
C-algebra can have a gamma-vector which is not log-concave. A 23-dimensional
example on twelve vertices has gamma-vector (1,67,485,1053,578,48,4), with
48²−578·4=−8. Its h-vector is strictly log-concave.

## Polynomial conventions and Dynkin input

For an algebra with n simples, let h_A(x) count semibricks by cardinality.
This is the h-polynomial of its support tau-tilting complex. Define
G_A(z) by

```text
h_A(x)=(1+x)^n G_A(x/(1+x)²).
```

These conventions use Aoki–Higashitani–Iyama–Kase–Mizuno, *Fans and polytopes
in tilting theory I: Foundations*, arXiv:2203.15213v4,
`source/arxiv-source.tex`, lines 1370–1374 and 1605–1617. The source's
log-concavity question concerns h, not G. Direct products multiply both
polynomials. Adding an isolated vertex multiplies h by 1+x and leaves G
unchanged.

For hereditary Dynkin algebras the h-polynomials are the generalized
Narayana polynomials. The needed rank-preserving dictionary is
Ingalls–Thomas, *Noncrossing partitions and representations of quivers*,
arXiv:math/0612219v4, locally `math-0612219v4/source/rep23comp.tex`,
lines 359–365, 1975–2020 and 2181–2191: the Coxeter product of the r
relative simples has reflection length r. Fomin–Reading, *Root systems
and generalized associahedra*, arXiv:math/0505518v3,
`source/rsga_final.tex`, lines 5380–5392, 5425–5436 and 5457–5470,
give the formulas and identify the coefficients with noncrossing ranks.

Write p_n=G_(A_n), with p_0=p_1=1, and put C_j=binom(2j,j)/(j+1).
The A and D formulas give

```text
p_n(z)=Σ_j binom(n,2j) C_j z^j,
d_n(z):=G_(D_n)(z)=b_n(z)−n z p_(n−2)(z),
b_n(z)=Σ_j binom(n,2j) binom(2j,j) z^j.
```

For the D formula, transform the source identity
N(D_n,x)=N(B_n,x)−n x N(A_(n−2),x). The gamma transform of the type B
Narayana polynomial is b_n. We also use the harmless extensions
d_0=d_1=d_2=1 and d_3=p_3. Thus d_3 describes the three-vertex path,
viewed as a central vertex with two short leaves and no long arm.

With P(t)=Σ_(n≥0) p_n(z)t^n and
R(t)=1/sqrt((1−t)²−4zt²), the binomial/Catalan formulas imply

```text
P=1+tP+zt²P²,
Σ_(n≥0) b_n t^n=R,
D(t):=Σ_(n≥0) d_n t^n
     =R−zt²(tP'+2P)
     =t/2+[1−t/2+(1−4z)t²/2]R.
```

All series are formal in t with polynomial coefficients in z.

## Edge inclusion–exclusion

First remove loops. On a representation of kQ/J², the action of a loop
at v, extended by zero at other vertices, is an A-endomorphism: every
composition with an arrow is zero. It squares to zero, so on a brick
it must vanish. Removing all loops therefore changes neither the brick
Hom category nor h or G. Parallel arrows between different vertices are
impossible here, because the Kronecker quotient is tau-tilting infinite.

Fix the loopless quiver and its vertex set V. For an arrow subset F let
G(F) denote the gamma-polynomial of k(V,F)/J². All these quotients are
tau-tilting finite. Define its edge inclusion–exclusion coefficient

```text
w(F)=Σ_(T⊆F) (−1)^(|F|−|T|) G(T).
```

Then G(E)=Σ_(F⊆E) w(F), where E is the full arrow set.

Suppose F has a vertex v with both incoming and outgoing arrows. For
every T⊆F, the [zero-node identity](2026-09-11-175852-wide-lattice-gluing-at-zero-nodes.md)
gives, after gamma transformation,

```text
G(T)=G(T without incoming arrows at v)
    +G(T without outgoing arrows at v)
    −G(T without any arrows at v).
```

All three terms retain the same vertex set. The last term can also be
viewed as the vertex-deletion quotient, since an isolated vertex has
gamma-polynomial 1. In the alternating sum defining w(F), the first
term cancels in pairs on any fixed incoming arrow of F; the second
cancels on an outgoing arrow; the third cancels on either. Hence w(F)=0.

Every potentially nonzero F therefore has only sources, sinks and
isolated vertices. Its algebra is hereditary. A hereditary algebra is
tau-tilting finite precisely in Dynkin type: a non-Dynkin connected
acyclic quiver has infinitely many exceptional preprojectives, whereas
Dynkin type is representation finite. Thus the nonisolated components
of F are bipartite orientations of A, D or E trees. Disconnected components
factor in the definition of w, and an isolated vertex contributes 1.

It remains to prove that the edge inclusion–exclusion weight w_X(z) of
each connected Dynkin tree X has nonnegative coefficients. Its
orientation does not matter, since every edge-deleted forest is still
hereditary of the same Dynkin types.

## Positive weights in type A

Set a_n=w_(A_n), with a_1=1. An edge subset of a path partitions it into
consecutive nonempty intervals. Summing their products gives p_n.
Consequently

```text
P(t)=1/(1−Σ_(n≥1) a_n t^n).
```

The quadratic equation for P now gives

```text
Σ_(n≥1) a_n t^n=1−1/P=t+zt²P.
```

Thus a_n=z p_(n−2) for n≥2. All its coefficients are nonnegative integers.

## Positive weights in type D

For m≥1 set b'_m=w_(D_(m+3)), and put b'_0=a_3=z. Write
B(t)=Σ_(m≥0) b'_m t^m. View the D_(m+3) tree as a central vertex with
two short leaves and a long arm of m vertices. In an edge subset, let r
be the length of the initial long-arm segment in the central component.
That component contains zero, one or two short leaves, contributing
a_(r+1), 2a_(r+2), or b'_r respectively. The remaining long-arm forest
contributes p_(m−r). Hence

```text
(D−1−t−t²)/t³ = P [1+z(t+2)P+B].
```

Put u=tP. The equation for P becomes P=1+u+zu² and t=u/P;
also R=P/(1−zu²). Substituting the expression for D and simplifying gives

```text
B = z(1+u)(1+2zu)P/(1−zu²),     u=tP.
```

Every factor on the right has nonnegative integral coefficients as a
formal t-series: expand the denominator geometrically. Thus every
w_(D_n), for n≥4, is coefficientwise nonnegative. This proves the entire
D family; the finite checks through D12 are only sanity checks. The
verifier also checks the displayed rational simplification symbolically.

## Exceptional weights and conclusion

Edge inclusion–exclusion using the source's E-polynomials gives

```text
w_E6 = 7z+33z²+10z³,
w_E7 = 16z+119z²+98z³,
w_E8 = 44z+472z²+731z³+103z⁴.
```

These involve respectively 32, 64 and 128 edge subsets. Each subset is
a disjoint Dynkin forest, so its gamma-polynomial is the product of the
listed Dynkin inputs; no module enumeration is involved. The
[exact verifier](../../../experiments/brick-conjectures/screen_radical_square_zero_positivity.py)
checks all terms of these finite identities.

We have proved the positive expansion

```text
G_A(z)=Σ_(F⊆E, every vertex a source or sink in F)
            product_(nonisolated components X of F) w_X(z).
```

The empty product is 1. Removing arrows simply removes summands;
removing a vertex removes all incident arrows and then an irrelevant
isolated vertex. This proves positivity and the monotonicity assertion.
Morita reduction to a basic algebra preserves radical-square-zero and
the semibrick cardinality polynomial, completing the stated scope.

## Gamma log-concavity fails in rank twelve

Let A=CQ/J² have arrows

```text
1→0, 1→2, 1→4, 0→5, 8→0, 0→10, 0→11,
3→2, 5→6, 7→6, 8→9.
```

Its three maximal alternating pieces have supports

```text
{0,1,2,3,4,8,9}: E7,
{0,5,10,11}: D4,
{5,6,7}: A3.
```

The first two meet only at 0, and the last two only at 5. As in the
original counterexample, the zero relations and a choice of complements
at each gluing vertex split every indecomposable into one of these
hereditary pieces. There are 63+12+6−2=79 indecomposables, all bricks.
The algebra has dimension 12+11=23.

The zero-node recursion and a direct rational QPA Hom-table count agree:

```text
h=(1,79,1221,8168,29011,60177,76386,60177,29011,8168,1221,79,1),
gamma=(1,67,485,1053,578,48,4).
```

The 79 explicit rational representatives have distinct dimension vectors
and one-dimensional endomorphism spaces. Rational scalar extension to C
preserves the Hom dimensions; Dynkin completeness gives precisely those
79 indecomposables over C. The certificate verifier recomputes all 6,241
Hom dimensions and independently counts all semibricks by ordered clique
enumeration. It checks the gamma expansion and 48²−578·4=−8 exactly.
This is an auxiliary counterexample to gamma-log-concavity, not a
refutation of either owner-selected assertion. No identified source
conjecturing gamma-log-concavity for this class is claimed.

There is also a short polynomial verification independent of QPA. Let R
be the six-vertex union of the D4 and A3 pieces. The Dynkin formulas and
zero-node gluing give

```text
G_R = (1+8z+2z²)(1+z)+(1+3z)²−(1+3z)(1+z)
    = 1+11z+16z²+2z³,
G_(R−0)=1+3z,
G_(E7−0)=(1+6z+2z²)(1+z).
```

Since G_E7=1+56z+245z²+140z³, a second gluing gives directly

```text
G_A=(1+56z+245z²+140z³)(1+3z)
    +(1+6z+2z²)(1+z)(8z+16z²+2z³),
```

which expands to the stated gamma-polynomial.

## Log-concavity search and remaining scope

The complete oriented-tree screen in ranks 2 through 12 has 219,511
tau-tilting finite cases modulo directed isomorphism and global opposite.
All have strictly log-concave h-vectors. The screen uses the exact zero-node
recursion, factoring disconnected graphs and recognizing Dynkin types at
the bipartite leaves. No partial module list is used.

Two additional finite families also give no failure:

* All source–sink pairs of rooted bipartite A2–A20, D4–D20 and E6–E8
  diagrams: 314 distinct rooted polynomial pairs and 49,454 distinct
  resulting h-polynomials, with rank at most 39.
* Attach one identical rooted Dynkin gadget at every vertex of a
  bipartitely oriented A_n path, with the gadget root having the opposite
  source/sink role. Use all 62 distinct rooted polynomial gadgets from
  A2–A8, D4–D8 and E6–E8, and 1≤n≤30: 1,860 specified cases, of rank
  at most 240.

For the second family, write g=G_B, d=G_(B−v), e=g−d. Repeated zero-node
gluing gives G=Σ_(T⊆[n]) G_(A_n[T]) d^|T| e^(n−|T|). The checker evaluates
this by decomposing T into consecutive runs. Thus the large ranks do not
require exponential module enumeration. These are specified families,
not a classification of algebras through rank 240.

The [manifest](../../../results/brick-conjectures/radical-square-zero-positivity.md)
records commands, software, per-rank counts, certificates and data paths.
The former scratch runs were preserved, not rerun merely to duplicate
their outputs. All finite jobs completed. The general h-log-concavity
question remains open even in radical square zero here; repeated positive
tests do not supply a proof. Gamma negativity must be sought beyond
radical square zero (and beyond any class with the same semibrick counts).

One further screen goes outside radical square zero: all connected cyclic
Nakayama C-algebras with 2≤n≤10 simples, at the level of brick polynomials.
An indecomposable uniserial module is a brick exactly when its length is
at most n. For larger length, shifting the cyclic composition sequence
by n gives a nonzero nilpotent endomorphism; for length at most n the
standard interval representation has scalar endomorphisms. Thus replacing
each projective length c_i by min(c_i,n) preserves the whole brick Hom
category. The capped series still satisfies c_(i+1)≥c_i−1 and c_i≥2.

The exact rational QPA screen enumerated every such capped Kupisch series
modulo rotation: 66,009 presentations in total. It computes one universal
n²-brick Hom table for kC_n/J^n and restricts to lengths l≤c_i at each
top i. Every tested h-vector is strictly log-concave and every gamma-vector
is nonnegative. The integral interval representatives and their complete
uniserial classification justify scalar extension to C. This covers
arbitrarily large Loewy lengths for the stated ranks by capping; it is
not a proof for unbounded rank or for other representation-finite algebras.

The source-paper forward-citation audit completed on both Semantic Scholar
and OpenAlex, returning 23 deduplicated records. No settlement was identified
among those leads or the focused public searches. Graph coverage is not
universal, and no publication-priority claim is made for this positive theorem.

## Canonical implications

Record the radical-square-zero theorem and the gamma-log-concavity
obstruction at proved/agent status. Both owner-selected general questions
remain open; no new full-pool resolution or allocation is counted. This
directed investigation is separate from the other session's current Wang
attack. No manuscript is edited, and no new thread is created.
