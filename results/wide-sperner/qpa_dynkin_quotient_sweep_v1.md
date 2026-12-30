# Dynkin-quiver quotient wide(Lambda) strong-Sperner sweep

Thread: wide-sperner. Date: 2026-07-11. Script: `experiments/wide-sperner/qpa_wide_poset.py`.

## Conventions

wide(Lambda) by inclusion over GF(2); every presentation is a quotient of a fixed labelled hereditary Dynkin quiver, with an arbitrary orientation and an arbitrary subset of oriented length-two paths imposed as monomial zero relations. Hence each algebra is representation-finite; QPA AR-knitting termination below cap 500 independently certifies the enumerated module list. Wide posets and exact strong-Sperner checks use the same conventions and two-algorithm cross-check as the rad^2-zero sweep.

## Scope and verdict

- Dynkin types: D4, D5.
- Labelled orientation/relation presentations generated: 104; run: 104; QPA-complete: 104.
- Presentations non-special-biserial already by the in/out-degree condition: 8.
- Strongly Sperner passes: 104; failures: 0; total time: 188.3 s.

The list is exhaustive as labelled presentations in the stated scope; diagram-isomorphic duplicates were deliberately retained as independent regression checks.

## Per-case table

| case | non-SB degree | indecs | bricks | wides | Whitney | strong Sperner | seconds |
|---|---:|---:|---:|---:|---|---:|---:|
| dynq_D4_o000_r00 | False | 12 | 12 | 50 | [1,12,24,12,1] | True | 1.62 |
| dynq_D4_o000_r01 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.62 |
| dynq_D4_o000_r10 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.43 |
| dynq_D4_o000_r11 | False | 8 | 8 | 32 | [1,8,14,8,1] | True | 1.34 |
| dynq_D4_o001_r00 | False | 12 | 12 | 50 | [1,12,24,12,1] | True | 1.53 |
| dynq_D4_o001_r01 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.39 |
| dynq_D4_o001_r10 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.42 |
| dynq_D4_o001_r11 | False | 8 | 8 | 32 | [1,8,14,8,1] | True | 1.27 |
| dynq_D4_o010_r00 | False | 12 | 12 | 50 | [1,12,24,12,1] | True | 1.54 |
| dynq_D4_o010_r01 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.42 |
| dynq_D4_o010_r10 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.67 |
| dynq_D4_o010_r11 | False | 8 | 8 | 32 | [1,8,14,8,1] | True | 1.35 |
| dynq_D4_o011_rnone | True | 12 | 12 | 50 | [1,12,24,12,1] | True | 1.7 |
| dynq_D4_o100_rnone | True | 12 | 12 | 50 | [1,12,24,12,1] | True | 1.79 |
| dynq_D4_o101_r00 | False | 12 | 12 | 50 | [1,12,24,12,1] | True | 1.79 |
| dynq_D4_o101_r01 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.55 |
| dynq_D4_o101_r10 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.54 |
| dynq_D4_o101_r11 | False | 8 | 8 | 32 | [1,8,14,8,1] | True | 1.44 |
| dynq_D4_o110_r00 | False | 12 | 12 | 50 | [1,12,24,12,1] | True | 1.9 |
| dynq_D4_o110_r01 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.43 |
| dynq_D4_o110_r10 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.54 |
| dynq_D4_o110_r11 | False | 8 | 8 | 32 | [1,8,14,8,1] | True | 1.37 |
| dynq_D4_o111_r00 | False | 12 | 12 | 50 | [1,12,24,12,1] | True | 1.86 |
| dynq_D4_o111_r01 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.44 |
| dynq_D4_o111_r10 | False | 9 | 9 | 37 | [1,9,17,9,1] | True | 1.47 |
| dynq_D4_o111_r11 | False | 8 | 8 | 32 | [1,8,14,8,1] | True | 1.32 |
| dynq_D5_o0000_r000 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 3.08 |
| dynq_D5_o0000_r001 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.79 |
| dynq_D5_o0000_r010 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.92 |
| dynq_D5_o0000_r011 | False | 11 | 11 | 86 | [1,11,31,31,11,1] | True | 1.51 |
| dynq_D5_o0000_r100 | False | 14 | 14 | 114 | [1,14,42,42,14,1] | True | 1.79 |
| dynq_D5_o0000_r101 | False | 11 | 11 | 88 | [1,11,32,32,11,1] | True | 1.47 |
| dynq_D5_o0000_r110 | False | 11 | 11 | 88 | [1,11,32,32,11,1] | True | 1.45 |
| dynq_D5_o0000_r111 | False | 10 | 10 | 78 | [1,10,28,28,10,1] | True | 1.36 |
| dynq_D5_o0001_r000 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.55 |
| dynq_D5_o0001_r001 | False | 14 | 14 | 118 | [1,14,44,44,14,1] | True | 1.87 |
| dynq_D5_o0001_r010 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.89 |
| dynq_D5_o0001_r011 | False | 12 | 12 | 94 | [1,12,34,34,12,1] | True | 1.66 |
| dynq_D5_o0001_r100 | False | 14 | 14 | 114 | [1,14,42,42,14,1] | True | 1.84 |
| dynq_D5_o0001_r101 | False | 11 | 11 | 86 | [1,11,31,31,11,1] | True | 1.81 |
| dynq_D5_o0001_r110 | False | 11 | 11 | 88 | [1,11,32,32,11,1] | True | 1.91 |
| dynq_D5_o0001_r111 | False | 10 | 10 | 76 | [1,10,27,27,10,1] | True | 1.6 |
| dynq_D5_o0010_r000 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 3.09 |
| dynq_D5_o0010_r001 | False | 14 | 14 | 118 | [1,14,44,44,14,1] | True | 2.18 |
| dynq_D5_o0010_r010 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 2.22 |
| dynq_D5_o0010_r011 | False | 12 | 12 | 94 | [1,12,34,34,12,1] | True | 1.87 |
| dynq_D5_o0010_r100 | False | 14 | 14 | 114 | [1,14,42,42,14,1] | True | 2.32 |
| dynq_D5_o0010_r101 | False | 11 | 11 | 86 | [1,11,31,31,11,1] | True | 1.86 |
| dynq_D5_o0010_r110 | False | 11 | 11 | 88 | [1,11,32,32,11,1] | True | 1.9 |
| dynq_D5_o0010_r111 | False | 10 | 10 | 76 | [1,10,27,27,10,1] | True | 1.79 |
| dynq_D5_o0011_r0 | True | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 3.13 |
| dynq_D5_o0011_r1 | True | 14 | 14 | 114 | [1,14,42,42,14,1] | True | 2.02 |
| dynq_D5_o0100_rnone | True | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 3.01 |
| dynq_D5_o0101_r00 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 3.22 |
| dynq_D5_o0101_r01 | False | 14 | 14 | 118 | [1,14,44,44,14,1] | True | 2.38 |
| dynq_D5_o0101_r10 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.77 |
| dynq_D5_o0101_r11 | False | 12 | 12 | 94 | [1,12,34,34,12,1] | True | 1.71 |
| dynq_D5_o0110_r00 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.39 |
| dynq_D5_o0110_r01 | False | 14 | 14 | 118 | [1,14,44,44,14,1] | True | 1.88 |
| dynq_D5_o0110_r10 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.56 |
| dynq_D5_o0110_r11 | False | 12 | 12 | 94 | [1,12,34,34,12,1] | True | 1.43 |
| dynq_D5_o0111_r00 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.4 |
| dynq_D5_o0111_r01 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.55 |
| dynq_D5_o0111_r10 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.85 |
| dynq_D5_o0111_r11 | False | 11 | 11 | 86 | [1,11,31,31,11,1] | True | 1.41 |
| dynq_D5_o1000_r00 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.41 |
| dynq_D5_o1000_r01 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.89 |
| dynq_D5_o1000_r10 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.6 |
| dynq_D5_o1000_r11 | False | 11 | 11 | 86 | [1,11,31,31,11,1] | True | 1.3 |
| dynq_D5_o1001_r00 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.35 |
| dynq_D5_o1001_r01 | False | 14 | 14 | 118 | [1,14,44,44,14,1] | True | 1.75 |
| dynq_D5_o1001_r10 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.59 |
| dynq_D5_o1001_r11 | False | 12 | 12 | 94 | [1,12,34,34,12,1] | True | 1.52 |
| dynq_D5_o1010_r00 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 3.08 |
| dynq_D5_o1010_r01 | False | 14 | 14 | 118 | [1,14,44,44,14,1] | True | 1.88 |
| dynq_D5_o1010_r10 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.59 |
| dynq_D5_o1010_r11 | False | 12 | 12 | 94 | [1,12,34,34,12,1] | True | 1.57 |
| dynq_D5_o1011_rnone | True | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.36 |
| dynq_D5_o1100_r0 | True | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.44 |
| dynq_D5_o1100_r1 | True | 14 | 14 | 114 | [1,14,42,42,14,1] | True | 2.17 |
| dynq_D5_o1101_r000 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.63 |
| dynq_D5_o1101_r001 | False | 14 | 14 | 118 | [1,14,44,44,14,1] | True | 1.76 |
| dynq_D5_o1101_r010 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.75 |
| dynq_D5_o1101_r011 | False | 12 | 12 | 94 | [1,12,34,34,12,1] | True | 1.49 |
| dynq_D5_o1101_r100 | False | 14 | 14 | 114 | [1,14,42,42,14,1] | True | 1.75 |
| dynq_D5_o1101_r101 | False | 11 | 11 | 86 | [1,11,31,31,11,1] | True | 1.32 |
| dynq_D5_o1101_r110 | False | 11 | 11 | 88 | [1,11,32,32,11,1] | True | 1.57 |
| dynq_D5_o1101_r111 | False | 10 | 10 | 76 | [1,10,27,27,10,1] | True | 1.27 |
| dynq_D5_o1110_r000 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.43 |
| dynq_D5_o1110_r001 | False | 14 | 14 | 118 | [1,14,44,44,14,1] | True | 1.74 |
| dynq_D5_o1110_r010 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.61 |
| dynq_D5_o1110_r011 | False | 12 | 12 | 94 | [1,12,34,34,12,1] | True | 1.46 |
| dynq_D5_o1110_r100 | False | 14 | 14 | 114 | [1,14,42,42,14,1] | True | 1.8 |
| dynq_D5_o1110_r101 | False | 11 | 11 | 86 | [1,11,31,31,11,1] | True | 1.96 |
| dynq_D5_o1110_r110 | False | 11 | 11 | 88 | [1,11,32,32,11,1] | True | 1.51 |
| dynq_D5_o1110_r111 | False | 10 | 10 | 76 | [1,10,27,27,10,1] | True | 1.28 |
| dynq_D5_o1111_r000 | False | 20 | 20 | 182 | [1,20,70,70,20,1] | True | 2.4 |
| dynq_D5_o1111_r001 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.55 |
| dynq_D5_o1111_r010 | False | 13 | 13 | 108 | [1,13,40,40,13,1] | True | 1.6 |
| dynq_D5_o1111_r011 | False | 11 | 11 | 86 | [1,11,31,31,11,1] | True | 1.31 |
| dynq_D5_o1111_r100 | False | 14 | 14 | 114 | [1,14,42,42,14,1] | True | 1.97 |
| dynq_D5_o1111_r101 | False | 11 | 11 | 88 | [1,11,32,32,11,1] | True | 1.54 |
| dynq_D5_o1111_r110 | False | 11 | 11 | 88 | [1,11,32,32,11,1] | True | 1.46 |
| dynq_D5_o1111_r111 | False | 10 | 10 | 78 | [1,10,28,28,10,1] | True | 1.43 |

