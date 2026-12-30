# R_I corank-2 characterization check v1

- Command: `uv run python experiments/enumeration/ri_corank2_check.py`
- Conventions: GF(2); special pair = corank-2 image-closed support not inside P u I; irr via 1-dim hom support test (thin cases).

| case | |P u I| | #special | checks |
|---|---|---|---|
| A3_lin | 5 | 2 | True |
| A3_fork | 6 | 0 | True |
| A4_lin | 7 | 4 | True |
| A4_flip | 8 | 4 | True |
| A4_alt | 8 | 6 | True |
| A5_lin | 9 | 6 | True |
| A5_LLLR | 10 | 6 | True |
| A5_LLRL | 10 | 8 | True |
| A5_LLRR | 10 | 8 | True |
| A5_LRRL | 10 | 8 | True |
| A5_alt | 10 | 8 | True |
| lin32 | 4 | 2 | True |
| lin42 | 5 | 4 | True |
| lin43 | 6 | 4 | True |
| lin52 | 6 | 6 | True |
| lin53 | 7 | 6 | True |
| lin54 | 8 | 6 | True |
| Lambda(2,2) | 2 | 4 | True |
| Lambda(2,3) | 2 | 4 | True |
| Lambda(2,4) | 2 | 4 | True |
| Lambda(3,3) | 3 | 6 | True |
| Lambda(3,4) | 3 | 6 | True |

All pass: **True**
