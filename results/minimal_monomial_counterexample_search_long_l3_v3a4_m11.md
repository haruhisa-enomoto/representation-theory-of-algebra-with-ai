# Long-Relation Minimal Monomial/String Counterexample Search

This search allows monomial path relations up to length `3` and uses the generalized string/no-band certificate.

## Scope

- Vertices: `1` to `3`
- Arrows: `1` to `4`
- Loops allowed: `True`
- Max parallel arrows per ordered vertex pair: `2`
- Connected underlying quiver: `True`
- Max relation length: `3`
- Lower-bound cap `vertices + arrows <= max_modules`: `True`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Arrow multisets emitted before connected/relation filters: `357`
- Lower-bound skipped arrow multisets: `0`
- Unique quiver/relation cases before prefilter: `502`
- String/no-band certified cases scanned by QPA: `177`
- QPA successful cases: `38`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `139`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `None`

## Minimal Counterexamples

| case | indecs | closed | rank polynomial | arrows | relations |
|---|---:|---:|---|---|---|
| long_m3_00269 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` |
| long_m3_00270 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |

## Counts By Indecomposable Number

| indecomposables | Peck | non-Peck | unresolved | total |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 1 |
| 3 | 2 | 0 | 0 | 2 |
| 4 | 1 | 0 | 0 | 1 |
| 5 | 2 | 0 | 0 | 2 |
| 6 | 5 | 0 | 0 | 5 |
| 7 | 6 | 0 | 0 | 6 |
| 8 | 5 | 0 | 0 | 5 |
| 9 | 7 | 0 | 0 | 7 |
| 10 | 5 | 0 | 0 | 5 |
| 11 | 2 | 2 | 0 | 4 |

## All Scanned String/No-Band Cases

| case | v | arrows | relations | indecs | closed | Peck | interest |
|---|---:|---|---|---:|---:|---|---|
| long_m1_00002 | 1 | `a1:1->1` | `a1_a1_a1` | 3 | 4 | True | `peck_by_normalized_matching` |
| long_m1_00003 | 1 | `a1:1->1` | `a1_a1` | 2 | 3 | True | `peck_by_normalized_matching` |
| long_m2_00010 | 2 | `a1:2->1` | `none` | 3 | 6 | True | `peck_by_normalized_matching` |
| long_m2_00012 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00013 | 2 | `a1:2->1,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00016 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00017 | 2 | `a1:1->2,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00019 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1` | 7 | 20 | True | `peck_by_normalized_matching` |
| long_m2_00020 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1,a2_a1_a2` | 6 | 16 | True | `peck_by_normalized_matching` |
| long_m2_00021 | 2 | `a1:1->2,a2:2->1` | `a1_a2` | 5 | 12 | True | `peck_by_normalized_matching` |
| long_m2_00022 | 2 | `a1:1->2,a2:2->1` | `a1_a2,a2_a1` | 4 | 9 | True | `peck_by_normalized_matching` |
| long_m2_00032 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00041 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00042 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00050 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00054 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00058 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00108 | 3 | `a1:3->1,a2:3->2` | `none` | 6 | 24 | True | `peck_by_exact_strong_sperner` |
| long_m3_00109 | 3 | `a1:2->3,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| long_m3_00110 | 3 | `a1:2->3,a2:3->1` | `a1_a2` | 5 | 18 | True | `peck_by_normalized_matching` |
| long_m3_00111 | 3 | `a1:2->1,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| long_m3_00113 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00114 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00115 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00117 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00118 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3` | 11 | 100 | True | `peck_by_normalized_matching` |
| long_m3_00119 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1,a3_a1_a3` | 10 | 80 | True | `peck_by_exact_strong_sperner` |
| long_m3_00120 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00121 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1_a2` | 10 | 80 | True | `peck_by_exact_strong_sperner` |
| long_m3_00122 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00123 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00126 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00128 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00129 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00130 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00132 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00133 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a2_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00135 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00137 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00138 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00140 | 3 | `a1:2->1,a2:3->1,a3:3->2` | `a3_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| long_m3_00142 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2` | 11 | 100 | True | `peck_by_exact_strong_sperner` |
| long_m3_00143 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00144 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2,a3_a2_a3` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00145 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00146 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a1_a3_a2` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00147 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00148 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00149 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00150 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00151 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00153 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00155 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00157 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00158 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a2_a1_a3` | 10 | 80 | True | `peck_by_normalized_matching` |
| long_m3_00159 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a2_a1_a3,a3_a2_a1` | 9 | 64 | True | `peck_by_normalized_matching` |
| long_m3_00160 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3` | 9 | 60 | True | `peck_by_normalized_matching` |
| long_m3_00161 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a3_a2_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| long_m3_00162 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1` | 7 | 36 | True | `peck_by_normalized_matching` |
| long_m3_00163 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1,a3_a2` | 6 | 27 | True | `peck_by_normalized_matching` |
| long_m3_00175 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00176 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00180 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00186 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00188 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1,a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00198 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00200 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00209 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00210 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00211 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a4_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00212 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a1_a2_a3,a4_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00222 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00223 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00229 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00231 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00262 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00263 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00264 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00265 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00266 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00267 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00268 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00269 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| long_m3_00270 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| long_m3_00273 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00274 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00278 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00285 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00286 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00289 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00290 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a1_a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00292 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00293 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00294 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00295 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00296 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00297 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00299 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00301 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00305 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00308 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00309 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00311 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00313 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00324 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00325 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00334 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00335 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00336 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00337 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00340 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00341 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a2_a3_a4,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00343 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00345 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00347 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00348 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00349 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00353 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00356 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00357 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00358 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00359 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1,a2_a3_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00361 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00362 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00364 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00377 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00378 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00379 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00380 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00383 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00384 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00387 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00388 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00390 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00395 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00396 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00397 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00398 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00403 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00404 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00405 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00406 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00407 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00408 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00409 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00410 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00411 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00412 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00413 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00414 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00415 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00416 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00452 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00453 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00455 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00456 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00457 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00458 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00459 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00460 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00461 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00465 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00466 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00471 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00475 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00478 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00479 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00481 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00484 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00485 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00487 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00489 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00490 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00491 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00492 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00499 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00501 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
