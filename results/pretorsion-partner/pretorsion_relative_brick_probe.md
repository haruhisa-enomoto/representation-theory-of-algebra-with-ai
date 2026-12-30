# Relative brick labels in fixed-middle fibers: exact test

Generated: 2026-07-12T20:07:39+09:00

Exact command: `bash tools/uv-run python experiments/pretorsion-partner/pretorsion_relative_brick_probe.py`

| case | fibers | survivor classes | (Z,brick) pairs | T1 | T2' | T3 | T4' (converse; may fail) | T6' | T7 (*) | T8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A2_hereditary | 8 | 8 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3_linear_hereditary | 56 | 76 | 172 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3_linear_rad2 | 28 | 44 | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3_fork_hereditary | 64 | 76 | 192 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| lollipop_rad3 | 40 | 42 | 106 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4_linear_hereditary | 608 | 984 | 3184 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4_alternating_hereditary | 880 | 1072 | 4496 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4_one_flip_hereditary | 784 | 1032 | 4032 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| commutative_square | 996 | 1528 | 5776 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A5_linear_hereditary | 9440 | 17216 | 75504 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D4_0in_hereditary | 2816 | 2440 | 17872 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D4_1in_hereditary | 2128 | 2312 | 13400 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D4_2in_hereditary | 2128 | 2312 | 13400 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| D4_3in_hereditary | 2816 | 2440 | 17872 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

T1/T2'/T3/T6' (the labeling direction) must be and are 0
everywhere.  T4' is the false converse: its witnesses
(D4_2in, z masks 4 and 6, module 10) certify that a Z-brick
outside the fiber bottom need not generate a surviving class.
Details in the note of 2026-07-12 19:30.
