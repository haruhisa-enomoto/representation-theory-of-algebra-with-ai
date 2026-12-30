# Representation-directed n=15: six-simple tree controls

Date: 2026-07-16T08:42:25+09:00

Command: `bash tools/uv-run python experiments/op-invariance/representation_directed_n15_six_tree.py`

Conventions: right modules; bound-quiver paths are written left-to-right; profiles use kept-set cardinality; quotient closure uses arbitrary direct-sum traces and submodule closure uses joint kernels; a listed thin module has one-dimensional spaces on its support and identity maps on every induced arrow.

## Exhaustive presentation screen

| underlying tree | canonical presentations | root-closure fifteen |
|---|---:|---:|
| degree-four center with one subdivided arm | 70 | 3 |
| two adjacent trivalent vertices | 45 | 3 |

For a weakly positive Tits form, every nonsimple positive `1`-root can be reduced by one standard basis vector to another positive `1`-root. Hence the additive root closure is exhaustive for every representation-directed candidate. Exactly six canonical presentations have fifteen roots; in each case all roots are zero-one and are realized by the fifteen displayed connected thin modules.

## Fifteen-object profiles

| presentation | Hom graph | common Q/S profile | GF(2)/GF(3) |
|---|---|---|---|
| `degree4_two_cross_paths` | acyclic | `(q+1)^2(q^2+1)(q^2+q+1)^2(q^3+q+1)(q^4+2q^3+2q^2+q+1)` | exact match |
| `degree4_internal_arm` | acyclic | `[2]_q [3]_q^2 [4]_q^2 [5]_q` | exact match |
| `degree4_radical_square_zero` | acyclic | `[2]_q [3]_q^2 [4]_q^2 [5]_q` | exact match |
| `double_one_central_path` | acyclic | `[2]_q [3]_q^2 [4]_q^2 [5]_q` | exact match |
| `double_two_paths_length_three_zero` | acyclic | `[2]_q [3]_q [4]_q^4` | exact match |
| `double_balanced_outer_path` | acyclic | `[2]_q [3]_q^2 [4]_q^2 [5]_q` | exact match |

Profile A coefficients: `[1, 6, 20, 49, 95, 152, 205, 236, 234, 200, 147, 92, 48, 20, 6, 1]`.

Profile B coefficients: `[1, 6, 20, 48, 91, 143, 191, 220, 220, 191, 143, 91, 48, 20, 6, 1]`.

Profile C coefficients: `[1, 6, 20, 49, 95, 152, 206, 239, 239, 206, 152, 95, 49, 20, 6, 1]`.

Every candidate already has fifteen explicit thin indecomposables, so under the `|ind A|=15` hypothesis this list is exhaustive. Naturality between thin modules imposes only scalar equality and zero constraints. The resulting Hom-image supports, Hom-cycle audit, arbitrary-direct-sum trace criterion, and joint-kernel criterion are therefore field-independent. Exhausting all `2^15` kept sets gives identical quotient and submodule profiles in every case. QPA over GF(2) and GF(3) independently reproduces the counts, distinct dimension vectors, and profiles.
