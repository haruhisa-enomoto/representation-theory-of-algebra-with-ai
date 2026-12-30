# Long-Relation Minimal Monomial/String Counterexample Search

This search allows monomial path relations up to length `6` and uses the generalized string/no-band certificate.

## Scope

- Vertices: `1` to `4`
- Arrows: `1` to `7`
- Loops allowed: `True`
- Max parallel arrows per ordered vertex pair: `2`
- Connected underlying quiver: `True`
- Max relation length: `6`
- Lower-bound cap `vertices + arrows <= max_modules`: `True`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Arrow multisets emitted before connected/relation filters: `13145`
- Lower-bound skipped arrow multisets: `11964`
- Unique quiver/relation cases before prefilter: `2260`
- String/no-band certified cases scanned by QPA: `621`
- QPA successful cases: `21`
- Non-Peck cases: `0`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `600`
- Minimal non-Peck indecomposable count: `None`
- No smaller counterexample certified in this scope: `True`
- No counterexample within module cap certified: `True`

## Minimal Counterexamples

None found

## Counts By Indecomposable Number

| indecomposables | Peck | non-Peck | unresolved | total |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 1 |
| 3 | 2 | 0 | 0 | 2 |
| 4 | 2 | 0 | 0 | 2 |
| 5 | 3 | 0 | 0 | 3 |
| 6 | 6 | 0 | 0 | 6 |
| 7 | 7 | 0 | 0 | 7 |

## All Scanned String/No-Band Cases

