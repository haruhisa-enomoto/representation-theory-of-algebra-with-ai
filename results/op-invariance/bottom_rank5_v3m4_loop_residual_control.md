# Bottom-rank-five v=3,m=4 loop residual control

Date: 2026-07-13. Field: `GF(2)`. Conventions: right modules.
The cores and singleton closures use full direct-sum trace/joint-kernel tests.
The run asserts every displayed indecomposable/core/fringe tuple for both
the direct algebra and its opposite before writing these artifacts.

| case | indecs | core Q/S | faithful rank 5 Q/S | opposite check |
|---|---:|---:|---:|---:|
| `loop_two_exits_dead` | 11 | 4 / 4 | 6 / 6 | 6 / 6 |
| `loop_two_exits_one_live` | 17 | 4 / 4 | 4 / 4 | 4 / 4 |
| `loop_through_projective_tail` | 17 | 4 / 4 | 4 / 4 | 4 / 4 |
| `loop_merge_one_live` | 15 | 4 / 4 | 5 / 5 | 5 / 5 |

Exact command:

```bash
bash tools/uv-run python experiments/op-invariance/bottom_rank5_v3m4_loop_residual_control.py
```

The JSON records the core/addable indices and all four torsionless module
dimension/top/socle vectors for every direct case and opposite.
