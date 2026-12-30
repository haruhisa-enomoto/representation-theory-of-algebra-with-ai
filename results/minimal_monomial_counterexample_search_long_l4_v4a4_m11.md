# Long-Relation Minimal Monomial/String Counterexample Search

This search allows monomial path relations up to length `4` and uses the generalized string/no-band certificate.

## Scope

- Vertices: `1` to `4`
- Arrows: `1` to `4`
- Loops allowed: `True`
- Max parallel arrows per ordered vertex pair: `2`
- Connected underlying quiver: `True`
- Max relation length: `4`
- Lower-bound cap `vertices + arrows <= max_modules`: `True`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Arrow multisets emitted before connected/relation filters: `3257`
- Lower-bound skipped arrow multisets: `0`
- Unique quiver/relation cases before prefilter: `1376`
- String/no-band certified cases scanned by QPA: `647`
- QPA successful cases: `82`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `565`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `None`

## Minimal Counterexamples

| case | indecs | closed | rank polynomial | arrows | relations |
|---|---:|---:|---|---|---|
| long_m3_00522 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` |
| long_m3_00523 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |

## Counts By Indecomposable Number

| indecomposables | Peck | non-Peck | unresolved | total |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 1 |
| 3 | 2 | 0 | 0 | 2 |
| 4 | 2 | 0 | 0 | 2 |
| 5 | 2 | 0 | 0 | 2 |
| 6 | 5 | 0 | 0 | 5 |
| 7 | 7 | 0 | 0 | 7 |
| 8 | 11 | 0 | 0 | 11 |
| 9 | 14 | 0 | 0 | 14 |
| 10 | 20 | 0 | 0 | 20 |
| 11 | 16 | 2 | 0 | 18 |

## All Scanned String/No-Band Cases

| case | v | arrows | relations | indecs | closed | Peck | interest |
|---|---:|---|---|---:|---:|---|---|
| long_m1_00002 | 1 | `a1:1->1` | `a1_a1_a1_a1` | 4 | 5 | True | `peck_by_normalized_matching` |
| long_m1_00003 | 1 | `a1:1->1` | `a1_a1_a1` | 3 | 4 | True | `peck_by_normalized_matching` |
| long_m1_00004 | 1 | `a1:1->1` | `a1_a1` | 2 | 3 | True | `peck_by_normalized_matching` |
| long_m2_00016 | 2 | `a1:2->1` | `none` | 3 | 6 | True | `peck_by_normalized_matching` |
| long_m2_00018 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2_a2` | 9 | 30 | True | `peck_by_exact_strong_sperner` |
| long_m2_00019 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00020 | 2 | `a1:2->1,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00023 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2_a2` | 9 | 30 | True | `peck_by_exact_strong_sperner` |
| long_m2_00024 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00025 | 2 | `a1:1->2,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00027 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2` | 9 | 30 | True | `peck_by_normalized_matching` |
| long_m2_00028 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2,a2_a1_a2_a1` | 8 | 25 | True | `peck_by_normalized_matching` |
| long_m2_00029 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1` | 7 | 20 | True | `peck_by_normalized_matching` |
| long_m2_00030 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1,a2_a1_a2` | 6 | 16 | True | `peck_by_normalized_matching` |
| long_m2_00031 | 2 | `a1:1->2,a2:2->1` | `a1_a2` | 5 | 12 | True | `peck_by_normalized_matching` |
| long_m2_00032 | 2 | `a1:1->2,a2:2->1` | `a1_a2,a2_a1` | 4 | 9 | True | `peck_by_normalized_matching` |
| long_m2_00055 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00056 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00075 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00076 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00087 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00088 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00092 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00094 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00096 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00097 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00101 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00102 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00253 | 3 | `a1:3->1,a2:3->2` | `none` | 6 | 24 | True | `peck_by_exact_strong_sperner` |
| long_m3_00254 | 3 | `a1:2->3,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| long_m3_00255 | 3 | `a1:2->3,a2:3->1` | `a1_a2` | 5 | 18 | True | `peck_by_normalized_matching` |
| long_m3_00256 | 3 | `a1:2->1,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| long_m3_00258 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00259 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00260 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00261 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00263 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00264 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00265 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00266 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00267 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3` | 11 | 100 | True | `peck_by_normalized_matching` |
| long_m3_00268 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1,a3_a1_a3` | 10 | 80 | True | `peck_by_exact_strong_sperner` |
| long_m3_00269 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00270 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1_a2` | 10 | 80 | True | `peck_by_exact_strong_sperner` |
| long_m3_00271 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00272 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00275 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00277 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00278 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00279 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00280 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00282 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00283 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00284 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a2_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00286 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1_a1` | 11 | 90 | True | `peck_by_exact_strong_sperner` |
| long_m3_00287 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00289 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00290 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00291 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00293 | 3 | `a1:2->1,a2:3->1,a3:3->2` | `a3_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00295 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00296 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00297 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3,a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00298 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2` | 11 | 100 | True | `peck_by_exact_strong_sperner` |
| long_m3_00299 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00300 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2,a3_a2_a3` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00301 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00302 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a1_a3_a2` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00303 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00304 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00305 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00306 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00307 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00309 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00310 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00312 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2_a2` | 11 | 90 | True | `peck_by_exact_strong_sperner` |
| long_m3_00313 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00315 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00316 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1,a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00317 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1,a2_a1_a3_a2,a3_a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00318 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00319 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a3_a2_a1_a3` | 11 | 100 | True | `peck_by_normalized_matching` |
| long_m3_00320 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a2_a1_a3` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00321 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a2_a1_a3,a3_a2_a1` | 9 | 64 | True | `peck_by_normalized_matching` |
| long_m3_00322 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00323 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a3_a2_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00324 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1` | 7 | 36 | True | `peck_by_normalized_matching` |
| long_m3_00325 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1,a3_a2` | 6 | 27 | True | `peck_by_normalized_matching` |
| long_m3_00340 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00342 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00343 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00344 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00348 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00350 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00352 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00353 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00360 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00361 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00363 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a2_a4_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00364 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1,a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00387 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00388 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00390 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a4_a2_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00391 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00410 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00411 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a4_a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00412 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00413 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a4_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00414 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a1_a2_a3,a4_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00426 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00427 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00428 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00429 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00435 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00437 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00438 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00440 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00441 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00511 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00512 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00513 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00514 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00515 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00516 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00517 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00518 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00519 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00520 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00521 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00522 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| long_m3_00523 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| long_m3_00525 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00527 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00528 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00529 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00533 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00535 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00537 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00538 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00545 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00547 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00548 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00549 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00553 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00554 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a1_a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00556 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00557 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00558 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00559 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00560 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00561 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00562 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00563 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00564 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00566 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00567 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00569 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a3_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00570 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00574 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00577 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00578 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00580 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00582 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00583 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00584 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00585 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00587 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00589 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00590 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00591 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00593 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00594 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00596 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00597 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00620 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00622 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00623 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00624 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00643 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00644 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00645 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00646 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00647 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00651 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00652 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a2_a3_a4,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00654 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00655 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00657 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a3_a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00658 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00660 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00661 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00662 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00663 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00664 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00665 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00669 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00672 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00673 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00675 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00677 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00678 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00679 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00680 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00682 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00684 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00685 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00686 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00687 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00688 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1,a2_a3_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00690 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00691 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00692 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00694 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00695 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00724 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00725 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a2_a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00727 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00729 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00731 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00745 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00746 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4,a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00747 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00748 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00749 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00751 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00753 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00754 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00755 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00757 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00759 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00760 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00761 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00763 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00764 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00791 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00792 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00793 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00794 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a1_a4_a3_a2,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00795 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00796 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00797 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00798 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00807 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00808 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a4_a3_a2,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00809 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00810 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00811 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00812 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00813 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00814 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00815 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00816 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00817 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00818 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00819 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00820 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00821 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00822 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00823 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00885 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00886 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00888 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00889 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00890 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00891 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00892 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00893 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00894 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00895 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00896 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00897 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00901 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00902 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00903 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00904 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00909 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00911 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00913 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00914 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00918 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00920 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00922 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00923 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00925 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00927 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00928 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00929 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00931 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00932 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00934 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00936 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00937 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00938 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00940 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00941 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00944 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00945 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00946 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00947 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00955 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00957 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00958 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00960 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00961 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_00963 | 4 | `a1:3->4,a2:4->1,a3:4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| long_m4_00964 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| long_m4_00965 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `a3_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| long_m4_00966 | 4 | `a1:3->2,a2:4->1,a3:4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| long_m4_00967 | 4 | `a1:2->4,a2:3->4,a3:4->1` | `a1_a3` | 9 | 96 | True | `peck_by_normalized_matching` |
| long_m4_00968 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| long_m4_00969 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a2_a1_a3` | 9 | 96 | True | `peck_by_normalized_matching` |
| long_m4_00970 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| long_m4_00971 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a2_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| long_m4_00972 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3,a2_a1` | 7 | 54 | True | `peck_by_normalized_matching` |
| long_m4_00973 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| long_m4_00974 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| long_m4_00976 | 4 | `a1:3->3,a2:3->4,a3:4->1,a4:4->2` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_00977 | 4 | `a1:3->3,a2:3->4,a3:4->1,a4:4->2` | `a1_a1,a2_a3,a1_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_00979 | 4 | `a1:3->3,a2:3->4,a3:4->1,a4:4->2` | `a1_a2,a2_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_00980 | 4 | `a1:3->3,a2:3->4,a3:4->1,a4:4->2` | `a1_a2,a2_a3,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_00982 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->4` | `a2_a4,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_00983 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->4` | `a2_a4,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_00984 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->4` | `a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_00985 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->4` | `a2_a3,a4_a4,a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_00987 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a3,a4_a1,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_00988 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a3,a4_a1,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_00989 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a3,a4_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_00990 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a3,a4_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_00991 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_00992 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_00993 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_00995 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->2` | `a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_00998 | 4 | `a1:3->2,a2:3->3,a3:4->1,a4:4->2` | `a2_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_00999 | 4 | `a1:3->2,a2:3->3,a3:4->1,a4:4->2` | `a2_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01000 | 4 | `a1:3->2,a2:3->3,a3:4->1,a4:4->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01003 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01004 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01005 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01006 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01007 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01008 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01009 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01010 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01011 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01012 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01013 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01014 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01015 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01017 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a3,a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01018 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a3,a2_a2,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01019 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01021 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a3,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01022 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a3,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01024 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a4,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01025 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a4,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01026 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01027 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a1_a4,a2_a2,a2_a3_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01029 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a1_a4,a2_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01030 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a1_a4,a2_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01031 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01033 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a2_a3,a3_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01034 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a2_a3,a3_a4,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01036 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a4,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01038 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a4,a4_a3,a2_a1_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01039 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a4,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01040 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a4,a4_a3,a2_a1_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01042 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a4,a2_a1,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01043 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a4,a2_a1,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01044 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01045 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01046 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01047 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01048 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01049 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01050 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a2_a1,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01052 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01053 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01054 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2_a1,a2_a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01055 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01056 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2_a1,a4_a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01057 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1_a4_a2,a4_a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01058 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2_a1,a2_a1_a4_a2,a4_a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01059 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01060 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2,a4_a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01061 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01062 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1_a4,a1_a4_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01063 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01064 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01065 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2_a1,a2_a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01066 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2,a4_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01067 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1_a4,a4_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01068 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a1_a4_a2,a2_a1_a4,a4_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01069 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01070 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a4_a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01071 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01072 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a4_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01073 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1_a3,a4_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01074 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01075 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01076 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01077 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01078 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2,a2_a1_a4` | 11 | 192 | True | `peck_by_normalized_matching` |
| long_m4_01079 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01080 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a4_a2,a2_a1_a3` | 11 | 192 | True | `peck_by_normalized_matching` |
| long_m4_01081 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01082 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01084 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a2_a1,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01085 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a2_a1,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01086 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a2_a1,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01087 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a2_a1,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01088 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a2_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01089 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a2_a1,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01090 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01091 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a2_a1,a4_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01092 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01093 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a4_a1,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01094 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01095 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a4_a1,a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01100 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01103 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01105 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01107 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a2,a2_a1_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01108 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01109 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a2,a2_a1_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01111 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01112 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01114 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a2_a1,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01115 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a2_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01117 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01118 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a2_a1,a3_a2,a3_a3_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| long_m4_01119 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01120 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3,a3_a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01121 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01122 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01123 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01124 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01125 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a3_a3,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01126 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01127 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a2_a1,a3_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| long_m4_01132 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a4,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01134 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a4,a4_a3,a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01135 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a4,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01136 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a4,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01138 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01139 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a4,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01140 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01141 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01142 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01143 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01144 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4,a1_a4_a3,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01145 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01146 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01150 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01151 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01152 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01153 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01154 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a1_a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01156 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01157 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01158 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01159 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01160 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01161 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01162 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01163 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01164 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01165 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01166 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01168 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a4_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01169 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a4_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01170 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a4_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01171 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a4_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01172 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a4_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01173 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a4_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01174 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01175 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01177 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->4` | `a1_a4,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01178 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->4` | `a1_a4,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01179 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01180 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->4` | `a1_a3,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01184 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01185 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01187 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01188 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01189 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01190 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01191 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01192 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01193 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01194 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4,a4_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01195 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01196 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01197 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01198 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01200 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01201 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01202 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01203 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01204 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01205 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01206 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01207 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01209 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01211 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01212 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01214 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a1_a4,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01215 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a1_a4,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01216 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01217 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01219 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a1_a4,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01220 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a1_a4,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01222 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a1_a4,a3_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01223 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a1_a4,a3_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01224 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01225 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a4_a4,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01226 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01228 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01229 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01230 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01231 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| long_m4_01234 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a1_a3,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01235 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a1_a3,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01237 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a1_a3,a2_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01238 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a1_a3,a2_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01239 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01240 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01242 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01243 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01244 | 4 | `a1:2->2,a2:3->1,a3:4->1,a4:4->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01246 | 4 | `a1:2->2,a2:3->1,a3:4->1,a4:4->2` | `a4_a1,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01247 | 4 | `a1:2->2,a2:3->1,a3:4->1,a4:4->2` | `a4_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01248 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01249 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1,a1_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01251 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a2,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01252 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a2,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01253 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01255 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a2,a2_a4,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01256 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a2,a2_a4,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01257 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->3` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01258 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->3` | `a1_a4,a3_a3,a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01260 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->3` | `a1_a4,a4_a3,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01261 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->3` | `a1_a4,a4_a3,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01263 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01264 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01265 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3_a2,a3_a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01266 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01267 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3_a2,a4_a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01268 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2_a4_a3,a4_a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01269 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3_a2,a3_a2_a4_a3,a4_a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01270 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01271 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3,a4_a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01272 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01273 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2_a4,a2_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01274 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3,a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01275 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01276 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3_a2,a3_a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01277 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01278 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01279 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a2_a4_a3,a3_a2_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01280 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01281 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01282 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01283 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01284 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a1_a4_a3,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01285 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01286 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2,a2_a4_a3` | 11 | 192 | True | `peck_by_normalized_matching` |
| long_m4_01287 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01288 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2,a1_a4_a3` | 11 | 192 | True | `peck_by_normalized_matching` |
| long_m4_01289 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01290 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3,a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01291 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01292 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01293 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01295 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a1_a4,a3_a2,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01296 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a1_a4,a3_a2,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01297 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a1_a4,a3_a2,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01298 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a1_a4,a3_a2,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01299 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01300 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a3_a2,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01301 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01302 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01303 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01304 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a2_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01305 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01306 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a2_a4_a1,a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01308 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01309 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01310 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01311 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01312 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01313 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01314 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01315 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2,a2_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01317 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01318 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01319 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01320 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01321 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01322 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01323 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01324 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a4_a1,a3_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01325 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01326 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01327 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01329 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a2_a3,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01331 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a2_a3,a1_a4_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01332 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a2_a3,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01333 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a2_a3,a1_a4_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01335 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a2_a3,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01336 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a2_a3,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01337 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01338 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01339 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01340 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01341 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01342 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01343 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01345 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a2_a3,a4_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01346 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a2_a3,a4_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01348 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a2_a3,a4_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01349 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a2_a3,a4_a2,a3_a3_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| long_m4_01350 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01351 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3,a4_a2` | 11 | 180 | True | `peck_by_normalized_matching` |
| long_m4_01353 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01354 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2_a3,a2_a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01355 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2_a3,a3_a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01356 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2_a3,a2_a3_a1_a4,a3_a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01357 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2_a3,a2_a3_a1_a4,a3_a1_a4_a2,a4_a2_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01358 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m4_01359 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2,a2_a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01360 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2,a4_a2_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01361 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2,a2_a3_a1_a4,a4_a2_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01362 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2,a2_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01363 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01364 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2,a3_a1_a4,a4_a2_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01365 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2,a2_a3_a1,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01366 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4_a2,a2_a3_a1,a3_a1_a4,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01367 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| long_m4_01368 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a4_a2_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01369 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_01370 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m4_01371 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3_a1,a4_a2_a3` | 11 | 192 | True | `peck_by_normalized_matching` |
| long_m4_01372 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01373 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| long_m4_01374 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a3_a1,a4_a2_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| long_m4_01375 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1` | 9 | 108 | True | `peck_by_normalized_matching` |
| long_m4_01376 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 8 | 81 | True | `peck_by_normalized_matching` |
