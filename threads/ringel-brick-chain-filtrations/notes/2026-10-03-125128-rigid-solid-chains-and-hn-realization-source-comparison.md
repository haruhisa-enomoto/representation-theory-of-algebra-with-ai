# Rigid solid chains and HN realization: exact source comparison

Date: 2026-10-03T12:51:28+09:00
Agent: Codex (constructing agent)

Status: Primary-source comparison completed. Individual numerical visibility
is an established consequence of Fei's rigid Newton-polytope theorem.
The direct any-field proof and the finite fixed-chain criterion below are
proved/agent elementary consequences, not independently audited or
novelty-certified. Universal HN realization of all rigid maximal chains
has NOT been established or refuted here. The stopped lattice-converse
route is not resumed.

## 1. Fix the exact realization problem

Work with finite right modules over kQ, Q a finite acyclic quiver. Fix a
rigid M and an actual maximal chain

    0=M_0 < M_1 < ... < M_r=M in Sol(M).

The recorded rigid theorem gives F_i=M_i/M_{i-1}=B_i^{m_i}, with B_i
exceptional, m_i>0, and Hom(B_i,B_j)=Ext^1(B_i,B_j)=0 for i<j.
The vectors dim B_i are linearly independent. These facts concern a
filtration of ONE M; the sequence need not be a complete forward
Hom-orthogonal sequence for all of mod kQ.

The allowed central charge is ONE additive map on the ORIGINAL heart:

    Z(d)=a dot d + i b dot d,
    a in R^n, b in R^n_{>0}.

Both a and b may be chosen for the prescribed chain. The entries of b
are arbitrary positive numbers on the original simple classes; we do
not assume b=(1,...,1) without loss of generality. After fixing b, only
one real weight a is allowed, not one independently chosen weight per cut.
Shifting exceptional objects and changing the heart is a different problem.

Put phi(X)=arg Z(X)/pi and mu(X)=(a dot dim X)/(b dot dim X).
Our convention is: semistable means phi(N)<=phi(X), equivalently
mu(N)>=mu(X), for every nonzero proper submodule N<X. Stable replaces
these inequalities by strict ones. The chain is HN exactly when its
F_i are semistable and

    phi(F_1)>...>phi(F_r), equivalently mu(F_1)<...<mu(F_r).       (1)

These strict inequalities matter: equal-phase consecutive pieces would
be combined in the HN filtration.

For existence of this HN filtration, semistability of F_i suffices.
Since F_i is a power of B_i, this is equivalent to semistability of B_i.
In fact, for a MAXIMAL solid chain, realization forces B_i to be stable;
F_i itself is stable only if m_i=1. Here is the short refinement argument.
In the abelian finite-length category of semistables of a fixed phase,
if a brick B has only one stable constituent type S, its first and last
Jordan--Hölder factors give a nonzero noninvertible endomorphism unless
B=S. If B is not stable, it therefore has at least two constituent types.
The torsion radical for a simple subobject type in this semistable
category gives a proper nonzero solid cut of B^{m_i}. Lifting it between
M_{i-1},M_i gives a solid cut of M: maps from earlier higher-phase pieces
or to later lower-phase pieces vanish, and the middle Hom vanishes by
that torsion radical. This contradicts maximality. No stability of the
power B_i^{m_i} is required when m_i>1.

## 2. What the primary results do and do not imply

### Igusa and Li--Liu

Igusa, arXiv:1706.06986v2, source/arxiv-source.tex 305--336 uses exactly
Z=a+i b with b strictly positive and the slope convention above.
Theorem C, lines 195--211, concerns whole-category finite HN systems,
complete forward Hom-orthogonal sequences, and nonlinear green paths.
It does not say that every finite exceptional sequence is linearly
realizable in the original heart.

Li--Liu, arXiv:1910.06510v2, source/arxiv-source.tex 689--700, states the
crossing-inequality criterion for a maximal green sequence running from
0 to the WHOLE abelian length category. Its complete labels N_i must
satisfy, for one a and b>0,

    (a dot dim N_i)/(b dot dim N_i)
      < (a dot dim N_{i+1})/(b dot dim N_{i+1}).

The proof at lines 742--769 derives stability of N_i by filtering every
subobject of N_i by the SAME COMPLETE label sequence. This is the
load-bearing hypothesis that a fixed M-chain does not supply.
A fixed chain may extend to an ambient torsion-class chain, but its
additional labels impose additional inequalities; no suitable finite
linear realization of such a completion has been proved here.

