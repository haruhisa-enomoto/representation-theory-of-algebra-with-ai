# Minimal Monomial/String Counterexample Search

This search targets minimal rank-symmetry / Peck counterexamples among representation-finite monomial string algebras in a bounded no-parallel loop-free search space.

## Scope

- Vertices: `2` to `4`
- Arrows: `1` to `5`
- Connected underlying quiver: `True`
- Relations: all subsets of length-2 monomial paths
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Unique quiver/relation cases before prefilter: `2566`
- String/no-band certified cases scanned by QPA: `162`
- QPA successful cases: `42`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `120`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `None`

## Minimal Counterexamples

| case | indecs | closed | rank polynomial | arrows | relations |
|---|---:|---:|---|---|---|
| minimal_m3_0062 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `1->2:a1,1->3:a2,2->1:a3,3->1:a4` | `a1_a3,a2_a4,a3_a2,a4_a1` |
| minimal_m3_0069 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `1->2:a1,1->3:a2,2->1:a3,3->1:a4` | `a1_a3,a2_a4,a3_a1,a4_a2` |

## Counts By Indecomposable Number

| indecomposables | Peck | non-Peck | unresolved | total |
|---:|---:|---:|---:|---:|
| 3 | 1 | 0 | 0 | 1 |
| 4 | 1 | 0 | 0 | 1 |
| 5 | 2 | 0 | 0 | 2 |
| 6 | 4 | 0 | 0 | 4 |
| 7 | 2 | 0 | 0 | 2 |
| 8 | 9 | 0 | 0 | 9 |
| 9 | 5 | 0 | 0 | 5 |
| 10 | 14 | 0 | 0 | 14 |
| 11 | 2 | 2 | 0 | 4 |

## All Scanned String/No-Band Cases

