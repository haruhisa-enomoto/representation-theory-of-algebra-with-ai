# Exact rank-four orientation Fourier census

- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_orientation_fourier.py`
- Python: `3.12.11`
- Scope: every orientation of A_4 through A_7.
- Method: Claim 49 exact source/sink-cover criterion on all four-sets.
- Sign convention: `x_i=+1` for `L`, `x_i=-1` for `R`.
- Global arrow reversal and the endpoint calibration values passed.

| n | minimum defect | maximum defect | minimizers | Fourier degrees (nonzero counts) |
|---:|---:|---:|:---|:---|
| 4 | 21 | 78 | LRL, RLR | 0:1, 2:3 |
| 5 | 248 | 648 | LRLR, RLRL | 0:1, 2:6, 4:1 |
| 6 | 1488 | 3255 | LRLRL, RLRLR | 0:1, 2:10, 4:5 |
| 7 | 6120 | 12145 | LRLRLR, RLRLRL | 0:1, 2:15, 4:15, 6:1 |

For `A_7`, the coefficient on the full sextic support
`x_1x_2x_3x_4x_5x_6` is exactly `3/32` (Walsh numerator `6`).
Thus the rank-four defect is not a quartic function of the arrows.
