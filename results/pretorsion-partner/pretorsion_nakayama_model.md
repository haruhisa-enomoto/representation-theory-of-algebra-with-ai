# Pretorsion lattices of Nakayama algebras (pure-Python model)

Generated: 2026-07-12T23:51:57+09:00

Exact command: `bash tools/uv-run python experiments/pretorsion-partner/pretorsion_nakayama_model.py`

| algebra | ind | L_Q | PT | torsion | JI = 2 ind? | SD |
|---|---:|---:|---:|---:|---|---|
| linear(n=2,l=2) | 3 | 6 | 17 | 5 | 6 vs 6 | both |
| linear(n=3,l=2) | 5 | 18 | 91 | 12 | 10 vs 10 | both |
| linear(n=3,l=3) | 6 | 24 | 155 | 14 | 12 vs 12 | both |
| linear(n=4,l=2) | 7 | 54 | 489 | 29 | 14 vs 14 | both |
| linear(n=4,l=3) | 9 | 96 | 1273 | 37 | 18 vs 18 | both |
| linear(n=4,l=4) | 10 | 120 | 2073 | 42 | 20 vs 20 | both |
| linear(n=5,l=2) | 9 | 162 | 2627 | 70 | 18 vs 18 | both |
| linear(n=5,l=3) | 12 | 384 | 10435 | 98 | 24 vs 24 | both |
| linear(n=5,l=4) | 14 | 600 | 24051 | 118 | 28 vs 28 | both |
| linear(n=5,l=5) | 15 | 720 | 38227 | 132 | 30 vs 30 | both |
| cyclic(n=2,l=2) | 4 | 9 | 29 | 6 | 8 vs 8 | both |
| cyclic(n=2,l=3) | 6 | 16 | 65 | 6 | 12 vs 12 | both |
| cyclic(n=2,l=4) | 8 | 25 | 121 | 6 | 16 vs 16 | both |
| cyclic(n=2,l=5) | 10 | 36 | 201 | 6 | 20 vs 20 | both |
| cyclic(n=3,l=2) | 6 | 27 | 155 | 14 | 12 vs 12 | both |
| cyclic(n=3,l=3) | 9 | 64 | 559 | 20 | 18 vs 18 | both |
| cyclic(n=3,l=4) | 12 | 125 | 1503 | 20 | 24 vs 24 | both |
| cyclic(n=4,l=2) | 8 | 81 | 833 | 34 | 16 vs 16 | both |
| cyclic(n=4,l=3) | 12 | 256 | 4561 | 50 | 24 vs 24 | both |
| linear(n=6,l=2) | 11 | 486 | 14113 | 169 | 22 vs 22 | both |
| linear(n=7,l=2) | 13 | 1458 | 75819 | 408 | 26 vs 26 | FAIL |
| cyclic(n=5,l=2) | 10 | 243 | 4475 | 82 | 20 vs 20 | both |

Every Nakayama case is semidistributive (Theorem SD:
uniserial modules have simple top and socle).
Linear rows with l = n reproduce the stored hereditary censuses.
