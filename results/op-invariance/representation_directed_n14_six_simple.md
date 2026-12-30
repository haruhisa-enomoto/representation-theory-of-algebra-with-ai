# Representation-directed n=14: six-simple tree controls

Date: 2026-07-16T07:49:02+09:00

Command: `bash tools/uv-run python experiments/op-invariance/representation_directed_n14_six_simple.py`

Conventions: right modules; bound-quiver paths are written left-to-right; every listed presentation is a monomial gentle algebra on an undirected tree; profiles use kept-set cardinality; quotient closure uses traces from arbitrary direct sums and submodule closure uses joint kernels.

## Exhaustive presentation screen

| underlying tree | types up to automorphism/opposite | string counts | fourteen-object types |
|---|---:|---|---:|
| degree-four center with one subdivided arm | 4 | `[13, 14, 14, 15]` | 2 |
| two adjacent trivalent vertices | 9 | `[13, 13, 14, 14, 14, 14, 15, 15, 16]` | 4 |

## Fourteen-object profiles

| presentation | rad²=0 | Hom graph | common Q/S profile |
|---|---|---|---|
| `degree4_cross_long` | no | acyclic | `[2]_q [3]_q^2 [4]_q^3` |
| `degree4_cross_short` | no | acyclic | `[2]_q [3]_q^2 [4]_q^3` |
| `double_central` | no | acyclic | `[2]_q [3]_q^2 [4]_q^3` |
| `double_left_branch` | no | acyclic | `[2]_q [3]_q^2 [4]_q^3` |
| `double_mixed_rad2` | yes | acyclic | `[2]_q [3]_q^3 [4]_q [5]_q` |
| `double_balanced_branch` | no | acyclic | `[2]_q [3]_q^2 [4]_q^3` |

The five non-radical-square-zero cases have coefficient profile `[1, 6, 20, 48, 90, 138, 177, 192, 177, 138, 90, 48, 20, 6, 1]`.

The radical-square-zero case has coefficient profile `[1, 6, 20, 47, 86, 129, 163, 176, 163, 129, 86, 47, 20, 6, 1]`.

The calculation is field-independent. A string is a permitted simple path in the underlying tree. For thin strings `X,Y`, the morphism equations place one scalar at each common vertex and impose only `f_u=f_v` or `f_u=0`. The script therefore computes the union of all morphism-image supports without choosing a field. A target lies in `Fac(C)` exactly when those image supports cover it; dually it embeds into a sum of objects of `C` exactly when the corresponding maps jointly detect every vertex. Exhausting all `2^14` kept sets gives the displayed profiles and includes arbitrary direct sums.
