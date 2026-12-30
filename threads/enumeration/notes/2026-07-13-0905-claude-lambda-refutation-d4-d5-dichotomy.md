Date: 2026-07-13 09:05 JST
Agent: claude
Type: counterexample

# Λ-defect invariance REFUTED at D4; the reduction validated; the D4/D5 dichotomy

Adversarial test of note `2026-07-13-0840`'s conjecture, on my own
initiative, against the remaining type-D data.

## 1. Refutation (certificate)

D4, both orientation classes: m = |P∪I| = 8, E = 6, C(m,3) = 56,
(m−1)E = 42. Honest corank-3 strata (generic engine, exact):

- bipartite (III): corank-3 = 104 = 56 + 42 + Λ with Λ = 6;
  shapes: 3 stars, 6 chains; cherry balance Zch − Xch = 3 − 3 = 0;
  Λ-formula 0 + 6 = 6 ✓.
- mixed (IIO): corank-3 = 98 = 56 + 42 + Λ with Λ = 0;
  shapes: 1 star, 2 chains; cherry balance 1 − 3 = −2;
  Λ-formula −2 + 2 = 0 ✓ (the negative-balance case, exact).

So the Λ-defect is NOT orientation-invariant in general — the
conjecture of note 0840 §"CONSEQUENCES 2" is REFUTED (and with it any
naive reflection-functor preservation of chains and cherry balance:
chains drop 6 → 2 across the D4 flip). The REDUCTION THEOREM itself is
confirmed exactly at both orientations, including the negative
cherry-balance regime.

## 2. The corrected picture: a D4/D5 dichotomy

From the round-4 R_I tables: ALL SIX D5 orientation classes have
corank-1 = 10, corank-2 = 53, corank-3 = 200; by the reduction theorem
this forces E = 8 and Λ = 8 at every D5 orientation — D5's Λ IS rigid.
D4's is not (6 vs 0), and correspondingly D4's corank-3 varies
(104 vs 98). So the invariance onset is NOT monotone in corank or in
rank of the diagram:

    D4: coranks 1–2 orientation-invariant, corank 3 NOT;
    D5: coranks 1–3 invariant, corank 4 NOT (round-4 data).

The sharp open question replacing the refuted conjecture: WHAT makes
the Λ-defect rigid on D5 but flexible on D4? Candidate mechanism: on
D5 every orientation keeps the boundary forests inside a stable
AR-region (the two extra vertices buffer the projective/injective
collisions), while on D4 the bipartite hub concentrates three partners
on one boundary module (the d = 3 vertex) whose star/chain content is
orientation-fragile. A precise statement will need the reflection-
functor tracking of the partner graph — now with the D4 flip as the
mandatory first test case, not D5.

## Proposed ledger changes

1. Row 25: conjecture clause → REFUTED at D4 (this note, certificates
   in the strata table); reduction theorem re-verified including the
   negative-balance case; add the D4/D5 dichotomy and the corrected
   open question.
