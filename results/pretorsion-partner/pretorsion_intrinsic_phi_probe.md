# Intrinsic phi via criticals + trace transfer: exact verification

Generated: 2026-07-12T19:15:12+09:00

Exact command: `bash tools/uv-run python experiments/pretorsion-partner/pretorsion_intrinsic_phi_probe.py`

| case | classes T | agree | max forcing depth |
|---|---:|---:|---:|
| A2_hereditary | 6 | 6 | 1 |
| A3_linear_hereditary | 24 | 24 | 2 |
| A3_linear_rad2 | 18 | 18 | 1 |
| A3_fork_hereditary | 24 | 24 | 2 |
| lollipop_rad3 | 20 | 20 | 2 |
| A4_linear_hereditary | 120 | 120 | 2 |
| A4_alternating_hereditary | 120 | 120 | 2 |
| A4_one_flip_hereditary | 120 | 120 | 2 |
| commutative_square | 168 | 168 | 2 |
| A5_linear_hereditary | 720 | 720 | 2 |
| D4_0in_hereditary | 192 | 192 | 2 |
| D4_1in_hereditary | 192 | 192 | 2 |
| D4_2in_hereditary | 192 | 192 | 2 |
| D4_3in_hereditary | 192 | 192 | 2 |

The least fixpoint of closure_S(Crit(T) | trace-transfer) equals
phi(T) for every T in every stored case; forcing stabilizes in <= 2 rounds.
