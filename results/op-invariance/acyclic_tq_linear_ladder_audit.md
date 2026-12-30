# Acyclic translation quivers: linear wall recursion versus ladders

- Date: 2026-07-13
- Script: `experiments/op-invariance/genuine_tq_orbit_class_hunt.py`
- Data: `data/op-invariance/acyclic_tq_linear_ladder_audit.json`
- Command: `bash tools/uv-run python experiments/op-invariance/genuine_tq_orbit_class_hunt.py --acyclic-green-audit-only`
- Convention: deleted-set size is corank; profiles are graded by kept size; the factor translation term is retained exactly when the internal middle is nonzero.

For an acyclic factor, process vertices in topological order. An old deleted projective receives `1 + predecessor sum`; an internal nonprojective source receives `0`; every other deleted nonprojective receives `predecessor sum - value(tau x)`. The audit compares strict positivity of this one linear vector with the full positive-part ladder oracle on every subset, on both sides.

## Exhaustive scopes

| multiplicity | n | connected presentations | subset-side checks | nonterminating | linear mismatches | sectional-shortcut mismatches |
|---:|---:|---:|---:|---:|---:|---:|
| <= 1 | 2 | 2 | 16 | 0 | 0 | 0 |
| <= 1 | 3 | 12 | 192 | 0 | 0 | 0 |
| <= 1 | 4 | 156 | 4992 | 0 | 0 | 0 |
| <= 1 | 5 | 3942 | 252288 | 0 | 0 | 0 |
| <= 1 | 6 | 180498 | 23103744 | 0 | 0 | 32 |
| <= 2 | 2 | 4 | 32 | 0 | 0 | 0 |
| <= 2 | 3 | 52 | 832 | 0 | 0 | 0 |
| <= 2 | 4 | 1972 | 63104 | 0 | 0 | 0 |
| <= 2 | 5 | 197780 | 12657920 | 0 | 0 | 0 |

## A3/D4 and direct-sum controls

| case | n | subset-side checks | linear mismatches | profile symmetric |
|---|---:|---:|---:|---|
| `A3_fork` | 6 | 128 | 0 | True |
| `A3_line` | 6 | 128 | 0 | True |
| `A3_rad2` | 5 | 64 | 0 | True |
| `D4_star` | 12 | 8192 | 0 | True |

The direct-sum control is multiplicative: `True`.

**Verdict:** The linear wall criterion agrees with the full ladder on all 36083120 exhaustive subset-side checks; mismatches=0.

The sectional-path shortcut is refuted by the smallest stored six-vertex diamond: two nonsectional paths minus one mesh relation leave one surviving wall class. The exact certificate is in the paired JSON.
