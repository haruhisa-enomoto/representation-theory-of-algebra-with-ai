# Minimal Monomial/String Counterexample Search

This search targets minimal rank-symmetry / Peck counterexamples among representation-finite monomial string algebras in a bounded no-parallel loop-free search space.

## Scope

- Vertices: `2` to `3`
- Arrows: `1` to `4`
- Connected underlying quiver: `True`
- Relations: all subsets of length-2 monomial paths
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Unique quiver/relation cases before prefilter: `118`
- String/no-band certified cases scanned by QPA: `23`
- QPA successful cases: `23`
- Non-Peck cases: `3`
- Unresolved successful cases: `0`
- Failed/timeout certified cases: `0`
- Minimal non-Peck indecomposable count: `11`
- No smaller counterexample certified in this scope: `True`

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
| 7 | 1 | 0 | 0 | 1 |
| 8 | 4 | 0 | 0 | 4 |
| 9 | 2 | 0 | 0 | 2 |
| 11 | 0 | 2 | 0 | 2 |
| 12 | 2 | 0 | 0 | 2 |
| 13 | 1 | 0 | 0 | 1 |
| 15 | 2 | 0 | 0 | 2 |
| 20 | 0 | 1 | 0 | 1 |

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
| minimal_m3_0011 | 3 | `1->2,1->3,2->1` | `a3_a1` | 12 | 120 | True | `peck_by_exact_strong_sperner` |
| minimal_m3_0012 | 3 | `1->2,1->3,2->1` | `a1_a3,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| minimal_m3_0014 | 3 | `1->2,1->3,2->1` | `a1_a3,a3_a2` | 8 | 48 | True | `peck_by_normalized_matching` |
| minimal_m3_0018 | 3 | `1->2,1->3,2->3` | `a1_a3` | 9 | 60 | True | `peck_by_exact_strong_sperner` |
| minimal_m3_0021 | 3 | `1->2,2->1,3->1` | `a2_a1` | 12 | 120 | True | `peck_by_exact_strong_sperner` |
| minimal_m3_0022 | 3 | `1->2,2->1,3->1` | `a1_a2,a2_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| minimal_m3_0024 | 3 | `1->2,2->1,3->1` | `a1_a2,a3_a1` | 8 | 48 | True | `peck_by_normalized_matching` |
| minimal_m3_0028 | 3 | `1->2,2->3,3->1` | `a1_a2` | 9 | 60 | True | `peck_by_normalized_matching` |
| minimal_m3_0029 | 3 | `1->2,2->3,3->1` | `a1_a2,a2_a3` | 7 | 36 | True | `peck_by_normalized_matching` |
| minimal_m3_0030 | 3 | `1->2,2->3,3->1` | `a1_a2,a2_a3,a3_a1` | 6 | 27 | True | `peck_by_normalized_matching` |
| minimal_m3_0062 | 3 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a2,a4_a1` | 11 | 126 | False | `rank_symmetry_failure` |
| minimal_m3_0068 | 3 | `1->2,1->3,2->1,3->1` | `a1_a3,a3_a1,a4_a2` | 20 | 780 | False | `rank_symmetry_failure` |
| minimal_m3_0069 | 3 | `1->2,1->3,2->1,3->1` | `a1_a3,a2_a4,a3_a1,a4_a2` | 11 | 126 | False | `rank_symmetry_failure` |
| minimal_m3_0084 | 3 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a1` | 13 | 200 | True | `peck_by_normalized_matching` |
| minimal_m3_0088 | 3 | `1->2,1->3,2->1,3->2` | `a1_a3,a2_a4,a3_a2` | 15 | 300 | True | `peck_by_normalized_matching` |
| minimal_m3_0099 | 3 | `1->2,1->3,2->1,3->2` | `a2_a4,a3_a1,a4_a3` | 15 | 300 | True | `peck_by_exact_strong_sperner` |
