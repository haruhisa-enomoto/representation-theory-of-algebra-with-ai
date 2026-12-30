# Rank-four one-break gap and second spectrum

- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_one_break_gap.py`
- Python: `3.12.11`; SymPy: `1.14.0`.
- Method: Claim 64 exact Fourier kernel and Claim 65 parity-chamber polynomiality.
- The four one-break parity formulas were checked on all 180 points of the total-degree-eight unisolvent grids.
- An additional 63 values outside those grids were checked.
- Every coefficient in each one-break positivity polynomial is positive.
- The symbolic fixed-total comparisons prove the endpoint minimizer in the complete one-break family.
- The second-extremal statement was exhaustively verified over all orientations of `A_n` for `4<=n<=20`.

| n | orientations | second gap | multiplicity | phase-break positions |
|---:|---:|---:|---:|:---|
| 4 | 8 | 20 | 4 | 1, 2 |
| 5 | 16 | 67 | 2 | 2 |
| 6 | 32 | 209 | 4 | 1, 4 |
| 7 | 64 | 450 | 4 | 2, 4 |
| 8 | 128 | 935 | 4 | 1, 6 |
| 9 | 256 | 1660 | 4 | 2, 6 |
| 10 | 512 | 2878 | 4 | 1, 8 |
| 11 | 1024 | 4565 | 4 | 2, 8 |
| 12 | 2048 | 7123 | 4 | 1, 10 |
| 13 | 4096 | 10483 | 4 | 2, 10 |
| 14 | 8192 | 15253 | 4 | 1, 12 |
| 15 | 16384 | 21275 | 4 | 2, 12 |
| 16 | 32768 | 29442 | 4 | 1, 14 |
| 17 | 65536 | 39438 | 4 | 2, 14 |
| 18 | 131072 | 52548 | 4 | 1, 16 |
| 19 | 262144 | 68198 | 4 | 2, 16 |
| 20 | 524288 | 88206 | 4 | 1, 18 |
