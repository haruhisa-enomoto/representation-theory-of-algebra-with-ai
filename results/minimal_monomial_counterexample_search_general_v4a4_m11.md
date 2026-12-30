# General Minimal Monomial/String Counterexample Search

This search allows loops and parallel arrows, while still restricting to bounded length-2 monomial relation subsets and string/no-band certified representation-finite cases.

## Scope

- Vertices: `1` to `4`
- Arrows: `1` to `4`
- Loops allowed: `True`
- Max parallel arrows per ordered vertex pair: `2`
- Connected underlying quiver: `True`
- Length-2 paths per quiver cap: `none`
- Relations per case: `all`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Raw quivers before filters: `5247`
- Unique quiver/relation cases before prefilter: `4361`
- String/no-band certified cases scanned by QPA: `143`
- QPA successful cases: `49`
- Non-Peck cases: `2`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `94`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `None`

## Minimal Counterexamples

| case | indecs | closed | rank polynomial | arrows | relations |
|---|---:|---:|---|---|---|
| general_m3_03113 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` |
| general_m3_03115 | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |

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
| general_m2_00013 | 2 | `a1:2->1` | `none` | 3 | 6 | True | `peck_by_normalized_matching` |
| general_m2_00016 | 2 | `a1:2->1,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| general_m2_00151 | 2 | `a1:1->2,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| general_m2_00190 | 2 | `a1:1->2,a2:2->1` | `a1_a2` | 5 | 12 | True | `peck_by_normalized_matching` |
| general_m2_00191 | 2 | `a1:1->2,a2:2->1` | `a1_a2,a2_a1` | 4 | 9 | True | `peck_by_normalized_matching` |
| general_m2_00213 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m3_01683 | 3 | `a1:3->1,a2:3->2` | `none` | 6 | 24 | True | `peck_by_exact_strong_sperner` |
| general_m3_01792 | 3 | `a1:2->3,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| general_m3_01793 | 3 | `a1:2->3,a2:3->1` | `a1_a2` | 5 | 18 | True | `peck_by_normalized_matching` |
| general_m3_01803 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m3_02084 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m3_02087 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_02088 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_02380 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_02426 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m3_02430 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a2_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| general_m3_02538 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_02701 | 3 | `a1:2->1,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| general_m3_02704 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m3_02743 | 3 | `a1:2->1,a2:3->1,a3:3->2` | `a3_a1` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| general_m3_02912 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3` |  |  | None | `module_count_gt_max` |
| general_m3_02915 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_02916 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| general_m3_03101 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_03113 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| general_m3_03115 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| general_m3_03164 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m3_03165 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a2_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| general_m3_03267 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_03268 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m3_03360 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m3_03401 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m3_03408 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m3_03487 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3` | 9 | 60 | True | `peck_by_normalized_matching` |
| general_m3_03488 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1` | 7 | 36 | True | `peck_by_normalized_matching` |
| general_m3_03489 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1,a3_a2` | 6 | 27 | True | `peck_by_normalized_matching` |
| general_m3_03527 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_03531 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_03535 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m3_03595 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_03599 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_03600 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m3_03658 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_03697 | 4 | `a1:3->4,a2:4->1,a3:4->2` | `a1_a2` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_03773 | 4 | `a1:3->3,a2:3->4,a3:4->1,a4:4->2` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| general_m4_03780 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_03781 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `a3_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_03801 | 4 | `a1:3->2,a2:4->1,a3:4->2` | `none` | 10 | 120 | True | `peck_by_exact_strong_sperner` |
| general_m4_03825 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->4` | `a2_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_03837 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_03839 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->3` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_03844 | 4 | `a1:3->2,a2:3->4,a3:4->1,a4:4->2` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_03851 | 4 | `a1:3->2,a2:3->3,a3:4->1,a4:4->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_03856 | 4 | `a1:2->4,a2:3->4,a3:4->1` | `a1_a3` | 9 | 96 | True | `peck_by_normalized_matching` |
| general_m4_03907 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_03920 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_03923 | 4 | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_03948 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a3,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_03949 | 4 | `a1:2->4,a2:3->3,a3:4->1,a4:4->3` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_03962 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a1_a4,a2_a2` |  |  | None | `module_count_gt_max` |
| general_m4_03969 | 4 | `a1:2->4,a2:3->3,a3:3->4,a4:4->1` | `a2_a2,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_03975 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_03976 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_03977 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a2_a1` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_03978 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3,a2_a1` | 7 | 54 | True | `peck_by_normalized_matching` |
| general_m4_03996 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04000 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->4` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04013 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04016 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04017 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04020 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04021 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04024 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a3,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04025 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->3` | `a1_a4,a2_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04033 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04036 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04037 | 4 | `a1:2->4,a2:3->2,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04052 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a1_a4,a2_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04055 | 4 | `a1:2->4,a2:3->2,a3:3->4,a4:4->1` | `a2_a1,a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04065 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04066 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04067 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04068 | 4 | `a1:2->4,a2:3->2,a3:3->3,a4:4->1` | `a1_a4,a2_a1,a3_a3` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_04096 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04100 | 4 | `a1:2->4,a2:3->1,a3:4->3,a4:4->4` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04122 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04126 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04127 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04130 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04134 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a3,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04135 | 4 | `a1:2->4,a2:3->1,a3:4->2,a4:4->3` | `a1_a4,a3_a1,a4_a2` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04137 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `none` | 10 | 120 | True | `peck_by_normalized_matching` |
| general_m4_04138 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `a1_a3` | 8 | 72 | True | `peck_by_normalized_matching` |
| general_m4_04148 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->4` | `a1_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04160 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04161 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->3` | `a1_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04165 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04168 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a3,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04169 | 4 | `a1:2->4,a2:3->1,a3:4->1,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04183 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04187 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04188 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->2` | `a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04192 | 4 | `a1:2->4,a2:3->1,a3:3->4,a4:4->1` | `a3_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04198 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04199 | 4 | `a1:2->4,a2:3->1,a3:3->3,a4:4->1` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04206 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04208 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->4` | `a3_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04211 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04212 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a3_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04213 | 4 | `a1:2->4,a2:3->1,a3:3->2,a4:4->1` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_04223 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04225 | 4 | `a1:2->3,a2:2->4,a3:3->3,a4:4->1` | `a2_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04228 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04229 | 4 | `a1:2->3,a2:2->4,a3:3->1,a4:4->1` | `a1_a3,a2_a4` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04231 | 4 | `a1:2->2,a2:3->1,a3:4->1,a4:4->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04235 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04239 | 4 | `a1:2->2,a2:2->4,a3:3->1,a4:4->1` | `a1_a1,a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04274 | 4 | `a1:1->4,a2:2->4,a3:3->3,a4:4->3` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04300 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04303 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04304 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04307 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04308 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04311 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a1_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04312 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->3` | `a2_a4,a3_a2,a4_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04319 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04321 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->2` | `a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04325 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04329 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04333 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04334 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| general_m4_04337 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a1_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04338 | 4 | `a1:1->4,a2:2->4,a3:3->2,a4:4->1` | `a2_a4,a3_a2,a4_a1` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04344 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04345 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3` |  |  | None | `module_count_gt_max` |
| general_m4_04352 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a3_a3,a4_a2` |  |  | None | `module_count_gt_max` |
| general_m4_04353 | 4 | `a1:1->4,a2:2->3,a3:3->3,a4:4->2` | `a1_a4,a3_a3,a4_a2` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_04357 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4` |  |  | None | `module_count_gt_max` |
| general_m4_04358 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3` | 10 | 144 | True | `peck_by_normalized_matching` |
| general_m4_04359 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a3_a1` | 11 | 180 | True | `peck_by_normalized_matching` |
| general_m4_04360 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1` | 9 | 108 | True | `peck_by_normalized_matching` |
| general_m4_04361 | 4 | `a1:1->4,a2:2->3,a3:3->1,a4:4->2` | `a1_a4,a2_a3,a3_a1,a4_a2` | 8 | 81 | True | `peck_by_normalized_matching` |
