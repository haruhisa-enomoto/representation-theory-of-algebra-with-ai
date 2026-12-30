# Long-Relation Minimal Monomial/String Counterexample Search

This search allows monomial path relations up to length `4` and uses the generalized string/no-band certificate.

## Scope

- Vertices: `1` to `3`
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

- Arrow multisets emitted before connected/relation filters: `357`
- Lower-bound skipped arrow multisets: `0`
- Unique quiver/relation cases before prefilter: `962`
- String/no-band certified cases scanned by QPA: `304`
- QPA successful cases: `46`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `258`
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
| 7 | 6 | 0 | 0 | 6 |
| 8 | 6 | 0 | 0 | 6 |
| 9 | 10 | 0 | 0 | 10 |
| 10 | 5 | 0 | 0 | 5 |
| 11 | 5 | 2 | 0 | 7 |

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
