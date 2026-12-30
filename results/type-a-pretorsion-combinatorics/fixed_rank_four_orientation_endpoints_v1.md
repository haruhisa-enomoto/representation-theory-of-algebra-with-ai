# Exact fixed-rank-four orientation endpoints

- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/fixed_rank_four_orientation_endpoints.py`
- Python: `3.12.11`
- Method: Claim 60 alternating-subsequence rooted circuits of premise size <=4; exact union marked in a colex bitset; independent Claim 49 source/sink-cover scan.
- All formula-determination assertions and the independent direct-cover crosschecks passed.
- Claims 63--64 supply the exact degree-eight (parity-)polynomial bound used for all-rank interpolation.

## Alternating orientation

| n | N | circuit rules | nonclosed 4-sets | closed 4-sets |
|---:|---:|---:|---:|---:|
| 2 | 3 | 0 | 0 | 0 |
| 3 | 6 | 0 | 0 | 15 |
| 4 | 10 | 2 | 21 | 189 |
| 5 | 15 | 13 | 248 | 1117 |
| 6 | 21 | 52 | 1488 | 4497 |
| 7 | 28 | 163 | 6120 | 14355 |
| 8 | 36 | 435 | 20008 | 38897 |
| 9 | 45 | 1035 | 55398 | 93597 |
| 10 | 55 | 2253 | 135937 | 205118 |
| 11 | 66 | 4568 | 303098 | 417622 |
| 12 | 78 | 8735 | 626628 | 799797 |
| 13 | 91 | 15899 | 1216484 | 1456186 |
| 14 | 105 | 27747 | 2241744 | 2538486 |
| 15 | 120 | 46686 | 3950400 | 4264170 |
| 16 | 136 | 76090 | 6700516 | 6933314 |
| 17 | 153 | 120558 | 10990548 | 10957302 |
| 18 | 171 | 186294 | 17507322 | 16882488 |
| 19 | 190 | 281460 | 27169836 | 25432329 |

## Equioriented orientation

| n | N | binary circuit rules | nonclosed 4-sets | closed 4-sets |
|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 |
| 2 | 3 | 0 | 0 | 0 |
| 3 | 6 | 1 | 3 | 12 |
| 4 | 10 | 5 | 78 | 132 |
| 5 | 15 | 15 | 648 | 717 |
| 6 | 21 | 35 | 3255 | 2730 |
| 7 | 28 | 70 | 12145 | 8330 |
| 8 | 36 | 126 | 37107 | 21798 |
| 9 | 45 | 210 | 98091 | 50904 |
| 10 | 55 | 330 | 232221 | 108834 |
