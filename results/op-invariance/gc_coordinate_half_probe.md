# g/c coordinate-half probe

Date: `2026-07-11T22:54:02+09:00`

Script: `experiments/op-invariance/gc_coordinate_half_probe.py`

Command: `bash tools/uv-run python experiments/op-invariance/gc_coordinate_half_probe.py`

Conventions: right A-modules over `GF(2)`; Q closure uses all Hom-image
spans from arbitrary direct sums, and S closure uses the independent
joint-kernel test. `red` is `cl_S(C)` and `green` is
`cl_S(ind A - C)`.

| case | #L_Q | red image/max fiber | green image/max fiber | ordered pair |
|---|---:|---:|---:|---:|
| A2 | 6 | 5/2 | 4/2 | 6/1 |
| A3_fork | 24 | 13/8 | 9/6 | 17/2 |
| D4_center_source | 192 | 35/104 | 25/32 | 51/32 |
| lollipop_x3 | 20 | 11/6 | 8/10 | 16/4 |

Each individual half already collapses on A2. The ordered pair is an
A2 false positive and collapses on the A3 fork, D4, and the lollipop.
The JSON records every input mask, both output masks, and a collision
certificate for each noninjective column.
