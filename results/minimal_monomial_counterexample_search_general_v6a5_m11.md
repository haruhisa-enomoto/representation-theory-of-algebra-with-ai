# General Minimal Monomial/String Counterexample Search

This search allows loops and parallel arrows, while still restricting to bounded length-2 monomial relation subsets and string/no-band certified representation-finite cases.

## Scope

- Vertices: `1` to `6`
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

- Arrow multisets emitted before connected/relation filters: `501363`
- Unique quiver/relation cases before prefilter: `2046`
- String/no-band certified cases scanned by QPA: `1024`
- QPA successful cases: `70`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `954`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `None`

## Minimal Counterexamples

| case | indecs | closed | rank polynomial | arrows | relations |
|---|---:|---:|---|---|---|
| general_m3_00090 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` |
| general_m3_00091 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |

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
| 11 | 16 | 2 | 0 | 18 |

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
| general_m3_00032 | 3 | `a1:2->1,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| general_m3_00034 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00036 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00037 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00038 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00041 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00043 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00045 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a2_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| general_m3_00048 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00050 | 3 | `a1:2->1,a2:3->1,a3:3->2` | `a3_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| general_m3_00052 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00053 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00054 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_00055 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00056 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| general_m3_00060 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3` | 9 | 60 | True | `peck_by_normalized_matching` |
| general_m3_00061 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1` | 7 | 36 | True | `peck_by_normalized_matching` |
| general_m3_00062 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1,a3_a2` | 6 | 27 | True | `peck_by_normalized_matching` |
| general_m3_00073 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00089 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00090 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| general_m3_00091 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| general_m3_00098 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00099 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00107 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m3_00112 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00114 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m3_00121 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00122 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00123 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00132 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00134 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00135 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_00146 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_00159 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1,a5:3->2` | `a1_a4,a2_a2,a3_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00226 | 4 | `a1:3->4,a2:4->1,a3:4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00227 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00228 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `a3_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00229 | 4 | `a1:3->2,a2:4->1,a3:4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00230 | 4 | `a1:2->4,a2:3->4,a3:4->1` | `a1_a3` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00231 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00232 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00233 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a2_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00234 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3,a2_a1` | 7 | 54 | True | `peck_by_normalized_matching` |
| general_m4_00235 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00236 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00238 | 4 | `a1:3->3,a2:3->4,a3:4->1,a4:4->2` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00241 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->4` | `a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00243 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00244 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00246 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->2` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00249 | 4 | `a1:3->2,a2:3->3,a3:4->1,a4:4->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00252 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00253 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00254 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00256 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a3,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00257 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00260 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00262 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00266 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00267 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00269 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00270 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00271 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00272 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00273 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00274 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00275 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00277 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00278 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00279 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00283 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00285 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00290 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00291 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00292 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00293 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a2_a1,a3_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00298 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00299 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00302 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00304 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00305 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00306 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00308 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00309 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00311 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00314 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00315 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00317 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00318 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00319 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00320 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00322 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00323 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00325 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00328 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00329 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00332 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00333 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00335 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00336 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00337 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00341 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00342 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00344 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00345 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00346 | 4 | `a1:2->2,a2:3->1,a3:4->1,a4:4->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00348 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00350 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00352 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->3` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00355 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00356 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00357 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00358 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00359 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00360 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00361 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00363 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00364 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00365 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00367 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00369 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00370 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00371 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00372 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00375 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00376 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00379 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00380 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3,a4_a2` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00382 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00383 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00384 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00385 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1` | 9 | 108 | True | `peck_by_normalized_matching` |
| general_m4_00386 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 8 | 81 | True | `peck_by_normalized_matching` |
| general_m4_00390 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a2,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00395 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a5,a2_a2,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00397 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a4,a2_a2,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00404 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00406 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a5,a2_a1,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00408 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00422 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->4` | `a1_a4,a2_a1,a3_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00424 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00425 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a4,a2_a1,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00426 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->3` | `a1_a5,a2_a1,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00434 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00438 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00455 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00457 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00458 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a5,a3_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00459 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2,a5:4->3` | `a1_a4,a3_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00468 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->1,a5:4->2` | `a1_a5,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00476 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->2,a5:4->3` | `a1_a4,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00477 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->2,a5:4->3` | `a1_a5,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00496 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00497 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00503 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a3_a1,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00504 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a4_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00505 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->3,a5:4->4` | `a1_a4,a3_a1,a4_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00513 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->4` | `a1_a4,a4_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00518 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00520 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00521 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00525 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->4` | `a1_a4,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00528 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00529 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00571 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1,a5:4->2` | `a2_a5,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00575 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1,a5:4->2` | `a2_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00590 | 4 | `a1:2->3,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a3,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00591 | 4 | `a1:2->3,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a3,a2_a5,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00597 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->4` | `a1_a3,a2_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00605 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00607 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00609 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a3,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00612 | 4 | `a1:2->2,a2:3->3,a3:3->4,a4:4->1,a5:4->2` | `a1_a1,a2_a2,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00650 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->3` | `a1_a1,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00652 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->3` | `a1_a1,a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00657 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1,a5:4->2` | `a1_a1,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00668 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:3->3,a5:4->1` | `a1_a1,a2_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00673 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:3->2,a5:4->1` | `a1_a1,a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00676 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00677 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->2,a5:4->3` | `a1_a4,a2_a5,a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00690 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00692 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a5,a2_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00693 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2,a5:4->3` | `a1_a4,a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00697 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00699 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00700 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00701 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00703 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00705 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00706 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00707 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00708 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00709 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00713 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00715 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00716 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a5,a2_a4,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00717 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->2` | `a1_a4,a2_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00723 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a2_a5,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00724 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a1_a5,a3_a2,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00725 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->3` | `a2_a5,a3_a2,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00733 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->2` | `a2_a5,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00737 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->2` | `a2_a5,a4_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00744 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00750 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00751 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a2_a5,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00752 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a1_a5,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00753 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:3->3,a5:4->1` | `a2_a5,a3_a2,a4_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00765 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00766 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a1_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00767 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00768 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a1_a5,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00769 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->3` | `a2_a5,a3_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00773 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a2_a5,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00776 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a1_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00777 | 4 | `a1:1->4,a2:2->4,a3:3->1,a4:3->2,a5:4->2` | `a2_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00785 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2,a5:4->4` | `a1_a4,a3_a3,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00796 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00797 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00800 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00804 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a4,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00805 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->1,a5:4->2` | `a1_a5,a3_a3,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00808 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a2_a4,a3_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00810 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a1_a5,a2_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00812 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->2` | `a2_a4,a3_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00818 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1` | `a1_a5,a2_a4,a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00820 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:3->4,a5:4->1` | `a2_a4,a3_a3,a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00828 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00830 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00831 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00832 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00833 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00836 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00840 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00841 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a3_a2,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00844 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a3,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00845 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m4_00848 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->4,a5:4->2` | `a2_a3,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00852 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->3,a5:4->2` | `a2_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00853 | 4 | `a1:1->4,a2:2->3,a3:3->2,a4:3->3,a5:4->2` | `a1_a5,a2_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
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
| general_m5_01026 | 5 | `a1:4->3,a2:4->5,a3:5->1,a4:5->2` | `a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01027 | 5 | `a1:4->2,a2:4->3,a3:5->1,a4:5->3` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01028 | 5 | `a1:3->5,a2:4->5,a3:5->1,a4:5->2` | `a1_a4,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01029 | 5 | `a1:3->5,a2:4->3,a3:5->1,a4:5->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01030 | 5 | `a1:3->5,a2:4->3,a3:5->1,a4:5->2` | `a1_a3,a2_a1` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01031 | 5 | `a1:3->5,a2:4->2,a3:5->1,a4:5->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01032 | 5 | `a1:3->5,a2:4->2,a3:5->1,a4:5->4` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01033 | 5 | `a1:3->5,a2:4->2,a3:5->1,a4:5->4` | `a1_a3,a4_a2` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01034 | 5 | `a1:3->5,a2:4->2,a3:5->1,a4:5->4` | `a1_a4,a4_a2` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01035 | 5 | `a1:3->5,a2:4->2,a3:5->1,a4:5->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01036 | 5 | `a1:3->5,a2:4->2,a3:5->1,a4:5->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01037 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01038 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01039 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01040 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01041 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1` | `a3_a1` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01042 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1` | `a1_a4,a3_a1` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01043 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->2` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01044 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01045 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01046 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01047 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1` | `a1_a3,a2_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01048 | 5 | `a1:3->2,a2:4->2,a3:5->1,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01049 | 5 | `a1:3->2,a2:4->2,a3:5->1,a4:5->4` | `a4_a2` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01050 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01051 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01052 | 5 | `a1:3->2,a2:4->1,a3:5->1,a4:5->2` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01053 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01054 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01055 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1` | `a1_a4,a3_a2` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01056 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1` | `a2_a4,a3_a2` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01057 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->4` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01058 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->4` | `a1_a4,a4_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01059 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01060 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01061 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01062 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1` | `a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01063 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1` | `a1_a4,a2_a3` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01064 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1` | `a3_a1` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01065 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1` | `a1_a4,a3_a1` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01066 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1` | `a2_a3,a3_a1` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01067 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1` | `a1_a4,a2_a3,a3_a1` | 9 | 162 | True | `peck_by_normalized_matching` |
| general_m5_01068 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01069 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01070 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1` | `a1_a4,a2_a3` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01071 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_01072 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1` | `a1_a4` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_01073 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01074 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1` | `a1_a4,a2_a1` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_01075 | 5 | `a1:3->5,a2:4->4,a3:4->5,a4:5->1,a5:5->2` | `a1_a5,a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01078 | 5 | `a1:3->5,a2:4->3,a3:4->5,a4:5->1,a5:5->2` | `a1_a5,a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01081 | 5 | `a1:3->5,a2:4->3,a3:4->4,a4:5->1,a5:5->2` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01082 | 5 | `a1:3->5,a2:4->3,a3:4->4,a4:5->1,a5:5->2` | `a1_a4,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01085 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1,a5:5->4` | `a1_a4,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01086 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1,a5:5->4` | `a1_a5,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01087 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1,a5:5->4` | `a1_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01088 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1,a5:5->3` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01090 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1,a5:5->3` | `a1_a5,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01091 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1,a5:5->3` | `a1_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01093 | 5 | `a1:3->5,a2:4->2,a3:4->5,a4:5->1,a5:5->2` | `a1_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01095 | 5 | `a1:3->5,a2:4->2,a3:4->4,a4:5->1,a5:5->4` | `a1_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01096 | 5 | `a1:3->5,a2:4->2,a3:4->4,a4:5->1,a5:5->4` | `a1_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01101 | 5 | `a1:3->5,a2:4->2,a3:4->4,a4:5->1,a5:5->2` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01102 | 5 | `a1:3->5,a2:4->2,a3:4->4,a4:5->1,a5:5->2` | `a1_a5,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01105 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->5` | `a1_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01106 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->5` | `a1_a4,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01108 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01109 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01110 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01111 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01112 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01113 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01114 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01116 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->3` | `a1_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01117 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->3` | `a1_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01118 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->3` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01120 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01121 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->2` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01122 | 5 | `a1:3->5,a2:4->2,a3:4->3,a4:5->1,a5:5->2` | `a1_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01128 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->4,a5:5->5` | `a1_a4,a4_a2,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01130 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->3,a5:5->4` | `a1_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01132 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->3,a5:5->4` | `a1_a4,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01133 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->3,a5:5->4` | `a1_a5,a4_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01135 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->2,a5:5->5` | `a1_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01138 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->2,a5:5->4` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01139 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->2,a5:5->4` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01141 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->2,a5:5->3` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01142 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->2,a5:5->3` | `a1_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01143 | 5 | `a1:3->5,a2:4->1,a3:4->2,a4:5->2,a5:5->3` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01152 | 5 | `a1:3->4,a2:3->5,a3:4->4,a4:5->1,a5:5->2` | `a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01155 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->5` | `a2_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01156 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->5` | `a1_a3,a2_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01158 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->4` | `a1_a3,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01160 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->4` | `a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01163 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->3` | `a2_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01164 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->3` | `a1_a3,a2_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01165 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->3` | `a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01166 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->3` | `a1_a3,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01167 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->3` | `a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01168 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->3` | `a1_a3,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01170 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->2` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01171 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->2` | `a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01172 | 5 | `a1:3->4,a2:3->5,a3:4->2,a4:5->1,a5:5->2` | `a1_a3,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01175 | 5 | `a1:3->3,a2:4->2,a3:4->5,a4:5->1,a5:5->3` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01176 | 5 | `a1:3->3,a2:4->2,a3:4->5,a4:5->1,a5:5->3` | `a1_a1,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01179 | 5 | `a1:3->3,a2:4->2,a3:4->3,a4:5->1,a5:5->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01181 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:5->1,a5:5->4` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01183 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:5->1,a5:5->4` | `a1_a1,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01185 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:5->1,a5:5->4` | `a1_a1,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01187 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:5->1,a5:5->4` | `a1_a1,a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01189 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:5->1,a5:5->2` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01191 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:5->1,a5:5->2` | `a1_a1,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01193 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:4->5,a5:5->1` | `a1_a1,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01195 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:4->5,a5:5->1` | `a1_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01199 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:4->3,a5:5->1` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01200 | 5 | `a1:3->3,a2:3->5,a3:4->2,a4:4->3,a5:5->1` | `a1_a1,a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01201 | 5 | `a1:3->3,a2:3->5,a3:4->1,a4:4->2,a5:5->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01203 | 5 | `a1:3->3,a2:3->5,a3:4->1,a4:4->2,a5:5->2` | `a1_a1,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01206 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1,a5:5->5` | `a3_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01208 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1,a5:5->4` | `a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01209 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1,a5:5->4` | `a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01210 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1,a5:5->4` | `a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01212 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1,a5:5->3` | `a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01213 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1,a5:5->3` | `a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01214 | 5 | `a1:3->2,a2:4->2,a3:4->5,a4:5->1,a5:5->3` | `a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01216 | 5 | `a1:3->2,a2:4->2,a3:4->4,a4:5->1,a5:5->4` | `a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01219 | 5 | `a1:3->2,a2:4->2,a3:4->4,a4:5->1,a5:5->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01221 | 5 | `a1:3->2,a2:4->2,a3:4->4,a4:5->1,a5:5->3` | `a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01223 | 5 | `a1:3->2,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01225 | 5 | `a1:3->2,a2:4->2,a3:4->3,a4:5->1,a5:5->4` | `a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01226 | 5 | `a1:3->2,a2:4->2,a3:4->3,a4:5->1,a5:5->3` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01228 | 5 | `a1:3->2,a2:4->1,a3:4->5,a4:5->1,a5:5->3` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01230 | 5 | `a1:3->2,a2:4->1,a3:4->5,a4:5->1,a5:5->3` | `a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01232 | 5 | `a1:3->2,a2:4->1,a3:4->5,a4:5->1,a5:5->2` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01235 | 5 | `a1:3->2,a2:4->1,a3:4->4,a4:5->1,a5:5->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01237 | 5 | `a1:3->2,a2:4->1,a3:4->4,a4:5->1,a5:5->3` | `a3_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01239 | 5 | `a1:3->2,a2:4->1,a3:4->4,a4:5->1,a5:5->2` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01242 | 5 | `a1:3->2,a2:4->1,a3:4->3,a4:5->1,a5:5->2` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01243 | 5 | `a1:2->5,a2:3->5,a3:4->4,a4:5->1,a5:5->4` | `a1_a5,a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01246 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01247 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01248 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01249 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01250 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01251 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a2_a4,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01252 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a2_a5,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01254 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->3` | `a1_a4,a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01255 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->3` | `a1_a5,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01256 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->3` | `a1_a4,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01257 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->2` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01259 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->2` | `a1_a5,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01261 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->2` | `a1_a5,a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01262 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->2` | `a1_a4,a2_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01263 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->2` | `a1_a5,a2_a4,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01264 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:5->1,a5:5->2` | `a1_a4,a2_a5,a3_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01271 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:4->4,a5:5->1` | `a1_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01272 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:4->4,a5:5->1` | `a2_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01273 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:4->4,a5:5->1` | `a1_a5,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01274 | 5 | `a1:2->5,a2:3->5,a3:4->3,a4:4->4,a5:5->1` | `a2_a5,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01278 | 5 | `a1:2->5,a2:3->5,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01279 | 5 | `a1:2->5,a2:3->5,a3:4->2,a4:4->3,a5:5->1` | `a2_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01280 | 5 | `a1:2->5,a2:3->5,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01282 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01284 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01285 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01286 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01288 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01289 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01291 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->1,a5:5->4` | `a1_a5,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01293 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01294 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->1,a5:5->3` | `a1_a5,a2_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01295 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01296 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->4,a5:5->4` | `a1_a5,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01299 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->4,a5:5->1` | `a1_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01301 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->4` | `a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01302 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->4` | `a1_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01303 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->4` | `a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01304 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->4` | `a1_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01305 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->4` | `a2_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01306 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->4` | `a1_a5,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01307 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->4` | `a2_a5,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01309 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->3` | `a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01310 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->3` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01311 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->3` | `a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01312 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01314 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->2` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01316 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->2` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01317 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->2` | `a2_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01318 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->2` | `a1_a5,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01319 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->2` | `a2_a5,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01321 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->1` | `a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01322 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->1` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01323 | 5 | `a1:2->5,a2:3->5,a3:4->1,a4:4->3,a5:5->1` | `a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01327 | 5 | `a1:2->5,a2:3->4,a3:4->4,a4:5->1,a5:5->3` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01328 | 5 | `a1:2->5,a2:3->4,a3:4->4,a4:5->1,a5:5->3` | `a1_a5,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01331 | 5 | `a1:2->5,a2:3->4,a3:4->4,a4:5->1,a5:5->3` | `a1_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01332 | 5 | `a1:2->5,a2:3->4,a3:4->4,a4:5->1,a5:5->3` | `a1_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01333 | 5 | `a1:2->5,a2:3->4,a3:4->4,a4:4->5,a5:5->1` | `a1_a5,a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01335 | 5 | `a1:2->5,a2:3->4,a3:4->4,a4:4->5,a5:5->1` | `a2_a4,a3_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01337 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01338 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01339 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01340 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01343 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:5->1,a5:5->4` | `a1_a4,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01344 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:5->1,a5:5->4` | `a1_a5,a3_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01345 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:4->5,a5:5->1` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01347 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:4->5,a5:5->1` | `a1_a5,a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01348 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:4->5,a5:5->1` | `a1_a5,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01349 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:4->5,a5:5->1` | `a2_a3,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01351 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:4->5,a5:5->1` | `a2_a3,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01352 | 5 | `a1:2->5,a2:3->4,a3:4->3,a4:4->5,a5:5->1` | `a2_a4,a3_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01357 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->5` | `a1_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01358 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->5` | `a1_a4,a2_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01359 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->5` | `a1_a4,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01360 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->5` | `a1_a4,a2_a3,a3_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01362 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->4` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01363 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->4` | `a1_a4,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01364 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->4` | `a1_a5,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01365 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->4` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01366 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->4` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01367 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->4` | `a1_a4,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01368 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->4` | `a1_a5,a3_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01370 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01371 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01372 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01373 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01374 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01375 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01376 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01377 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01378 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01379 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01380 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01381 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01382 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01383 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a2_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01384 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a2_a3,a3_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01386 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->2` | `a1_a5,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01388 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->2` | `a1_a5,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01389 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->2` | `a1_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01390 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->2` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01391 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->2` | `a1_a4,a2_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01392 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:5->1,a5:5->2` | `a1_a5,a2_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01399 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->5,a5:5->1` | `a1_a5,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01400 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->5,a5:5->1` | `a1_a5,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01403 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->5,a5:5->1` | `a2_a3,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01404 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->5,a5:5->1` | `a2_a4,a3_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01409 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->4,a5:5->1` | `a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01410 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->4,a5:5->1` | `a1_a5,a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01411 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->4,a5:5->1` | `a2_a3,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01412 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->4,a5:5->1` | `a1_a5,a2_a3,a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01415 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01416 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01419 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01420 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01421 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01422 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01423 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01424 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01425 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a2_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01426 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01427 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a2_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01428 | 5 | `a1:2->5,a2:3->4,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01435 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->5` | `a1_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01436 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->5` | `a1_a4,a2_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01439 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->4` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01440 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->4` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01443 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01444 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->3` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01445 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01446 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->3` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01447 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01448 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->3` | `a1_a5,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01450 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01452 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->2` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01453 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->2` | `a1_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01454 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->2` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01455 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->2` | `a1_a4,a2_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01456 | 5 | `a1:2->5,a2:3->4,a3:4->1,a4:5->1,a5:5->2` | `a1_a5,a2_a3,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01459 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->4,a5:5->1` | `a1_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01460 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->4,a5:5->1` | `a3_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01462 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->2,a5:5->1` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01464 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->2,a5:5->1` | `a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01465 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->2,a5:5->1` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01466 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->2,a5:5->1` | `a1_a5,a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01467 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->2,a5:5->1` | `a3_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01468 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->2,a5:5->1` | `a2_a4,a3_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01470 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->4` | `a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01472 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->4` | `a3_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01475 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->3` | `a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01476 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->3` | `a2_a4,a3_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01477 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->3` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01478 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->3` | `a1_a5,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01479 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->3` | `a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01480 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->3` | `a2_a4,a3_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01481 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01482 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->2` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01485 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->2` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01486 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->2` | `a1_a5,a2_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01487 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->2` | `a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01488 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->2` | `a2_a4,a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01490 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->1` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01491 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->1` | `a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01492 | 5 | `a1:2->5,a2:3->4,a3:3->5,a4:4->1,a5:5->1` | `a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01503 | 5 | `a1:2->5,a2:3->3,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01504 | 5 | `a1:2->5,a2:3->3,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01505 | 5 | `a1:2->5,a2:3->3,a3:4->2,a4:5->1,a5:5->3` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01506 | 5 | `a1:2->5,a2:3->3,a3:4->2,a4:5->1,a5:5->3` | `a1_a5,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01511 | 5 | `a1:2->5,a2:3->3,a3:4->2,a4:4->3,a5:5->1` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01512 | 5 | `a1:2->5,a2:3->3,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01513 | 5 | `a1:2->5,a2:3->3,a3:4->2,a4:4->3,a5:5->1` | `a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01514 | 5 | `a1:2->5,a2:3->3,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01519 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01520 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01523 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a2_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01524 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01527 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01528 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:5->1,a5:5->3` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01531 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:4->5,a5:5->3` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01532 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:4->5,a5:5->3` | `a2_a2,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01535 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:4->3,a5:5->1` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01536 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:4->3,a5:5->1` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01539 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:4->2,a5:5->3` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01540 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:4->2,a5:5->3` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01541 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:4->2,a5:5->3` | `a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01542 | 5 | `a1:2->5,a2:3->3,a3:4->1,a4:4->2,a5:5->3` | `a1_a5,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01547 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->2,a5:5->1` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01549 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->2,a5:5->1` | `a2_a2,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01551 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->2,a5:5->1` | `a1_a5,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01553 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->2,a5:5->1` | `a2_a2,a3_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01555 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->1,a5:5->4` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01557 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->1,a5:5->4` | `a2_a2,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01559 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->1,a5:5->4` | `a1_a5,a2_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01561 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->1,a5:5->4` | `a2_a2,a3_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01563 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->1,a5:5->1` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01565 | 5 | `a1:2->5,a2:3->3,a3:3->5,a4:4->1,a5:5->1` | `a2_a2,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01567 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->2,a5:5->1` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01568 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01571 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->2,a5:5->1` | `a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01572 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01575 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->2,a5:5->1` | `a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01576 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01579 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->2,a5:5->1` | `a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01580 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01587 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->1,a5:5->3` | `a2_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01588 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->1,a5:5->3` | `a1_a5,a2_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01589 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->1,a5:5->3` | `a2_a2,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01590 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->1,a5:5->3` | `a1_a5,a2_a2,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01591 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->1,a5:5->1` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01592 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a5,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01595 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->1,a5:5->1` | `a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01596 | 5 | `a1:2->5,a2:3->3,a3:3->4,a4:4->1,a5:5->1` | `a1_a5,a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01603 | 5 | `a1:2->5,a2:3->2,a3:4->2,a4:4->3,a5:5->1` | `a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01604 | 5 | `a1:2->5,a2:3->2,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01605 | 5 | `a1:2->5,a2:3->2,a3:4->2,a4:4->3,a5:5->1` | `a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01606 | 5 | `a1:2->5,a2:3->2,a3:4->2,a4:4->3,a5:5->1` | `a1_a5,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01607 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01609 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01610 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01611 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01612 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01613 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01614 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01615 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01617 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a2_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01618 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01619 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01620 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01621 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a2_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01622 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a2_a1,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01625 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->5` | `a1_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01626 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->5` | `a1_a4,a2_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01631 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->4` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01632 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->4` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01633 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->4` | `a1_a4,a2_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01634 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->4` | `a1_a5,a2_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01636 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->3` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01637 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01638 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->3` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01639 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01640 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->3` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01641 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->3` | `a1_a4,a2_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01642 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->3` | `a1_a5,a2_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01644 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->2` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01645 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->2` | `a1_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01646 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:5->1,a5:5->2` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01647 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->3` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01648 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->3` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01650 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->3` | `a2_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01651 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->3` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01652 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->3` | `a1_a5,a2_a1,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01653 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->3` | `a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01654 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->3` | `a2_a1,a4_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01657 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->1` | `a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01658 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->5,a5:5->1` | `a2_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01663 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->4,a5:5->1` | `a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01664 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->4,a5:5->1` | `a1_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01665 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->4,a5:5->1` | `a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01666 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->4,a5:5->1` | `a1_a5,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01668 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->3,a5:5->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01669 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->3,a5:5->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01670 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->3,a5:5->1` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01671 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->3,a5:5->1` | `a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01672 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->3,a5:5->1` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01673 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->3,a5:5->1` | `a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01674 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->3,a5:5->1` | `a1_a5,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01676 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->2,a5:5->1` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01677 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->2,a5:5->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01678 | 5 | `a1:2->5,a2:3->2,a3:4->1,a4:4->2,a5:5->1` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01680 | 5 | `a1:2->5,a2:3->2,a3:3->5,a4:4->1,a5:5->1` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01682 | 5 | `a1:2->5,a2:3->2,a3:3->5,a4:4->1,a5:5->1` | `a2_a1,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01687 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->5` | `a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01688 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->5` | `a2_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01689 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->5` | `a3_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01690 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->5` | `a2_a1,a3_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01692 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01693 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01694 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->1` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01695 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01696 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->1` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01697 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->1` | `a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01698 | 5 | `a1:2->5,a2:3->2,a3:3->4,a4:4->1,a5:5->1` | `a1_a5,a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01703 | 5 | `a1:2->5,a2:3->2,a3:3->3,a4:4->1,a5:5->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01704 | 5 | `a1:2->5,a2:3->2,a3:3->3,a4:4->1,a5:5->1` | `a1_a5,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01705 | 5 | `a1:2->5,a2:3->2,a3:3->3,a4:4->1,a5:5->1` | `a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01706 | 5 | `a1:2->5,a2:3->2,a3:3->3,a4:4->1,a5:5->1` | `a1_a5,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01711 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->4,a5:5->5` | `a1_a4,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01712 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->4,a5:5->5` | `a1_a4,a4_a3,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01716 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01717 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->3,a5:5->4` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01718 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->3,a5:5->4` | `a1_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01719 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->2,a5:5->4` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01721 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->2,a5:5->4` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01722 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->2,a5:5->4` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01723 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->2,a5:5->4` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01725 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->2,a5:5->4` | `a1_a4,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01726 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:5->2,a5:5->4` | `a1_a5,a4_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01727 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:4->5,a5:5->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01729 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:4->5,a5:5->2` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01730 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:4->5,a5:5->2` | `a4_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01733 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:4->2,a5:5->5` | `a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01734 | 5 | `a1:2->5,a2:3->1,a3:4->1,a4:4->2,a5:5->5` | `a4_a1,a5_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01737 | 5 | `a1:2->4,a2:2->5,a3:3->1,a4:4->4,a5:5->1` | `a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01738 | 5 | `a1:2->4,a2:2->5,a3:3->1,a4:4->4,a5:5->1` | `a2_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01740 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->4,a5:5->3` | `a1_a5,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01742 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->4,a5:5->3` | `a1_a5,a4_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01743 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->3,a5:5->4` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01744 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->3,a5:5->4` | `a1_a5,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01746 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->3,a5:5->4` | `a1_a5,a4_a3,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01748 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->4` | `a2_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01749 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->4` | `a1_a5,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01750 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->4` | `a2_a5,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01751 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->4` | `a1_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01752 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->4` | `a2_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01753 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->4` | `a1_a5,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01754 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->4` | `a2_a5,a4_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01756 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a2_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01757 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01758 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a2_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01759 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01760 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01761 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a1_a5,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01762 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a2_a5,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01763 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01764 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a2_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01765 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a1_a5,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01766 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a2_a5,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01767 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a1_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01768 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a2_a5,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01769 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a1_a5,a3_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01770 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->3` | `a2_a5,a3_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01772 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->2` | `a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01774 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->2` | `a2_a5,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01775 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->2` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01776 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->2` | `a2_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01777 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->2` | `a1_a5,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01778 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->2` | `a2_a5,a3_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01779 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01781 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01783 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01785 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01787 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01788 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a2_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01789 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01790 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a2_a5,a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01791 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01792 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a2_a5,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01793 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a1_a5,a3_a4,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01794 | 5 | `a1:1->5,a2:2->5,a3:3->4,a4:4->2,a5:5->1` | `a2_a5,a3_a4,a4_a2,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01795 | 5 | `a1:1->5,a2:2->5,a3:3->3,a4:4->2,a5:5->3` | `a1_a5,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01796 | 5 | `a1:1->5,a2:2->5,a3:3->3,a4:4->2,a5:5->3` | `a2_a5,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01797 | 5 | `a1:1->5,a2:2->5,a3:3->3,a4:4->2,a5:5->3` | `a1_a5,a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01798 | 5 | `a1:1->5,a2:2->5,a3:3->3,a4:4->2,a5:5->3` | `a2_a5,a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01803 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01805 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a1_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01807 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01808 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a2_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01809 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a1_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01810 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a2_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01811 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a1_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01812 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a2_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01813 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a1_a5,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01814 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a2_a5,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01815 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a1_a5,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01816 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a2_a5,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01817 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a1_a5,a3_a2,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01818 | 5 | `a1:1->5,a2:2->5,a3:3->2,a4:4->1,a5:5->4` | `a2_a5,a3_a2,a4_a1,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01819 | 5 | `a1:1->5,a2:2->4,a3:3->3,a4:4->3,a5:5->2` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01820 | 5 | `a1:1->5,a2:2->4,a3:3->3,a4:4->3,a5:5->2` | `a1_a5,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01821 | 5 | `a1:1->5,a2:2->4,a3:3->3,a4:4->3,a5:5->2` | `a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01822 | 5 | `a1:1->5,a2:2->4,a3:3->3,a4:4->3,a5:5->2` | `a1_a5,a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m5_01827 | 5 | `a1:1->5,a2:2->4,a3:3->3,a4:4->3,a5:5->2` | `a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01828 | 5 | `a1:1->5,a2:2->4,a3:3->3,a4:4->3,a5:5->2` | `a1_a5,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01829 | 5 | `a1:1->5,a2:2->4,a3:3->3,a4:4->3,a5:5->2` | `a2_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01830 | 5 | `a1:1->5,a2:2->4,a3:3->3,a4:4->3,a5:5->2` | `a1_a5,a2_a4,a3_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01836 | 5 | `a1:1->5,a2:2->4,a3:3->2,a4:4->1,a5:5->3` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m5_01837 | 5 | `a1:1->5,a2:2->4,a3:3->2,a4:4->1,a5:5->3` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m5_01838 | 5 | `a1:1->5,a2:2->4,a3:3->2,a4:4->1,a5:5->3` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01839 | 5 | `a1:1->5,a2:2->4,a3:3->2,a4:4->1,a5:5->3` | `a1_a5,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_01840 | 5 | `a1:1->5,a2:2->4,a3:3->2,a4:4->1,a5:5->3` | `a1_a5,a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_01841 | 5 | `a1:1->5,a2:2->4,a3:3->2,a4:4->1,a5:5->3` | `a1_a5,a2_a4,a3_a2,a4_a1` | 11 | 324 | True | `peck_by_normalized_matching` |
| general_m5_01842 | 5 | `a1:1->5,a2:2->4,a3:3->2,a4:4->1,a5:5->3` | `a1_a5,a2_a4,a3_a2,a4_a1,a5_a3` | 10 | 243 | True | `peck_by_normalized_matching` |
| general_m6_01843 | 6 | `a1:4->6,a2:5->3,a3:5->6,a4:6->1,a5:6->2` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01844 | 6 | `a1:4->6,a2:5->3,a3:5->4,a4:6->1,a5:6->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01845 | 6 | `a1:4->6,a2:5->3,a3:5->4,a4:6->1,a5:6->2` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01846 | 6 | `a1:4->6,a2:5->2,a3:5->3,a4:6->1,a5:6->5` | `a1_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01847 | 6 | `a1:4->6,a2:5->2,a3:5->3,a4:6->1,a5:6->5` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01848 | 6 | `a1:4->6,a2:5->2,a3:5->3,a4:6->1,a5:6->3` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01849 | 6 | `a1:4->6,a2:5->2,a3:5->3,a4:6->1,a5:6->3` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01850 | 6 | `a1:4->5,a2:4->6,a3:5->3,a4:6->1,a5:6->2` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01851 | 6 | `a1:4->5,a2:4->6,a3:5->3,a4:6->1,a5:6->2` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01852 | 6 | `a1:4->3,a2:5->3,a3:5->6,a4:6->1,a5:6->2` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01853 | 6 | `a1:4->3,a2:5->2,a3:5->6,a4:6->1,a5:6->4` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01854 | 6 | `a1:4->3,a2:5->2,a3:5->6,a4:6->1,a5:6->4` | `a3_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01855 | 6 | `a1:4->3,a2:5->2,a3:5->6,a4:6->1,a5:6->4` | `a3_a4,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01856 | 6 | `a1:4->3,a2:5->2,a3:5->6,a4:6->1,a5:6->4` | `a3_a5,a5_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01857 | 6 | `a1:4->3,a2:5->2,a3:5->6,a4:6->1,a5:6->3` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01858 | 6 | `a1:4->3,a2:5->2,a3:5->6,a4:6->1,a5:6->3` | `a3_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01859 | 6 | `a1:4->3,a2:5->2,a3:5->4,a4:6->1,a5:6->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01860 | 6 | `a1:4->3,a2:5->2,a3:5->4,a4:6->1,a5:6->3` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01861 | 6 | `a1:4->3,a2:5->2,a3:5->4,a4:6->1,a5:6->3` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01862 | 6 | `a1:4->3,a2:5->2,a3:5->4,a4:6->1,a5:6->2` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01863 | 6 | `a1:4->3,a2:5->2,a3:5->4,a4:6->1,a5:6->2` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01864 | 6 | `a1:4->3,a2:5->2,a3:5->3,a4:6->1,a5:6->2` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01865 | 6 | `a1:3->6,a2:4->6,a3:5->4,a4:6->1,a5:6->2` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01866 | 6 | `a1:3->6,a2:4->6,a3:5->4,a4:6->1,a5:6->2` | `a1_a5,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01867 | 6 | `a1:3->6,a2:4->6,a3:5->2,a4:6->1,a5:6->5` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01868 | 6 | `a1:3->6,a2:4->6,a3:5->2,a4:6->1,a5:6->5` | `a1_a5,a2_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01869 | 6 | `a1:3->6,a2:4->6,a3:5->2,a4:6->1,a5:6->2` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01870 | 6 | `a1:3->6,a2:4->6,a3:5->2,a4:5->4,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01871 | 6 | `a1:3->6,a2:4->6,a3:5->2,a4:5->4,a5:6->1` | `a2_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01872 | 6 | `a1:3->6,a2:4->6,a3:5->2,a4:5->4,a5:6->1` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01873 | 6 | `a1:3->6,a2:4->6,a3:5->2,a4:5->4,a5:6->1` | `a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01874 | 6 | `a1:3->6,a2:4->6,a3:5->1,a4:5->2,a5:6->5` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01875 | 6 | `a1:3->6,a2:4->6,a3:5->1,a4:5->2,a5:6->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01876 | 6 | `a1:3->6,a2:4->5,a3:5->3,a4:6->1,a5:6->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01877 | 6 | `a1:3->6,a2:4->5,a3:5->3,a4:6->1,a5:6->2` | `a1_a4,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01878 | 6 | `a1:3->6,a2:4->5,a3:5->3,a4:6->1,a5:6->2` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01879 | 6 | `a1:3->6,a2:4->5,a3:5->3,a4:6->1,a5:6->2` | `a1_a4,a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01880 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->5` | `a1_a4,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01881 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->5` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01882 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->5` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01883 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->5` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01884 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->4` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01885 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->4` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01886 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->4` | `a1_a4,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01887 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->4` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01888 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->4` | `a1_a4,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01889 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->4` | `a1_a5,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01890 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->4` | `a1_a4,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01891 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->4` | `a1_a5,a2_a3,a5_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01892 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01893 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01894 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->2` | `a1_a4,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01895 | 6 | `a1:3->6,a2:4->5,a3:5->2,a4:6->1,a5:6->2` | `a1_a5,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01896 | 6 | `a1:3->6,a2:4->5,a3:4->6,a4:5->2,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01897 | 6 | `a1:3->6,a2:4->5,a3:4->6,a4:5->2,a5:6->1` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01898 | 6 | `a1:3->6,a2:4->5,a3:4->6,a4:5->2,a5:6->1` | `a3_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01899 | 6 | `a1:3->6,a2:4->5,a3:4->6,a4:5->2,a5:6->1` | `a2_a4,a3_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01900 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->5` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01901 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->5` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01902 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->5` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01903 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->5` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01904 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->5` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01905 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->5` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01906 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->5` | `a1_a4,a2_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01907 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->5` | `a1_a5,a2_a1,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01908 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01909 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01910 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->2` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01911 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:6->1,a5:6->2` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01912 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->6,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01913 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->6,a5:6->1` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01914 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->6,a5:6->1` | `a4_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01915 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->6,a5:6->1` | `a2_a1,a4_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01916 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->4,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01917 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->4,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01918 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->4,a5:6->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01919 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->4,a5:6->1` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01920 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->4,a5:6->1` | `a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01921 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->4,a5:6->1` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01922 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->4,a5:6->1` | `a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01923 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->4,a5:6->1` | `a1_a5,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01924 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->3,a5:6->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01925 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->3,a5:6->1` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01926 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->3,a5:6->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01927 | 6 | `a1:3->6,a2:4->3,a3:5->2,a4:5->3,a5:6->1` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01928 | 6 | `a1:3->6,a2:4->3,a3:5->1,a4:5->2,a5:6->2` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01929 | 6 | `a1:3->6,a2:4->3,a3:5->1,a4:5->2,a5:6->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01930 | 6 | `a1:3->6,a2:4->3,a3:5->1,a4:5->2,a5:6->2` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01931 | 6 | `a1:3->6,a2:4->3,a3:5->1,a4:5->2,a5:6->2` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01932 | 6 | `a1:3->6,a2:4->3,a3:4->5,a4:5->2,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01933 | 6 | `a1:3->6,a2:4->3,a3:4->5,a4:5->2,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01934 | 6 | `a1:3->6,a2:4->3,a3:4->5,a4:5->2,a5:6->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01935 | 6 | `a1:3->6,a2:4->3,a3:4->5,a4:5->2,a5:6->1` | `a1_a5,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01936 | 6 | `a1:3->6,a2:4->3,a3:4->5,a4:5->2,a5:6->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01937 | 6 | `a1:3->6,a2:4->3,a3:4->5,a4:5->2,a5:6->1` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01938 | 6 | `a1:3->6,a2:4->3,a3:4->5,a4:5->2,a5:6->1` | `a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01939 | 6 | `a1:3->6,a2:4->3,a3:4->5,a4:5->2,a5:6->1` | `a1_a5,a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01940 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:6->1,a5:6->5` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01941 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:6->1,a5:6->5` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01942 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:6->1,a5:6->5` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01943 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:6->1,a5:6->5` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01944 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:5->6,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01945 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:5->6,a5:6->1` | `a4_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01946 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:5->3,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01947 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:5->3,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01948 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:5->3,a5:6->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01949 | 6 | `a1:3->6,a2:4->2,a3:5->2,a4:5->3,a5:6->1` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01950 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->4,a5:6->5` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01951 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->4,a5:6->5` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01952 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->4,a5:6->5` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01953 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->4,a5:6->5` | `a1_a4,a4_a2,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01954 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->2,a5:6->5` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01955 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->2,a5:6->5` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01956 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->2,a5:6->5` | `a1_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01957 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->2,a5:6->5` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01958 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:6->1,a5:6->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01959 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->6,a5:6->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01960 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->6,a5:6->2` | `a4_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01961 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->4,a5:6->2` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01962 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->4,a5:6->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01963 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->4,a5:6->2` | `a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01964 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->4,a5:6->2` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01965 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->4,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01966 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->4,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01967 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->4,a5:6->1` | `a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01968 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->4,a5:6->1` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01969 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->3,a5:6->2` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01970 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->3,a5:6->2` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01971 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->3,a5:6->2` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01972 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->3,a5:6->2` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_01973 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->2,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01974 | 6 | `a1:3->6,a2:4->2,a3:5->1,a4:5->2,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01975 | 6 | `a1:3->5,a2:3->6,a3:4->2,a4:5->2,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01976 | 6 | `a1:3->5,a2:3->6,a3:4->2,a4:5->2,a5:6->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01977 | 6 | `a1:3->5,a2:3->6,a3:4->2,a4:5->2,a5:6->1` | `a2_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01978 | 6 | `a1:3->5,a2:3->6,a3:4->2,a4:5->2,a5:6->1` | `a1_a4,a2_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01979 | 6 | `a1:3->2,a2:4->2,a3:5->1,a4:6->1,a5:6->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_01980 | 6 | `a1:3->2,a2:4->2,a3:5->1,a4:6->1,a5:6->4` | `a5_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01981 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->3,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01982 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->3,a5:6->1` | `a2_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01983 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->3,a5:6->1` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01984 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->3,a5:6->1` | `a2_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01985 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->3,a5:6->1` | `a1_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01986 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->3,a5:6->1` | `a2_a5,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01987 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->3,a5:6->1` | `a1_a5,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01988 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->3,a5:6->1` | `a2_a5,a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01989 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->1,a5:6->5` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01990 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->1,a5:6->5` | `a1_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01991 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->1,a5:6->4` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01992 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->1,a5:6->4` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01993 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->1,a5:6->4` | `a1_a5,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01994 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->1,a5:6->4` | `a1_a5,a3_a4,a5_a3` |  |  | None | `module_count_gt_max` |
| general_m6_01995 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->1,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01996 | 6 | `a1:2->6,a2:3->6,a3:4->5,a4:5->1,a5:6->1` | `a1_a5,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m6_01997 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->2,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_01998 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_01999 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->2,a5:6->1` | `a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02000 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02001 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->5` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_02002 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->5` | `a2_a5` |  |  | None | `module_count_gt_max` |
| general_m6_02003 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->5` | `a1_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02004 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->5` | `a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02005 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->5` | `a1_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02006 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->5` | `a2_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02007 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->5` | `a1_a5,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02008 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->5` | `a2_a5,a3_a2,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02009 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_02010 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->1` | `a2_a5` |  |  | None | `module_count_gt_max` |
| general_m6_02011 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->1` | `a1_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02012 | 6 | `a1:2->6,a2:3->6,a3:4->3,a4:5->1,a5:6->1` | `a2_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02013 | 6 | `a1:2->6,a2:3->6,a3:4->1,a4:5->1,a5:6->5` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_02014 | 6 | `a1:2->6,a2:3->6,a3:4->1,a4:5->1,a5:6->5` | `a1_a5,a5_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02015 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_02016 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_02017 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02018 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02019 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02020 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02021 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02022 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02023 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02024 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02025 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02026 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02027 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02028 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02029 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a2_a4,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02030 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->2,a5:6->1` | `a1_a5,a2_a4,a3_a2,a4_a1` | 11 | 486 | True | `peck_by_normalized_matching` |
| general_m6_02031 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->1,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_02032 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->1,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_02033 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->1,a5:6->1` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02034 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->1,a5:6->1` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02035 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->1,a5:6->1` | `a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02036 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->1,a5:6->1` | `a1_a5,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02037 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->1,a5:6->1` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02038 | 6 | `a1:2->6,a2:3->5,a3:4->3,a4:5->1,a5:6->1` | `a1_a5,a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m6_02039 | 6 | `a1:2->6,a2:3->5,a3:4->1,a4:5->2,a5:6->1` | `none` |  |  | None | `module_count_gt_max` |
| general_m6_02040 | 6 | `a1:2->6,a2:3->5,a3:4->1,a4:5->2,a5:6->1` | `a1_a5` |  |  | None | `module_count_gt_max` |
| general_m6_02041 | 6 | `a1:2->6,a2:3->5,a3:4->1,a4:5->2,a5:6->1` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02042 | 6 | `a1:2->6,a2:3->5,a3:4->1,a4:5->2,a5:6->1` | `a1_a5,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m6_02043 | 6 | `a1:2->6,a2:3->5,a3:4->1,a4:5->2,a5:6->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02044 | 6 | `a1:2->6,a2:3->5,a3:4->1,a4:5->2,a5:6->1` | `a1_a5,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02045 | 6 | `a1:2->6,a2:3->5,a3:4->1,a4:5->2,a5:6->1` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m6_02046 | 6 | `a1:2->6,a2:3->5,a3:4->1,a4:5->2,a5:6->1` | `a1_a5,a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
