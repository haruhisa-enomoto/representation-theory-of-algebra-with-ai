# Proposition 7.1 six-candidate exclusions: handoff to the mathematical worker

Date: 2026-09-06T14:58:01+09:00
Agent: Codex
Status: open — load-bearing crown and valuation arguments are not supplied; no counterexample established

## Scope and stop

The D02 finite graph calculation and its occurrence on the actual bounded
diamond are now Lean checked. They exclude four additional relative-arrow
types immediately and show that at most one of the six remaining types can
occur. See the
compiled checkpoint
and commit `e0978cd5`.

The next paragraph of Proposition 7.1 separately claims to exclude those six
surviving types. The owner requires the formalization worker to record and
stop at a nonroutine mathematical gap, leaving the repair to the mathematical
worker. Formalization therefore stops here; this note does not propose a
replacement proof.

## Frozen source and exact obligations

Source: frozen
`body.tex`,
lines 4752–4784.

The six surviving types are the loops `t→t`, `x→x`, and `z→z`, the reverse
arrow `x→t`, and the two cross-arrows `y→z` and `z→y`. The printed exclusions
leave the following load-bearing data implicit.

### 1. Endpoint loops at `t` and `x`

Lines 4752–4753 exclude these loops “by the choice of direction and valuation
in the first layer.” A complete argument must show that an arbitrary relative
loop at either endpoint is the appropriate first endpoint parameter and then
derive the relevant factorization or valuation contradiction from the bounded
diamond. The choice of direction alone does not identify every possible
relative loop with the chosen parameter.

### 2. A reverse arrow `h:x→t`

Lines 4754–4760 assert that quotienting by the next `G`-layer makes
`(sigma,G,rho,h)` an extendable crown. A repair must specify the quotient and
prove:

- survival and nonzeroness of all four displayed rays;
- the four adjacent source/target incomparability statements which make them
  a crown;
- extendability of each displayed ray in that quotient; and
- properness of the quotient and the mildness input used to exclude the
  crown.

It must also explain why an arbitrary additional **relative** arrow `h`
provides the full reverse arrow needed by the existing two-object separated-
cycle argument, if that argument is used instead.

### 3. A loop `epsilon:z→z`

Lines 4760–4768 make the parallel assertion that
`(g,G,d,epsilon)` is an extendable crown. The same four kinds of quotient,
incomparability, survival, and extendability checks are required here. The
sentence about consecutive comparisons describes the intended dichotomy but
does not establish it for all four adjacent comparisons.

### 4. Cross-arrows `y↔z`

Lines 4770–4783 assert that, after exchanging the paths, the only residual
comparison for `c:y→z` is

`c d = b rho`, `a c = sigma^m g` with `m≥2`,

and then invoke associativity and endpoint valuation; the reverse direction
is declared dual. A repair must prove the exhaustion which reduces every
possible adjacent comparison to either a forbidden nontrivial factorization
or these two equations, prove that the same orientation may be chosen for
both equations, and justify `m≥2`. It must then state the exact endpoint-
valuation result used on `G rho = sigma^m G`. The dual case needs the
corresponding checked data, not only the displayed final equation.

## Available formal boundaries

- D02's frozen certificate checks separated-graph candidates and pairs. It
  does not certify these six exclusions. In particular, certificate case
  `C10` is marked `graph argument only`; it supplies a graph once four
  suitable relative rays exist, not the quotient survival, incomparability,
  or extendability claims above.
- `A24.Projective.false_of_twoEndpointParameters_noFactor` proves the C10
  contradiction from a nonzero full arrow in each direction, first source
  and target parameters, and two explicit ambient no-factor hypotheses. None
  of those missing hypotheses follows merely from the declaration that
  `h:x→t` is an additional relative arrow.
- `A27.FourCrownExclusions`, `A27.fourCrown_isExtendable`, and the mild
  zigzag obstruction give a reusable crown endpoint only after all four
  adjacent incomparabilities and four extendability facts are supplied.

Thus the executable certificate and current Lean library provide terminal
contradictions but not the mathematical bridge from an arbitrary one of the
six D02 candidates to their hypotheses.

## Requested mathematical output and revision direction

Please supply a natural-language lemma or case analysis deriving all six
exclusions from a bounded diamond in the manuscript setting. It should make
the quotient ideal, surviving rays, comparison exhaustion, exponent bounds,
and endpoint-valuation invocation explicit. A different proof route is
welcome if it closes the same six cases without assuming the conclusion of
Proposition 7.1.

The eventual manuscript revision should replace lines 4752–4783 with those
arguments or cite precise preceding lemmas that supply every listed input.
This is a proof-completeness objection, not a refutation of Proposition 7.1
or the main theorem. No manuscript edit, new mathematical repair,
computation, or `data/` artifact accompanies this handoff.
