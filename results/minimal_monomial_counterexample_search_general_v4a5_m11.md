# General Minimal Monomial/String Counterexample Search

This search allows loops and parallel arrows, while still restricting to bounded length-2 monomial relation subsets and string/no-band certified representation-finite cases.

## Scope

- Vertices: `1` to `4`
- Arrows: `1` to `5`
- Loops allowed: `True`
- Max parallel arrows per ordered vertex pair: `2`
- Connected underlying quiver: `True`
- Length-2 paths per quiver cap: `none`
- Relations per case: `all`
- String-local generation filter: `True`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Raw quivers before filters: `19473`
- Unique quiver/relation cases before prefilter: `1025`
- String/no-band certified cases scanned by QPA: `298`
- QPA successful cases: `49`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `249`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `None`

## Minimal Counterexamples

| case | indecs | closed | rank polynomial | arrows | relations |
|---|---:|---:|---|---|---|
| general_m3_00082 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` |
| general_m3_00083 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |

## Counts By Indecomposable Number

| indecomposables | Peck | non-Peck | unresolved | total |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 1 |
| 3 | 1 | 0 | 0 | 1 |
| 4 | 1 | 0 | 0 | 1 |
| 5 | 2 | 0 | 0 | 2 |
| 6 | 4 | 0 | 0 | 4 |
| 7 | 4 | 0 | 0 | 4 |
| 8 | 9 | 0 | 0 | 9 |
| 9 | 7 | 0 | 0 | 7 |
| 10 | 14 | 0 | 0 | 14 |
| 11 | 4 | 2 | 0 | 6 |

## All Scanned String/No-Band Cases

| case | v | arrows | relations | indecs | closed | Peck | interest |
|---|---:|---|---|---:|---:|---|---|
| general_m1_00002 | 1 | `a1:1->1` | `a1_a1` | 2 | 3 | True | `peck_by_normalized_matching` |
| general_m2_00005 | 2 | `a1:2->1` | `none` | 3 | 6 | True | `peck_by_normalized_matching` |
| general_m2_00007 | 2 | `a1:2->1,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| general_m2_00010 | 2 | `a1:1->2,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| general_m2_00012 | 2 | `a1:1->2,a2:2->1` | `a1_a2` | 5 | 12 | True | `peck_by_normalized_matching` |
| general_m2_00013 | 2 | `a1:1->2,a2:2->1` | `a1_a2,a2_a1` | 4 | 9 | True | `peck_by_normalized_matching` |
| general_m2_00017 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00029 | 3 | `a1:3->1,a2:3->2` | `none` | 6 | 24 | True | `peck_by_exact_strong_sperner` |
| general_m3_00030 | 3 | `a1:2->3,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| general_m3_00031 | 3 | `a1:2->3,a2:3->1` | `a1_a2` | 5 | 18 | True | `peck_by_normalized_matching` |
| general_m3_00033 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00035 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00036 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00037 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00043 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00045 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00047 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a2_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| general_m3_00056 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00059 | 3 | `a1:2->1,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| general_m3_00061 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00063 | 3 | `a1:2->1,a2:3->1,a3:3->2` | `a3_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| general_m3_00073 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00074 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00075 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00081 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00082 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| general_m3_00083 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| general_m3_00084 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00085 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| general_m3_00094 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00095 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00103 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00108 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00110 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00119 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1,a5:3->2` | `a1_a4,a2_a2,a3_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00125 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3` | 9 | 60 | True | `peck_by_normalized_matching` |
| general_m3_00126 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1` | 7 | 36 | True | `peck_by_normalized_matching` |
| general_m3_00127 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1,a3_a2` | 6 | 27 | True | `peck_by_normalized_matching` |
| general_m3_00133 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00134 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00135 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00144 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00146 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00147 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00170 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00226 | 4 | `a1:3->4,a2:4->1,a3:4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00228 | 4 | `a1:3->3,a2:3->4,a3:4->1,a4:4->2` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00230 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00231 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `a3_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00232 | 4 | `a1:3->2,a2:4->1,a3:4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00234 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->4` | `a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00236 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00237 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00239 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->2` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00242 | 4 | `a1:3->2,a2:3->3,a3:4->1,a4:4->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00244 | 4 | `a1:2->4,a2:3->4,a3:4->1` | `a1_a3` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00246 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00247 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00248 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00250 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a3,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00251 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00254 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00256 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00261 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a2,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00266 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a5,a2_a2,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00268 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a4,a2_a2,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00272 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00273 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00274 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a2_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00275 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3,a2_a1` | 7 | 54 | True | `peck_by_normalized_matching` |
| general_m4_00278 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00279 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00281 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00282 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00283 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00284 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00285 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00286 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00287 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00289 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00290 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00291 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00295 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00297 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00301 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00303 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a5,a2_a1,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00305 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00316 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00317 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00318 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00319 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a2_a1,a3_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00327 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->4` | `a1_a4,a2_a1,a3_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00329 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00330 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00331 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a5,a2_a1,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00339 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00343 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00359 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00360 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00363 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00365 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00366 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00367 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00369 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00370 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00371 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00372 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00374 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00377 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00378 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00380 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00381 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00382 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00385 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00387 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00388 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00392 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00394 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00395 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a5,a3_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00396 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00400 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00407 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->1,a5:4->2` | `a1_a5,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00415 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->2,a5:4->3` | `a1_a4,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00416 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->2,a5:4->3` | `a1_a5,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00423 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00424 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00439 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00440 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00443 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00444 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00450 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a3_a1,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00451 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a4_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00452 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a3_a1,a4_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00460 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->4` | `a1_a4,a4_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00465 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00467 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00468 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00470 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00471 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00472 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00476 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->4` | `a1_a4,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00479 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00480 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00518 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00519 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00527 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1,a5:4->2` | `a2_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00531 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1,a5:4->2` | `a2_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00546 | 4 | `a1:2->3,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a3,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00547 | 4 | `a1:2->3,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a3,a2_a5,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00551 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00552 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00556 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->4` | `a1_a3,a2_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00564 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00566 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00568 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00571 | 4 | `a1:2->2,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a1,a2_a2,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00581 | 4 | `a1:2->2,a2:3->1,a3:4->1,a4:4->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00603 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00605 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00615 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->3` | `a1_a1,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00617 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->3` | `a1_a1,a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00622 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a1,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00633 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:3->3,a5:4->1` | `a1_a1,a2_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00638 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:3->2,a5:4->1` | `a1_a1,a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00639 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->3` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00643 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00644 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->2,a5:4->3` | `a1_a4,a2_a5,a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00650 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00651 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00652 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00653 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00654 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00655 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00656 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00662 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00663 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00668 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00670 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00671 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00672 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00674 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00676 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00677 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00678 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00679 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00683 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00685 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00686 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00687 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00689 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00691 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00692 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00693 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00694 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00695 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00699 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00701 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00702 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a5,a2_a4,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00703 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00709 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a2_a5,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00710 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a1_a5,a3_a2,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00711 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a2_a5,a3_a2,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00719 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->2` | `a2_a5,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00723 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->2` | `a2_a5,a4_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00730 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00736 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00737 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a2_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00738 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00739 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a2_a5,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00751 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00752 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a1_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00753 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00754 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a1_a5,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00755 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00759 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a2_a5,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00762 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a1_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00763 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a2_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00766 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00767 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00770 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00771 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3,a4_a2` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00779 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2,a5:4->4` | `a1_a4,a3_a3,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00790 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00791 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00794 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00798 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00799 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00802 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a2_a4,a3_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00804 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a1_a5,a2_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00806 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a2_a4,a3_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00812 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1` | `a1_a5,a2_a4,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00814 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1` | `a2_a4,a3_a3,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00822 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00824 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00825 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00826 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00827 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00830 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00834 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00835 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00838 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a3,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00839 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00842 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00846 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->3,a5:4->2` | `a2_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00847 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->3,a5:4->2` | `a1_a5,a2_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00853 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00854 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00855 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00856 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1` | 9 | 108 | True | `peck_by_normalized_matching` |
| general_m4_00857 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 8 | 81 | True | `peck_by_normalized_matching` |
| general_m4_00867 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a2_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00868 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00869 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a2_a3,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00870 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00871 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a2_a3,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00872 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a3_a1,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00873 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a2_a3,a3_a1,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00879 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00880 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a2_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00881 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00886 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00887 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00888 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00889 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00900 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00904 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00905 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a5,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00906 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00908 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a2_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00910 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00911 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00912 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a2_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00913 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a5,a2_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00917 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->2` | `a3_a5,a4_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00921 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->2` | `a3_a5,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00928 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->1` | `a1_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00929 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->1` | `a3_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00933 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:4->3` | `a2_a4,a3_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00937 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:4->3` | `a3_a5,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00948 | 4 | `a1:1->4,a2:2->2,a3:3->3,a4:3->4,a5:4->2` | `a2_a2,a3_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00964 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00965 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00970 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a2_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00971 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00972 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a2_a2,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00973 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a2,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00979 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->4,a5:4->2` | `a1_a5,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00981 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->4,a5:4->2` | `a2_a2,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00991 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->3,a5:4->2` | `a1_a5,a2_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00992 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->3,a5:4->2` | `a2_a2,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00993 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->3,a5:4->2` | `a1_a5,a2_a2,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01007 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->2,a5:4->4` | `a2_a2,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01014 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a1_a5,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01016 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a2_a2,a3_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01018 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a1_a5,a2_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01020 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a2_a2,a3_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01022 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a1_a5,a2_a2,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01024 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a2_a2,a3_a5,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
