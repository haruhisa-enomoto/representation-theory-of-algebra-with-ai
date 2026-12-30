# General Minimal Monomial/String Counterexample Search

This search allows loops and parallel arrows, while still restricting to bounded length-2 monomial relation subsets and string/no-band certified representation-finite cases.

## Scope

- Vertices: `1` to `5`
- Arrows: `1` to `4`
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

- Raw quivers before filters: `28347`
- Unique quiver/relation cases before prefilter: `361`
- String/no-band certified cases scanned by QPA: `192`
- QPA successful cases: `67`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `125`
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
| 10 | 21 | 0 | 0 | 21 |
| 11 | 14 | 2 | 0 | 16 |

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
| general_m4_00152 | 4 | `a1:1->2,a2:1->3,a3:2->4` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00153 | 4 | `a1:1->2,a2:1->3,a3:2->4` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00154 | 4 | `a1:1->2,a2:1->3,a3:4->1` | `a3_a1` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00155 | 4 | `a1:1->2,a2:1->3,a3:4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_00156 | 4 | `a1:1->2,a2:2->3,a3:3->4` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00157 | 4 | `a1:1->2,a2:2->3,a3:3->4` | `a1_a2` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00158 | 4 | `a1:1->2,a2:2->3,a3:3->4` | `a2_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00159 | 4 | `a1:1->2,a2:2->3,a3:3->4` | `a1_a2,a2_a3` | 7 | 54 | True | `peck_by_normalized_matching` |
| general_m4_00160 | 4 | `a1:1->2,a2:2->3,a3:4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_00161 | 4 | `a1:1->2,a2:2->3,a3:4->3` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_00162 | 4 | `a1:1->2,a2:2->3,a3:4->3` | `a1_a2` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_00173 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:2->4` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00175 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00177 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00179 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00181 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:3->4` | `a1_a1,a2_a3,a3_a4` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00185 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00186 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->1` | `a1_a1,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00187 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00189 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->2` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00191 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00193 | 4 | `a1:1->1,a2:1->2,a3:2->3,a4:4->3` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00196 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:3->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00198 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:4->2` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00200 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00202 | 4 | `a1:1->1,a2:1->2,a3:3->1,a4:4->3` | `a1_a1,a3_a2,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00203 | 4 | `a1:1->1,a2:1->2,a3:3->2,a4:3->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00205 | 4 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00207 | 4 | `a1:1->1,a2:1->2,a3:3->2,a4:4->3` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00209 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00211 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:3->4` | `a1_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00213 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2` | `a1_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00215 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:4->2` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00217 | 4 | `a1:1->1,a2:2->1,a3:2->3,a4:4->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00219 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00221 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:3->4` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00223 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->2` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00225 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00227 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3` | `a1_a1,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00229 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3` | `a1_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00231 | 4 | `a1:1->1,a2:2->1,a3:3->2,a4:4->3` | `a1_a1,a3_a2,a4_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00233 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00234 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:2->4` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00236 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00237 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00238 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00239 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a1_a3,a2_a4,a3_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00241 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00243 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:3->4` | `a1_a3,a2_a4,a3_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00245 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1` | `a1_a3,a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00246 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1` | `a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00247 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->1` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00248 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00249 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00250 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->2` | `a3_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00252 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00253 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00255 | 4 | `a1:1->2,a2:1->3,a3:2->1,a4:4->3` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00256 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:2->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00259 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00261 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:3->4` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00263 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00265 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:4->1` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00266 | 4 | `a1:1->2,a2:1->3,a3:2->3,a4:4->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00269 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00270 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:3->4` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00271 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00272 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00273 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00274 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a1_a3,a3_a4,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00276 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00277 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a3_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00278 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->1` | `a1_a3,a3_a4,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00280 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2` | `a1_a3,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00281 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00282 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->2` | `a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00284 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00285 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_00286 | 4 | `a1:1->2,a2:1->3,a3:2->4,a4:4->3` | `a1_a3,a3_a4` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00288 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00289 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->2` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00291 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00292 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a1_a2,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00294 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00295 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a2_a1,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_00296 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a1_a2,a2_a1,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00298 | 4 | `a1:1->2,a2:2->1,a3:3->1,a4:4->3` | `a1_a2,a3_a1,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00299 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00300 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00301 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a2_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00302 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a1_a2,a2_a3,a3_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00304 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a1_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00305 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a2_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_00306 | 4 | `a1:1->2,a2:2->3,a3:3->1,a4:4->1` | `a1_a2,a2_a3,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00308 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m4_00309 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2,a2_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_00310 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2,a3_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_00311 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2,a2_a3,a3_a4` | 9 | 108 | True | `peck_by_normalized_matching` |
| general_m4_00312 | 4 | `a1:1->2,a2:2->3,a3:3->4,a4:4->1` | `a1_a2,a2_a3,a3_a4,a4_a1` | 8 | 81 | True | `peck_by_normalized_matching` |
| general_m5_00313 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:2->5` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_00314 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00315 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_00316 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:3->5` | `a1_a3,a2_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_00317 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00318 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5` | `a1_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00319 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_00320 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:4->5` | `a1_a3,a3_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_00321 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->1` | `a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_00322 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->1` | `a1_a3,a4_a1` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00323 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->1` | `a4_a2` |  |  | None | `module_count_gt_max` |
| general_m5_00324 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->1` | `a1_a3,a4_a2` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00325 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_00326 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->2` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_00327 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->3` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00328 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m5_00329 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00330 | 5 | `a1:1->2,a2:1->3,a3:2->4,a4:5->4` | `a1_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00331 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->1` | `a3_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m5_00332 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->2` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_00333 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->2` | `a3_a2` |  |  | None | `module_count_gt_max` |
| general_m5_00334 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->4` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m5_00335 | 5 | `a1:1->2,a2:1->3,a3:4->1,a4:5->4` | `a3_a1,a4_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00336 | 5 | `a1:1->2,a2:1->3,a3:4->2,a4:4->5` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00337 | 5 | `a1:1->2,a2:1->3,a3:4->2,a4:5->3` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00338 | 5 | `a1:1->2,a2:1->3,a3:4->2,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00339 | 5 | `a1:1->2,a2:1->3,a3:4->2,a4:5->4` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_00340 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00341 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_00342 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a2_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00343 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a1_a2,a2_a3` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_00344 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m5_00345 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a1_a2,a3_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_00346 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a2_a3,a3_a4` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_00347 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:4->5` | `a1_a2,a2_a3,a3_a4` | 9 | 162 | True | `peck_by_normalized_matching` |
| general_m5_00348 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->2` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_00349 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->2` | `a1_a2,a2_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00350 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->3` | `a2_a3` |  |  | None | `module_count_gt_max` |
| general_m5_00351 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->3` | `a1_a2,a2_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00352 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->3` | `a4_a3` |  |  | None | `module_count_gt_max` |
| general_m5_00353 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->3` | `a1_a2,a4_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00354 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00355 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->4` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_00356 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->4` | `a2_a3` | 11 | 288 | True | `peck_by_normalized_matching` |
| general_m5_00357 | 5 | `a1:1->2,a2:2->3,a3:3->4,a4:5->4` | `a1_a2,a2_a3` | 10 | 216 | True | `peck_by_normalized_matching` |
| general_m5_00358 | 5 | `a1:1->2,a2:2->3,a3:4->2,a4:5->3` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_00359 | 5 | `a1:1->2,a2:2->3,a3:4->3,a4:5->4` | `none` |  |  | None | `module_count_gt_max` |
| general_m5_00360 | 5 | `a1:1->2,a2:2->3,a3:4->3,a4:5->4` | `a1_a2` |  |  | None | `module_count_gt_max` |
| general_m5_00361 | 5 | `a1:1->2,a2:2->3,a3:4->3,a4:5->4` | `a1_a2,a4_a3` | 10 | 216 | True | `peck_by_normalized_matching` |
