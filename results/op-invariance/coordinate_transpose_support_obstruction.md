# Coordinate transpose support is not coordinate-preserving

Date: `2026-07-11T21:57:43+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/coordinate_transpose_support_obstruction.py`

Conventions: all algebras and Hom spaces are over `GF(2)`.  A coordinate
subset `C` denotes the vertices killed in
`Gamma/Gamma e_C Gamma`.  Quotient closure is tested by projectivity of the
corresponding one-sided coordinate ideal; the opposite one-sided test gives
submodule closure.

| case | Q states | S states | distinct transpose supports | supports in S | complements in S | largest fiber |
|---|---:|---:|---:|---:|---:|---:|
| A2 | 6 | 6 | 2 | 6 | 4 | 4 |
| D4 | 192 | 192 | 29 | 54 | 25 | 25 |

## First D4 coordinate failure

The singleton Q-state with mask `2` has

```text
Tr dimension vector = (4, 5, 0, 0, 0, 0, 0, 0, 1, 0, 3, 3)
Tr support          = (1, 2, 9, 11, 12)
support complement  = (3, 4, 5, 6, 7, 8, 10)
```

The support is not submodule-closed.  Concretely it contains D4 module `11`,
of dimension vector `(1,1,0,1)`, but omits its simple submodule `4`.
The support complement also fails the exact left/right projective-ideal test.
Thus neither convention—using the transpose support as the killed set, or
using the annihilator-support quotient which kills its complement—produces a
left-pd-one coordinate quotient for this state.

## Interpretation

Already for A2, six Q-states collapse to two transpose supports, because
transpose discards projective summands.  Recording those summands could label
the fibers, but D4 gives a stronger obstruction: the transpose support itself
usually leaves the S-closed coordinate family (`54`
of `192` survive).  Therefore support-level
Auslander-Bridger transpose does not give the desired coordinate bijection.
Any repair needs an additional rule that changes support, not merely the
standard transpose and passive bookkeeping of discarded projectives.