| case | v | arrows | relations | indecs | closed | Peck | interest |
|---|---:|---|---|---:|---:|---|---|
| long_m1_00002 | 1 | `a1:1->1` | `a1_a1_a1_a1_a1_a1` | 6 | 7 | True | `peck_by_normalized_matching` |
| long_m1_00003 | 1 | `a1:1->1` | `a1_a1_a1_a1_a1` | 5 | 6 | True | `peck_by_normalized_matching` |
| long_m1_00004 | 1 | `a1:1->1` | `a1_a1_a1_a1` | 4 | 5 | True | `peck_by_normalized_matching` |
| long_m1_00005 | 1 | `a1:1->1` | `a1_a1_a1` | 3 | 4 | True | `peck_by_normalized_matching` |
| long_m1_00006 | 1 | `a1:1->1` | `a1_a1` | 2 | 3 | True | `peck_by_normalized_matching` |
| long_m2_00031 | 2 | `a1:2->1` | `none` | 3 | 6 | True | `peck_by_normalized_matching` |
| long_m2_00033 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00034 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00035 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00036 | 2 | `a1:2->1,a2:2->2` | `a2_a1,a2_a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00037 | 2 | `a1:2->1,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00040 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00041 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00042 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00043 | 2 | `a1:1->2,a2:2->2` | `a1_a2,a2_a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00044 | 2 | `a1:1->2,a2:2->2` | `a2_a2` | 7 | 20 | True | `peck_by_exact_strong_sperner` |
| long_m2_00046 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00047 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2_a1_a2,a2_a1_a2_a1_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00048 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00049 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2_a1,a2_a1_a2_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00050 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00051 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1_a2,a2_a1_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00052 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1` | 7 | 20 | True | `peck_by_normalized_matching` |
| long_m2_00053 | 2 | `a1:1->2,a2:2->1` | `a1_a2_a1,a2_a1_a2` | 6 | 16 | True | `peck_by_normalized_matching` |
| long_m2_00054 | 2 | `a1:1->2,a2:2->1` | `a1_a2` | 5 | 12 | True | `peck_by_normalized_matching` |
| long_m2_00055 | 2 | `a1:1->2,a2:2->1` | `a1_a2,a2_a1` | 4 | 9 | True | `peck_by_normalized_matching` |
| long_m2_00122 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00123 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00124 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00125 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a3,a2_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00164 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00165 | 2 | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m2_00182 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00183 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00184 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00185 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a1_a1,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00189 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1_a1_a1,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00191 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1_a1,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00193 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3_a3_a3,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00194 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1_a1,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00196 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00197 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00199 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3_a3,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00200 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00201 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1_a1,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00203 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00204 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00205 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00207 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00208 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00209 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a3_a3_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00210 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a2,a1_a1_a1,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m2_00214 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00215 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00216 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m2_00217 | 2 | `a1:1->1,a2:2->1,a3:2->2` | `a2_a1,a3_a3,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00738 | 3 | `a1:3->1,a2:3->2` | `none` | 6 | 24 | True | `peck_by_exact_strong_sperner` |
| long_m3_00739 | 3 | `a1:2->3,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| long_m3_00740 | 3 | `a1:2->3,a2:3->1` | `a1_a2` | 5 | 18 | True | `peck_by_normalized_matching` |
| long_m3_00741 | 3 | `a1:2->1,a2:3->1` | `none` | 6 | 24 | True | `peck_by_normalized_matching` |
| long_m3_00743 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00744 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00745 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00746 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a3,a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00747 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00748 | 3 | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00750 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00751 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00752 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3_a1_a3,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00753 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00754 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00755 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00756 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00757 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00758 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00759 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00760 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00761 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00762 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00763 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00764 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00765 | 3 | `a1:2->3,a2:3->1,a3:3->2` | `a1_a3,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00768 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00770 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00771 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00772 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00773 | 3 | `a1:2->2,a2:3->1,a3:3->2` | `a3_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00774 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00775 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00777 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00778 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00779 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00780 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00781 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a1,a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00783 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00784 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00785 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00786 | 3 | `a1:2->2,a2:2->3,a3:3->1` | `a1_a2,a2_a3,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00788 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00789 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00790 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00791 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a2,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00792 | 3 | `a1:2->1,a2:3->1,a3:3->3` | `a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00794 | 3 | `a1:2->1,a2:3->1,a3:3->2` | `a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00796 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00797 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00798 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3_a2_a3,a3_a2_a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00799 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00800 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00801 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3_a2,a3_a2_a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00802 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00803 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00804 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2_a3,a3_a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00805 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00806 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00807 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a2_a3_a2,a3_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00808 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00809 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00810 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a1_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00811 | 3 | `a1:1->3,a2:2->3,a3:3->2` | `a2_a3,a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00812 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00813 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a2_a2,a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00814 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00816 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00817 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00818 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00819 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a3_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00821 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00822 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00823 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00824 | 3 | `a1:1->3,a2:2->2,a3:3->2` | `a1_a3,a3_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00826 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00827 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3_a2,a2_a1_a3_a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00828 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3_a2,a2_a1_a3_a2_a1_a3,a3_a2_a1_a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00829 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00830 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3,a3_a2_a1_a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00831 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3,a2_a1_a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00832 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1_a3,a2_a1_a3_a2_a1,a3_a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00833 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00834 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1,a3_a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00835 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1,a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00836 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2_a1,a2_a1_a3_a2,a3_a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00837 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_00838 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a3_a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00839 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00840 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3_a2,a2_a1_a3,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00841 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00842 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00843 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1` | 7 | 36 | True | `peck_by_normalized_matching` |
| long_m3_00844 | 3 | `a1:1->3,a2:2->1,a3:3->2` | `a1_a3,a2_a1,a3_a2` | 6 | 27 | True | `peck_by_normalized_matching` |
| long_m3_00865 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00866 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00867 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00869 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00870 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00871 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00872 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00873 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a1,a2_a4,a4_a3,a1_a2_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00877 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1_a1_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00879 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00881 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4_a4_a4,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00882 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00884 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00885 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00887 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4_a4,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00888 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4_a4,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00889 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00891 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00892 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00893 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00895 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00896 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00897 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a4_a4_a4,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00898 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a4,a4_a3,a1_a1_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_00905 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00906 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00907 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00908 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00910 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a2_a4_a3,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00911 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a2_a4_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00912 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a2_a4_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00913 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->3` | `a1_a2,a2_a3,a4_a4,a1_a1_a1,a2_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_00980 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00981 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00982 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00983 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00985 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a4_a2_a3,a1_a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00986 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a4_a2_a3,a1_a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00987 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a4_a2_a3,a1_a1_a1_a1` |  |  | None | `module_count_gt_max` |
| long_m3_00988 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a2,a2_a4,a4_a1,a1_a1_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01027 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01028 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a4_a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01029 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a1_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01030 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a4_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01031 | 3 | `a1:2->2,a2:2->3,a3:3->1,a4:3->2` | `a1_a1,a2_a4,a4_a2,a1_a2_a3,a4_a1_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01047 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01048 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4_a2_a4,a4_a2_a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01049 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01050 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4_a2,a4_a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01051 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01052 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01053 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01054 | 3 | `a1:2->1,a2:2->3,a3:3->1,a4:3->2` | `a2_a3,a4_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01060 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2_a2_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01062 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01063 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01065 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01066 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01067 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01069 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01070 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01071 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01072 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a1,a4_a3,a2_a2_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01074 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01075 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01076 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01077 | 3 | `a1:2->1,a2:2->2,a3:3->1,a4:3->3` | `a2_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01254 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01255 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01256 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4_a2_a4,a4_a2_a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01257 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01258 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01259 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4_a2,a4_a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01260 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01261 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01262 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2_a4,a4_a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01263 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01264 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01265 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a2_a4_a2,a4_a2_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01266 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01267 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01268 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01269 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01270 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01271 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01272 | 3 | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01274 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01275 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01276 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01278 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01279 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01280 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01281 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01282 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a2_a2,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01286 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2_a2_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01288 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01290 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01291 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01293 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01294 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01296 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01297 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01298 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01300 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01301 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01302 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01304 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01305 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01306 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01307 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a2_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01314 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01315 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01316 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01318 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01319 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01320 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01321 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01322 | 3 | `a1:1->3,a2:2->2,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01326 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01327 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a1_a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01329 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01330 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01331 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3_a1_a3,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01332 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01333 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01334 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01335 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01336 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01337 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01338 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01339 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01340 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01341 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01342 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a2_a2,a3_a1,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01343 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a2_a2,a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01345 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01346 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01347 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01348 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01350 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a3_a1_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01351 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a3_a1_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01352 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a3_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01353 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a4_a2,a2_a2_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01357 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3_a1_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01360 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2_a2_a2,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01361 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3_a1_a3,a2_a2_a2_a2_a2_a2,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01363 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01365 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2_a2,a1_a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01366 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2_a2,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01367 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2_a2,a1_a3_a1_a3_a1_a3,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01368 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01370 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3_a1_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01372 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01373 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01374 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3_a1,a2_a2_a2_a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01376 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01377 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01379 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a1_a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01380 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01381 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a1_a3_a1_a3_a1_a3,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01382 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01383 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01384 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01385 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01387 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01388 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01390 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a3_a1_a3_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01391 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a3_a1_a3_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01392 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01393 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1_a3,a2_a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01395 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01396 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01397 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01399 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01400 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01401 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3_a1_a3,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01402 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01403 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01404 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01405 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01406 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01407 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01408 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01410 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01411 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01412 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01414 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a3_a1_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01415 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a3_a1_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01416 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a3_a1_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01417 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a2_a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01418 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a4_a2,a1_a3_a1,a2_a2_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01420 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01421 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01422 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01423 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01425 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01426 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01427 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01428 | 3 | `a1:1->3,a2:2->2,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01495 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01496 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01497 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01499 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01500 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01501 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01502 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01503 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a3,a3_a4,a4_a2,a1_a4_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01542 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01543 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01544 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01545 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01546 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->2` | `a2_a2,a3_a4,a4_a3,a1_a4_a2,a4_a2_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01550 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01551 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a2_a3_a4,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01553 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01554 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01555 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01556 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01558 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a3_a4_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01559 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a3_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01560 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a3_a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01561 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a2_a2_a2,a3_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01563 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01564 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01565 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4_a1_a4,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01566 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01567 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01568 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01569 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01570 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01571 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01572 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01573 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01574 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01578 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4_a1_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01581 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2_a2_a2,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01582 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4_a1_a4,a2_a2_a2_a2_a2_a2,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01584 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01586 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2_a2,a1_a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01587 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2_a2,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01588 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2_a2,a1_a4_a1_a4_a1_a4,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01589 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01591 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4_a1_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01593 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01594 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2_a2,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01595 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4_a1,a2_a2_a2_a2_a2,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01597 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01598 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01600 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a1_a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01601 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01602 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a1_a4_a1_a4_a1_a4,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01603 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01604 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01605 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01606 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01608 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01609 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01611 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01612 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01613 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01614 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1_a4,a2_a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01616 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01617 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01618 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01620 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01621 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01622 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4_a1_a4,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01623 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01624 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01625 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01626 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01627 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01628 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01629 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01631 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01632 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01633 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01635 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a4_a1_a4,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01636 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a4_a1_a4,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01637 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a4_a1_a4,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01638 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a2_a2_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01639 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a1_a4_a1,a2_a2_a2,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01640 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01641 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a2,a4_a1,a2_a3_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01643 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01644 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01645 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01646 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a1_a4,a2_a3,a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01647 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a2,a3_a4,a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01649 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01650 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01651 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01652 | 3 | `a1:1->3,a2:2->2,a3:2->3,a4:3->1` | `a2_a3,a3_a4,a4_a1,a2_a2_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01786 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01787 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01789 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a2_a1_a3_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01790 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a2_a1_a3_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01791 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01792 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a2_a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01794 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01795 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01796 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01798 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01799 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01800 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01802 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01803 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01804 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01838 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01839 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a3_a2_a1,a4_a4_a4,a2_a1_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01840 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01841 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a2_a1_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01842 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a4_a3,a1_a3_a2,a2_a1_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01844 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01845 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01846 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01848 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01849 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01850 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01851 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01852 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a4_a3,a1_a3_a2,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01854 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01855 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01856 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01858 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01859 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01860 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01861 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01862 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a3_a2,a4_a3,a2_a1_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01864 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01865 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01866 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01867 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01962 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01963 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a2_a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01964 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01965 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01966 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a1_a4_a3_a2,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01967 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01968 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01969 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01970 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_01980 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01981 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a3_a2_a1,a4_a3_a2,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01982 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01983 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a2_a1_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01984 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a4_a4,a1_a4_a3,a2_a1_a4,a3_a2_a1,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01985 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01986 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01987 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01988 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01989 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a4_a4,a1_a4_a3,a4_a3_a2` |  |  | None | `module_count_gt_max` |
| long_m3_01990 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01991 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01992 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_01993 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01994 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a3_a2,a4_a4,a1_a4_a3,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01995 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_01996 | 3 | `a1:1->3,a2:2->1,a3:3->2,a4:3->3` | `a1_a3,a2_a1,a3_a2,a4_a4,a1_a4_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02104 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_02105 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a2_a1,a4_a2,a3_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02107 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02108 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02109 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3_a1_a3,a3_a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02110 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02111 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02112 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3_a1,a3_a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02113 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02114 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02115 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1_a3,a3_a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02116 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02117 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02118 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a2_a1,a4_a2,a1_a3_a1,a3_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02119 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_02120 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a3,a3_a1,a4_a2,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02121 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2` |  |  | None | `module_count_gt_max` |
| long_m3_02122 | 3 | `a1:1->3,a2:2->1,a3:3->1,a4:3->2` | `a1_a4,a3_a1,a4_a2,a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02126 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02127 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4_a1_a4,a4_a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02128 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02129 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4_a1,a4_a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02130 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02131 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1_a4,a4_a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02132 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02133 | 3 | `a1:1->3,a2:2->1,a3:2->3,a4:3->1` | `a2_a1,a3_a4,a1_a4_a1,a4_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02138 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02140 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02142 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4_a4_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02143 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02145 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02146 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02148 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02149 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02150 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02152 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02153 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02154 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02156 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02157 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02158 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a4_a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02159 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a2,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02163 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02165 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02167 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4_a4_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02168 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02170 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02171 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02173 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02174 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02175 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02177 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02178 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02179 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02181 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02182 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02183 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a4_a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02184 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a2,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02186 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02187 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02188 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02190 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02191 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02192 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02193 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02194 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a3_a3,a3_a2_a1,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02196 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02197 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02198 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02199 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a1_a4,a2_a1,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02201 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02202 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02203 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02205 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02206 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02207 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02208 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02209 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a2,a4_a4,a2_a1_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02211 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02212 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02213 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02214 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a2,a4_a4,a3_a3_a3` |  |  | None | `module_count_gt_max` |
| long_m3_02217 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a2_a1_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02218 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02219 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a3_a3,a4_a4,a2_a1_a4,a3_a2_a1` |  |  | None | `module_count_gt_max` |
| long_m3_02220 | 3 | `a1:1->3,a2:2->1,a3:2->2,a4:3->3` | `a2_a1,a3_a3,a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02230 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02232 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02233 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02235 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02236 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02237 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02239 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02240 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02241 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02242 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a1_a3,a2_a4,a3_a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02244 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02245 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02246 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m3_02247 | 3 | `a1:1->2,a2:1->3,a3:2->2,a4:3->3` | `a2_a4,a3_a3,a4_a4_a4` |  |  | None | `module_count_gt_max` |
| long_m4_02249 | 4 | `a1:3->4,a2:4->1,a3:4->2` | `a1_a2` |  |  | None | `module_count_gt_max` |
| long_m4_02250 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `none` |  |  | None | `module_count_gt_max` |
| long_m4_02251 | 4 | `a1:3->2,a2:4->1,a3:4->3` | `a3_a1` |  |  | None | `module_count_gt_max` |
| long_m4_02252 | 4 | `a1:3->2,a2:4->1,a3:4->2` | `none` |  |  | None | `module_count_gt_max` |
| long_m4_02253 | 4 | `a1:2->4,a2:3->4,a3:4->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_02254 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `none` |  |  | None | `module_count_gt_max` |
| long_m4_02255 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a2_a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_02256 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
| long_m4_02257 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a2_a1` |  |  | None | `module_count_gt_max` |
| long_m4_02258 | 4 | `a1:2->4,a2:3->2,a3:4->1` | `a1_a3,a2_a1` | 7 | 54 | True | `peck_by_normalized_matching` |
| long_m4_02259 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `none` |  |  | None | `module_count_gt_max` |
| long_m4_02260 | 4 | `a1:2->4,a2:3->1,a3:4->1` | `a1_a3` |  |  | None | `module_count_gt_max` |
