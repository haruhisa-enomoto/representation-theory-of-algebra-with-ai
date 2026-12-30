# Large coefficients on both ends of a stage arrow

Date: 2026-12-16T13:05:12+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k. Work with left modules over B.
Use the strict torsion pair (t,f) and ambient class K containing t
with the [equal-class property](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).
Lengths |−| are k-dimensions. For a finite stage S in F write
U_i for its negative simples and T_j for its positive simples.
Let M be the unimodular matrix with columns their B-composition
vectors, in this order. Write i→j when Hom_B(U_i,T_j)≠0.
At all sufficiently late stages this graph has at most one arrow
per pair and maximum degree four by Claim 107.

## Statement

Fix finite lists of nonzero modules X_r∈t and Y_s∈f. There is
a constant c>0 such that at **every sufficiently late stage** the
following holds for all combinations

    v = Σ_r x_r[X_r] − Σ_s y_s[Y_s],       x_r,y_s ≥ 0,

with both sums of coefficients positive. The coefficients can be
real. Put m=M⁻¹ v. There is an arrow i→j with

    −m_{U_i} ≥ c min(|U_i|,|T_j|) Σ_r x_r,
     m_{T_j} ≥ c min(|U_i|,|T_j|) Σ_s y_s.                         (1)

The stage threshold and c are independent of the coefficients.
In particular for any fixed nonzero X∈t, Y∈f both signs of the
inverse image of [X]−[Y] grow at least proportionally to the
minimum simple size. They occur already across a single edge
of the graph. Limits in (1) allow either sum of coefficients
to vanish.

## Ranks on arrows

Fix X∈t and Y∈f nonzero. For any arrow choose a nonzero map
a:U_i→T_j. It has full rank by the sign tests on labels.
Consider the two linear maps

    a_*: Ext¹_B(X,U_i) → Ext¹_B(X,T_j),
    a^*: Ext¹_B(T_j,Y) → Ext¹_B(U_i,Y).                            (2)

Their ranks are at least c₀ min(|U_i|,|T_j|) for a constant
c₀>0 independent of the sufficiently late stage and the arrow.

Indeed apply the [single evaluation theorem](2026-12-16-085915-a-single-evaluation-for-independent-morphisms-of-the-tilted-heart.md)
to the identity of X in the tilted heart. It survives modulo
the ideal there by Claim 96. Thus there is a fixed earlier stage
A with a nonzero idempotent e and natural injections

    e W → Hom(X,W[1])=Ext¹_B(X,W)

on modules for sufficiently late stages. Naturality here holds
for A-linear maps between the modules since the injections are
given by postcomposition with evaluation at vectors of e W.
Also dim e W≥c_X |W|. All maps a above are A-linear for late
enough S by the defect test in Claim 95. Restricting a to e
has rank the smaller of the two e-dimensions since a is monic
or epic. This gives the first estimate. Use the theorem over
the opposite algebra with D Y in place of X for the other
estimate. For finite lists take a common c₀. By additivity
the two bounds for direct sums X=⊕ X_r^{x_r}, Y=⊕ Y_s^{y_s}
acquire the factors Σ x_r and Σ y_s respectively.

## Two simultaneous extensions

First take nonnegative integral coefficients with both sums
positive. Separate the negative and positive coordinates of m,
forming

    A = ⊕_L L^{max(−m_L,0)},    D' = ⊕_L L^{max(m_L,0)},

where L runs over the S-simples. Thus [X]+[A]=[Y]+[D'].
Let a_i be the multiplicity of U_i in A and b_j the multiplicity
of T_j in D'. Choose extensions

    ξ: 0 → A → Z → X → 0,       η: 0 → Y → W → D' → 0.

All sufficiently late stage simples are in K, so Z∈K. The
equal-class property gives a nonzero map Z→W. This induces
a nonzero h:A→D' by restriction followed by projection. Indeed
Hom_B(X,D')=Hom_B(A,Y)=Hom_B(X,Y)=0. For example any nonzero
map from a fixed X_r into a long positive label would have to
be onto by relative simplicity. Dually a map from a long
negative label into Y_s would have to be monic. The remaining
vanishings use Hom(t,f)=0. These tests are independent of the
multiplicities.

The induced h satisfies

    h_* ξ=0,             h^* η=0,                                 (3)

since h lifts to W and extends to Z with target D'. The supports
of A and D' are disjoint. Thus the only possible nonzero blocks
of h occur on arrows i→j and are scalar matrices of size b_j
by a_i times the chosen arrow map.

## A cycle of dependencies

Write r_{ij},s_{ij} for the two ranks in (2), now for X,Y with
multiplicities. The vectors of ξ at the a_i copies of U_i are
independent choices of elements of Ext¹_B(X,U_i), with the
analogous freedom for η at the b_j copies of T_j.

At each j and for every subset of its incoming edges satisfying
a_i≤r_{ij}/4 on that subset, we may require **all** the vectors
of ξ there, pushed forward to Ext¹_B(X,T_j), to be jointly
linearly independent. To see nonemptiness of this open condition
order the subset by increasing r_{ij}. At each step the total
number of vectors up to that step is at most the current rank
because there are at most four neighbors. Choose successively
in the indicated images. There are finitely many requirements,
so all can be attained at once. For η impose the same conditions
at i on the pulled-back vectors from subsets of outgoing edges
with b_j≤s_{ij}/4. Take such ξ and η before choosing h.

Keep just the edges with nonzero block of h and their endpoints.
At every remaining j there is a remaining neighbor i with

    a_i > r_{ij}/4.

Otherwise the first equation of (3) and joint independence,
applied to each row of h at j, kill all those blocks. Dually
at every remaining i there is a remaining neighbor j with

    b_j > s_{ij}/4.

Choose one such neighbor at each vertex and direct a step toward
it. There is a directed cycle, possibly just two opposite steps
on the same edge. Choose a vertex of smallest module dimension
on this cycle and its successor. The step **into** the chosen
vertex and the step out give (1) on their common choice of
minimum dimension, using c=c₀/4 and the edge to the successor.
This finishes the integral proof. Homogeneity and closedness
of a finite union of pairs of weak inequalities give the real
assertion.

## Canonical implications

This adds the estimate (1) to the constraints on the graph of
Claim 107. It uses neither bounded basic dimension nor
stabilization of the original interval simples. It does not
give an upper bound for the indicated entries of M⁻¹.
