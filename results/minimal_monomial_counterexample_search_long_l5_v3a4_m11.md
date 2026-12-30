# Long-Relation Minimal Monomial/String Counterexample Search

This search allows monomial path relations up to length `5` and uses the generalized string/no-band certificate.

## Scope

- Vertices: `1` to `3`
- Arrows: `1` to `4`
- Loops allowed: `True`
- Max parallel arrows per ordered vertex pair: `2`
- Connected underlying quiver: `True`
- Max relation length: `5`
- Lower-bound cap `vertices + arrows <= max_modules`: `True`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Arrow multisets emitted before connected/relation filters: `357`
- Lower-bound skipped arrow multisets: `0`
- Unique quiver/relation cases before prefilter: `1539`
- String/no-band certified cases scanned by QPA: `445`
- QPA successful cases: `51`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `394`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `None`

## Minimal Counterexamples

| case | indecs | closed | rank polynomial | arrows | relations |
|---|---:|---:|---|---|---|
| long_m3_00853 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` |
| long_m3_00854 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |

## Counts By Indecomposable Number

| indecomposables | Peck | non-Peck | unresolved | total |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 1 |
| 3 | 2 | 0 | 0 | 2 |
| 4 | 2 | 0 | 0 | 2 |
| 5 | 3 | 0 | 0 | 3 |
| 6 | 5 | 0 | 0 | 5 |
| 7 | 6 | 0 | 0 | 6 |
| 8 | 6 | 0 | 0 | 6 |
| 9 | 10 | 0 | 0 | 10 |
| 10 | 6 | 0 | 0 | 6 |
| 11 | 8 | 2 | 0 | 10 |

## All Scanned String/No-Band Cases

| case | v | arrows | relations | indecs | closed | Peck | interest |
|---|---:|---|---|---:|---:|---|---|
| long_m1_00002 | 1 | `a1:1->1` | `a1_a1_a1_a1_a1` | 5 | 6 | True | `peck_by_normalized_matching` |
| long_m1_00003 | 1 | `a1:1->1` | `a1_a1_a1_a1` | 4 | 5 | True | `peck_by_normalized_matching` |
| long_m1_00004 | 1 | `a1:1->1` | `a1_a1_a1` | 3 | 4 | True | `peck_by_normalized_matching` |
| long_m1_00005 | 1 | `a1:1->1` | `a1_a1` | 2 | 3 | True | `peck_by_normalized_matching` |
| long_m2_00023 | 2 | `a1:2->1` | `none` | 3 | 6 | True | `peck_by_normalized_matching` |
| long_m2_00025 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2_a2_a2` | 11 | 42 | True | `peck_by_exact_strong_sperner` |
| long_m2_00026 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2_a2` | 9 | 30 | True | `peck_by_exact_strong_sperner` |
| long_m2_00027 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00028 | 2 | `a1:2->1,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00031 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2_a2_a2` | 11 | 42 | True | `peck_by_exact_strong_sperner` |
| long_m2_00032 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2_a2` | 9 | 30 | True | `peck_by_exact_strong_sperner` |
| long_m2_00033 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00034 | 2 | `a1:1->2,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00036 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2_a1` | 11 | 42 | True | `peck_by_normalized_matching` |
| long_m2_00037 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2_a1,a2_a1_a2_a1_a2` | 10 | 36 | True | `peck_by_normalized_matching` |
| long_m2_00038 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2` | 9 | 30 | True | `peck_by_normalized_matching` |
| long_m2_00039 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2,a2_a1_a2_a1` | 8 | 25 | True | `peck_by_normalized_matching` |
| long_m2_00040 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1` | 7 | 20 | True | `peck_by_normalized_matching` |
| long_m2_00041 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1,a2_a1_a2` | 6 | 16 | True | `peck_by_normalized_matching` |
| long_m2_00042 | 2 | `a1:1->2,a2:2->1` | `a1_a2` | 5 | 12 | True | `peck_by_normalized_matching` |
| long_m2_00043 | 2 | `a1:1->2,a2:2->1` | `a1_a2,a2_a1` | 4 | 9 | True | `peck_by_normalized_matching` |
| long_m2_00085 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00086 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00087 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00116 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00117 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00131 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00132 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00133 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00137 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1_a1,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00139 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00141 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00142 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00144 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00145 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00147 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00148 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00149 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00153 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00154 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00155 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00461 | 3 | `a1:3->1,a2:3->2` | `none` | 6 | 24 | True | `peck_by_exact_strong_sperner` |
| long_m3_00462 | 3 | `a1:2->3,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| long_m3_00463 | 3 | `a1:2->3,a2:3->1` | `a1_a2` | 5 | 18 | True | `peck_by_normalized_matching` |
| long_m3_00464 | 3 | `a1:2->1,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| long_m3_00466 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00467 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00468 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00469 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00470 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00472 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00473 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00474 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00475 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00476 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00477 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00478 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00479 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3` | 11 | 100 | True | `peck_by_normalized_matching` |
| long_m3_00480 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1,a3_a1_a3` | 10 | 80 | True | `peck_by_exact_strong_sperner` |
| long_m3_00481 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00482 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1_a2` | 10 | 80 | True | `peck_by_exact_strong_sperner` |
| long_m3_00483 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00484 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00487 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00489 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00490 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00491 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00492 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00493 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00495 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00496 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00497 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00498 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a2_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00500 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00501 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1_a1` | 11 | 90 | True | `peck_by_exact_strong_sperner` |
| long_m3_00502 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00504 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00505 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00506 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00507 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00509 | 3 | `a1:2->1,a2:3->1,a3:3->2` | `a3_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00511 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00512 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00513 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3_a2,a3_a2_a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00514 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00515 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00516 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3,a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00517 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2` | 11 | 100 | True | `peck_by_exact_strong_sperner` |
| long_m3_00518 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00519 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2,a3_a2_a3` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00520 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00521 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a1_a3_a2` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00522 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00523 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00524 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00525 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00526 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00528 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00529 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00530 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00532 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00533 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2_a2` | 11 | 90 | True | `peck_by_exact_strong_sperner` |
| long_m3_00534 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00536 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00537 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3,a2_a1_a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00538 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3,a2_a1_a3_a2_a1,a3_a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00539 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00540 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1,a3_a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00541 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1,a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00542 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1,a2_a1_a3_a2,a3_a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00543 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00544 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a3_a2_a1_a3` | 11 | 100 | True | `peck_by_normalized_matching` |
| long_m3_00545 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a2_a1_a3` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00546 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a2_a1_a3,a3_a2_a1` | 9 | 64 | True | `peck_by_normalized_matching` |
| long_m3_00547 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00548 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a3_a2_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00549 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1` | 7 | 36 | True | `peck_by_normalized_matching` |
| long_m3_00550 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1,a3_a2` | 6 | 27 | True | `peck_by_normalized_matching` |
| long_m3_00568 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00569 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00571 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00572 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00573 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00574 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00578 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00580 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00582 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4_a4,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00583 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00585 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00586 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00588 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00589 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00590 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00597 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00598 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00599 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00601 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a2_a4_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00602 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a2_a4_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00603 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1,a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00645 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00646 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00647 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00649 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a4_a2_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00650 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a4_a2_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00651 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00680 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00681 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a4_a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00682 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00683 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a4_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00684 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a1_a2_a3,a4_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00698 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00699 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4_a2,a4_a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00700 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00701 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00702 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00703 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00709 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00711 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00712 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00714 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00715 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00716 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00718 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00719 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00720 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00839 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00840 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00841 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4_a2,a4_a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00842 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00843 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00844 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00845 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00846 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00847 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00848 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00849 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00850 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00851 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00852 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00853 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| long_m3_00854 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| long_m3_00856 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00857 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00859 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00860 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00861 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00862 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00866 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00868 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00870 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00871 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00873 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00874 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00876 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00877 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00878 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00885 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00886 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00888 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00889 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00890 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00891 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00895 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00896 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a1_a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00898 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00899 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00900 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00901 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00902 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00903 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00904 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00905 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00906 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00907 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00908 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00909 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00911 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00912 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00913 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00915 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a3_a1_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00916 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a3_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00917 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00921 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00924 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00925 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3_a1,a2_a2_a2_a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00927 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00929 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00930 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00931 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00932 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00934 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00936 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a3_a1_a3_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00937 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00938 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00940 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00941 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00943 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00944 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00945 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00946 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00947 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00948 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00949 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00951 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00952 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00954 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a3_a1_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00955 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00956 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00957 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00959 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00960 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00961 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00963 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00964 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00965 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01007 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01008 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01010 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01011 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01012 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01013 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01042 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01043 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01044 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01045 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01046 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01050 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01051 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a2_a3_a4,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01053 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01054 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01055 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01057 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a3_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01058 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a3_a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01059 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01061 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01062 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01063 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01064 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01065 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01066 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01067 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01068 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01069 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01073 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01076 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2_a2,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01077 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4_a1,a2_a2_a2_a2_a2,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01079 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01081 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01082 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01083 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01084 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01086 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01088 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01089 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01090 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01092 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01093 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01095 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01096 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01097 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01098 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01099 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01100 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01101 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01103 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01104 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01106 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a4_a1_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01107 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01108 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01109 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01110 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01111 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1,a2_a3_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01113 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01114 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01115 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01116 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01118 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01119 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01120 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01191 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01193 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a2_a1_a3_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01194 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01195 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a2_a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01197 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01198 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01200 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01201 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01203 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01204 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01228 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01229 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4,a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01230 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01231 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01232 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01234 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01235 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01237 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01238 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01239 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01240 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01242 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01243 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01245 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01246 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01247 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01248 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01250 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01251 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01252 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01312 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01313 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a2_a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01314 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01315 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01316 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a1_a4_a3_a2,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01317 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01318 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01319 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01320 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01330 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01331 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a4_a3_a2,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01332 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01333 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01334 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01335 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01336 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01337 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01338 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01339 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01340 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01341 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01342 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01343 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01344 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01345 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01346 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01431 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01432 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01434 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01435 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01436 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01437 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01438 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01439 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01440 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01441 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01442 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01443 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01444 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01445 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01446 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01450 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01451 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01452 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01453 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01454 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01455 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01460 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01462 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01464 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01465 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01467 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01468 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01470 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01471 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01472 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01476 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01478 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01480 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01481 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01483 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01484 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01486 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01487 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01488 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01490 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01491 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01493 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01494 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01495 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01496 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01498 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01499 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01500 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01502 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01503 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01505 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01506 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01507 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01508 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01510 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01511 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01512 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01515 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01516 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01517 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01518 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01527 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01529 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01530 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01532 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01533 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01534 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01536 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01537 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01538 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
