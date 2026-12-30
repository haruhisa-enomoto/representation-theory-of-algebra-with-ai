# Type A orientation spectrum v1

- Date: 2026-07-12; scope n = 2..6, every quiver-iso class.
- Script: `experiments/enumeration/type_a_orientation_spectrum.py`
- Command: `uv run python experiments/enumeration/type_a_orientation_spectrum.py 6`
- Conventions: GF(2); w[i]=R means arrow i->i+1; iso classes w ~ reverse(flip(w)); PT by Theorem A (pretorsion-partner row 1, strict reject form); middles = |L_I|; im phi via partner-set intersections (row 13).
- Checks passed: |L_Q| = |L_S| = (n+1)!, torsion = Catalan C_{n+1},
  calibration table (pretorsion rows 9/18, image-closed census,
  median Genocchi), op-invariance of #PT within each n.

| n | word | #PT | torsion | im phi | L_I = #middles |
|---|---|---|---|---|---|
| 2 | L | 17 | 5 | 5 | 8 |
| 3 | LL | 155 | 14 | 15 | 56 |
| 3 | LR | 163 | 14 | 14 | 64 |
| 3 | RL | 163 | 14 | 14 | 64 |
| 4 | LLL | 2073 | 42 | 52 | 608 |
| 4 | LLR | 2297 | 42 | 46 | 784 |
| 4 | LRL | 2441 | 42 | 43 | 880 |
| 4 | RLL | 2297 | 42 | 46 | 784 |
| 5 | LLLL | 38227 | 132 | 203 | 9440 |
| 5 | LLLR | 44299 | 132 | 172 | 13312 |
| 5 | LLRL | 49915 | 132 | 153 | 16432 |
| 5 | LLRR | 47379 | 132 | 162 | 15328 |
| 5 | LRLL | 49915 | 132 | 153 | 16432 |
| 5 | LRLR | 53627 | 132 | 142 | 18752 |
| 5 | LRRL | 50115 | 132 | 151 | 16992 |
| 5 | RLLL | 44299 | 132 | 172 | 13312 |
| 5 | RLRL | 53627 | 132 | 142 | 18752 |
| 5 | RRLL | 47379 | 132 | 162 | 15328 |
| 6 | LLLLL | 929569 | 429 | 877 | 198272 |
| 6 | LLLLR | 1117457 | 429 | 717 | 298432 |
| 6 | LLLRL | 1320545 | 429 | 614 | 395200 |
| 6 | LLLRR | 1272961 | 429 | 641 | 384832 |
| 6 | LLRLL | 1400993 | 429 | 585 | 433456 |
| 6 | LLRLR | 1523697 | 429 | 537 | 504416 |
| 6 | LLRRL | 1443937 | 429 | 563 | 474048 |
| 6 | LRLLL | 1320545 | 429 | 614 | 395200 |
| 6 | LRLLR | 1513721 | 429 | 533 | 505696 |
| 6 | LRLRL | 1634833 | 429 | 499 | 564096 |
| 6 | LRRLL | 1443937 | 429 | 563 | 474048 |
| 6 | LRRRL | 1321297 | 429 | 601 | 413504 |
| 6 | RLLLL | 1117457 | 429 | 717 | 298432 |
| 6 | RLLRL | 1513721 | 429 | 533 | 505696 |
| 6 | RLRLL | 1523697 | 429 | 537 | 504416 |
| 6 | RRLLL | 1272961 | 429 | 641 | 384832 |
