# Positive-root arrangement obstruction

Date: 2026-07-12T10:38:30+09:00

Command: `bash tools/uv-run python experiments/incidence-op/root_arrangement_obstruction.py`

The hyperplanes are perpendicular to the indecomposable dimension
vectors. The displayed modular ranks are exact rational ranks: every
integer minor has absolute value below the chosen prime. Chamber counts
then follow from the characteristic polynomial and Zaslavsky's theorem.

| case | roots | Q-closed sets | arrangement chambers | difference | formula |
|---|---:|---:|---:|---:|---|
| radical_square_zero_A3_control | 5 | 18 | 18 | 0 | True |
| diamond | 11 | 168 | 160 | 8 | False |
| poset_n5_01_02_03_04_13_23 | 18 | 1536 | 1440 | 96 | False |
| poset_n5_01_02_03_04_13_14_23 | 19 | 1800 | 1680 | 120 | False |

The radical-square-zero control agrees, as do hereditary Dynkin controls
by the usual Coxeter arrangement. The commutative diamond is already a
counterexample: 168 quotient-closed subcategories versus 160 chambers.
Thus representation-directedness, positive-root uniqueness, and the Tits
form do not turn weak OP into ordinary root-hyperplane chamber counting.
Any fixed invertible change from dimension coordinates to K0/projective
coordinates leaves the arrangement matroid unchanged, so that repair does
not alter the obstruction.