Indeed, for our B_i, crossing inequalities alone are always feasible:
for ANY fixed b>0 choose arbitrary increasing numbers s_i, prescribe
a dot dim B_i=s_i(b dot dim B_i), and extend linearly, using independence
of the dim B_i. This proves only the desired order, not semistability.

### Standard exceptional-sequence constructions

Macri, *Stability conditions on curves*, arXiv:0705.3794v1,
source/arxiv-source.tex 480--489, 531--540 and 585--591, constructs a
heart from a COMPLETE Ext-exceptional collection, and after suitable
shifts makes its exceptional objects stable. This is a theorem about
the constructed heart. Neither its simple objects nor its positivity
condition is automatically that of the original module category.
It cannot be used as a fixed-heart realization theorem without proving
that extra identification. The source works over C.

Derksen--Weyman, *The Combinatorics of Quiver Representations*,
arXiv:math/0608288v2, source/stab.tex 1886--1897, supplies stability
for an individual Schur root using a suitable weight. It does not give
one common weight and the prescribed phase order for all our labels.
Its HN stable-decomposition discussion, lines 2200--2245, gives a
Schur-sequence necessary condition; it is not the unrestricted converse
required here. The field in this source is algebraically closed.

Conclusion of this comparison: the question is NOT shown to be automatic
by these results. This is not a proof that automatic realization fails,
nor an exhaustive claim that no other known theorem answers it.

## 3. A known positive fact: every individual rigid cut is numerical

Let P(M)=conv{dim N : N<=M}, the polytope of actual submodule dimensions.
Over C, Fei's *Combinatorics of F-polynomials*, arXiv:1909.10151v3,
source/Combinatorics-of-F-polynomials-07-31-21.tex 833--885,
Theorem labelled T:acyclicv, gives the
rigid vertex criterion gamma perpendicular (dim M-gamma). The standard
vertex-submodule/torsion-part interpretation is recalled in Fei,
arXiv:1911.10513v6,
source/tropical-F-general-P-2-15-2023.tex 1213--1224.

Together with rigidity, these identify the vertices with solid cuts.
Thus the INDIVIDUAL numerical visibility of rigid solid cuts is already
known in this setting. We are not proposing this as a new theorem.

Here is an elementary proof for actual submodules over any field, also
giving a useful weight without an algebraic-closure inference. For a
solid U set Q_U=M/U and define the Euler weight

    theta_U(d)=<dim U,d>-<d,dim Q_U>.                    (2)

For any N<=M, hereditary rigidity gives Ext^1(N,Q_U)=0 and
Hom(U,M)=End(U). Therefore

    theta_U(dim N)
      =dim Hom(U,N)-dim Ext^1(U,N)-dim Hom(N,Q_U)
      <=dim End(U)=theta_U(dim U).

Equality forces Hom(U,N)=Hom(U,M) and Hom(N,Q_U)=0. The first condition
makes the inclusion U->M factor through N, so U<=N; the second makes
the inclusion N->M factor through U, so N<=U. Thus U is the UNIQUE
maximizer of (2), even among all actual submodules.

Conversely, expose a vertex by theta with a unique maximizing dimension
vector. Two maximizing submodules have maximizing sum and intersection,
by additivity of theta, so their equal dimension forces equality.
Let U be this unique maximizing submodule. A nonzero map U->M/U has
image I which is both a quotient of U and a submodule of M/U.
Maximality gives theta(I)>=0 from its kernel in U and theta(I)<=0
from its inverse image in M. Thus theta(I)=0 and the proper kernel
is another maximizer, a contradiction. Hence U is solid.

Consequently, over any field,

    P(M)=conv{dim U : U in Sol(M)},                     (3)

and the indicated solid dimensions are precisely its vertices.
This proof is a source-compatible elementary corollary, not a claim of
priority over the Newton-polytope literature.

## 4. Exact fixed-chain criterion using only Sol(M)

Write d_i=dim M_i and beta_i=d_i-d_{i-1}. For each w=dim W with
W in Sol(M), define

    E_i(w)=(b dot beta_i)(a dot (w-d_{i-1}))
             -(a dot beta_i)(b dot (w-d_{i-1})).

