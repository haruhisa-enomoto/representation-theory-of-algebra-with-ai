# Perpendicular-support matching skeleton

Script: `experiments/op-invariance/perpendicular_support_matching.py`
Command: `uv run python experiments/op-invariance/perpendicular_support_matching.py`
Date: 2026-07-16T07:30:35+09:00
Conventions: right modules over GF(2); zero-based QPA indecomposable indices; Eperp(E) = complement objects receiving no nonzero hom from add E; coPerp(F) = complement objects admitting no nonzero hom to add F; edges pair quotient-closed E with submodule-closed F of equal size with F inside E+Eperp(E) and E inside F+coPerp(F); matching counts computed exactly for layers of width at most COUNT_CAP; scope is exactly the listed fixed algebras over GF(2)

| case | n | every layer has a perfect matching | all counted layers unique | per-layer matching counts |
|---|---:|---|---|---|
| A2_linear | 3 | True | False | [1, 2, 1, 1] |
| A3_linear | 6 | False | False | [1, 6, 13, 4, 0, 0, 1] |
| A3_zigzag | 6 | False | False | [1, 6, 20, 5, 0, 0, 1] |
| kx2_selfinj | 2 | True | True | [1, 1, 1] |
| C3_nakayama_rad2 | 6 | True | False | [1, 6, 37, 9, 1, 1, 1] |
| nak_A4_rad2 | 7 | True | False | [1, 24, 26736, 265368, 544, 8, 1, 1] |
| res7_k2 | 6 | False | False | [1, 2, 1, 0, 0, 1, 1] |
| lollipop_r3 | 7 | False | False | [1, 2, 1, 0, 0, 0, 0, 1] |
| loop_two_exits | 11 | False | False | [1, 6, 32, 0, 0, 0, 0, 0, 0, 0, 0, 1] |
| string_cycle_beta_delta | 11 | False | False | [1, 6, 32, 8, 0, 0, 0, 0, 0, 0, 0, 1] |
| bowtie | 11 | False | False | [1, 6, 88, 80, 0, 0, 0, 0, 0, 0, 0, 1] |
| comm_square | 11 | False | False | [1, 24, 181976, 844566008, 0, 0, 0, 1] |
| D4_hereditary | 12 | False | False | [1, 24, 34776, 63006336, 0, 0, 0, 1] |
| crossing | 13 | False | False | [1, 120, 3770832960, 0, 0, 1] |
| star_tail | 14 | False | False | [1, 120, 5809216320, 0, 0, 1] |
