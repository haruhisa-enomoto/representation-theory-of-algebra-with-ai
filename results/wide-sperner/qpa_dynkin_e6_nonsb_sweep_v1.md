# Dynkin-quiver quotient wide(Lambda) strong-Sperner sweep

Thread: wide-sperner. Date: 2026-07-11. Script: `experiments/wide-sperner/qpa_wide_poset.py`.

## Conventions

wide(Lambda) by inclusion over GF(2); every presentation is a quotient of a fixed labelled hereditary Dynkin quiver, with an arbitrary orientation and an arbitrary subset of oriented length-two paths imposed as monomial zero relations. Hence each algebra is representation-finite; QPA AR-knitting termination below cap 500 independently certifies the enumerated module list. Wide posets and exact strong-Sperner checks use the same conventions and two-algorithm cross-check as the rad^2-zero sweep.

## Scope and verdict

- Dynkin types: E6.
- Non-special-biserial-by-degree filter: True.
- Labelled orientation/relation presentations generated: 18; run: 18; QPA-complete: 18.
- Presentations non-special-biserial already by the in/out-degree condition: 18.
- Strongly Sperner passes: 18; failures: 0; total time: 120.2 s.

The list is exhaustive as labelled presentations in the stated scope; diagram-isomorphic duplicates were deliberately retained as independent regression checks.

## Per-case table

| case | non-SB degree | indecs | bricks | wides | Whitney | strong Sperner | seconds |
|---|---:|---:|---:|---:|---|---:|---:|
| dynq_E6_o00101_r0 | True | 36 | 36 | 833 | [1,36,204,351,204,36,1] | True | 8.82 |
| dynq_E6_o00101_r1 | True | 22 | 22 | 406 | [1,22,100,160,100,22,1] | True | 3.4 |
| dynq_E6_o00111_r00 | True | 36 | 36 | 833 | [1,36,204,351,204,36,1] | True | 9.28 |
| dynq_E6_o00111_r01 | True | 22 | 22 | 406 | [1,22,100,160,100,22,1] | True | 3.9 |
| dynq_E6_o00111_r10 | True | 22 | 22 | 406 | [1,22,100,160,100,22,1] | True | 4.31 |
| dynq_E6_o00111_r11 | True | 16 | 16 | 261 | [1,16,64,99,64,16,1] | True | 2.26 |
| dynq_E6_o01000_r0 | True | 36 | 36 | 833 | [1,36,204,351,204,36,1] | True | 9.55 |
| dynq_E6_o01000_r1 | True | 22 | 22 | 406 | [1,22,100,160,100,22,1] | True | 4.2 |
| dynq_E6_o01010_rnone | True | 36 | 36 | 833 | [1,36,204,351,204,36,1] | True | 9.54 |
| dynq_E6_o10101_rnone | True | 36 | 36 | 833 | [1,36,204,351,204,36,1] | True | 10.11 |
| dynq_E6_o10111_r0 | True | 36 | 36 | 833 | [1,36,204,351,204,36,1] | True | 11.01 |
| dynq_E6_o10111_r1 | True | 22 | 22 | 406 | [1,22,100,160,100,22,1] | True | 4.35 |
| dynq_E6_o11000_r00 | True | 36 | 36 | 833 | [1,36,204,351,204,36,1] | True | 10.89 |
| dynq_E6_o11000_r01 | True | 22 | 22 | 406 | [1,22,100,160,100,22,1] | True | 4.57 |
| dynq_E6_o11000_r10 | True | 22 | 22 | 406 | [1,22,100,160,100,22,1] | True | 4.58 |
| dynq_E6_o11000_r11 | True | 16 | 16 | 261 | [1,16,64,99,64,16,1] | True | 3.42 |
| dynq_E6_o11010_r0 | True | 36 | 36 | 833 | [1,36,204,351,204,36,1] | True | 11.57 |
| dynq_E6_o11010_r1 | True | 22 | 22 | 406 | [1,22,100,160,100,22,1] | True | 4.41 |

