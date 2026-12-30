# Finite stable orthogonal systems and perfect-field base change

Constructing author: `/root/homological_candidates`, 2026-09-27.
Status: proved/agent reduction; Zhang's conjecture remains unresolved.
No independent mathematical audit or canonical edit.

## Exact recorded target and scope

The final formal conjecture in Zhen Zhang, arXiv2509.24184v2,
`source/sms_s_over_Brauer_graph_algebras-8.tex:2252--2254`, asserts that
for a self-injective algebra every finite weakly simple-minded system is
a simple-minded system. Its existing repository provenance includes the
ninth-campaign `papers/local-formal-conjectures.json` and the sixth-campaign
`silting/handoff.md`; it is not a newly discovered external target.

The source's finite-dimensional k-algebra convention is at line152.
I did not locate an explicit standing algebraically-closed-field sentence
in this source. Working over an algebraically closed field is certainly
within scope. Definitions221--248 require stable End(S_i)=k, zero stable
Hom between distinct members, and the weak condition

    Hom_stable(S_i,X) != 0 for some i whenever X != 0 in stmod A.

The Hom direction is from the system to X. The SMS condition is generation
by finite unshifted extensions and direct summands, not thick generation.
The conjecture is general self-injective, although the paper proves the
2-domestic Brauer-graph case.

No internal closure or continuing separate allocation was found. The
syzygy-dynamics note `2026-09-01-211819-second-method-led-selection-closure.md`
only records that the derivative-zero syzygy-localization mechanism cannot
supply such a counterexample. The sixth-campaign handoff records the prior
stopped attack and the same-day source/citation screen. Those sources were
reused, not searched again. In particular, arXiv2606.21881v1 supplies only
a theorem with additional shift-closure and finite-to-all-module
perpendicular-transfer assumptions.

## Proposition

Let k be perfect, let A be a finite-dimensional self-injective k-algebra,
and let S={S_1,...,S_r} be a finite stable orthogonal system with
stable End_A(S_i)=k. Write A_bar=A tensor_k kbar and
S_bar={S_i tensor_k kbar}. Then:

1. S_bar is a stable orthogonal system.
2. S is weakly simple-minded if and only if S_bar is weakly simple-minded.
3. S is simple-minded if and only if S_bar is simple-minded.

Thus a finite-field counterexample in this exact stable-brick sense would
already yield an algebraically closed-field counterexample. Counting only
the rational parameters of homogeneous tubes cannot evade the general
perpendicular obstruction.

## Proof

For finite modules over a finite-dimensional algebra, Hom and the subspace
of maps factoring through projectives commute with scalar extension.
For the latter, factor every projective-factor map through a finite direct
sum of copies of A; the factor-map subspace is the image of the resulting
finite-dimensional evaluation map. Flat scalar extension preserves this
image and its cokernel. Hence stable Hom commutes with scalar extension.
This proves (1), including the stable endomorphism field statement.
Self-injectivity of A is preserved under field extension: the finite module
DA is projective, and its scalar extension is the dual of A_bar and is
projective.

Every finite-dimensional A_bar-module is defined over some finite extension
L/k: only finitely many matrix entries are involved and all lie in the
algebraic closure. Since k is perfect, L/k is separable. The same is true
of any finite diagram of modules, maps, direct-summand splittings and
short exact sequences.

Restriction and extension along A->A_L preserve finite projectives. The
ordinary extension-restriction adjunction descends to stable categories:

    Hom_stable,A(S, Res M)
       = Hom_stable,A_L(S tensor L, M).

Indeed either direction of the adjunction takes a factorization through
projectives to such a factorization. A nonprojective A_L-module M remains
nonprojective on restriction. Otherwise extension of its projective
restriction would be projective, whereas separability makes M a direct
summand of that extension.

Suppose S weakly detects finite A-modules, and let a nonzero stable
A_bar-module X be defined by M over finite L. If every stable Hom from
S_bar to X vanished, flat base change would give zero stable Hom from
S_L to M. The adjunction gives zero stable Hom from S to Res M. But Res M
is nonprojective, a contradiction. Thus weak detection ascends. Descent
uses stable-Hom base change and faithful-flat descent of projectivity.
This proves (2).

Suppose S generates stmod A by extensions. Given X over A_bar, descend it
to M over finite separable L. Res M is in F(S). Extending to kbar gives
(Res M)_bar in F(S_bar). Separability decomposes L tensor_k kbar into a
product of copies of kbar, and X is one direct summand of (Res M)_bar.
Since the extension closure of an orthogonal system is closed under direct
summands, X lies in F(S_bar).

Conversely, suppose S_bar generates. For a finite A-module M, choose a
finite extension filtration of M_bar by S_bar, including its finite
projective stabilizations and direct-summand splittings. This finite
diagram descends to a finite extension L/k, giving M_L in F(S_L).
Restriction is exact and preserves projectives, so Res M_L lies in F(S).
As an A-module Res M_L is a direct sum of [L:k] copies of M, and M is a
direct summand. Thus M is in F(S). This proves (3).

## Remaining construction boundary

The prior sixth-campaign analysis excludes the most immediate local-group,
quantum-exterior regular-tube and regular-only wild-Kronecker constructions.
It locates the general gap in termination of a relative radical tower:
weak detection produces successive approximations, but lengths of the
successive radical objects may grow without a uniform bound.

This pass considered a different realization idea: a proper thick subcategory
with zero finite-dimensional right perpendicular, arising from full-support
objects in a self-injective stable category. It does not yet give the required
finite stable orthogonal detector, and thick generation would still be weaker
than the source's unshifted extension generation. No such candidate is claimed.

No full proof or counterexample was obtained. No computation, data/ output,
new source fetch or citation-provider query was performed in this pass.
