# Extremal deletion response probe

Date: 2026-07-12T10:33:29+09:00

Command: `bash tools/uv-run python experiments/incidence-op/extremal_deletion_probe.py`

Conventions: right modules over GF(2); vertex 0 is the deleted minimal
poset element. `old_rank` counts indecomposables supported away from
vertex 0 and `new_rank` counts those with nonzero vertex-0 coordinate.
FAC uses collective Hom-image spans; SUB uses joint Hom-kernels.

| case | indec (old/new) | FAC/SUB states | graded OP | bivariate `(old,new)` aggregate | fiber multisets by old rank | first mismatch |
|---|---:|---:|---:|---:|---:|---|
| diamond | 11 (6/5) | 168/168 | True | False | False | (0,2): 2 vs 0 |
| poset_n5_01_02_03_04_13_23 | 18 (7/11) | 1536/1536 | True | False | False | (0,2): 3 vs 0 |
| poset_n5_01_02_03_04_13_14_23 | 19 (10/9) | 1800/1800 | True | False | False | (0,2): 2 vs 0 |

For every row and both closure types, projection to the old modules is
an old closed set and exhaustive reconstruction from `(C0,D)` plus the
full Horn boundary is exact. Thus the extremal deletion formula passes
the three first-contact cases. The bivariate comparison tests a stronger
candidate recurrence than graded OP; any mismatch rules out a recurrence
depending only on the old and new ranks, even though diagonal sums may
still agree by graded OP.