Then the prescribed chain is the HN filtration for Z=a+i b if and only if

    b_j>0 for every vertex j,
    (a dot beta_i)/(b dot beta_i)
       <(a dot beta_{i+1})/(b dot beta_{i+1}) for every i,
    E_i(w)>=0 for every i and every W in Sol(M).         (4)

This is the usual HN polygon support condition specialized via (3).
It is a finite criterion on the actual solid lattice with dimension
labels. It eliminates the need to test all subobjects of every B_i;
it is not a new general central-charge theorem.

Proof of sufficiency: (3) extends each linear inequality E_i>=0 from
solid vertices to every submodule dimension of M. For a submodule
C of F_i, its inverse image N between M_{i-1},M_i satisfies
dim N-d_{i-1}=dim C. Thus E_i(dim N)>=0 is exactly
mu(C)>=mu(F_i). The factors are semistable, and the strict inequalities
supply their HN order.

Proof of necessity: for any N<=M, intersect N with the prescribed HN
chain. Its successive factors C_j are submodules of F_j. Put
s_j=mu(F_j). Semistability gives mu(C_j)>=s_j for nonzero C_j.
For fixed i,

    (a-s_i b) dot dim N
      >=sum_j (s_j-s_i)(b dot dim C_j)
      >=sum_{j<i}(s_j-s_i)(b dot beta_j)
       =(a-s_i b) dot d_{i-1}.

The second inequality uses C_j<=F_j, b>0, negative coefficients for
j<i and nonnegative coefficients for j>=i. This is E_i(dim N)>=0.

For a fixed b, all conditions on a are linear, with strict separation
between adjacent factors. In a finite system those strict inequalities
can be normalized to margin at least 1 by a positive rescaling of a.
Thus a fixed-b obstruction has a finite linear infeasibility certificate.
Allowing b to vary is a genuinely different feasibility problem;
b=(1,...,1) is not substituted without justification.

Geometrically, the points (b dot dim N,a dot dim N) have the prescribed
chain as their lower HN boundary. Each cut separately has an exposing
weight by (2); (4) asks whether the supporting weights can all lie on
one line a-t b in the correct order. Separate numerical visibility does
not by itself prove simultaneous straight-line visibility.

No counterexample to (4) for every b>0 was obtained, and no proof that
(4) is always feasible for rigid maximal chains was obtained. Claiming
one of those answers from independence of exceptional dimensions would
discard the E_i inequalities and repeat the whole-category/fixed-object
confusion identified above.

## 5. Scope of the checkpoint and next discriminator

The deliverable is the exact source boundary, the known individual-cut
corollary, and criterion (4), not a universal realization theorem.
An appropriate next discriminating task is to take a structurally chosen
rigid M and a maximal chain and either construct a,b satisfying (4), or
produce an obstruction valid for ALL b>0. Failure at the classical
choice b=1 alone would not refute the question. A symbolic obstruction
or a structural feasibility argument is preferable to an example census.

Fei's arXiv:1911.10513v6, lines 1864--1871, already gives an edge-path
filtration that is not HN, but over a quiver WITH POTENTIAL and with
nonzero Hom between nonconsecutive factors. It does not answer the
rigid acyclic question, whose forward Hom vanishing is already proved.

No broad enumeration, numerical search, verification script, data/ output,
manuscript edit, or new conjecture campaign was undertaken.

## Exact source links and canonical consequences

- [Igusa, 1706.06986v2](https://arxiv.org/abs/1706.06986v2)
- [Li--Liu, 1910.06510v2](https://arxiv.org/abs/1910.06510v2)
- [Macri, 0705.3794v1](https://arxiv.org/abs/0705.3794v1)
- [Derksen--Weyman, math/0608288v2](https://arxiv.org/abs/math/0608288v2)
- [Fei, 1909.10151v3](https://arxiv.org/abs/1909.10151v3)
- [Fei, 1911.10513v6](https://arxiv.org/abs/1911.10513v6)
- [Rigid solid-lattice theorem and its review scope](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md)
- [Previous assessment](2026-10-03-123238-ar-duality-lattice-attempt-and-research-assessment.md)

Update the ledger from “not yet undertaken” to the precise comparison
and criterion. Keep the universal realization assertion unresolved here,
with no novelty certification. Keep the lattice=>compatibility route
stopped and Claims 37--39 unchanged. Do not append a catalog theorem for
a standard HN-polytope reformulation or the already known vertex theorem.
