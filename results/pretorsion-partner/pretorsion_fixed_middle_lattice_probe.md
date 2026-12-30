# Fixed-middle lattice audit

Generated: 2026-07-12T09:39:58+09:00

Exact command:
`bash tools/uv-run python experiments/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.py`

Every stored complete pretorsion relation is checked exactly. A fiber
consists of all pairs with one fixed overlap `Z = T intersect F`.
The ambient operations use the proved candidate meet/join formulas.

| case | fibers | singleton = interval | lattice = ambient sublattice = SD both | componentwise = distributive = graded = modular | comparable rectangles |
|---|---:|---:|---:|---:|---:|
| A2_hereditary | 8 | 4 | 8 | 7 | 15 |
| A3_linear_hereditary | 56 | 24 | 56 | 49 | 254 |
| A3_linear_rad2 | 28 | 8 | 28 | 25 | 154 |
| A3_fork_hereditary | 64 | 40 | 64 | 58 | 273 |
| lollipop_rad3 | 40 | 24 | 40 | 37 | 120 |
| A4_linear_hereditary | 608 | 236 | 608 | 528 | 5374 |
| A4_alternating_hereditary | 880 | 544 | 880 | 832 | 6575 |
| A4_one_flip_hereditary | 784 | 464 | 784 | 722 | 6103 |
| commutative_square | 996 | 452 | 996 | 908 | 10015 |
| A5_linear_hereditary | 9440 | 3328 | 9440 | 8148 | 142288 |
| D4_0in_hereditary | 2816 | 2080 | 2816 | 2752 | 16539 |
| D4_1in_hereditary | 2128 | 1440 | 2128 | 2034 | 13669 |
| D4_2in_hereditary | 2128 | 1440 | 2128 | 2034 | 13669 |
| D4_3in_hereditary | 2816 | 2080 | 2816 | 2752 | 16539 |

All fibers are lattices, ambient sublattices, and meet- and
join-semidistributive. Exactly two property profiles occur:
distributive/modular/graded with componentwise operations, or
non-distributive/nonmodular/non-graded without those operations.
A fiber is an ambient interval exactly when it is a singleton.

Smallest negative witness: for `A2_hereditary` and `Z = 0`, the
five torsion pairs form `N5`. The componentwise join of pairs
with masks `(1,2)` and `(2,5)` is `(3,0)`, which is not
pretorsion; their actual join is `(7,0)`.

Total distinct comparable same-middle pairs: 231587.
Every outer cross is pretorsion with strictly larger middle; no
inner cross is pretorsion for a distinct same-middle pair.
