# Discovery dossier: pure grade does not stabilize higher-Ext iteration

Date: 2026-10-03T02:37:20+09:00
Agent: Codex (Astra, high)
Authority: dot's bounded autonomous question-discovery delegation.
Status: proved/agent for the explicit construction; not independently audited
or owner-checked. Known mechanisms and computational scope are separated below.
No manuscript work, standalone campaign, model change, or broad example scan.

## Question selected and why

The existing higher double-Ext triangle identity gives a split inclusion

    N -> Ext^n(Ext^n(N,A),A)

when N is a suitable first Ext image; sides alternate. The thread's
opportunity list suggests stabilization of alternating iterates as a route
to a better duality. Finite length of each term does not bound the lengths
of the whole sequence. The natural question tested here is:

    If every successive Ext^n image remains pure of the SAME positive
    grade n, must these split inclusions eventually become isomorphisms?

An answer distinguishes control of grade from control of biduality defects.
It matters because Gelinas's higher Auslander--Bridger sequence separates
injectivity from bijectivity of higher evaluation, with different syzygy
consequences. The question is not a new invariant or a famous-conjecture
allocation.

Two other leads were screened, not attacked. The AR-only prescribed-middle
problem already has an explicit unresolved incidence obstruction and a
recent owner-directed string/CE programme; another small AR benchmark would
repeat its recorded route. General finite-waist classification with relations
has a real gap but no comparably specific mechanism beyond the existing path
and rectangle tests. The grade-versus-stabilization tension gives a sharper
single test and an existing owning thread.

## Known results and prior failed routes

1. Gelinas, The depth, the delooping level and the finitistic dimension,
   arXiv:2004.04828v1, Proposition 2.19 (local source/depth.tex 1034--1044,
   label propositionreflexivesequence) distinguishes injective higher
   evaluation from bijective higher evaluation. Its following corollary,
   lines 1093--1102, label corollaryreflexivesequence, gives the respective
   one-step and two-step stable syzygy splittings. The section credits
   Hoshino--Nishida for the preceding higher sequence.
2. The same source, lines 1130--1153, formulates the higher triangle identity
   as an analogue of the ordinary section-retract M* -> M*** -> M*.
   The repository's proof of that identity is an input at its existing
   agent-proof status; it does not assert that either map is an isomorphism.
3. Huang--Qin, Homological Behavior of Auslander's k-Gorenstein Rings,
   arXiv:math/0409161v2, Corollaries 3.4--3.5, local
   source/arxiv-source.tex 817--858, supplies actual Ext duality at the
   TOP self-injective dimension under quasi-Auslander-Gorenstein hypotheses.
   This is a known positive range with additional ring-level hypotheses.
   It cannot be inferred merely from purity of a selected orbit.
4. The same paper's Theorem 3.2, lines 695--796, controls diagonal triple
   Ext vanishing under quasi-infinity-Gorenstein hypotheses. Its degree-zero
   part explicitly uses reflexivity of dual modules in that setting.
5. The previous thread counterexample is a hereditary branching quiver:
   a first Ext image has a grade-zero submodule despite itself having grade
   one. It blocks extension of purity to quasi-Gorenstein rings, but does
   NOT test stabilization when every term really is pure.
6. The previous large searches sought an adjacent-vanishing/hosted-simple
   separation and were negative. None is rerun: this test addresses a
   different question and has a symbolic mechanism.

The ordinary dual calculation and the tensor-resolution identity below are
standard homological algebra. The contribution here is their explicit use
to test the selected positive-grade stabilization expectation. This is not
a claimed new tensor or duality theory. The focused literature check does
not certify priority for the exact example.

## Smallest useful mechanism tested: one nine-dimensional algebra

Let k be ANY field and

    R=k[u,v]/(u,v)^2,  H=k(a -> b),  A=R tensor_k H.

Thus A is the triangular two-by-two algebra over the three-dimensional
local algebra R, and dim_k A=9. All starting modules are right modules.

Let S=R/(u,v). Its ordinary ring dual is

    Hom_R(S,R)=soc R=(u,v) isomorphic to S^2.

The left/right distinction for R disappears because R is commutative.
More generally Hom_R(S^m,R) is isomorphic to S^(2m).
This familiar non-Gorenstein growth is the seed, not a new result.

Let P,Q denote the simple RIGHT H-module at a and the simple LEFT
H-module at b, respectively. Directly from the two-vertex projective
resolutions,

    Hom_H(P,H)=0,    Ext_H^1(P,H)=Q,    Ext_H^j(P,H)=0 for j!=1,
    Hom_(H-op)(Q,H)=0, Ext_(H-op)^1(Q,H)=P.

For every finite right R-module X, tensor a projective resolution of X
with the length-one projective resolution of P. Its total complex is a
projective A-resolution of X tensor P. Termwise finite projectivity gives

    Hom_A(P_R tensor P_H,A)
      = Hom_R(P_R,R) tensor Hom_H(P_H,H).

Taking cohomology over the field k, the second factor has cohomology in
degree one only. Hence, naturally as left A-modules,

    Ext_A^j(X tensor P,A)
      = Ext_R^(j-1)(X,R) tensor Q       for j>=1,
    Hom_A(X tensor P,A)=0.

