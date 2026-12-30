# Fixed-rank orientation-kernel sums

- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/fixed_rank_orientation_kernel_sums.py`
- Python: `3.12.11`
- Scope: all boundary-full kernel strata m<=2r for r=2,3,4.
- Method: Claim 49 exact source/sink-cover criterion for every kernel word.

| rank r | S_(r,0),...,S_(r,2r) | valuation shift nu_r | stable divisibility |
|---:|:---|---:|:---|
| 2 | [0, 0, 2, 8, 8] | 3 | 2^(n-2) |
| 3 | [0, 0, 6, 94, 404, 680, 400] | 4 | 2^(n-3) |
| 4 | [0, 0, 6, 326, 3636, 16598, 37086, 40592, 17496] | 3 | 2^(n-6) |