| case | v | arrows | relations | indecs | closed | Peck | interest |
|---|---:|---|---|---:|---:|---|---|
| minimal_m2_0001 | 2 | `1->2` | `none` | 3 | 6 | True | `peck_by_normalized_matching` |
| minimal_m2_0003 | 2 | `1->2,2->1` | `a1_a2` | 5 | 12 | True | `peck_by_normalized_matching` |
| minimal_m2_0004 | 2 | `1->2,2->1` | `a1_a2,a2_a1` | 4 | 9 | True | `peck_by_normalized_matching` |
| minimal_m3_0005 | 3 | `1->2,1->3` | `none` | 6 | 24 | True | `peck_by_exact_strong_sperner` |
| minimal_m3_0006 | 3 | `1->2,2->3` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| minimal_m3_0007 | 3 | `1->2,2->3` | `a1_a2` | 5 | 18 | True | `peck_by_normalized_matching` |
| minimal_m3_0008 | 3 | `1->2,3->2` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| minimal_m3_0011 | 3 | `1->2,1->3,2->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m3_0012 | 3 | `1->2,1->3,2->1` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| minimal_m3_0014 | 3 | `1->2,1->3,2->1` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| minimal_m3_0018 | 3 | `1->2,1->3,2->3` | `a1_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| minimal_m3_0021 | 3 | `1->2,2->1,3->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| minimal_m3_0022 | 3 | `1->2,2->1,3->1` | `a1_a2,a2_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| minimal_m3_0024 | 3 | `1->2,2->1,3->1` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| minimal_m3_0028 | 3 | `1->2,2->3,3->1` | `a1_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| minimal_m3_0029 | 3 | `1->2,2->3,3->1` | `a1_a2,a2_a3` | 7 | 36 | True | `peck_by_normalized_matching` |
| minimal_m3_0030 | 3 | `1->2,2->3,3->1` | `a1_a2,a2_a3,a3_a1` | 6 | 27 | True | `peck_by_normalized_matching` |
| minimal_m3_0062 | 3 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a2,a4_a1` | 11 | 126 | False | `rank_symmetry_failure` |
| minimal_m3_0068 | 3 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m3_0069 | 3 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| minimal_m3_0084 | 3 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m3_0088 | 3 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m3_0099 | 3 | `1->2,1->3,2->1,3->2` | `a2_a4,a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0376 | 4 | `1->2,1->3,2->4` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| minimal_m4_0377 | 4 | `1->2,1->3,2->4` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| minimal_m4_0379 | 4 | `1->2,1->3,4->1` | `a3_a1` | 9 | 96 | True | `peck_by_normalized_matching` |
| minimal_m4_0381 | 4 | `1->2,1->3,4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| minimal_m4_0382 | 4 | `1->2,2->3,3->4` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| minimal_m4_0383 | 4 | `1->2,2->3,3->4` | `a1_a2` | 8 | 72 | True | `peck_by_normalized_matching` |
| minimal_m4_0384 | 4 | `1->2,2->3,3->4` | `a2_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| minimal_m4_0385 | 4 | `1->2,2->3,3->4` | `a1_a2,a2_a3` | 7 | 54 | True | `peck_by_normalized_matching` |
| minimal_m4_0387 | 4 | `1->2,2->3,4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| minimal_m4_0389 | 4 | `1->2,2->3,4->3` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| minimal_m4_0390 | 4 | `1->2,2->3,4->3` | `a1_a2` | 8 | 72 | True | `peck_by_normalized_matching` |
| minimal_m4_0410 | 4 | `1->2,1->3,2->1,2->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0411 | 4 | `1->2,1->3,2->1,2->4` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0420 | 4 | `1->2,1->3,2->1,3->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0421 | 4 | `1->2,1->3,2->1,3->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0422 | 4 | `1->2,1->3,2->1,3->4` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0423 | 4 | `1->2,1->3,2->1,3->4` | `a1_a3,a2_a4,a3_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0425 | 4 | `1->2,1->3,2->1,3->4` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0427 | 4 | `1->2,1->3,2->1,3->4` | `a1_a3,a2_a4,a3_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0445 | 4 | `1->2,1->3,2->1,4->1` | `a1_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0450 | 4 | `1->2,1->3,2->1,4->1` | `a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0451 | 4 | `1->2,1->3,2->1,4->1` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0467 | 4 | `1->2,1->3,2->1,4->2` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0469 | 4 | `1->2,1->3,2->1,4->2` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0474 | 4 | `1->2,1->3,2->1,4->2` | `a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0482 | 4 | `1->2,1->3,2->1,4->3` | `a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0483 | 4 | `1->2,1->3,2->1,4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0485 | 4 | `1->2,1->3,2->1,4->3` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0489 | 4 | `1->2,1->3,2->3,2->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0495 | 4 | `1->2,1->3,2->3,3->4` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_0497 | 4 | `1->2,1->3,2->3,3->4` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_0503 | 4 | `1->2,1->3,2->3,4->1` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0505 | 4 | `1->2,1->3,2->3,4->1` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0509 | 4 | `1->2,1->3,2->3,4->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0515 | 4 | `1->2,1->3,2->4,3->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0516 | 4 | `1->2,1->3,2->4,3->4` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0521 | 4 | `1->2,1->3,2->4,4->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0522 | 4 | `1->2,1->3,2->4,4->1` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0523 | 4 | `1->2,1->3,2->4,4->1` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0524 | 4 | `1->2,1->3,2->4,4->1` | `a1_a3,a3_a4,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0526 | 4 | `1->2,1->3,2->4,4->1` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0527 | 4 | `1->2,1->3,2->4,4->1` | `a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0528 | 4 | `1->2,1->3,2->4,4->1` | `a1_a3,a3_a4,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0536 | 4 | `1->2,1->3,2->4,4->2` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_0537 | 4 | `1->2,1->3,2->4,4->2` | `a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0539 | 4 | `1->2,1->3,2->4,4->2` | `a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0542 | 4 | `1->2,1->3,2->4,4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0543 | 4 | `1->2,1->3,2->4,4->3` | `a3_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_0544 | 4 | `1->2,1->3,2->4,4->3` | `a1_a3,a3_a4` | 11 | 180 | True | `peck_by_normalized_matching` |
| minimal_m4_0560 | 4 | `1->2,2->1,3->1,4->2` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0562 | 4 | `1->2,2->1,3->1,4->2` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0570 | 4 | `1->2,2->1,3->1,4->3` | `a2_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0571 | 4 | `1->2,2->1,3->1,4->3` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0573 | 4 | `1->2,2->1,3->1,4->3` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0578 | 4 | `1->2,2->1,3->1,4->3` | `a2_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0579 | 4 | `1->2,2->1,3->1,4->3` | `a1_a2,a2_a1,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0581 | 4 | `1->2,2->1,3->1,4->3` | `a1_a2,a3_a1,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0588 | 4 | `1->2,2->3,3->1,4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0589 | 4 | `1->2,2->3,3->1,4->1` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0590 | 4 | `1->2,2->3,3->1,4->1` | `a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0591 | 4 | `1->2,2->3,3->1,4->1` | `a1_a2,a2_a3,a3_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0593 | 4 | `1->2,2->3,3->1,4->1` | `a1_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0594 | 4 | `1->2,2->3,3->1,4->1` | `a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0595 | 4 | `1->2,2->3,3->1,4->1` | `a1_a2,a2_a3,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0601 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0602 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2,a2_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| minimal_m4_0603 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2,a3_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0604 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2,a2_a3,a3_a4` | 9 | 108 | True | `peck_by_normalized_matching` |
| minimal_m4_0605 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2,a2_a3,a3_a4,a4_a1` | 8 | 81 | True | `peck_by_normalized_matching` |
| minimal_m4_1057 | 4 | `1->2,1->3,2->1,2->4,3->1` | `a1_a3,a2_a5,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1077 | 4 | `1->2,1->3,2->1,2->4,3->1` | `a1_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1081 | 4 | `1->2,1->3,2->1,2->4,3->1` | `a1_a3,a2_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1082 | 4 | `1->2,1->3,2->1,2->4,3->1` | `a1_a4,a2_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1178 | 4 | `1->2,1->3,2->1,2->4,3->2` | `a1_a4,a2_a5,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_1209 | 4 | `1->2,1->3,2->1,2->4,3->2` | `a1_a3,a2_a5,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_1217 | 4 | `1->2,1->3,2->1,2->4,3->2` | `a1_a3,a2_a5,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_1273 | 4 | `1->2,1->3,2->1,2->4,3->4` | `a1_a3,a2_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1274 | 4 | `1->2,1->3,2->1,2->4,3->4` | `a1_a4,a2_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1281 | 4 | `1->2,1->3,2->1,2->4,3->4` | `a1_a3,a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1455 | 4 | `1->2,1->3,2->1,3->1,4->2` | `a1_a3,a2_a4,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1465 | 4 | `1->2,1->3,2->1,3->1,4->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1467 | 4 | `1->2,1->3,2->1,3->1,4->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1530 | 4 | `1->2,1->3,2->1,3->1,4->2` | `a2_a4,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_1567 | 4 | `1->2,1->3,2->1,3->2,3->4` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1575 | 4 | `1->2,1->3,2->1,3->2,3->4` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1598 | 4 | `1->2,1->3,2->1,3->2,3->4` | `a2_a4,a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_1663 | 4 | `1->2,1->3,2->1,3->2,4->1` | `a1_a3,a2_a4,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1691 | 4 | `1->2,1->3,2->1,3->2,4->1` | `a1_a3,a2_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1706 | 4 | `1->2,1->3,2->1,3->2,4->1` | `a2_a4,a3_a1,a4_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1819 | 4 | `1->2,1->3,2->1,3->2,4->3` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1823 | 4 | `1->2,1->3,2->1,3->2,4->3` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1834 | 4 | `1->2,1->3,2->1,3->2,4->3` | `a2_a4,a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_1919 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a1_a3,a2_a4,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1933 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a1_a3,a3_a2,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1935 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a1_a3,a2_a4,a3_a2,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_1945 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a1_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1946 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a2_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1947 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a1_a3,a2_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1960 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a3_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1961 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a1_a3,a3_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1962 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a2_a4,a3_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_1963 | 4 | `1->2,1->3,2->1,3->4,4->1` | `a1_a3,a2_a4,a3_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_2011 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2015 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_2025 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a1_a3,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2027 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a1_a3,a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2029 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a1_a3,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2031 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a1_a3,a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2042 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a2_a4,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_2056 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a3_a1,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_2058 | 4 | `1->2,1->3,2->1,3->4,4->2` | `a2_a4,a3_a1,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_2090 | 4 | `1->2,1->3,2->1,3->4,4->3` | `a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2091 | 4 | `1->2,1->3,2->1,3->4,4->3` | `a1_a3,a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2095 | 4 | `1->2,1->3,2->1,3->4,4->3` | `a1_a3,a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2105 | 4 | `1->2,1->3,2->1,3->4,4->3` | `a1_a3,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_2109 | 4 | `1->2,1->3,2->1,3->4,4->3` | `a1_a3,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_2120 | 4 | `1->2,1->3,2->1,3->4,4->3` | `a3_a1,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_2121 | 4 | `1->2,1->3,2->1,3->4,4->3` | `a1_a3,a3_a1,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_2125 | 4 | `1->2,1->3,2->1,3->4,4->3` | `a1_a3,a3_a2,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_2215 | 4 | `1->2,1->3,2->1,4->1,4->3` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_2273 | 4 | `1->2,1->3,2->3,2->4,4->1` | `a1_a3,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2281 | 4 | `1->2,1->3,2->3,2->4,4->1` | `a1_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_2387 | 4 | `1->2,1->3,2->3,3->4,4->1` | `a1_a3,a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2395 | 4 | `1->2,1->3,2->3,3->4,4->1` | `a1_a3,a2_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2397 | 4 | `1->2,1->3,2->3,3->4,4->1` | `a1_a3,a3_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2403 | 4 | `1->2,1->3,2->3,3->4,4->1` | `a1_a3,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_2405 | 4 | `1->2,1->3,2->3,3->4,4->1` | `a1_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_2411 | 4 | `1->2,1->3,2->3,3->4,4->1` | `a1_a3,a2_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_2413 | 4 | `1->2,1->3,2->3,3->4,4->1` | `a1_a3,a3_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_2443 | 4 | `1->2,1->3,2->3,3->4,4->2` | `a1_a3,a2_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2445 | 4 | `1->2,1->3,2->3,3->4,4->2` | `a1_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2515 | 4 | `1->2,1->3,2->4,3->4,4->1` | `a2_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2516 | 4 | `1->2,1->3,2->4,3->4,4->1` | `a1_a3,a2_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2518 | 4 | `1->2,1->3,2->4,3->4,4->1` | `a1_a3,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2519 | 4 | `1->2,1->3,2->4,3->4,4->1` | `a2_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2520 | 4 | `1->2,1->3,2->4,3->4,4->1` | `a1_a3,a2_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_2542 | 4 | `1->2,1->3,2->4,3->4,4->2` | `a1_a3,a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| minimal_m4_2557 | 4 | `1->2,1->3,2->4,3->4,4->2` | `a2_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_2561 | 4 | `1->2,1->3,2->4,3->4,4->2` | `a2_a4,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
