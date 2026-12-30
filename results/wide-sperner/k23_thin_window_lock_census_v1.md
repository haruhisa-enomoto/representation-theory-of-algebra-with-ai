# K_{2,3} thin-window insertion-lock census

- Date: 2026-07-13  Agent: claude  Thread: wide-sperner
- Script: `experiments/wide-sperner/k23_thin_window_lock_census.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/k23_thin_window_lock_census.py --include-h4`
- Data: `data/wide-sperner/k23_thin_window_lock_census_v1.json`
- Status: complete
- Owner applet: `http://127.0.0.1:8080/api` (client `wsp-claude-k23-v1`)

## Conventions

wide(Lambda) is ordered by inclusion of its indecomposable-member set; rank is graded inclusion rank (= |semibrick|); a thin window is a rank-two interval with exactly two middles; a K23 hit is five distinct same-rank elements X,Y,A1,A2,A3 with all six pairs {X,Ai},{Y,Ai} exact thin middle pairs and six pairwise-distinct window lower endpoints. Algebra enumeration is solely by the owner's Kotlin FD-applet; shard orders via lib/python/subcat/shard_orders.py (kappa/CLO conventions of the owner's arXiv:2201.00595).

## Question

Does the first unresolved six-path insertion lock of the symmetric-
linkage route (a K_{2,3} of six thin rank-two windows with six
distinct lower endpoints; notes 2026-07-12-0028/-0048) ever occur in
an actual wide poset?

## Verdict

K23 hits: **33689** across 837 zoo algebras, 8 shard orders, 3 controls.

| arm | posets | thin windows | K22 sq (distinct lowers) | K23 near-miss | K23 degenerate (uppers collapse) | K23 LOCK HITS | cap hit |
|---|---:|---:|---:|---:|---:|---:|---:|
| control | 3 | 128 | 126 | 190 | 10 | 1 | 0 |
| zoo | 837 | 174540 | 262610 | 345545 | 48056 | 33688 | 0 |
| shard | 8 | 28233 | 6528 | 23094 | 698 | 0 | 0 |

## Per-poset detail (shard orders and controls)

| poset | elements | thin windows | max common thin-nbhd | K22 | near-miss | degenerate | LOCK HITS |
|---|---:|---:|---:|---:|---:|---:|---:|
| Boolean B5 | 32 | 80 | 4 | 120 | 190 | 10 | 0 |
| chain product C3xC3xC3 | 27 | 36 | 2 | 0 | 0 | 0 | 0 |
| synthetic K23 (self-test) | 19 | 12 | 3 | 6 | 0 | 0 | 1 |
| Psi(A3) | 24 | 7 | 1 | 0 | 0 | 0 | 0 |
| Psi(B3) | 48 | 17 | 1 | 0 | 0 | 0 | 0 |
| Psi(H3) | 120 | 47 | 1 | 0 | 0 | 0 | 0 |
| Psi(D4) | 192 | 192 | 3 | 12 | 3 | 0 | 0 |
| Psi(A4) | 120 | 157 | 4 | 0 | 4 | 0 | 0 |
| Psi(B4) | 384 | 607 | 6 | 80 | 159 | 4 | 0 |
| Psi(F4) | 1152 | 1789 | 5 | 208 | 464 | 0 | 0 |
| Psi(H4) | 14400 | 25417 | 9 | 6228 | 22464 | 694 | 0 |

## HIT DETAIL

### synthetic K23 (self-test)
```json
[
 {
  "rank": 2,
  "X": 7,
  "Y": 8,
  "A": [
   9,
   10,
   11
  ],
  "lowers": [
   1,
   2,
   3,
   4,
   5,
   6
  ],
  "uppers": [
   12,
   13,
   14,
   15,
   16,
   17
  ],
  "n_distinct_uppers": 6,
  "is_lock": true
 }
]
```
### zoo idx 37694
```json
[
 {
  "rank": 2,
  "X": 170,
  "Y": 543,
  "A": [
   51,
   143,
   252
  ],
  "lowers": [
   1,
   39,
   42,
   15,
   29,
   102
  ],
  "uppers": [
   319,
   322,
   428,
   553,
   591,
   592
  ],
  "n_distinct_uppers": 6,
  "is_lock": true
 },
 {
  "rank": 2,
  "X": 170,
  "Y": 543,
  "A": [
   51,
   143,
   257
  ],
  "lowers": [
   1,
   39,
   42,
   15,
   29,
   103
  ],
  "uppers": [
   319,
   322,
   430,
   553,
   591,
   592
  ],
  "n_distinct_uppers": 6,
  "is_lock": true
 },
 {
  "rank": 2,
  "X": 170,
  "Y": 543,
  "A": [
   51,
   144,
   251
  ],
  "lowers": [
   1,
   42,
   39,
   15,
   29,
   102
  ],
  "uppers": [
   319,
   322,
   428,
   553,
   592,
   591
  ],
  "n_distinct_uppers": 6,
  "is_lock": true
 }
]
```
### zoo idx 155238
```json
[
 {
  "rank": 2,
  "X": 227,
  "Y": 267,
  "A": [
   86,
   135,
   186
  ],
  "lowers": [
   19,
   26,
   23,
   12,
   24,
   3
  ],
  "uppers": [
   378,
   324,
   362,
   360,
   361,
   459
  ],
  "n_distinct_uppers": 6,
  "is_lock": true
 },
 {
  "rank": 2,
  "X": 227,
  "Y": 267,
  "A": [
   118,
   135,
   186
  ],
  "lowers": [
   19,
   26,
   23,
   43,
   24,
   3
  ],
  "uppers": [
   392,
   324,
   362,
   360,
   361,
   459
  ],
  "n_distinct_uppers": 6,
  "is_lock": true
 },
 {
  "rank": 2,
  "X": 244,
  "Y": 265,
  "A": [
   69,
   152,
   187
  ],
  "lowers": [
   28,
   26,
   27,
   7,
   35,
   3
  ],
  "uppers": [
   372,
   343,
   363,
   357,
   356,
   457
  ],
  "n_distinct_uppers": 6,
  "is_lock": true
 }
]
```

## Notes

- Zoo cases with >=1 near-miss (K_{2,3} incidence failing only lower-distinctness): 662/837.
- The synthetic control poset is a detector self-test: it must report exactly one hit.
- Scope: bounded census over the stored corpus; no exhaustiveness claim; a zero here does NOT prove exclusion.

## Timing

- elapsed_s: 201.64
- total_wall_s: 201.64
