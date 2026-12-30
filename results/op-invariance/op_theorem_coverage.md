# Theorem coverage of the verified OP census cases

Command: `uv run python experiments/op-invariance/op_theorem_coverage.py`

Each verified presentation is tested against the presentation-level OP
theorems in the op-invariance claim catalog and against self-oppositeness.
A case tagged by at least one filter carries no new evidence.  Residual
counts are also given up to passage to the opposite algebra, since OP for
`A` and for `A^op` are the same statement.

| stratum | verified | residual | up to opposite | cyclic quiver | acyclic quiver |
|---|---:|---:|---:|---:|---:|
| gentle, at most 4 simples | 356 | 224 | 112 | 218 | 6 |
| monomial string, rad^3=0, at most 3 simples | 114 | 54 | 27 | 54 | 0 |
| quadratic monomial string | 44 | 12 | 6 | 12 | 0 |
| long-relation monomial string | 485 | 152 | 76 | 152 | 0 |
| union | 810 | 372 | 186 | 366 | 6 |

## Filters that fire, union over all strata

| filter | cases |
|---|---:|
| in-degree<=1 | 227 |
| out-degree<=1 | 227 |
| self-opposite | 210 |
| Nakayama | 115 |
| n<=9 | 49 |
| branch-separated | 21 |
| rad^2=0 | 16 |
| Dynkin quotient | 16 |

## Selected non-census cases

| algebra | n | self-opposite | other filters |
|---|---:|---|---|
| Asashiba nonstandard RFS Lambda(2), type (D_6,1/3,1) | 20 | yes | none |
| preprojective algebra of A_3 | 12 | yes | none |
| three-edge Brauer line algebra | 12 | yes | none |

