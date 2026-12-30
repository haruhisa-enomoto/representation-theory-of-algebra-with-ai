# Dimension-25 P2 method pilots

Date: 2026-07-25T18:43:33+09:00
Agent: codex, with implementation and audit work by internal agents
Status: proved/agent (Route 1 relation-generator implication);
verified-computationally (complete Route 1 projection and P2 QPA audit, Route 2
controls, and one-template Route 2 exclusion)

## Result

Two alternatives to the presentation-first P2 closure were implemented and
measured on the fixed Claim-171 binary profile
`D25-S12-(2,2)-P2`.

Route 1 gives a new complete proof of the existing Claim 175 conclusion. The
coupled left/right finite-projective-dimension system for terminal tuple
`(5,4;5,4)` has exactly 261 distinct Betti projections in degrees two through
five. Every projection has `beta_2(S1,P0)>=2`. Every presentation in the P2
normal-form cover has a single supplied minimal generator in the relevant
relation corner, so

```text
beta_2(S1,P0)=dim e_1 I/(JI+IJ)e_0 <= 1.
```

The coupled system with this bound is infeasible. Thus no tail enumeration,
filtered-isomorphism action, or sixth-syzygy calculation is needed for the
P2 bounded exclusion.

For an exact audit, QPA computed the second Betti term on every one of the 256
terminal-flat quotients and their opposites. The only matrices are
`[[3,1],[1,2]]` and `[[4,1],[1,2]]`, each on 128 tails, whereas the 261
templates have ten types `[[3,1],[m,2]]` or `[[4,1],[m,2]]`,
`2<=m<=6`.

Route 2 compiles all 256 QPA multiplication tables into one eight-Boolean
family and encodes exact minimal projective resolutions using `A`-linear
differentials and explicit `GF(2)` contracting homotopies. The positive
global-dimension-two control is SAT; a shortened nonexact control is UNSAT.
For P2, the 51,048-bit one-sided model excludes the lexicographically first
Route 1 template over all 256 tails. This is a genuine direct exclusion, but
it covers only one of 261 templates.

## Method comparison

The maintained Method 0 cover and closure take 47.72 seconds. Route 1 takes
about 2.94 seconds including the existing 1.14-second cover construction,
the complete 1.79-second projection enumeration, and the final 0.007-second
GLPK infeasibility check. Its all-tail QPA audit takes another 13.30 seconds
but is not required by the deployed screen. Route 2 takes 32.28 seconds for
one template: 15.33 seconds of family/QPA preparation, 12.31 seconds of
formula construction, and 4.58 seconds solving.

Therefore presentation-level Betti bounds should become the first screen on
new bounded-global-dimension profiles. The direct model is promising only
after numerical and relation-generator screens leave a small template set,
or when a SAT witness would be valuable. Method 0 remains the complete
fallback.

The reusable part of Route 1 was promoted to
[`cartan_search.finite_pd`](../../../lib/cartan_search/finite_pd.py): it
enumerates exact finite affine projections of a filtration system with
projection-only blocking. P2 reshaping and the direct model remain
experiment-local.

## Evidence

- [`resolution audit`](../../../results/cartan-determinant-counterexample/rank-two-dimension25-p2-gf2-resolution-audit.md)
- `Route 1 artifact`
- `Route 2 controls`
- `Route 2 P2 artifact`
- [`resolution_first.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension25-p2-gf2/resolution_first.py)
- [`direct_existential.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension25-p2-gf2/direct_existential.py)
- [`verify_pilots.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension25-p2-gf2/verify_pilots.py)

## Canonical implications

- Add Route 1 as sharper independent evidence for Claim 175; its statement
  does not change.
- Apply minimal-relation Betti upper bounds before launching complete filtered
  covers on the remaining bounded-global-dimension profiles.
- Keep Route 2 as a residual pilot, not a complete replacement for the
  presentation-first method.
