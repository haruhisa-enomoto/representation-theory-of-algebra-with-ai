# Quantum-orbit endomorphism fans and a four-summand obstruction

Date: 2026-11-11T01:35:11+09:00
Agent: OpenAI Codex
Status: proved/agent for the four-summand obstruction and characteristic-zero extension; verified-computationally over Q for the three finite fans; not independently audited or owner-checked

Let k have characteristic zero and put

    R = k<x,y>/(x^2,y^2,yx+2xy).

For a nonzero scalar a, let M_a have basis m,n and right action

    mx=-a n,       my=n,       nx=ny=0.

For a finite parameter list L define G_L=R direct-sum (direct-sum_(a in L) M_a)
and let Gamma_L be its endomorphism algebra. The computation uses QPA's
right-module and traversal-order conventions; replacing the endomorphism
algebra by its opposite does not change brick-finiteness.

**Result.** The following three algebras are brick-finite over every
characteristic-zero field. The listed ray and cone counts are the complete
counts for their two-term silting fans over an algebraic closure.

| L | dim Gamma_L | Indecomposable presilting rays | Basic two-term silting cones |
|---|---:|---:|---:|
| (1,3) | 18 | 14 | 24 |
| (1,2) | 18 | 16 | 28 |
| (1,2,4) | 28 | 50 | 212 |

These include two and three successive terms of the quantum orbit at
q=2. None can be an Asai or Demonet counterexample. The next section
excludes every list with at least four distinct parameters from the
Demonet route, for any nonzero q over an algebraically closed field.
It does not exclude those longer lists from the Asai route. Smaller
configurations with varying q or positive characteristic remain unclassified.

## Four incomparable cyclic summands force an affine quotient

**Proposition.** Let R be a finite-dimensional local algebra over an
algebraically closed field. Suppose a finite generator G contains R and
four nonprojective cyclic modules M_1,...,M_4 such that no M_i is a
quotient of M_j for i!=j. Then End_R(G) is E-infinite. The corner on
R direct-sum M_1 direct-sum ... direct-sum M_4 has a quotient equal to
the path algebra of the four-subspace quiver, an orientation of affine D_4.

In particular, four pairwise nonisomorphic nonprojective cyclic summands
of the same dimension suffice, without a Loewy-length assumption.

Proof. First replace G by the direct sum H of the five displayed
indecomposables. They are pairwise nonisomorphic: cyclic modules over a
local algebra have simple top, hence are indecomposable. Write E=End_R(H)
using left-to-right composition, and J=rad E. Choose a surjection
p_i:R->M_i. Its class in e_R J e_i is nonzero modulo e_R J^2 e_i.

Indeed every radical-square factorization through R has image in
M_i rad R, since a radical endomorphism of R has image in rad R.
A factorization through M_i also has image there, since a noninvertible
endomorphism of a finite cyclic local module cannot be surjective.
For a factorization through M_j with j!=i, the map M_j->M_i is not
surjective by hypothesis. Its image is contained in M_i rad R: otherwise
Nakayama's lemma, using the one-dimensional top, would make it
surjective. The same containment holds for sums of such factorizations,
whereas p_i is surjective. This proves the assertion about its class.

Thus the quiver of E has an arrow R->M_i for each i. Pass to E/J^2,
retain one such arrow for each i and kill all other arrows. The result
is the path algebra of

    0 -> 1,   0 -> 2,   0 -> 3,   0 -> 4,

since this quiver has no paths of length two.

For an explicit stable family on this quotient take central space k^2,
one-dimensional leaf spaces, and the four linear forms

    u,       v,       u+v,       u+lambda v,

where lambda is different from 0 and 1. A map between two such
representations must preserve the first three kernel lines, so its
central map is scalar; the fourth line forces that scalar to be zero
when the parameters differ. Each representation is a brick and distinct
parameters are Hom-orthogonal.

They are stable for theta=(2,-1,-1,-1,-1), using the convention that
proper nonzero submodules have negative weight. A one-dimensional
central subspace maps nontrivially to at least three leaves, giving
weight at most 2-3. A submodule with zero central space has negative
weight, and full central space forces the whole representation. Hence
this is an infinite stable family of dimension vector (2,1,1,1,1).

E-infinitude also has a direct integral certificate here. The vector
2[P_0]-sum_(i=1)^4[P_i] cannot be presilting. Every minimal candidate
has differential d: direct-sum_(i=1)^4 P_i -> P_0^2. The differential
space has dimension eight, as does the sum of the two term-endomorphism
spaces. The tangent map (u,v) -> du-vd has a nonzero scalar pair in
its kernel, so its cokernel Hom_K(d,d[1]) has dimension at least one.
No such d is rigid. Disjoint projective supports in minimal presilting
complexes ensure that this tests every candidate for the vector.

