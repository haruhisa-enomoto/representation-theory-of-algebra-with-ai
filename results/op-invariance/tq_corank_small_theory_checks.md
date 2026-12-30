# Small-corank TQ-OP theory checks

- Date: 2026-07-28 09:22:15
- Script: `experiments/op-invariance/tq_corank_small_theory_checks.py`
- Data: `data/op-invariance/tq_corank_small_theory_checks.json`

## A. LP vs Q_num on exhaustive n = 4 (unimodular mesh matrix)
- 15451 connected valid TQs, 3970 with unimodular mesh matrix;
- LP == Q_num on 1202, differ on 2768: the two profiles are DISTINCT invariants;
- reversal-asymmetric specimens: LP 0, Q_num 0 (both zero: each conjecture holds separately on the full stratum).

## B. Closed-form deletability at |D| <= 3
- 400 random valid TQs (n = 4, 5, seed 20260728): 0 mismatches against the ladder engine.

## C. Random stress hunt, full profiles, nonterm = bad
- n = 6: 800 tested, 270 with non-terminating deleted sets, asymmetric: 0.
- n = 7: 400 tested, 152 with non-terminating deleted sets, asymmetric: 0.
- n = 8: 300 tested, 141 with non-terminating deleted sets, asymmetric: 0.
- n = 9: 150 tested, 74 with non-terminating deleted sets, asymmetric: 0.

## D. Corank-3 theorem ingredients
- 500 random valid TQs (n = 4..6, seed 31337); failure counts: K3Q_form 0, K3S_form 0, K3_balance 0, sigma_hop 0, rooted_balance 0, c3_total 0.

## E. Wall-advance recursion and pointed identity
- 200 trials (seed 2468): 88 with p projective-noninjective, 91 with p projective-injective; failure counts: eq1 0, eq2 0, monotone 0, pointed 0.

Elapsed: 34.6 s.
