# Gentle tree algebras census (n <= 5 vertices) v1

- Command: `uv run python experiments/enumeration/gentle_trees_census.py`
- Conventions: GF(2); gentle tree algebras = tree quiver, in/out <= 2, quadratic monomial relations with gentle/string conditions; profiles deduplicated by (#ind, |L_Q|, R_Q, |L_I|, R_I).
- 138 cases, 38 invariant profiles; |L_Q| = |L_S| asserted in every case.

| tree | #ind | |L_Q| | R_Q palin | |L_I| | mult |
|---|---|---|---|---|---|
| path3 | 5 | 18 | True | 28 | 2 |
| path3 | 6 | 24 | True | 56 | 2 |
| path3 | 6 | 24 | True | 64 | 2 |
| path4 | 7 | 54 | True | 100 | 2 |
| path4 | 8 | 72 | True | 184 | 4 |
| path4 | 8 | 72 | True | 208 | 4 |
| path4 | 10 | 120 | True | 608 | 2 |
| path4 | 10 | 120 | True | 784 | 4 |
| path4 | 10 | 120 | True | 880 | 2 |
| path5 | 9 | 162 | True | 356 | 2 |
| path5 | 10 | 216 | True | 608 | 2 |
| path5 | 10 | 216 | True | 664 | 4 |
| path5 | 10 | 216 | True | 680 | 2 |
| path5 | 10 | 216 | True | 752 | 4 |
| path5 | 11 | 288 | True | 1168 | 2 |
| path5 | 11 | 288 | True | 1312 | 4 |
| path5 | 11 | 288 | True | 1472 | 2 |
| path5 | 12 | 360 | True | 1936 | 4 |
| path5 | 12 | 360 | True | 2464 | 4 |
| path5 | 12 | 360 | True | 2480 | 4 |
| path5 | 12 | 360 | True | 2768 | 4 |
| path5 | 15 | 720 | True | 9440 | 2 |
| path5 | 15 | 720 | True | 13312 | 4 |
| path5 | 15 | 720 | True | 15328 | 2 |
| path5 | 15 | 720 | True | 16432 | 4 |
| path5 | 15 | 720 | True | 16992 | 2 |
| path5 | 15 | 720 | True | 18752 | 2 |
| spider211 | 11 | 288 | True | 1112 | 4 |
| spider211 | 11 | 288 | True | 1168 | 4 |
| spider211 | 11 | 288 | True | 1184 | 4 |
| spider211 | 13 | 480 | True | 3424 | 4 |
| spider211 | 13 | 480 | True | 3856 | 4 |
| spider211 | 13 | 480 | True | 4320 | 4 |
| spider211 | 13 | 480 | True | 4384 | 4 |
| spider211 | 14 | 600 | True | 6352 | 4 |
| spider211 | 14 | 600 | True | 8000 | 4 |
| star3 | 9 | 96 | True | 352 | 12 |
| star4 | 13 | 504 | False | 3312 | 12 |
