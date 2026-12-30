# Broad Monomial Peck Census

This is an automated bounded search over small connected loop-free monomial quiver algebras over `GF(2)`.
For each generated case, QPA enumerates indecomposables up to the configured module cap, the trace-top quotient-closed lattice is computed exactly, and Sage Greene-Kleitman is used when normalized matching does not certify Peck.

## Summary

- Cases attempted: `109`
- Finite cases within module cap: `32`
- Representation-finite cases certified by string/no-band criterion: `17`
- Peck cases among finite cases: `30`
- Exact Greene-Kleitman resolutions: `13`
- Normalized-matching failures among finite cases: `13`
- Genuine rank/log-concavity/Sperner/Peck failures found: `2`
- Unresolved finite cases: `0`

## Interest Counts

| interest | count |
|---|---:|
| `not_finite_dimensional` | 38 |
| `timeout` | 24 |
| `peck_by_normalized_matching` | 17 |
| `module_count_gt_max` | 15 |
| `peck_by_exact_strong_sperner` | 13 |
| `rank_symmetry_failure` | 2 |

## Failure Or Unresolved Cases

| case | arrows | relations | status | rep-finite cert | indecs | closed | rank polynomial | normal | Peck | method | interest |
|---|---|---|---|---|---:|---:|---|---|---|---|---|
| broad_m3_0062 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a1,a4_a2` | ok | `string_no_band` | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | yes | no | `rank_or_sperner_obstruction` | `rank_symmetry_failure` |
| broad_m3_0063 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a2,a4_a1` | ok | `string_no_band` | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | yes | no | `rank_or_sperner_obstruction` | `rank_symmetry_failure` |

## All Cases

