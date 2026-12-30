# Incremental-architecture battery (proof-followability campaign)

Date: 2026-07-20.  Command (repo root):

```bash
bash tools/uv-run python experiments/op-invariance/incremental_architecture_battery.py
```

Machine-readable output: `data/op-invariance/incremental_architecture_battery.json`.

## Scope

Thirteen representation-directed control algebras over GF(2) (QPA):
`A2`, `A3lin`, `A3fork_in`, `A3fork_out`, `A3rad2`, `A4lin`, `A4rad2`,
`A4ab`, `D4in`, `D4out`, `square` (commutative square, binomial relation),
`A5rad2`, and `D5binom` (the claim-119 fifteen-indecomposable binomial
five-simple control).  GF(3) re-runs of the increment equivalence on
`A3fork_in`, `A3rad2`, `square`.  All checks are convention checks for the
proofs in the 2026-07-20 campaign notes; they are not evidence beyond the
listed finite scopes.

## Checks and outcome

All implemented assertions pass on all algebras:

- T0: Armstrong-sorted deleted sets coincide with quotient-closed
  complements (claim 124 sanity; e.g. 840 sorted sets on `D5binom`).
- T1: the per-position closure characterization (claim 128 / Lemma A);
  exhaustive for `n <= 10`, family-plus-one-flip sampling above.
- T2: increment equivalence — for every sorted base `D0` and every new top
  `m`, `D0 ∪ {m}` is sorted iff `X_m` is not covered by the earlier kept
  modules (2685 increments on `D5binom` alone); re-verified over GF(3)
  on three algebras (488 nonprojective increments).
- T4/T9: for reduced `D'`, the original-projective row sum of
  `K_{D'D'}^{-1}` at column `m` equals `dim X_m − dim t_{E'}(X_m)`,
  is positive exactly on sorted increments, and satisfies the one-step
  formula (R1) (claims 129-130).
- T5: every nonreduced increment is covered (Lemma F).
- T7/T8/TW: the full orbit word is reduced; first orbit occurrences are
  exactly the projectives; the module mesh matrix equals the combinatorial
  word mesh of the orbit word.
- T3 (statistics, expected failures): the NAIVE full-theta knitting
  criterion is refuted — deleted mesh-ancestry can hit a redundant
  projective on covered increments (e.g. 2 mismatches on `A3lin`, 55 on
  `D5binom`).  The corrected mesh-layer trace criterion belongs to claim
  128.  Its reported M1/M2 counts (2420+1018 instances) come from campaign
  scratch mining, not from the retained script/data, so this artifact does
  not certify those fine counts.

## Role

This battery is the computational certificate cited by claims 128-130 and
the 2026-07-20 incremental-architecture note.  The GF(2)/GF(3) module
layers agree on every tested statement; the Coxeter-side computations are
field-free.
