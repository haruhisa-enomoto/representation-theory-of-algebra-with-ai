# Projective trace-ideal flag obstruction

Date: `2026-07-12T00:37:05+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/projective_trace_flag_obstruction.py`

Conventions: right modules over `GF(2)`.  Fac closure uses quotients of finite direct sums; Sub closure uses the independent joint-kernel criterion. A basic word is a full saturated chain of closed coordinate subsets.

This is a targeted flag test, not a census.

| case | n | rank | cover edges | two-step flags | Q basic words | S basic words |
|---|---:|---|---|---|---:|---:|
| `A2_grade_defect_control` | 3 | MATCH | MATCH | MATCH | 3 | 3 |
| `A3_hereditary_fork` | 6 | MATCH | DIFF | DIFF | 60 | 60 |
| `D4_hereditary` | 12 | MATCH | DIFF | DIFF | 110880 | 103464 |
| `lollipop_x3` | 7 | MATCH | DIFF | DIFF | 33 | 35 |
| `bowtie_cycle` | 11 | MATCH | MATCH | MATCH | 25080 | 25080 |
| `crossing` | 13 | MATCH | MATCH | MATCH | 3912480 | 3912480 |
| `auslander_A3_fork` | 18 | MATCH | DIFF | DIFF | 67044257280 | 67044257280 |
| `auslander_A4_left_cut` | 23 | MATCH | MATCH | DIFF | 19591337641075200 | 19739756865628800 |

## Exact first failures

### A3_hereditary_fork

First cover-edge difference: `{'lower_rank': 2, 'Q': 12, 'S': 13}`.

First saturated two-step difference: `{'lower_rank': 2, 'Q': 24, 'S': 28}`.

Q component signatures `(size, closed, words)`: `[(1, 2, 1), (5, 12, 10)]`.

S component signatures `(size, closed, words)`: `[(1, 2, 1), (1, 2, 1), (4, 6, 2)]`.

### D4_hereditary

First cover-edge difference: `{'lower_rank': 2, 'Q': 36, 'S': 33}`.

First saturated two-step difference: `{'lower_rank': 2, 'Q': 141, 'S': 120}`.

Q component signatures `(size, closed, words)`: `[(1, 2, 1), (1, 2, 1), (1, 2, 1), (9, 24, 84)]`.

S component signatures `(size, closed, words)`: `[(1, 2, 1), (11, 96, 8622)]`.

### lollipop_x3

First cover-edge difference: `{'lower_rank': 2, 'Q': 6, 'S': 7}`.

First saturated two-step difference: `{'lower_rank': 2, 'Q': 11, 'S': 14}`.

Q component signatures `(size, closed, words)`: `[(7, 20, 33)]`.

S component signatures `(size, closed, words)`: `[(1, 2, 1), (6, 10, 5)]`.

### auslander_A3_fork

First cover-edge difference: `{'lower_rank': 2, 'Q': 127, 'S': 126}`.

First saturated two-step difference: `{'lower_rank': 2, 'Q': 764, 'S': 754}`.

Q component signatures `(size, closed, words)`: `[(1, 2, 1), (1, 2, 1), (4, 6, 2), (5, 7, 2), (7, 21, 38)]`.

S component signatures `(size, closed, words)`: `[(1, 2, 1), (5, 7, 2), (5, 12, 10), (7, 21, 38)]`.

### auslander_A4_left_cut

First cover-edge difference: `None`.

First saturated two-step difference: `{'lower_rank': 5, 'Q': 36331, 'S': 36332}`.

Q component signatures `(size, closed, words)`: `[(1, 2, 1), (2, 3, 1), (2, 3, 1), (3, 4, 1), (3, 4, 1), (5, 7, 2), (7, 20, 33)]`.

S component signatures `(size, closed, words)`: `[(1, 2, 1), (2, 3, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 7, 2), (6, 16, 19)]`.

## Interpretation

A full flag of quotient-closed coordinates is exactly a nested full flag of right-projective coordinate ideals in Lambda=End_A(G), while Sub flags are left-projective; for Gamma=Lambda^op the side names reverse.  Therefore the displayed differences rule out an inclusion-preserving, rank-preserving duality of these ideals.  The A4-left-cut target is especially sharp: the rank and one-edge profiles still agree, but composition of two coordinate deletions already differs.  Any OP mechanism through projective trace ideals must discard flag/incidence data and work by a genuinely aggregate cancellation.
