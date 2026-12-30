# Component A Realization Scan

This scans existing bounded search JSON outputs for a full algebra whose trace-top quotient-closed lattice could be the bowtie Component A.

A full algebra realizing Component A as its whole ranked lattice must pass the necessary rank invariant:

- indecomposables: `7`;
- closed sets: `21`;
- rank polynomial: `[1, 2, 3, 5, 4, 3, 2, 1]`.

No lattice-isomorphism check is needed unless a candidate passes this rank-polynomial filter.

## Scope

- Input files scanned: `72`
- Total rows scanned: `261684`
- Computed rows scanned: `3406`
- Unique computed cases scanned: `239`

## Result

- Target rank-polynomial matches: `0`
- Target closed-set-count matches: `0`
- Unique computed cases with `7` indecomposables: `16`

There are no candidates in the scanned outputs. In particular, within these bounded monomial string/no-band computations, Component A has only appeared as a direct factor of the bowtie lattice, not as the whole lattice of a smaller algebra.

## Seven-Indecomposable Rank Polynomials

| rank polynomial | unique cases |
|---|---:|
| `[1, 2, 3, 4, 4, 3, 2, 1]` | 7 |
| `[1, 3, 6, 8, 8, 6, 3, 1]` | 6 |
| `[1, 4, 9, 13, 13, 9, 4, 1]` | 3 |

## Inputs

- `data/bowtie_structural_analysis.json`
- `data/broad_monomial_peck_census.json`
- `data/component_a_length6_cap7_search.json`
- `data/component_a_realization_scan.json`
- `data/exact_strong_sperner_normality_failures.json`
- `data/gentle_6_4_verify.json`
- `data/length2_monomial_string_minimality_theorem.json`
- `data/length3_monomial_string_minimality_theorem.json`
- `data/length4_monomial_string_minimality_theorem.json`
- `data/length5_monomial_string_minimality_theorem.json`
- `data/long_relation_smoke_v1a1_l3.json`
- `data/loop_x2_trace_top.json`
- `data/minimal_monomial_counterexample_search.json`
- `data/minimal_monomial_counterexample_search_general_v3a3_m10.json`
- `data/minimal_monomial_counterexample_search_general_v3a3_m11.json`
- `data/minimal_monomial_counterexample_search_general_v3a4_m10.json`
- `data/minimal_monomial_counterexample_search_general_v3a4_m11.json`
- `data/minimal_monomial_counterexample_search_general_v4a4_m10.json`
- `data/minimal_monomial_counterexample_search_general_v4a4_m11.json`
- `data/minimal_monomial_counterexample_search_general_v4a5_m10.json`
- `data/minimal_monomial_counterexample_search_general_v4a5_m11.json`
- `data/minimal_monomial_counterexample_search_general_v4a6_m10.json`
- `data/minimal_monomial_counterexample_search_general_v4a6_m11.json`
- `data/minimal_monomial_counterexample_search_general_v4a7_m10.json`
- `data/minimal_monomial_counterexample_search_general_v4a7_m11.json`
- `data/minimal_monomial_counterexample_search_general_v4a8_m10.json`
- `data/minimal_monomial_counterexample_search_general_v4a8_m11.json`
- `data/minimal_monomial_counterexample_search_general_v5a10_m11.json`
- `data/minimal_monomial_counterexample_search_general_v5a4_m10.json`
- `data/minimal_monomial_counterexample_search_general_v5a4_m11.json`
- `data/minimal_monomial_counterexample_search_general_v5a5_m10.json`
- `data/minimal_monomial_counterexample_search_general_v5a5_m11.json`
- `data/minimal_monomial_counterexample_search_general_v5a6_m10.json`
- `data/minimal_monomial_counterexample_search_general_v5a6_m11.json`
- `data/minimal_monomial_counterexample_search_general_v5a7_m11.json`
- `data/minimal_monomial_counterexample_search_general_v5a8_m11.json`
- `data/minimal_monomial_counterexample_search_general_v5a9_m11.json`
- `data/minimal_monomial_counterexample_search_general_v6a5_m11.json`
- `data/minimal_monomial_counterexample_search_general_v6a6_m11.json`
- `data/minimal_monomial_counterexample_search_long_l3_v3a4_m11.json`
- `data/minimal_monomial_counterexample_search_long_l3_v4a4_m11.json`
- `data/minimal_monomial_counterexample_search_long_l3_v4a5_m11.json`
- `data/minimal_monomial_counterexample_search_long_l3_v4a6_m11.json`
- `data/minimal_monomial_counterexample_search_long_l3_v4a7_m11.json`
- `data/minimal_monomial_counterexample_search_long_l3_v5a6_m11.json`
- `data/minimal_monomial_counterexample_search_long_l3_v6a5_m11.json`
- `data/minimal_monomial_counterexample_search_long_l4_v3a4_m11.json`
- `data/minimal_monomial_counterexample_search_long_l4_v4a4_m11.json`
- `data/minimal_monomial_counterexample_search_long_l4_v4a5_m11.json`
- `data/minimal_monomial_counterexample_search_long_l4_v4a6_m11.json`
- `data/minimal_monomial_counterexample_search_long_l4_v4a7_m11.json`
- `data/minimal_monomial_counterexample_search_long_l4_v5a6_m11.json`
- `data/minimal_monomial_counterexample_search_long_l4_v6a5_m11.json`
- `data/minimal_monomial_counterexample_search_long_l5_v3a4_m11.json`
- `data/minimal_monomial_counterexample_search_long_l5_v4a4_m11.json`
- `data/minimal_monomial_counterexample_search_long_l5_v4a5_m11.json`
- `data/minimal_monomial_counterexample_search_long_l5_v4a6_m11.json`
- `data/minimal_monomial_counterexample_search_long_l5_v4a7_m11.json`
- `data/minimal_monomial_counterexample_search_long_l5_v5a6_m11.json`
- `data/minimal_monomial_counterexample_search_long_l5_v6a5_m11.json`
- `data/minimal_monomial_counterexample_search_long_l6_v3a4_m11.json`
- `data/minimal_monomial_counterexample_search_long_l6_v4a7_m11.json`
- `data/minimal_monomial_counterexample_search_v4a4.json`
- `data/minimal_monomial_counterexample_search_v4a5_m10.json`
- `data/minimal_monomial_counterexample_search_v4a5_m11.json`
- `data/peck_analysis_baseline.json`
- `data/small_exact_peck_census.json`
- `data/small_monomial_peck_scan.json`
- `data/string_7_6_rank.json`
- `data/string_7_6_rank_beta_delta.json`
- `data/string_7_6_rank_both.json`
- `data/string_7_6_rank_delta_beta.json`
