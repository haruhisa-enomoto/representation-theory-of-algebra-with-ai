# Rank-four alternating-phase Newton certificate

- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_phase_newton.py`
- Python: `3.12.11`; NumPy: `2.4.3`.
- Scope: all parity chambers with two through six alternating phases.
- Every rank-four gap Newton coefficient is nonnegative.
- After subtracting Claim 72's second-extremal candidate, every Newton coefficient remains nonnegative.
- For three through six phases the excess constant is strictly positive, so equality is impossible.

| phases | breaks | parity chambers | coefficients/chamber | gap zeros | excess zeros | minimum excess constant | outside checks |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 4 | 28 | 8 | 35 | 0 | 8 |
| 3 | 2 | 8 | 84 | 44 | 52 | 284160 | 24 |
| 4 | 3 | 16 | 210 | 144 | 144 | 2557440 | 64 |
| 5 | 4 | 32 | 462 | 540 | 540 | 11965440 | 160 |
| 6 | 5 | 64 | 924 | 1584 | 1584 | 42816000 | 384 |
