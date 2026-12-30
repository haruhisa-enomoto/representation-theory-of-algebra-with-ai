# Minimal Monomial/String Counterexample Search

This search targets minimal rank-symmetry / Peck counterexamples among representation-finite monomial string algebras in a bounded no-parallel loop-free search space.

## Scope

- Vertices: `2` to `4`
- Arrows: `1` to `4`
- Connected underlying quiver: `True`
- Relations: all subsets of length-2 monomial paths
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Unique quiver/relation cases before prefilter: `349`
- String/no-band certified cases scanned by QPA: `92`
- QPA successful cases: `42`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `50`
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
| minimal_m4_0120 | 4 | `1->2,1->3,2->4` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| minimal_m4_0121 | 4 | `1->2,1->3,2->4` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| minimal_m4_0123 | 4 | `1->2,1->3,4->1` | `a3_a1` | 9 | 96 | True | `peck_by_normalized_matching` |
| minimal_m4_0125 | 4 | `1->2,1->3,4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| minimal_m4_0126 | 4 | `1->2,2->3,3->4` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| minimal_m4_0127 | 4 | `1->2,2->3,3->4` | `a1_a2` | 8 | 72 | True | `peck_by_normalized_matching` |
| minimal_m4_0128 | 4 | `1->2,2->3,3->4` | `a2_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| minimal_m4_0129 | 4 | `1->2,2->3,3->4` | `a1_a2,a2_a3` | 7 | 54 | True | `peck_by_normalized_matching` |
| minimal_m4_0131 | 4 | `1->2,2->3,4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| minimal_m4_0133 | 4 | `1->2,2->3,4->3` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| minimal_m4_0134 | 4 | `1->2,2->3,4->3` | `a1_a2` | 8 | 72 | True | `peck_by_normalized_matching` |
| minimal_m4_0154 | 4 | `1->2,1->3,2->1,2->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0155 | 4 | `1->2,1->3,2->1,2->4` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0164 | 4 | `1->2,1->3,2->1,3->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0165 | 4 | `1->2,1->3,2->1,3->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0166 | 4 | `1->2,1->3,2->1,3->4` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0167 | 4 | `1->2,1->3,2->1,3->4` | `a1_a3,a2_a4,a3_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0169 | 4 | `1->2,1->3,2->1,3->4` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0171 | 4 | `1->2,1->3,2->1,3->4` | `a1_a3,a2_a4,a3_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0189 | 4 | `1->2,1->3,2->1,4->1` | `a1_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0194 | 4 | `1->2,1->3,2->1,4->1` | `a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0195 | 4 | `1->2,1->3,2->1,4->1` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0211 | 4 | `1->2,1->3,2->1,4->2` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0213 | 4 | `1->2,1->3,2->1,4->2` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0218 | 4 | `1->2,1->3,2->1,4->2` | `a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0226 | 4 | `1->2,1->3,2->1,4->3` | `a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0227 | 4 | `1->2,1->3,2->1,4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0229 | 4 | `1->2,1->3,2->1,4->3` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0233 | 4 | `1->2,1->3,2->3,2->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0239 | 4 | `1->2,1->3,2->3,3->4` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_0241 | 4 | `1->2,1->3,2->3,3->4` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_0247 | 4 | `1->2,1->3,2->3,4->1` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0249 | 4 | `1->2,1->3,2->3,4->1` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0253 | 4 | `1->2,1->3,2->3,4->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0259 | 4 | `1->2,1->3,2->4,3->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0260 | 4 | `1->2,1->3,2->4,3->4` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0265 | 4 | `1->2,1->3,2->4,4->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0266 | 4 | `1->2,1->3,2->4,4->1` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0267 | 4 | `1->2,1->3,2->4,4->1` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0268 | 4 | `1->2,1->3,2->4,4->1` | `a1_a3,a3_a4,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0270 | 4 | `1->2,1->3,2->4,4->1` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0271 | 4 | `1->2,1->3,2->4,4->1` | `a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0272 | 4 | `1->2,1->3,2->4,4->1` | `a1_a3,a3_a4,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0280 | 4 | `1->2,1->3,2->4,4->2` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_0281 | 4 | `1->2,1->3,2->4,4->2` | `a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0283 | 4 | `1->2,1->3,2->4,4->2` | `a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0286 | 4 | `1->2,1->3,2->4,4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0287 | 4 | `1->2,1->3,2->4,4->3` | `a3_a4` |  |  | None | `module_count_gt_max` |
| minimal_m4_0288 | 4 | `1->2,1->3,2->4,4->3` | `a1_a3,a3_a4` | 11 | 180 | True | `peck_by_normalized_matching` |
| minimal_m4_0304 | 4 | `1->2,2->1,3->1,4->2` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0306 | 4 | `1->2,2->1,3->1,4->2` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0314 | 4 | `1->2,2->1,3->1,4->3` | `a2_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0315 | 4 | `1->2,2->1,3->1,4->3` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0317 | 4 | `1->2,2->1,3->1,4->3` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0322 | 4 | `1->2,2->1,3->1,4->3` | `a2_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| minimal_m4_0323 | 4 | `1->2,2->1,3->1,4->3` | `a1_a2,a2_a1,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0325 | 4 | `1->2,2->1,3->1,4->3` | `a1_a2,a3_a1,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0332 | 4 | `1->2,2->3,3->1,4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0333 | 4 | `1->2,2->3,3->1,4->1` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0334 | 4 | `1->2,2->3,3->1,4->1` | `a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0335 | 4 | `1->2,2->3,3->1,4->1` | `a1_a2,a2_a3,a3_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0337 | 4 | `1->2,2->3,3->1,4->1` | `a1_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0338 | 4 | `1->2,2->3,3->1,4->1` | `a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| minimal_m4_0339 | 4 | `1->2,2->3,3->1,4->1` | `a1_a2,a2_a3,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0345 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2` |  |  | None | `module_count_gt_max` |
| minimal_m4_0346 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2,a2_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| minimal_m4_0347 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2,a3_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| minimal_m4_0348 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2,a2_a3,a3_a4` | 9 | 108 | True | `peck_by_normalized_matching` |
| minimal_m4_0349 | 4 | `1->2,2->3,3->4,4->1` | `a1_a2,a2_a3,a3_a4,a4_a1` | 8 | 81 | True | `peck_by_normalized_matching` |