The opposite-side formula replaces Q by P. This supplies a proof of
the particular tensor identity used here, rather than leaving its
module structure to a dimension calculation.

Start M_0=S tensor P and define M_(j+1)=Ext^1(M_j,A), alternating sides.
Induction gives

    M_(2i)   = (S tensor P)^(2^(2i)),
    M_(2i+1) = (S tensor Q)^(2^(2i+1)).

Therefore length(M_j)=2^j for every j>=0.

Every M_j is semisimple, supported on a single simple of grade one.
Every nonzero submodule is another sum of that simple and has grade one.
Thus ALL iterates are pure of grade exactly one. The same remains true
of every nonzero direct summand.

For j>=1, M_j is a first Ext image of the grade-one module M_(j-1),
and its opposite grade is one. The established higher triangle identity
therefore makes the canonical higher evaluation

    sigma_1(M_j): M_j -> M_(j+2)

a split monomorphism. It is never surjective because the lengths are
2^j and 4*2^j. Its complement is semisimple of length 3*2^j and still
has grade one. Growth is not caused by a low-grade impurity submodule,
nor can the complement simply be classified as a higher-grade error.

This answers the chosen stabilization expectation NEGATIVELY, including
eventual stabilization, over every field. The argument does not need
a family search or a classification of all A-modules.

## Why the known duality theorems are not contradicted

The chosen algebra is not assumed Auslander-Gorenstein. In fact its
self-injective dimension is infinite. The minimal R-resolution of S
has terms R^(2^i); after applying Hom_R(-,R), one obtains

    dim Ext_R^i(S,R)=3*2^(i-1) for i>=1.

The same tensor-resolution identity makes Ext_A^(i+1)(M_0,A) nonzero
for every i>=1. Thus Huang--Qin's finite top-self-injective-dimension
duality does not apply. Also these nonzero higher Ext modules are still
sums of the grade-one simple on the opposite side, so the full Auslander
strong-grade inequalities fail in higher degrees.

No claim is made here that objectwise purity can replace the ring-level
n-Gorenstein hypotheses of the existing purity theorem, or that the
counterexample satisfies those hypotheses. Conversely no new threshold
for stabilization under finite-level Auslander conditions is asserted.

## Exact finite evidence

The sole computed algebra is the displayed nine-dimensional A, with
loops u,v at a, loops p,q at b, and c:a->b. Relations are all four
loop products at each vertex and

    uc=cp, vc=cq.

The opposite presentation reverses c and the commutation relations.
Source-faithful qpa-rust 0.1.0 checks, over GF(2) and GF(5), the simple
orbit supports and their multiplicity-two sums on BOTH sides:

    Hom_A(S_a^m,A)=0,
    (dim Ext_A^1(S_a^m,e_a A), dim Ext_A^1(S_a^m,e_b A))=(0,2m),

with the reversed vector (2m,0) on the opposite side, for m=1,2.
These are eight fixed cases, not an exhaustive module or algebra search.
The ordinary dual seed is checked as an actual semisimple module over R.

The calculation checks component dimensions for Ext^1; it does not
compute module structures of all higher Ext images or the higher
evaluation maps. Those statements are proved by the tensor-resolution
argument and the existing triangle theorem. The saved-certificate
verifier only checks the stated finite outputs.

[Computation manifest](../../../results/higher-double-ext-duality/pure_grade_ext_growth.md).

## Assessment and proposed next step

Known: the section-retract identity, the higher Auslander--Bridger
sequence, top-grade duality under quasi-Auslander-Gorenstein hypotheses,
and ordinary non-Gorenstein dual growth.

Inference before the test: orbitwise purity might rule out the extra
summand and turn the retractions into eventual duality.

Actual new evidence in this cycle: a fixed finite-dimensional algebra
whose entire positive-grade Ext orbit is pure but grows exponentially,
with the split complement remaining in the SAME grade. This closes that
particular inference and refines the thread's stabilization opportunity.
It is agent proof, not an independently checked theorem or certified
publication novelty.

Assessment: the negative answer is useful calibration, but its mechanism
is a standard degree shift of ordinary dual growth. It is not enough,
by itself, to justify a new theory or paper. Do not generalize the example
to higher degrees merely to multiply counterexamples.

A worthwhile next bounded question, if the parent selects this direction,
is to locate in the existing higher Auslander--Bridger sequence the
same-grade complement of a FIRST Ext image and compare that obstruction
with the exact finite-level Auslander assumptions used in known
reflexivity results. The question should be whether those existing
ring-level conditions force the complement to vanish, not whether more
objectwise purity adjectives can be added. Primary-source comparison
must come first; the top-grade case is already known. No such next
investigation is started at this checkpoint.

## Canonical implications

Retain the established higher triangle and purity claims unchanged.
Record that same-grade purity along an entire alternating Ext orbit
does not imply stabilization. Replace the speculative unrestricted
stabilization opportunity by its ring-level obstruction question.
No new claim-catalog milestone or manuscript insertion is warranted.
The separate finite-observation core review remains scoped to that
core; it supplies no review status to this example or other later work.
