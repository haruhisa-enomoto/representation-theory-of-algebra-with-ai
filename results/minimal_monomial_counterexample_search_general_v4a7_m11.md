# General Minimal Monomial/String Counterexample Search

This search allows loops and parallel arrows, while still restricting to bounded length-2 monomial relation subsets and string/no-band certified representation-finite cases.

## Scope

- Vertices: `1` to `4`
- Arrows: `1` to `7`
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

- Raw quivers before filters: `175121`
- Unique quiver/relation cases before prefilter: `2915`
- String/no-band certified cases scanned by QPA: `356`
- QPA successful cases: `49`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `307`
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
| general_m4_00246 | 4 | `a1:3->4,a2:4->1,a3:4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00248 | 4 | `a1:3->3,a2:3->4,a3:4->1,a4:4->2` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00250 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00251 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `a3_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00252 | 4 | `a1:3->2,a2:4->1,a3:4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00254 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->4` | `a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00256 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00257 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00259 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->2` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00262 | 4 | `a1:3->2,a2:3->3,a3:4->1,a4:4->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00264 | 4 | `a1:2->4,a2:3->4,a3:4->1` | `a1_a3` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00266 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00267 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00268 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00270 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a3,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00271 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00274 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00276 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00281 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a2,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00286 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a5,a2_a2,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00288 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a4,a2_a2,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00292 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00293 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00294 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a2_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00295 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3,a2_a1` | 7 | 54 | True | `peck_by_normalized_matching` |
| general_m4_00298 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00299 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00301 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00302 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00303 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00304 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00305 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00306 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00307 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00309 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00310 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00311 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00315 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00317 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00321 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00323 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a5,a2_a1,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00325 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00336 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00337 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00338 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00339 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a2_a1,a3_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00347 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->4` | `a1_a4,a2_a1,a3_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00349 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00350 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00351 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a5,a2_a1,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00359 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00363 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00379 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00380 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00383 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00385 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00386 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00387 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00389 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00390 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00391 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00392 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00394 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00397 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00398 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00400 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00401 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00402 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00405 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00407 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00408 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00412 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00414 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00415 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a5,a3_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00416 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00420 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00427 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->1,a5:4->2` | `a1_a5,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00435 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->2,a5:4->3` | `a1_a4,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00436 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->2,a5:4->3` | `a1_a5,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00443 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00444 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00459 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00460 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00463 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00464 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00470 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a3_a1,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00471 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a4_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00472 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a3_a1,a4_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00480 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->4` | `a1_a4,a4_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00485 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00487 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00488 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00490 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00491 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00492 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00496 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->4` | `a1_a4,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00499 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00500 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00573 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00574 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00582 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1,a5:4->2` | `a2_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00586 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1,a5:4->2` | `a2_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00622 | 4 | `a1:2->3,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a3,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00623 | 4 | `a1:2->3,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a3,a2_a5,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00641 | 4 | `a1:2->3,a2:2->4,a3:3->2,a4:3->3,a5:4->1,a6:4->2` | `a1_a3,a2_a6,a3_a1,a4_a4,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00647 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00648 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00652 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->4` | `a1_a3,a2_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00660 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00662 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00664 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00695 | 4 | `a1:2->2,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a1,a2_a2,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00705 | 4 | `a1:2->2,a2:3->1,a3:4->1,a4:4->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00758 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00760 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00770 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->3` | `a1_a1,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00772 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->3` | `a1_a1,a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00777 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a1,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00800 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:3->3,a5:4->1` | `a1_a1,a2_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00829 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:3->2,a5:4->1` | `a1_a1,a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00842 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->3` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00846 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00847 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->2,a5:4->3` | `a1_a4,a2_a5,a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00853 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00854 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00855 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00856 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00857 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00858 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00859 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00865 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00866 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00871 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00873 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00874 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00875 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00877 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00879 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00880 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00881 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00882 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00886 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00888 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00889 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00890 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00892 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00894 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00895 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00896 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00897 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00898 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00902 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00904 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00905 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a5,a2_a4,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00906 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00912 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a2_a5,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00913 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a1_a5,a3_a2,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00914 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a2_a5,a3_a2,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00922 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->2` | `a2_a5,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00926 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->2` | `a2_a5,a4_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00941 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00947 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00948 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a2_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00949 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00950 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a2_a5,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00956 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1,a6:4->3` | `a1_a5,a2_a6,a4_a4,a5_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00957 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1,a6:4->3` | `a1_a6,a2_a5,a3_a2,a4_a4,a5_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00958 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1,a6:4->3` | `a1_a5,a2_a6,a3_a2,a4_a4,a5_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00974 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1,a6:4->2` | `a1_a5,a2_a6,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00982 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1,a6:4->2` | `a1_a5,a2_a6,a4_a4,a5_a1,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01014 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01015 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a1_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01016 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01017 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a1_a5,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01018 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01028 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a2_a5,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01031 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a1_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01032 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a2_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01043 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2,a6:4->3` | `a1_a6,a2_a5,a3_a1,a4_a2,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01047 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2,a6:4->3` | `a1_a6,a2_a5,a3_a1,a5_a2,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01048 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2,a6:4->3` | `a1_a5,a2_a6,a3_a1,a5_a2,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01057 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01058 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01061 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01062 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3,a4_a2` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_01070 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2,a5:4->4` | `a1_a4,a3_a3,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01081 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01082 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01085 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01089 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01090 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01093 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a2_a4,a3_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01095 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a1_a5,a2_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01097 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a2_a4,a3_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01107 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1` | `a1_a5,a2_a4,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01109 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1` | `a2_a4,a3_a3,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01117 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1,a6:4->2` | `a1_a5,a2_a4,a3_a3,a4_a6,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01123 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1,a6:4->2` | `a1_a6,a2_a4,a3_a3,a4_a5,a5_a1,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01125 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1,a6:4->2` | `a1_a5,a2_a4,a3_a3,a4_a6,a5_a1,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01137 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01139 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01140 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01141 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01142 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01145 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01149 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01150 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01153 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a3,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01154 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01157 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01173 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->1,a6:4->3` | `a1_a5,a2_a4,a3_a2,a4_a6,a5_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01175 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->1,a6:4->3` | `a1_a5,a2_a3,a3_a2,a4_a6,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01176 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->1,a6:4->3` | `a1_a5,a2_a3,a3_a2,a4_a6,a5_a1,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01183 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->1,a6:4->2` | `a1_a5,a2_a3,a3_a2,a4_a6,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01184 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->1,a6:4->2` | `a1_a5,a2_a4,a3_a2,a4_a6,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01191 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->1,a6:4->2` | `a1_a5,a2_a3,a4_a6,a5_a1,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01203 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->3,a5:4->2` | `a2_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01204 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->3,a5:4->2` | `a1_a5,a2_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01223 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->3,a5:4->1,a6:4->2` | `a1_a5,a2_a3,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01224 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->3,a5:4->1,a6:4->2` | `a1_a6,a2_a3,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01234 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01235 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_01236 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_01237 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1` | 9 | 108 | True | `peck_by_normalized_matching` |
| general_m4_01238 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 8 | 81 | True | `peck_by_normalized_matching` |
| general_m4_01248 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a2_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01249 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01250 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a2_a3,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01251 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01252 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a2_a3,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01253 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a3_a1,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01254 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->4` | `a1_a4,a2_a3,a3_a1,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01260 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01261 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a2_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01262 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01267 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01268 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01269 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01270 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01281 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01285 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01286 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a5,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01287 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01289 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a2_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01291 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01292 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01293 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a4,a2_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01294 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->1,a5:4->2` | `a1_a5,a2_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01301 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:3->4,a5:4->2,a6:4->3` | `a1_a5,a2_a4,a3_a1,a4_a6,a5_a2,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01304 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:3->4,a5:4->2,a6:4->3` | `a1_a5,a2_a3,a3_a1,a4_a6,a5_a2,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01338 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:3->3,a5:4->2,a6:4->4` | `a1_a5,a2_a3,a3_a1,a4_a4,a5_a2,a6_a6` |  |  | None | `module_count_gt_max` |
| general_m4_01357 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:3->3,a5:4->1,a6:4->2` | `a1_a5,a2_a3,a3_a1,a4_a4,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01361 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:3->3,a5:4->1,a6:4->2` | `a1_a5,a2_a3,a4_a4,a5_a1,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01379 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->2` | `a3_a5,a4_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01383 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->2` | `a3_a5,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01394 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->1` | `a1_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01395 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->1` | `a3_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01403 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->1,a6:4->2` | `a1_a5,a3_a6,a4_a4,a5_a1,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01411 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->3,a5:4->1,a6:4->2` | `a1_a5,a3_a6,a4_a4,a5_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01423 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->2,a5:3->3,a6:4->2` | `a2_a4,a3_a6,a4_a2,a5_a5,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01436 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->2,a5:3->3,a6:4->1` | `a1_a6,a2_a4,a4_a2,a5_a5,a6_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01437 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->2,a5:3->3,a6:4->1` | `a2_a4,a3_a6,a4_a2,a5_a5,a6_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01455 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:4->3` | `a2_a4,a3_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01459 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:4->3` | `a3_a5,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01499 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:4->1,a6:4->2` | `a1_a5,a2_a4,a3_a6,a5_a1,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01503 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:4->1,a6:4->2` | `a1_a5,a2_a4,a3_a6,a4_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01505 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:4->1,a6:4->2` | `a1_a6,a2_a4,a3_a5,a5_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01507 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:4->1,a6:4->2` | `a1_a5,a2_a4,a3_a6,a5_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01515 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:3->3,a6:4->2` | `a2_a4,a3_a6,a4_a1,a5_a5,a6_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01523 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:3->3,a6:4->2` | `a2_a4,a3_a6,a4_a1,a5_a5,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01535 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:3->2,a6:4->3` | `a2_a5,a3_a6,a4_a1,a5_a2,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01539 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:3->2,a6:4->3` | `a2_a5,a3_a6,a4_a1,a5_a3,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01543 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->1,a5:3->2,a6:4->3` | `a2_a4,a3_a6,a4_a1,a5_a2,a6_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01617 | 4 | `a1:1->4,a2:2->2,a3:3->3,a4:3->4,a5:4->2` | `a2_a2,a3_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01637 | 4 | `a1:1->4,a2:2->2,a3:3->3,a4:3->4,a5:4->1,a6:4->2` | `a1_a5,a2_a2,a3_a3,a4_a6,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01681 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01682 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01687 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a2_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01688 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01689 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a4,a2_a2,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01690 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a5,a2_a2,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01696 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->4,a5:4->2` | `a1_a5,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01698 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->4,a5:4->2` | `a2_a2,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01712 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->4,a5:4->2,a6:4->3` | `a1_a6,a2_a2,a3_a1,a4_a5,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01714 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->4,a5:4->2,a6:4->3` | `a1_a5,a2_a2,a3_a1,a4_a6,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01732 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->3,a5:4->2` | `a1_a5,a2_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01733 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->3,a5:4->2` | `a2_a2,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01734 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->3,a5:4->2` | `a1_a5,a2_a2,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01796 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->2,a5:4->4` | `a2_a2,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01812 | 4 | `a1:1->4,a2:2->2,a3:3->1,a4:3->2,a5:4->3,a6:4->4` | `a1_a5,a2_a2,a3_a1,a5_a4,a6_a6` |  |  | None | `module_count_gt_max` |
| general_m4_01887 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a1_a5,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01889 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a2_a2,a3_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01891 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a1_a5,a2_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01893 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a2_a2,a3_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01895 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a1_a5,a2_a2,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01897 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->3` | `a2_a2,a3_a5,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01913 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->2,a6:4->3` | `a1_a6,a2_a2,a3_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01919 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->2,a6:4->3` | `a1_a6,a2_a2,a3_a5,a5_a3,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01921 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->2,a6:4->3` | `a1_a6,a2_a2,a3_a5,a4_a1,a5_a3,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01935 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->1,a6:4->3` | `a1_a6,a2_a2,a3_a5,a5_a1,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01937 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:4->1,a6:4->3` | `a1_a5,a2_a2,a3_a6,a5_a1,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01945 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:3->3,a6:4->3` | `a2_a2,a3_a6,a4_a1,a5_a5,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01970 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:3->3,a6:4->2` | `a2_a2,a3_a6,a4_a1,a5_a5,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01988 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:3->2,a6:4->3` | `a2_a2,a3_a6,a4_a1,a5_a3,a6_a4` |  |  | None | `module_count_gt_max` |
| general_m4_01995 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:3->2,a6:4->3` | `a1_a6,a2_a2,a4_a1,a5_a3,a6_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01996 | 4 | `a1:1->4,a2:2->2,a3:2->4,a4:3->1,a5:3->2,a6:4->3` | `a2_a2,a3_a6,a4_a1,a5_a3,a6_a5` |  |  | None | `module_count_gt_max` |
| general_m4_02080 | 4 | `a1:1->4,a2:2->2,a3:2->3,a4:3->1,a5:3->4,a6:4->2` | `a1_a6,a2_a2,a3_a5,a4_a1,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_02083 | 4 | `a1:1->4,a2:2->2,a3:2->3,a4:3->1,a5:3->4,a6:4->2` | `a2_a2,a3_a4,a4_a1,a5_a6,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_02084 | 4 | `a1:1->4,a2:2->2,a3:2->3,a4:3->1,a5:3->4,a6:4->2` | `a2_a2,a3_a5,a4_a1,a5_a6,a6_a3` |  |  | None | `module_count_gt_max` |
| general_m4_02124 | 4 | `a1:1->4,a2:2->2,a3:2->3,a4:3->1,a5:3->2,a6:4->4` | `a2_a2,a3_a5,a4_a1,a5_a3,a6_a6` |  |  | None | `module_count_gt_max` |
| general_m4_01455 | 4 | `a1:1->4,a2:2->3,a3:2->4,a4:3->2,a5:3->3,a6:4->1,a7:4->2` | `a1_a6,a2_a4,a3_a7,a4_a2,a5_a5,a6_a1,a7_a3` |  |  | None | `module_count_gt_max` |
