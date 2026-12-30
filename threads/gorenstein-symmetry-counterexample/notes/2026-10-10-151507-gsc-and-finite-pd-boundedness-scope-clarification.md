# GSC and finite-pd Boundedness: implication and strategy clarification

Date: 2026-10-10T15:15:07+09:00
Agent: assistant (pi)
Status: scope and strategy correction; no new implication or nonimplication proved
Scope: ordinary finite-dimensional algebras over each fixed field k; finite right modules

The owner challenged the previous recommendation to prefer a rank-neutral
Wakamatsu replacement merely because preserving the old rank deficit would
also refute finite-pd Boundedness. The owner also asked whether GSC implies
finite-pd Boundedness. This note separates that question from the existing
conditional transfer. It does not restart a separate campaign or change
owner priority.

## The requested implication

Write BC_fp(k) for the following universal assertion: for every finite-
dimensional k-algebra A and finite right A-module U,

    pd(U_A)<infinity and Ext_A^{>0}(U,U)=0 imply |U|<=s(A).

Here |U| counts indecomposable summand types and s(A) counts simple types.
The requested arrow is

    GSC_all(k) => BC_fp(k),

or, contrapositively, failure of BC_fp(k) implies failure of GSC_all(k).
A counterexample conversion would prove this; an abstract existence
argument would suffice too. Neither was established by this check, and
no matching theorem was found in the sources and repository records
checked below. This is not a proof of nonimplication or independence.

## What our actual transfer establishes

The [four-corner dimension calculation](../../homological-implications/notes/2026-09-17-120405-four-corner-injective-dimensions-and-the-wakamatsu-gap.md)
gives the equivalent-strength restriction of WTC:

    T_A Wakamatsu, E=End_A(T),
    pd(T_A)<infinity and id(_E T)<infinity
      => T_A tilting,

assuming GSC universally. In particular such T has |T|=s(A). The
calculation retains its constructing-agent evidence and has not been
independently audited here.

For the rank-deficient input |T|<s(A), the
[mixed-dimension note](2026-10-10-145831-mixed-wakamatsu-dimensions-and-cosyzygy-monomorphism-lifts.md)
shows simultaneously:

- the mixed finite dimensions would give a GSC counterexample;
- DT would be a self-orthogonal right E-module with finite projective
  dimension and |DT|=s(A)>s(E)=|T|, refuting BC_fp(k).

One special input producing both counterexamples proves neither general
implication between GSC and BC_fp. An arbitrary finite-pd self-orthogonal
U need not be Wakamatsu and comes with no guaranteed finite injective
dimension over End_A(U). An algebra-changing construction supplying the
needed conditions remains missing. This identifies a gap in the present
reduction, not an impossibility theorem for other reductions.

## OpenAI input and the strategic correction

The [audited symmetric witness](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)
is S symmetric and N nonprojective self-orthogonal. The basic form of
S direct_sum N is oversized and self-orthogonal. Its projective dimension
is infinite: over a self-injective finite-dimensional algebra every
finite-pd finite module is projective. Thus this witness refutes
unrestricted Boundedness, not BC_fp(k).

That distinction does not rank the difficulty of the two construction
problems. In particular:

- establishing an additional counterexample could be leverage rather
  than an adverse obstruction;
- OpenAI's self-orthogonality construction motivates considering its
  methods for the finite-pd problem, although finite-pd preservation
  needs a new argument;
- a rank-neutral replacement avoids the simultaneous BC_fp consequence,
  but this fact alone supplies no reason to prefer it.

Withdraw the previous strategic preference insofar as it rested only on
this counting consequence. Retain both rank-changing and rank-neutral
routes. The concrete finite-endpoint and filtered-bridge exclusions remain
unchanged; they are proved obstructions, unlike a difficulty comparison.

## Sources and extent of the check

The local catalog was consulted before forward-citation discovery.

- Enomoto, *Maximal self-orthogonal modules and a new generalization of
  tilting modules*, arXiv:2301.13498v2, TeX lines 935–990 and 999–1089:
  exact-category Gorenstein symmetry characterizes WTC; the unrestricted
  Boundedness implications use Wakamatsu duality. These statements do
  not supply the requested ordinary-GSC implication with finite pd.
- Schroer, *FD-Atlas* (2023 local edition), Section 13.6, Conjectures
  13.45–13.46: distinguishes unrestricted and finite-pd summand bounds.
- Happel, *Selforthogonal modules* (1995), locally available opening
  pages 257–258: distinguishes finite-pd self-orthogonality from
  existence of a tilting completion. Only these opening pages were read.
- The existing four-corner and mixed-dimension notes above supply the
  precise usable restricted statement, not a general BC_fp arrow.

The forward-citation helper for arXiv:2301.13498v2 returned eight distinct
works on 10 October 2026; Semantic Scholar returned eight and OpenAlex
one, with both provider queries fully paginated. Relevant leads were
compared with the available Wakamatsu, resolving-duality, and
Chang–Tang source passages. This bounded source check is not an
exhaustive literature review or a certified universal absence result.

## Canonical implications

Clarify ACTIVE.md that the counting consequence does not justify a
rank-neutral preference and that the requested universal implication is
not established. Claims 79–81 and their mathematical evidence remain
unchanged. No new claim-catalog entry, manuscript edit, computation, or
data/ file is warranted.
