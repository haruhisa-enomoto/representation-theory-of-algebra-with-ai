# Hom-matrix principal-pivot closure criterion

Script: `experiments/op-invariance/hom_matrix_pivot_criterion.py`
Command: `uv run python experiments/op-invariance/hom_matrix_pivot_criterion.py`
Date: 2026-07-16T11:43:25+09:00
Conventions: right modules over GF(2); zero-based QPA indecomposable indices; H[i][j] = dim_GF(2) Hom(X_i, X_j) from the QPA hom bases; exact rational linear algebra; closure families from the direct-sum-safe trace/joint-kernel oracles; exhaustive over all 2^n subsets for n <= EXHAUSTIVE_MAX, forward-inclusion-only otherwise; scope is exactly the listed fixed algebras over GF(2)

| case | n | mode | Q-criterion matches | S-criterion matches |
|---|---:|---|---|---|
| A2_linear | 3 | exhaustive | True | True |
| A3_linear | 6 | exhaustive | True | True |
| A3_zigzag | 6 | exhaustive | True | True |
| kx2_selfinj | 2 | exhaustive | True | True |
| C3_nakayama_rad2 | 6 | exhaustive | True | True |
| C3_nakayama_rad3 | 9 | exhaustive | True | True |
| nak_A4_rad2 | 7 | exhaustive | True | True |
| res7_k2 | 6 | exhaustive | True | True |
| lollipop_r3 | 7 | exhaustive | True | True |
| loop_two_exits | 11 | exhaustive | True | True |
| string_cycle_beta_delta | 11 | exhaustive | True | True |
| bowtie | 11 | exhaustive | True | True |
| comm_square | 11 | exhaustive | True | True |
| D4_hereditary | 12 | exhaustive | True | True |
| crossing | 13 | exhaustive | True | True |
| star_tail | 14 | exhaustive | True | True |
| Auslander_kx3 | 21 | forward-inclusion-only | True | True |
| D5_hereditary | 20 | forward-inclusion-only | True | True |

