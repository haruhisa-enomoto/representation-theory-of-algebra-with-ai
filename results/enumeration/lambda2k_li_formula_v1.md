# Lambda(2,k) |L_I| formula verification v1

- Command: `uv run python experiments/enumeration/lambda2k_li_formula.py`
- Conventions: Lambda(2,k) = cyclic Nakayama, 2 vertices, Loewy length k; arcs M(a,j), socle a+j-1 mod 2; GF(2) engine ground truth.
- Layers: engine (k<=8) = model (k<=9) = 4-tuples (k<=25) = quasi-cubic formula.

| k | engine | model | tuples | formula |
|---|---|---|---|---|
| 2 | 13 | 13 | 13 | 13 |
| 3 | 28 | 28 | 28 | 28 |
| 4 | 53 | 53 | 53 | 53 |
| 5 | 88 | 88 | 88 | 88 |
| 6 | 137 | 137 | 137 | 137 |
| 7 | 200 | 200 | 200 | 200 |
| 8 | 281 | 281 | 281 | 281 |
| 9 | None | 380 | 380 | 380 |
| 10 | None | None | 501 | 501 |
| 11 | None | None | 644 | 644 |
| 12 | None | None | 813 | 813 |
| 13 | None | None | 1008 | 1008 |
| 14 | None | None | 1233 | 1233 |
| 15 | None | None | 1488 | 1488 |
| 16 | None | None | 1777 | 1777 |
| 17 | None | None | 2100 | 2100 |
| 18 | None | None | 2461 | 2461 |
| 19 | None | None | 2860 | 2860 |
| 20 | None | None | 3301 | 3301 |
| 21 | None | None | 3784 | 3784 |
| 22 | None | None | 4313 | 4313 |
| 23 | None | None | 4888 | 4888 |
| 24 | None | None | 5513 | 5513 |
| 25 | None | None | 6188 | 6188 |

All layers agree: **True**
