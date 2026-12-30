# Capped box theorem check v1

Exhaustive verification of capped T1 (realizability + alpha formula +
box count) on linear Nakayama kA_n/rad^l.

- Command: `uv run python experiments/enumeration/nakayama_capped_box_check.py`
- Conventions: GF(2); intervals M[a,b], b-a+1<=l; beta/alpha coordinates as in pretorsion-partner note 2026-07-11-1810 sec. 1, capped; engine = subcat.thinreps (Theorem A, strict form).

| n | l | (T,Z) checked | V1 fails | V2 fails | V3 fails | #PT |
|---|---|---|---|---|---|---|
| 3 | 2 | 147 | 0 | 0 | 0 | 91 |
| 4 | 2 | 1029 | 0 | 0 | 0 | 489 |
| 4 | 3 | 4725 | 0 | 0 | 0 | 1273 |
| 5 | 2 | 7203 | 0 | 0 | 0 | 2627 |
| 5 | 3 | 70875 | 0 | 0 | 0 | 10435 |
| 5 | 4 | 302715 | 0 | 0 | 0 | 24051 |
| 6 | 2 | 50421 | 0 | 0 | 0 | 14113 |
| 6 | 3 | 1063125 | 0 | 0 | 0 | 85777 |

All pass: **True**
