# Transpose coordinate-shadow probe

Date: 2026-07-11 22:22 JST

Script: `experiments/op-invariance/transpose_coordinate_shadow_probe.py`

Command: `bash tools/uv-run python experiments/op-invariance/transpose_coordinate_shadow_probe.py`

Conventions: right modules over GF(2); Q closure uses the full trace
of arbitrary direct sums; S closure uses the full joint-kernel test.
`left_perp` is `cl_S({Y:Hom(Y,C)=0})`. `pair` is the ordered pair
of `cl_S(C)` and that second shadow. Indices use the deterministic QPA ordering;
dimension/top/socle metadata for collision checking are in the JSON.

| case | n | #L_Q | cl_S image/max fiber | cl_S(left_perp) | join | meet | pair |
|---|---:|---:|---:|---:|---:|---:|---:|
| A2 | 3 | 6 | 5/2 | 3/3 | 2/4 | 2/5 | 5/2 |
| A3_fork | 6 | 24 | 13/8 | 5/13 | 5/10 | 2/17 | 13/8 |
| D4_center_source | 12 | 192 | 35/104 | 9/135 | 8/112 | 8/185 | 35/104 |
| lollipop_x3 | 7 | 20 | 11/6 | 4/15 | 8/7 | 2/17 | 11/6 |

The two individual coordinate shadows and their ordered pair already
collapse in A2. Pair-image sizes are only 5/6 on A2, 13/24 on A3,
35/192 on D4, and 11/20 on the lollipop. Thus the nonprojective transpose and its
presentation differential carry essential information; neither projective
support, nor both supports together after native S-closure, can define an
injection into L_S.

