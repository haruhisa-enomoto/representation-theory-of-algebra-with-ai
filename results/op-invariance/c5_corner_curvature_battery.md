# Corank-five corner-curvature first-contact battery

Date: `2026-07-14T11:12:23+09:00`

Command:

```text
uv run python experiments/op-invariance/c5_corner_curvature_battery.py
```

Conventions: right modules over `GF(2)`; FAC is computed by joint direct-sum traces and SUB by the joint-kernel criterion.  These are four existing mandatory/control algebras, not a census extension.

For `X[e,k] = sum_D a(D) binom(b(D),k)`, the tested curvature is

```text
X[4,0] + X[3,1]/2 + X[2,2]/3 + X[1,3]/4
  - (n-4)(X[1,2]+X[2,1])/12.
```

`incoming` is the death-persistence part `I`; `activation` is the genuine repair part `J`.

| case | n | persistence defect | activation defect | total | g5 Q-S |
|---|---:|---:|---:|---:|---:|
| `D4_hereditary` | 12 | 10 | -10 | 0 | 0 |
| `comm_square` | 11 | 0 | 0 | 0 | 0 |
| `loop_two_exits` | 11 | 6 | -6 | 0 | 0 |
| `star_tail` | 14 | 17 | -17 | 0 | 0 |

The formula agrees with the exact fifth coefficient in every case.  More importantly, persistence and activation are separately nonzero on all three asymmetric controls and cancel only after being combined. Thus separate Q/S invariance of either sector is refuted.
