# Cyclic capped box theorem check v1

- Command: `uv run python experiments/enumeration/cyclic_box_check.py`
- Conventions: GF(2); arcs M(a,j) with 0-based vertices in code, 1 <= j <= k; column d = socle vertex; t = cyclic distance to d; engine = subcat.thinreps (Theorem A, strict form).

| n | k | (T,Z) checked | V1 fails | V3 fails | sum formula | #PT |
|---|---|---|---|---|---|---|
| 3 | 2 | 343 | 0 | 0 | 155 | 155 |
| 3 | 3 | 3375 | 0 | 0 | 559 | 559 |
| 4 | 2 | 2401 | 0 | 0 | 833 | 833 |
| 4 | 3 | 50625 | 0 | 0 | 4561 | 4561 |
| 4 | 4 | 923521 | 0 | 0 | 17753 | 17753 |
| 5 | 2 | 16807 | 0 | 0 | 4475 | 4475 |
| 5 | 3 | 759375 | 0 | 0 | 37467 | 37467 |

All pass: **True**
