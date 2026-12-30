# Nakayama-support reflection controls

Date: 2026-07-13

Conventions: right modules; `D` is the deleted set. Q/S acceptance is the exact ambient principal-cone test.

Command:

```bash
bash tools/uv-run python experiments/op-invariance/nakayama_support_reflection_controls.py
```

For every genuine Nakayama pair below, Iyama's rail supports `s-` and `s+` have the same size.

| mesh | pair | eta ladder | s- test | s+ test |
|---|---:|---|---|---|
| A3_fork | 4->4 | `3+5 -> 4 -> 0` | D=[0, 2, 4]; Q=True, S=True | D=[3, 4, 5]; Q=False, S=True |
| D4_star | 5->9 | `4 -> 6+7 -> 8 -> 9 -> 0` | D=[0, 5, 8, 10, 11]; Q=True, S=True | D=[4, 6, 7, 8, 9]; Q=False, S=True |
| D4_star | 6->10 | `4 -> 5+7 -> 8 -> 10 -> 0` | D=[0, 6, 8, 9, 11]; Q=True, S=True | D=[4, 5, 7, 8, 10]; Q=False, S=True |
| D4_star | 7->11 | `4 -> 5+6 -> 8 -> 11 -> 0` | D=[0, 7, 8, 9, 10]; Q=True, S=True | D=[4, 5, 6, 8, 11]; Q=False, S=True |
| lollipop_dual | 2->3 | `4 -> 5 -> 3 -> 0` | D=[1, 2, 6]; Q=True, S=True | D=[3, 4, 5]; Q=False, S=False |
| lollipop_dual | 3->2 | `5 -> 6 -> 4 -> 2 -> 0` | D=[1, 3, 5, 6]; Q=True, S=True | D=[2, 4, 5, 6]; Q=False, S=False |
| crossing | 1->9 | `11 -> 8 -> 9 -> 0` | D=[0, 1, 10]; Q=True, S=True | D=[8, 9, 11]; Q=False, S=False |
| crossing | 2->10 | `12 -> 8 -> 10 -> 0` | D=[0, 2, 9]; Q=True, S=True | D=[8, 10, 12]; Q=False, S=False |
| crossing | 5->5 | `6+7 -> 5 -> 0` | D=[5, 11, 12]; Q=False, S=True | D=[5, 6, 7]; Q=False, S=True |

The two lollipop failures are exact. For `D=[3,4,5]`, the S solve is `(1,0,0)`; for `D=[2,4,5,6]`, it is `(2/3,-1/3,-2/3,1/3)`. Strict positivity fails in both cases.

The `crossing` arrow quiver is acyclic. Its failing rows show that acyclicity does not repair full-support Nakayama reflection.
A stored topological order of that AR arrow quiver is `[3, 4, 0, 9, 2, 10, 1, 8, 11, 12, 5, 6, 7]`.
For the first failed reflected packet the factor translation is empty, so every packet vertex is factor-projective and the factor tau-category is strict. Both zero solve vectors come instead from absence of the original projective and injective walls.

The JSON certificate records every principal block and exact Q/S solve vector.