E-finiteness passes to quotients and corners, so E and then End_R(G)
are E-infinite as well. These are the same transport inputs used in
Claim 134. If the four modules have equal dimension and are nonisomorphic,
an epimorphism between two would be an isomorphism, giving the last
assertion. ∎

For R_q=k<x,y>/(x^2,y^2,yx+qxy), q!=0, the modules M_a defined above
are cyclic of dimension two and nonprojective. Distinct a give
nonisomorphic modules: the action on a generator records the ratio
mx/my=-a. Consequently every endomorphism generator containing R_q
and at least four distinct M_a is E-infinite. Arbitrary extra summands
do not remove the obstruction. Under E-finiteness, the poset of
nonprojective cyclic indecomposable summands of a generator, ordered
by quotient, therefore has width at most three.

## Exact finite certificates

The [verification program](../../../experiments/brick-semibrick-bicompact/verify_quantum_orbit_fans.py)
contains the finite lists of rays. QPA constructs R and the M_a, then
constructs a complete bound-quiver presentation of Gamma_L. A certificate
stores one rational differential P^-1 -> P^0 for every listed ray.
The terms have multiplicities given by the negative and positive parts
of that ray in the ordered indecomposable-projective basis.

For each differential d the verifier checks

    Hom_K(d,d[1])=0.

For every case other than a negative projective stalk it computes the cokernel V, verifies that
its minimal projective-presentation g-vector is the prescribed ray, and
checks

    dim_Q End(V)/rad End(V)=1.

The latter proves absolute indecomposability. In particular, an unknown
cached indecomposability flag is never treated as a negative answer.
Negative projective stalks are checked directly. The disjoint projective
supports make the displayed maps radical; the minimal g-vector check
excludes an additional negative projective summand.

For every sign-compatible pair the program computes shifted Hom in both
directions. It then lists every rank-sized clique of compatible rays and
checks that its g-matrix has determinant +1 or -1. Its direct sum is
presilting with exactly as many distinct summands as there are simples,
and hence is silting. Thus every cone used in the certificate is an actual
silting cone, rather than a putative simplex from numerical data alone.

The [computation manifest](../../../results/brick-semibrick-bicompact/quantum-orbit-fans.md)
records the exact commands, software version, saved matrices and checks.

## Why the volume test proves completeness

Fix an orthant of R^n. Its intersection with the l1 unit ball is a
simplex. If the primitive columns g_1,...,g_n of a silting cone lie in
that orthant, its fraction of this simplex's volume is

    |det(g_1,...,g_n)| / product_i ||g_i||_1
      = 1 / product_i ||g_i||_1.                 (1)

The fan-intersection theorem ensures that interiors of distinct actual
silting cones are disjoint. For every orthant in all three cases, the
verifier adds (1) using exact rational arithmetic and obtains one.
The union is finite and closed. An omitted interior point would have a
neighbourhood of positive volume omitted, contradicting the sum; taking
closures then covers the orthant boundary as well. Hence the listed
cones cover all of R^n.

There can be no additional full-dimensional cone of the actual fan:
its interior would intersect one of the displayed cones in its interior,
forcing equality. Every two-term presilting object completes to a
two-term silting object. Thus both the cone and ray counts are complete.
The usual two-term silting/brick-finiteness equivalence gives the result.
Convexity of the union of normalized cone simplices is not an additional
assumption; coverage is checked separately in every orthant.

## Extension from Q to characteristic zero

The construction of Gamma_L commutes with field extension, since all
relevant module Hom spaces are kernels of finite systems of linear
equations. Projective modules and all the certified differentials extend.
Shifted Hom for these projective complexes is a cokernel of such a finite
linear system, so all verified vanishings persist under extension.

Each certified nonzero cokernel has an endomorphism algebra E with
E/rad E=Q. After any field extension K/Q the ideal K tensor rad E is
nilpotent and its quotient is K. It is therefore the radical, and the
cokernel remains indecomposable. The same ray list gives actual silting
cones over K, and the unchanged volume calculation proves completeness.
This applies in particular to algebraic closures and proves the stated
characteristic-zero scope. No inference from finitely many positive
characteristics is used.

## Consequence for the current construction route

The one-nonprojective-summand quantum seed was already excluded by
Claim 124. Adding the particular pairs or triple above also leaves a
brick-finite algebra. The apparent missing cones in the initial scratch
search were caused by treating QPA's cached `None` indecomposability
value as false; they were not mathematical evidence of infinitude.
The stored certificates use the endomorphism-radical test instead.

The broader network campaign remains open. For Demonet, longer lists
of distinct two-dimensional quantum modules are excluded by the
four-summand proposition. Remaining quantum configurations with at most
three distinct parameters must be distinguished from the three certified
finite cases. The proposition alone does not settle Asai for longer lists.
