# General Minimal Monomial/String Counterexample Search

This search allows loops and parallel arrows, while still restricting to bounded length-2 monomial relation subsets and string/no-band certified representation-finite cases.

## Scope

- Vertices: `1` to `5`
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

- Raw quivers before filters: `153203`
- Unique quiver/relation cases before prefilter: `1842`
- String/no-band certified cases scanned by QPA: `820`
- QPA successful cases: `69`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `751`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `None`

## Minimal Counterexamples

| case | indecs | closed | rank polynomial | arrows | relations |
|---|---:|---:|---|---|---|
| general_m3_00137 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->2,a2:1->3,a3:2->1,a4:3->1` | `a1_a3,a2_a4,a3_a2,a4_a1` |
| general_m3_00140 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->2,a2:1->3,a3:2->1,a4:3->1` | `a1_a3,a2_a4,a3_a1,a4_a2` |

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
| 9 | 8 | 0 | 0 | 8 |
| 10 | 22 | 0 | 0 | 22 |
| 11 | 15 | 2 | 0 | 17 |

## All Scanned String/No-Band Cases

| case | v | arrows | relations | indecs | closed | Peck | interest |
|---|---:|---|---|---:|---:|---|---|
| general_m1_00002 | 1 | `a1:1->1` | `a1_a1` | 2 | 3 | True | `peck_by_normalized_matching` |
| general_m2_00005 | 2 | `a1:1->2` | `none` | 3 | 6 | True | `peck_by_normalized_matching` |
| general_m2_00007 | 2 | `a1:1->1,a2:1->2` | `a1_a1` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| general_m2_00009 | 2 | `a1:1->1,a2:2->1` | `a1_a1` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| general_m2_00012 | 2 | `a1:1->2,a2:2->1` | `a1_a2` | 5 | 12 | True | `peck_by_normalized_matching` |
| general_m2_00013 | 2 | `a1:1->2,a2:2->1` | `a1_a2,a2_a1` | 4 | 9 | True | `peck_by_normalized_matching` |
| general_m2_00019 | 2 | `a1:1->1,a2:1->2,a3:2->1` | `a1_a1,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00029 | 3 | `a1:1->2,a2:1->3` | `none` | 6 | 24 | True | `peck_by_exact_strong_sperner` |
| general_m3_00030 | 3 | `a1:1->2,a2:2->3` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| general_m3_00031 | 3 | `a1:1->2,a2:2->3` | `a1_a2` | 5 | 18 | True | `peck_by_normalized_matching` |
| general_m3_00032 | 3 | `a1:1->2,a2:3->2` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| general_m3_00035 | 3 | `a1:1->1,a2:1->2,a3:2->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00037 | 3 | `a1:1->1,a2:1->2,a3:2->3` | `a1_a1,a2_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| general_m3_00040 | 3 | `a1:1->1,a2:1->2,a3:3->1` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00041 | 3 | `a1:1->1,a2:1->2,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00043 | 3 | `a1:1->1,a2:2->1,a3:2->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00045 | 3 | `a1:1->1,a2:2->1,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00047 | 3 | `a1:1->1,a2:2->1,a3:3->2` | `a1_a1,a3_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| general_m3_00049 | 3 | `a1:1->2,a2:1->3,a3:2->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00050 | 3 | `a1:1->2,a2:1->3,a3:2->1` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00052 | 3 | `a1:1->2,a2:1->3,a3:2->1` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00054 | 3 | `a1:1->2,a2:1->3,a3:2->3` | `a1_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| general_m3_00055 | 3 | `a1:1->2,a2:2->1,a3:3->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00056 | 3 | `a1:1->2,a2:2->1,a3:3->1` | `a1_a2,a2_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00058 | 3 | `a1:1->2,a2:2->1,a3:3->1` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00060 | 3 | `a1:1->2,a2:2->3,a3:3->1` | `a1_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| general_m3_00061 | 3 | `a1:1->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3` | 7 | 36 | True | `peck_by_normalized_matching` |
| general_m3_00062 | 3 | `a1:1->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a3_a1` | 6 | 27 | True | `peck_by_normalized_matching` |
| general_m3_00078 | 3 | `a1:1->1,a2:1->2,a3:2->1,a4:2->3` | `a1_a1,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00081 | 3 | `a1:1->1,a2:1->2,a3:2->1,a4:3->2` | `a1_a1,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00097 | 3 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00098 | 3 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1` | `a1_a1,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00099 | 3 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1` | `a1_a1,a2_a3,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00102 | 3 | `a1:1->1,a2:1->2,a3:2->3,a4:3->2` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00106 | 3 | `a1:1->1,a2:1->2,a3:2->3,a4:3->2` | `a1_a1,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00114 | 3 | `a1:1->1,a2:1->2,a3:2->3,a4:3->3` | `a1_a1,a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00123 | 3 | `a1:1->1,a2:2->1,a3:2->3,a4:3->2` | `a1_a1,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00127 | 3 | `a1:1->1,a2:2->1,a3:2->3,a4:3->2` | `a1_a1,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00137 | 3 | `a1:1->2,a2:1->3,a3:2->1,a4:3->1` | `a1_a3,a2_a4,a3_a2,a4_a1` | 11 | 126 | False | `rank_symmetry_failure` |
| general_m3_00139 | 3 | `a1:1->2,a2:1->3,a3:2->1,a4:3->1` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00140 | 3 | `a1:1->2,a2:1->3,a3:2->1,a4:3->1` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| general_m3_00142 | 3 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00144 | 3 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00146 | 3 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2` | `a2_a4,a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00177 | 3 | `a1:1->1,a2:1->2,a3:2->1,a4:2->3,a5:3->2` | `a1_a1,a2_a3,a3_a2,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00226 | 4 | `a1:1->2,a2:1->3,a3:2->4` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00227 | 4 | `a1:1->2,a2:1->3,a3:2->4` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00228 | 4 | `a1:1->2,a2:1->3,a3:4->1` | `a3_a1` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00229 | 4 | `a1:1->2,a2:1->3,a3:4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00230 | 4 | `a1:1->2,a2:2->3,a3:3->4` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00231 | 4 | `a1:1->2,a2:2->3,a3:3->4` | `a1_a2` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00232 | 4 | `a1:1->2,a2:2->3,a3:3->4` | `a2_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00233 | 4 | `a1:1->2,a2:2->3,a3:3->4` | `a1_a2,a2_a3` | 7 | 54 | True | `peck_by_normalized_matching` |
| general_m4_00234 | 4 | `a1:1->2,a2:2->3,a3:4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00235 | 4 | `a1:1->2,a2:2->3,a3:4->3` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00236 | 4 | `a1:1->2,a2:2->3,a3:4->3` | `a1_a2` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00247 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00249 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00251 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00253 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00255 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4` | `a1_a1,a2_a3,a3_a4` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00259 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00260 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00261 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00263 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00265 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00267 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00270 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00272 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:4->2` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00274 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00276 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3` | `a1_a1,a3_a2,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00277 | 4 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00279 | 4 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00281 | 4 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00283 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00285 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00287 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00289 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00291 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:4->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00293 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00295 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00297 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->2` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00299 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00301 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00303 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00305 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3` | `a1_a1,a3_a2,a4_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00307 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00308 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00310 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00311 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00312 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00313 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a1_a3,a2_a4,a3_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00315 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00317 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a1_a3,a2_a4,a3_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00319 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1` | `a1_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00320 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1` | `a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00321 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00322 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00323 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00324 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2` | `a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00326 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00327 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00329 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00330 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00333 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00335 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00337 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00339 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00340 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:4->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00343 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00344 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00345 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00346 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00347 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00348 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a1_a3,a3_a4,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00350 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00351 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00352 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a1_a3,a3_a4,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00354 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00355 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00356 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2` | `a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00358 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00359 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00360 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3` | `a1_a3,a3_a4` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00362 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00363 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00365 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00366 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00368 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00369 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a2_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00370 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a1_a2,a2_a1,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00372 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a1_a2,a3_a1,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00373 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00374 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00375 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00376 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a1_a2,a2_a3,a3_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00378 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a1_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00379 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00380 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a1_a2,a2_a3,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00382 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00383 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2,a2_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00384 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2,a3_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00385 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2,a2_a3,a3_a4` | 9 | 108 | True | `peck_by_normalized_matching` |
| general_m4_00386 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2,a2_a3,a3_a4,a4_a1` | 8 | 81 | True | `peck_by_normalized_matching` |
| general_m4_00472 | 4 | `a1:1->1,a2:1->2,a3:2->1,a4:2->3,a5:3->4` | `a1_a1,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00476 | 4 | `a1:1->1,a2:1->2,a3:2->1,a4:2->3,a5:3->4` | `a1_a1,a2_a3,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00481 | 4 | `a1:1->1,a2:1->2,a3:2->1,a4:2->3,a5:4->2` | `a1_a1,a2_a3,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00484 | 4 | `a1:1->1,a2:1->2,a3:2->1,a4:2->3,a5:4->3` | `a1_a1,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00487 | 4 | `a1:1->1,a2:1->2,a3:2->1,a4:3->2,a5:3->4` | `a1_a1,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00491 | 4 | `a1:1->1,a2:1->2,a3:2->1,a4:3->2,a5:4->3` | `a1_a1,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00495 | 4 | `a1:1->1,a2:1->2,a3:2->1,a4:3->2,a5:4->3` | `a1_a1,a2_a3,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00530 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->1` | `a1_a1,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00532 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->1` | `a1_a1,a2_a3,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00533 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->1` | `a1_a1,a2_a4,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00536 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->2` | `a1_a1,a2_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00540 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->2` | `a1_a1,a2_a3,a3_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00546 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->3` | `a1_a1,a2_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00554 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->4` | `a1_a1,a2_a3,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00556 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->4` | `a1_a1,a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00562 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:3->4` | `a1_a1,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00563 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:3->4` | `a1_a1,a2_a3,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00565 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:3->4` | `a1_a1,a2_a3,a3_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00568 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:4->2` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00569 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:4->2` | `a1_a1,a2_a3,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00573 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:4->2` | `a1_a1,a3_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00576 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:4->3` | `a1_a1,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00577 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:4->3` | `a1_a1,a2_a3,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00581 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->1,a5:4->3` | `a1_a1,a2_a3,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00582 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->2,a5:3->4` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00586 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->2,a5:3->4` | `a1_a1,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00595 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->2,a5:4->1` | `a1_a1,a2_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00597 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->2,a5:4->1` | `a1_a1,a3_a4,a4_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00598 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->2,a5:4->3` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00600 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->2,a5:4->3` | `a1_a1,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00608 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->3,a5:3->4` | `a1_a1,a2_a3,a3_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00621 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->3,a5:4->1` | `a1_a1,a2_a3,a4_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00624 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->3,a5:4->2` | `a1_a1,a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00639 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->1` | `a1_a1,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00640 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->1` | `a1_a1,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00641 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->1` | `a1_a1,a2_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00642 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->1` | `a1_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00643 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->1` | `a1_a1,a2_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00644 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->1` | `a1_a1,a3_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00645 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->1` | `a1_a1,a2_a3,a3_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00648 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00650 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a2_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00652 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a2_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00656 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00658 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00660 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a3_a4,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00666 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->3` | `a1_a1,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00668 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->3` | `a1_a1,a2_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00672 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->3` | `a1_a1,a2_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00674 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->3` | `a1_a1,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00676 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->3` | `a1_a1,a2_a3,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00688 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->4` | `a1_a1,a2_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00690 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->4` | `a1_a1,a3_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00692 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->4` | `a1_a1,a2_a3,a3_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00701 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:4->3` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00716 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3,a5:4->4` | `a1_a1,a2_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00725 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:4->2` | `a1_a1,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00729 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:4->3` | `a1_a1,a3_a2,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00733 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:4->3` | `a1_a1,a3_a2,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00741 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:4->2,a5:4->3` | `a1_a1,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00748 | 4 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4,a5:4->3` | `a1_a1,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00752 | 4 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4,a5:4->3` | `a1_a1,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00758 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->2,a5:3->4` | `a1_a1,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00762 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->2,a5:3->4` | `a1_a1,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00768 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->2,a5:4->2` | `a1_a1,a3_a4,a4_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00772 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->2,a5:4->2` | `a1_a1,a3_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00774 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->2,a5:4->3` | `a1_a1,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00776 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->2,a5:4->3` | `a1_a1,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00788 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00790 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00792 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a3_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00796 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00798 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00800 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->2` | `a1_a1,a3_a4,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00804 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->3` | `a1_a1,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00808 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->3` | `a1_a1,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00816 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->4` | `a1_a1,a3_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00824 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->2` | `a1_a1,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00828 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->2` | `a1_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00834 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->3` | `a1_a1,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00836 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->3` | `a1_a1,a3_a2,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00840 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->3` | `a1_a1,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00842 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->3` | `a1_a1,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00844 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->3` | `a1_a1,a3_a2,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00856 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->1` | `a1_a3,a2_a5,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00858 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->1` | `a1_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00860 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->1` | `a1_a3,a2_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00861 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->1` | `a1_a4,a2_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00863 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->2` | `a1_a4,a2_a5,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00867 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->2` | `a1_a3,a2_a5,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00869 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->2` | `a1_a3,a2_a5,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00872 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->4` | `a1_a3,a2_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00873 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->4` | `a1_a4,a2_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00876 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->4` | `a1_a3,a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00879 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->1,a5:4->2` | `a1_a3,a2_a4,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00880 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->1,a5:4->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00881 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->1,a5:4->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00885 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->1,a5:4->2` | `a2_a4,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00886 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:3->4` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00888 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:3->4` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00890 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:3->4` | `a2_a4,a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00895 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:4->1` | `a1_a3,a2_a4,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00899 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:4->1` | `a1_a3,a2_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00901 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:4->1` | `a2_a4,a3_a1,a4_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00902 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:4->3` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00903 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:4->3` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00904 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->2,a5:4->3` | `a2_a4,a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00913 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00915 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a1_a3,a3_a2,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00917 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a3_a2,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00919 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a1_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00920 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a2_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00921 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00922 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a3_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00923 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a1_a3,a3_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00924 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a2_a4,a3_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00925 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a3_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00927 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00929 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00930 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a1_a3,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00931 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a1_a3,a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00932 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a1_a3,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00933 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a1_a3,a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00935 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a2_a4,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00938 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a3_a1,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00939 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->2` | `a2_a4,a3_a1,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00946 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->3` | `a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00947 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->3` | `a1_a3,a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00949 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->3` | `a1_a3,a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00951 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->3` | `a1_a3,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00953 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->3` | `a1_a3,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00954 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->3` | `a3_a1,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00955 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->3` | `a1_a3,a3_a1,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00957 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->3` | `a1_a3,a3_a2,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00965 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:4->3` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00976 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:4->1` | `a1_a3,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00980 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:4->1` | `a1_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00987 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00991 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00993 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->1` | `a1_a3,a3_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00995 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00997 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->1` | `a1_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00999 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01001 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->1` | `a1_a3,a3_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_01004 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->2` | `a1_a3,a2_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01005 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->2` | `a1_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01012 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->1` | `a2_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01013 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01015 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->1` | `a1_a3,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01016 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->1` | `a2_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01017 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->1` | `a1_a3,a2_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_01019 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->2` | `a1_a3,a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m4_01023 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->2` | `a2_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_01025 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->2` | `a2_a4,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01026 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01027 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01028 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01029 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5` | `a1_a3,a2_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01030 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01031 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5` | `a1_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01032 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01033 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5` | `a1_a3,a3_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01034 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01035 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->1` | `a1_a3,a4_a1` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01036 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->1` | `a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01037 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->1` | `a1_a3,a4_a2` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01038 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01039 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->2` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01040 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->3` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01041 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01042 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01043 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->4` | `a1_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01044 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->1` | `a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01045 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->2` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01046 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->2` | `a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01047 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01048 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->4` | `a3_a1,a4_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01049 | 5 | `a1:1->2,a2:1->3,a3:4->2,a4:4->5` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01050 | 5 | `a1:1->2,a2:1->3,a3:4->2,a4:5->3` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01051 | 5 | `a1:1->2,a2:1->3,a3:4->2,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01052 | 5 | `a1:1->2,a2:1->3,a3:4->2,a4:5->4` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01053 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01054 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01055 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a2_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01056 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a1_a2,a2_a3` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01057 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01058 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a1_a2,a3_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01059 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a2_a3,a3_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01060 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a1_a2,a2_a3,a3_a4` | 9 | 162 | True | `peck_by_normalized_matching` |
| general_m5_01061 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->2` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01062 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->2` | `a1_a2,a2_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01063 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->3` | `a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01064 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->3` | `a1_a2,a2_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01065 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->3` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01066 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->3` | `a1_a2,a4_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01067 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01068 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->4` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01069 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->4` | `a2_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01070 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->4` | `a1_a2,a2_a3` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01071 | 5 | `a1:1->2,a2:2->3,a3:4->2,a4:5->3` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01072 | 5 | `a1:1->2,a2:2->3,a3:4->3,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01073 | 5 | `a1:1->2,a2:2->3,a3:4->3,a4:5->4` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01074 | 5 | `a1:1->2,a2:2->3,a3:4->3,a4:5->4` | `a1_a2,a4_a3` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01119 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->5` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01121 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->5` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01123 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->5` | `a1_a1,a2_a3,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01125 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:3->5` | `a1_a1,a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01128 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:5->1` | `a1_a1,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01129 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:5->2` | `a1_a1,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01131 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:5->3` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01133 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4,a5:5->3` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01135 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:3->5` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01137 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:3->5` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01139 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->5` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01141 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01143 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01145 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01147 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01149 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a2_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01151 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01153 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a2_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01159 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->1` | `a1_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01160 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->1` | `a1_a1,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01161 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->1` | `a1_a1,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01162 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->1` | `a1_a1,a2_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01163 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->2` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01165 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->2` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01167 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->2` | `a1_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01169 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->2` | `a1_a1,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01171 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->3` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01173 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->3` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01175 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->3` | `a1_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01177 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->3` | `a1_a1,a2_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01179 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01181 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->4` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01183 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->4` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01185 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4,a5:5->4` | `a1_a1,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01189 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:4->5` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01190 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:4->5` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01192 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:5->2` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01194 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:5->2` | `a1_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01197 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:5->3` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01198 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:5->3` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01201 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:5->4` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01202 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:5->4` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01205 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:5->4` | `a1_a1,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01206 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1,a5:5->4` | `a1_a1,a2_a3,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01207 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2,a5:4->5` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01209 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2,a5:4->5` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01211 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2,a5:5->3` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01213 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2,a5:5->3` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01215 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2,a5:5->4` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01217 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2,a5:5->4` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01219 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2,a5:5->4` | `a1_a1,a2_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01221 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2,a5:5->4` | `a1_a1,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01223 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3,a5:4->5` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01225 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3,a5:4->5` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01227 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3,a5:5->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01229 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3,a5:5->4` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01231 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3,a5:5->4` | `a1_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01233 | 5 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3,a5:5->4` | `a1_a1,a2_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01236 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:4->5` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01238 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:4->5` | `a1_a1,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01240 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:5->2` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01242 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:5->3` | `a1_a1,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01244 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:5->3` | `a1_a1,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01246 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4,a5:5->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01248 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->2,a5:4->5` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01250 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->2,a5:5->3` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01252 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->2,a5:5->3` | `a1_a1,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01254 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->2,a5:5->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01256 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->2,a5:5->4` | `a1_a1,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01258 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3,a5:4->5` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01260 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3,a5:4->5` | `a1_a1,a3_a2,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01262 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3,a5:5->3` | `a1_a1,a3_a2,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01264 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3,a5:5->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01266 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3,a5:5->4` | `a1_a1,a3_a2,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01268 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3,a5:5->4` | `a1_a1,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01270 | 5 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3,a5:5->4` | `a1_a1,a3_a2,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01271 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4,a5:4->5` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01273 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4,a5:4->5` | `a1_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01275 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4,a5:5->3` | `a1_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01277 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4,a5:5->3` | `a1_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01279 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4,a5:5->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01281 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3,a5:4->5` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01283 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3,a5:4->5` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01285 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3,a5:5->3` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01287 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3,a5:5->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01289 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01291 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01293 | 5 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01295 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:3->5` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01297 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->5` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01299 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01301 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01303 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:4->5` | `a1_a1,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01305 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:5->2` | `a1_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01307 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:5->2` | `a1_a1,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01309 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:5->2` | `a1_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01311 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:5->2` | `a1_a1,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01313 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:5->3` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01315 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:5->3` | `a1_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01317 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:5->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01319 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4,a5:5->4` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01321 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:4->5` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01323 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:4->5` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01325 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:5->2` | `a1_a1,a4_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01327 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:5->3` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01329 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:5->3` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01331 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:5->4` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01333 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:5->4` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01335 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:5->4` | `a1_a1,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01337 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2,a5:5->4` | `a1_a1,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01339 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->3,a5:4->5` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01341 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->3,a5:5->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01343 | 5 | `a1:1->1,a2:2->1,a3:2->3,a4:4->3,a5:5->4` | `a1_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01345 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->5` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01347 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->5` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01349 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->5` | `a1_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01351 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:4->5` | `a1_a1,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01353 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:5->2` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01355 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:5->2` | `a1_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01357 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:5->3` | `a1_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01359 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:5->3` | `a1_a1,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01361 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:5->3` | `a1_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01363 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:5->3` | `a1_a1,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01365 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:5->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01367 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4,a5:5->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01369 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->2,a5:5->3` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01371 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->2,a5:5->3` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01373 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->2,a5:5->3` | `a1_a1,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01375 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->2,a5:5->3` | `a1_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01377 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:4->5` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01379 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:4->5` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01381 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:4->5` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01383 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:4->5` | `a1_a1,a3_a2,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01385 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->3` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01387 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->3` | `a1_a1,a3_a2,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01389 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01391 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01393 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01395 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a3_a2,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01397 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01399 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01401 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01403 | 5 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3,a5:5->4` | `a1_a1,a3_a2,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01405 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->5` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01406 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->5` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01407 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->5` | `a1_a3,a2_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01408 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->5` | `a1_a4,a2_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01409 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->5` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01411 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:3->5` | `a1_a3,a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01413 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:5->1` | `a1_a3,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01415 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:5->1` | `a1_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01416 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:5->1` | `a1_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01417 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:5->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01418 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:5->3` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01419 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4,a5:5->3` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01421 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:3->5` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01422 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:3->5` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01424 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:3->5` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01425 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01426 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01427 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01428 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01430 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01432 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01433 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01434 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a1_a3,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01435 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01436 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a1_a3,a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01438 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a1_a3,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01440 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:4->5` | `a1_a3,a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01442 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->1` | `a1_a3,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01444 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->1` | `a1_a3,a2_a4,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01445 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->1` | `a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01446 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->1` | `a1_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01447 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->1` | `a2_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01448 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->1` | `a1_a3,a2_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01449 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->2` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01450 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01451 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->2` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01452 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->2` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01453 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->2` | `a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01454 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->2` | `a2_a4,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01457 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->3` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01458 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->3` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01460 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->3` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01461 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->3` | `a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01462 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->3` | `a1_a3,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01464 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->3` | `a1_a3,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01465 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01466 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01467 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->4` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01468 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->4` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01470 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->4` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01472 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4,a5:5->4` | `a1_a3,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01474 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:4->5` | `a1_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01475 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:4->5` | `a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01476 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:4->5` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01477 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->2` | `a1_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01478 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01480 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->2` | `a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01482 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->3` | `a1_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01483 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->3` | `a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01484 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->3` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01486 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->4` | `a1_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01487 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->4` | `a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01488 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->4` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01490 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->4` | `a1_a3,a3_a2,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01491 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->4` | `a3_a1,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01492 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1,a5:5->4` | `a1_a3,a3_a1,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01493 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:4->5` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01494 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:4->5` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01495 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:4->5` | `a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01497 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01498 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->3` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01499 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->3` | `a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01501 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01502 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->4` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01503 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->4` | `a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01505 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->4` | `a1_a3,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01506 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->4` | `a1_a3,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01507 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2,a5:5->4` | `a3_a1,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01509 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:4->5` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01510 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:4->5` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01512 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:4->5` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01513 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:5->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01514 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:5->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01516 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:5->4` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01517 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:5->4` | `a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01518 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:5->4` | `a1_a3,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01520 | 5 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3,a5:5->4` | `a1_a3,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01521 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:3->5` | `a1_a3,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01523 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:3->5` | `a1_a3,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01525 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:4->5` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01527 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:4->5` | `a1_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01529 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:5->1` | `a1_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01531 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:5->1` | `a1_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01534 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:5->2` | `a1_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01535 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4,a5:5->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01538 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:3->5` | `a1_a3,a2_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01540 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->5` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01542 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->5` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01544 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->5` | `a1_a3,a2_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01546 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:4->5` | `a1_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01548 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:5->1` | `a1_a3,a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01550 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:5->1` | `a1_a3,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01552 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:5->1` | `a1_a3,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01554 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:5->1` | `a1_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01555 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:5->2` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01556 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:5->2` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01560 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:5->4` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01562 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4,a5:5->4` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01564 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:4->5` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01566 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:4->5` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01568 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:5->1` | `a1_a3,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01569 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:5->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01570 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:5->2` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01574 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:5->4` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01576 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:5->4` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01578 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:5->4` | `a1_a3,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01580 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1,a5:5->4` | `a1_a3,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01581 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->2,a5:4->5` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01583 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->2,a5:5->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01585 | 5 | `a1:1->2,a2:1->3,a3:2->3,a4:4->2,a5:5->4` | `a1_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01587 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:3->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01589 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:3->4` | `a1_a3,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01590 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:3->4` | `a1_a4,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01591 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->1` | `a1_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01592 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->1` | `a1_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01593 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->1` | `a1_a3,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01594 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->1` | `a1_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01595 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->1` | `a1_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01597 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->1` | `a1_a3,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01598 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->1` | `a1_a4,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01599 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01601 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->3` | `a1_a3,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01602 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5,a5:4->3` | `a1_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01604 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->5` | `a1_a3,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01605 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->5` | `a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01606 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:4->5` | `a1_a3,a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01608 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:5->1` | `a1_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01609 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:5->1` | `a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01610 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:5->1` | `a1_a3,a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01611 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:5->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01612 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:5->2` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01614 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4,a5:5->2` | `a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01615 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01616 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a1_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01617 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01618 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a1_a3,a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01619 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01620 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a1_a3,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01621 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a2_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01622 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a1_a3,a2_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01624 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a1_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01626 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a1_a3,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01627 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01628 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a1_a3,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01629 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a2_a4,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01630 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->1` | `a1_a3,a2_a4,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01633 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->2` | `a1_a3,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01634 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->2` | `a1_a3,a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01635 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->2` | `a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01636 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->2` | `a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01637 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->2` | `a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01638 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->2` | `a2_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01640 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->3` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01641 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->3` | `a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01642 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->3` | `a1_a3,a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01644 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->3` | `a1_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01645 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->3` | `a3_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01646 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->3` | `a1_a3,a3_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01648 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->5` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01649 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->5` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01650 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->5` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01651 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->5` | `a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01652 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->5` | `a1_a3,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01653 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->5` | `a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01654 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5,a5:4->5` | `a1_a3,a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01656 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->1` | `a1_a3,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01657 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->1` | `a3_a4,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01658 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->1` | `a1_a3,a3_a4,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01659 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->1` | `a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01660 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->1` | `a1_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01661 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->1` | `a3_a4,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01662 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->1` | `a1_a3,a3_a4,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01663 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01664 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->2` | `a1_a3,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01665 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->2` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01666 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->2` | `a1_a3,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01667 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->2` | `a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01668 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->2` | `a3_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01670 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->2` | `a3_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01671 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->3` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01672 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->3` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01673 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->3` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01674 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->3` | `a1_a3,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01676 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01677 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->3` | `a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01678 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->3` | `a1_a3,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01679 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->4` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01680 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->4` | `a1_a3,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01681 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->4` | `a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01682 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->4` | `a1_a3,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01683 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->4` | `a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01684 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->4` | `a1_a3,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01686 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1,a5:5->4` | `a1_a3,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01688 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->1` | `a1_a3,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01689 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->1` | `a4_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01690 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->1` | `a3_a4,a4_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01692 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->1` | `a1_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01693 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->1` | `a4_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01694 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->1` | `a3_a4,a4_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01696 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->3` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01697 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->3` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01698 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->3` | `a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01699 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->4` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01700 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->4` | `a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01702 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2,a5:5->4` | `a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01703 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:4->5` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01704 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:4->5` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01706 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:4->5` | `a1_a3,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01708 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->1` | `a1_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01709 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->1` | `a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01710 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->1` | `a1_a3,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01712 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->1` | `a1_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01713 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->1` | `a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01714 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->1` | `a1_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01715 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01716 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->2` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01718 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->2` | `a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01719 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->4` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01720 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->4` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01722 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3,a5:5->4` | `a1_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01723 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01724 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a1_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01725 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01726 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a1_a3,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01727 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01728 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a1_a3,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01729 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a3_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01730 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a1_a3,a3_a4,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01732 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a1_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01733 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01734 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a1_a3,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01735 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01736 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a1_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01737 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a3_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01738 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->1` | `a1_a3,a3_a4,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01740 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->2` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01741 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->2` | `a1_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01742 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->2` | `a1_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01743 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->2` | `a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01744 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->2` | `a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01745 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->2` | `a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01746 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->2` | `a3_a4,a4_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01748 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01749 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->3` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01750 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->3` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01751 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->3` | `a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01752 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->3` | `a1_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01753 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->3` | `a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01754 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->3` | `a1_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01757 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->4` | `a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01758 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->4` | `a1_a3,a3_a4,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01759 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->4` | `a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01760 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->4` | `a1_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01761 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->4` | `a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01762 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5,a5:5->4` | `a1_a3,a4_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01765 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->3,a5:5->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01767 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2,a5:5->3` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01768 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2,a5:5->3` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01769 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2,a5:5->3` | `a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01771 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2,a5:5->3` | `a1_a2,a2_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01772 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2,a5:5->3` | `a1_a2,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01773 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2,a5:5->3` | `a2_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01775 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->3` | `a2_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01776 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->3` | `a1_a2,a2_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01778 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->3` | `a1_a2,a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01779 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01780 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01782 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01783 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a2_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01784 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a1_a2,a2_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01786 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a1_a2,a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01787 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a2_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01788 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a1_a2,a2_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01790 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a1_a2,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01791 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a2_a1,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01792 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a1_a2,a2_a1,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01794 | 5 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3,a5:5->4` | `a1_a2,a3_a1,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01795 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->2` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01796 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->2` | `a1_a2,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01797 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->2` | `a1_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01798 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->2` | `a1_a2,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01799 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->2` | `a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01800 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->2` | `a2_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01802 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->2` | `a2_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01803 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01804 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01805 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01806 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a1_a2,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01808 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a1_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01809 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01810 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a1_a2,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01811 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01812 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a1_a2,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01813 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a2_a3,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01814 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a1_a2,a2_a3,a3_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01816 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a1_a2,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01817 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a2_a3,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01818 | 5 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1,a5:5->4` | `a1_a2,a2_a3,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01819 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01820 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01821 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01822 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a2,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01823 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01824 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01825 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a2_a3,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01826 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a2,a2_a3,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01828 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01829 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a2_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01830 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a2,a2_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01831 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01832 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a2,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01833 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a2_a3,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01834 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a2,a2_a3,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01836 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5,a5:5->1` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01837 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5,a5:5->1` | `a1_a2,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01838 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5,a5:5->1` | `a1_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01839 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5,a5:5->1` | `a1_a2,a2_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01840 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5,a5:5->1` | `a1_a2,a2_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01841 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5,a5:5->1` | `a1_a2,a2_a3,a3_a4,a4_a5` | 11 | 324 | True | `peck_by_normalized_matching` |
| general_m5_01842 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5,a5:5->1` | `a1_a2,a2_a3,a3_a4,a4_a5,a5_a1` | 10 | 243 | True | `peck_by_normalized_matching` |