| case | arrows | relations | status | rep-finite cert | indecs | closed | rank polynomial | normal | Peck | method | interest |
|---|---|---|---|---|---:|---:|---|---|---|---|---|
| broad_m3_0001 | `1->2,1->3` | `none` | ok | `string_no_band` | 6 | 24 | `[1, 3, 5, 6, 5, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0002 | `1->2,2->3` | `none` | ok | `string_no_band` | 6 | 24 | `[1, 3, 5, 6, 5, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0003 | `1->2,2->3` | `a1_a2` | ok | `string_no_band` | 5 | 18 | `[1, 3, 5, 5, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0004 | `1->2,3->2` | `none` | ok | `string_no_band` | 6 | 24 | `[1, 3, 5, 6, 5, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0005 | `1->2,1->3,2->1` | `none` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0006 | `1->2,1->3,2->1` | `a1_a3` | ok | `not_certified` | 11 | 96 | `[1, 3, 6, 10, 13, 15, 15, 13, 10, 6, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0007 | `1->2,1->3,2->1` | `a3_a1` | ok | `string_no_band` | 12 | 120 | `[1, 3, 6, 10, 14, 17, 18, 17, 14, 10, 6, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0008 | `1->2,1->3,2->1` | `a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0009 | `1->2,1->3,2->1` | `a1_a3,a3_a1` | ok | `string_no_band` | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0010 | `1->2,1->3,2->1` | `a1_a3,a3_a2` | ok | `string_no_band` | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0011 | `1->2,1->3,2->1` | `a3_a1,a3_a2` | ok | `not_certified` | 9 | 60 | `[1, 3, 6, 9, 11, 11, 9, 6, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0012 | `1->2,1->3,2->1` | `a1_a3,a3_a1,a3_a2` | ok | `not_certified` | 7 | 36 | `[1, 3, 6, 8, 8, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0013 | `1->2,1->3,2->3` | `none` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0014 | `1->2,1->3,2->3` | `a1_a3` | ok | `string_no_band` | 9 | 60 | `[1, 3, 6, 9, 11, 11, 9, 6, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0015 | `1->2,2->1,3->1` | `none` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0016 | `1->2,2->1,3->1` | `a1_a2` | ok | `not_certified` | 11 | 96 | `[1, 3, 6, 10, 13, 15, 15, 13, 10, 6, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0017 | `1->2,2->1,3->1` | `a2_a1` | ok | `string_no_band` | 12 | 120 | `[1, 3, 6, 10, 14, 17, 18, 17, 14, 10, 6, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0018 | `1->2,2->1,3->1` | `a3_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0019 | `1->2,2->1,3->1` | `a1_a2,a2_a1` | ok | `string_no_band` | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0020 | `1->2,2->1,3->1` | `a1_a2,a3_a1` | ok | `string_no_band` | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0021 | `1->2,2->1,3->1` | `a2_a1,a3_a1` | ok | `not_certified` | 9 | 60 | `[1, 3, 6, 9, 11, 11, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0022 | `1->2,2->1,3->1` | `a1_a2,a2_a1,a3_a1` | ok | `not_certified` | 7 | 36 | `[1, 3, 6, 8, 8, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0023 | `1->2,2->3,3->1` | `none` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0024 | `1->2,2->3,3->1` | `a1_a2` | ok | `string_no_band` | 9 | 60 | `[1, 3, 6, 9, 11, 11, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0025 | `1->2,2->3,3->1` | `a1_a2,a2_a3` | ok | `string_no_band` | 7 | 36 | `[1, 3, 6, 8, 8, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0026 | `1->2,2->3,3->1` | `a1_a2,a2_a3,a3_a1` | ok | `string_no_band` | 6 | 27 | `[1, 3, 6, 7, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0027 | `1->2,1->3,2->1,2->3` | `none` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0028 | `1->2,1->3,2->1,2->3` | `a1_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0029 | `1->2,1->3,2->1,2->3` | `a1_a4` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0030 | `1->2,1->3,2->1,2->3` | `a1_a3,a1_a4` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0031 | `1->2,1->3,2->1,2->3` | `a1_a3,a3_a1` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0032 | `1->2,1->3,2->1,2->3` | `a1_a3,a3_a2` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0033 | `1->2,1->3,2->1,2->3` | `a1_a4,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0034 | `1->2,1->3,2->1,2->3` | `a1_a3,a1_a4,a3_a1` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0035 | `1->2,1->3,2->1,2->3` | `a1_a3,a1_a4,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0036 | `1->2,1->3,2->1,2->3` | `a1_a3,a1_a4,a3_a1,a3_a2` | ok | `not_certified` | 13 | 180 | `[1, 3, 7, 12, 18, 23, 26, 26, 23, 18, 12, 7, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0037 | `1->2,1->3,2->1,3->1` | `none` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0038 | `1->2,1->3,2->1,3->1` | `a1_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0039 | `1->2,1->3,2->1,3->1` | `a3_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0040 | `1->2,1->3,2->1,3->1` | `a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0041 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0042 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0043 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0044 | `1->2,1->3,2->1,3->1` | `a1_a3,a4_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0045 | `1->2,1->3,2->1,3->1` | `a1_a3,a4_a2` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0046 | `1->2,1->3,2->1,3->1` | `a3_a1,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0047 | `1->2,1->3,2->1,3->1` | `a3_a1,a4_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0048 | `1->2,1->3,2->1,3->1` | `a3_a1,a4_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0049 | `1->2,1->3,2->1,3->1` | `a3_a2,a4_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0050 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0051 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0052 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0053 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1,a4_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0054 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1,a4_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0055 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a2,a4_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0056 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a2,a4_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0057 | `1->2,1->3,2->1,3->1` | `a1_a3,a4_a1,a4_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0058 | `1->2,1->3,2->1,3->1` | `a3_a1,a3_a2,a4_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0059 | `1->2,1->3,2->1,3->1` | `a3_a1,a3_a2,a4_a2` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0060 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a1,a3_a2` | ok | `not_certified` | 13 | 192 | `[1, 3, 7, 13, 19, 25, 28, 28, 25, 19, 13, 7, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0061 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a1,a4_a1` | ok | `not_certified` | 13 | 192 | `[1, 3, 7, 13, 19, 25, 28, 28, 25, 19, 13, 7, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0062 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a1,a4_a2` | ok | `string_no_band` | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | yes | no | `rank_or_sperner_obstruction` | `rank_symmetry_failure` |
| broad_m3_0063 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a2,a4_a1` | ok | `string_no_band` | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | yes | no | `rank_or_sperner_obstruction` | `rank_symmetry_failure` |
| broad_m3_0064 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1,a3_a2,a4_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0065 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1,a3_a2,a4_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0066 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1,a4_a1,a4_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0067 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a2,a4_a1,a4_a2` | ok | `not_certified` | 14 | 240 | `[1, 3, 7, 13, 20, 27, 32, 34, 32, 27, 20, 13, 7, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0068 | `1->2,1->3,2->1,3->1` | `a3_a1,a3_a2,a4_a1,a4_a2` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0069 | `1->2,1->3,2->1,3->2` | `none` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0070 | `1->2,1->3,2->1,3->2` | `a1_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0071 | `1->2,1->3,2->1,3->2` | `a2_a4` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0072 | `1->2,1->3,2->1,3->2` | `a3_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0073 | `1->2,1->3,2->1,3->2` | `a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0074 | `1->2,1->3,2->1,3->2` | `a4_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0075 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0076 | `1->2,1->3,2->1,3->2` | `a1_a3,a3_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0077 | `1->2,1->3,2->1,3->2` | `a1_a3,a3_a2` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0078 | `1->2,1->3,2->1,3->2` | `a1_a3,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0079 | `1->2,1->3,2->1,3->2` | `a2_a4,a3_a1` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0080 | `1->2,1->3,2->1,3->2` | `a2_a4,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0081 | `1->2,1->3,2->1,3->2` | `a2_a4,a4_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0082 | `1->2,1->3,2->1,3->2` | `a3_a1,a3_a2` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0083 | `1->2,1->3,2->1,3->2` | `a3_a1,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0084 | `1->2,1->3,2->1,3->2` | `a3_a2,a4_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0085 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a1` | ok | `string_no_band` | 13 | 200 | `[1, 3, 7, 13, 20, 26, 30, 30, 26, 20, 13, 7, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0086 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0087 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a4_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0088 | `1->2,1->3,2->1,3->2` | `a1_a3,a3_a1,a3_a2` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0089 | `1->2,1->3,2->1,3->2` | `a1_a3,a3_a1,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0090 | `1->2,1->3,2->1,3->2` | `a1_a3,a3_a2,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0091 | `1->2,1->3,2->1,3->2` | `a2_a4,a3_a1,a3_a2` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0092 | `1->2,1->3,2->1,3->2` | `a2_a4,a3_a1,a4_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0093 | `1->2,1->3,2->1,3->2` | `a2_a4,a3_a2,a4_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0094 | `1->2,1->3,2->1,3->2` | `a3_a1,a3_a2,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0095 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a1,a3_a2` | ok | `not_certified` | 11 | 120 | `[1, 3, 7, 12, 17, 20, 20, 17, 12, 7, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0096 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a1,a4_a3` | ok | `not_certified` | 11 | 120 | `[1, 3, 7, 12, 17, 20, 20, 17, 12, 7, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0097 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a2,a4_a3` | ok | `not_certified` | 12 | 150 | `[1, 3, 7, 12, 18, 22, 24, 22, 18, 12, 7, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| broad_m3_0098 | `1->2,1->3,2->1,3->2` | `a1_a3,a3_a1,a3_a2,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0099 | `1->2,1->3,2->1,3->2` | `a2_a4,a3_a1,a3_a2,a4_a3` | ok | `not_certified` | 12 | 150 | `[1, 3, 7, 12, 18, 22, 24, 22, 18, 12, 7, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| broad_m3_0100 | `1->2,1->3,2->3,3->2` | `none` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0101 | `1->2,1->3,2->3,3->2` | `a1_a3` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0102 | `1->2,1->3,2->3,3->2` | `a3_a4` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0103 | `1->2,1->3,2->3,3->2` | `a1_a3,a2_a4` | skip | `` |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| broad_m3_0104 | `1->2,1->3,2->3,3->2` | `a1_a3,a3_a4` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0105 | `1->2,1->3,2->3,3->2` | `a1_a3,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0106 | `1->2,1->3,2->3,3->2` | `a3_a4,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0107 | `1->2,1->3,2->3,3->2` | `a1_a3,a2_a4,a3_a4` | skip | `` |  |  | `` | unknown | unknown | `` | `module_count_gt_max` |
| broad_m3_0108 | `1->2,1->3,2->3,3->2` | `a1_a3,a3_a4,a4_a3` | timeout | `` |  |  | `` | unknown | unknown | `` | `timeout` |
| broad_m3_0109 | `1->2,1->3,2->3,3->2` | `a1_a3,a2_a4,a3_a4,a4_a3` | ok | `not_certified` | 13 | 180 | `[1, 3, 7, 12, 18, 23, 26, 26, 23, 18, 12, 7, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
