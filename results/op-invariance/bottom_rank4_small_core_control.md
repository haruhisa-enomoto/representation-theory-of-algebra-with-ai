# Bottom rank-four small-core control

Date: 2026-07-13T19:43:31.479096+09:00
Command: `bash tools/uv-run python experiments/op-invariance/bottom_rank4_small_core_control.py`

Conventions: right modules over `GF(2)`; quotient closure uses the
span of images of all maps from the whole selected direct sum;
submodule closure uses the joint kernel of all maps to the selected
direct sum. Both opposite algebras are included. This is a finite
control for the field-free proof, not its field-extension argument.

| case | n | core | ordinary rank 4 | faithful rank 4 Q/S | singleton sizes Q/S |
|---|---:|---:|---:|---:|---|
| L0_dead | 5 | 3 | 2 | 2 / 2 | [1, 1] / [1, 1] |
| L0_dead_op | 5 | 3 | 2 | 2 / 2 | [1, 1] / [1, 1] |
| L1_live | 7 | 3 | 4 | 2 / 2 | [1, 1, 2, 3] / [1, 1, 2, 3] |
| L1_live_op | 7 | 3 | 4 | 2 / 2 | [1, 1, 2, 3] / [1, 1, 2, 3] |

All four runs pass Q/S profile equality, the common core size three,
faithful rank-four count `2=2`, the expected full-trace singleton
closure sizes, and opposite handedness.
