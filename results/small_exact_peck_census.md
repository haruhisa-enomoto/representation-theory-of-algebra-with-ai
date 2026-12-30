# Small Exact Peck Census

This census reruns the small monomial/gentle neighborhoods through the config-driven QPA trace-top pipeline.
It treats normalized matching only as a sufficient certificate. When rank symmetry and unimodality survive but normalized matching fails, it runs the exact Sage Greene-Kleitman strong-Sperner check.

## Summary

- Total cases attempted: `11`
- Finite-dimensional cases analyzed: `10`
- Cases certified Peck by normalized matching: `8`
- Cases certified Peck by exact Greene-Kleitman after normality failure: `2`
- Genuine non-Peck or rank/Sperner failures found: `0`
- Unresolved finite cases: `0`

## Cases

| family | relations | status | indecs | closed | rank polynomial | normal | Peck | method | interest |
|---|---|---|---:|---:|---|---|---|---|---|
| section_7_6_nearby | `alpha_beta` | skip |  |  | `` | unknown | unknown | `` | `not_finite_dimensional` |
| section_7_6_nearby | `beta_delta` | ok | 11 | 96 | `[1, 3, 6, 10, 13, 15, 15, 13, 10, 6, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| section_7_6_nearby | `alpha_beta,beta_delta` | ok | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| section_7_6_nearby | `delta_beta` | ok | 12 | 120 | `[1, 3, 6, 10, 14, 17, 18, 17, 14, 10, 6, 3, 1]` | no | yes | `greene_kleitman` | `peck_by_exact_strong_sperner` |
| section_7_6_nearby | `alpha_beta,delta_beta` | ok | 9 | 60 | `[1, 3, 6, 9, 11, 11, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| section_7_6_nearby | `beta_delta,delta_beta` | ok | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| section_7_6_nearby | `alpha_beta,beta_delta,delta_beta` | ok | 7 | 36 | `[1, 3, 6, 8, 8, 6, 3, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| gentle_6_4_nearby_cycle_killed | `beta_delta,delta_beta` | ok | 14 | 400 | `[1, 4, 10, 20, 33, 46, 56, 60, 56, 46, 33, 20, 10, 4, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| gentle_6_4_nearby_cycle_killed | `alpha_beta,beta_delta,delta_beta` | ok | 12 | 240 | `[1, 4, 10, 19, 29, 37, 40, 37, 29, 19, 10, 4, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| gentle_6_4_nearby_cycle_killed | `beta_delta,delta_beta,gamma_delta` | ok | 12 | 240 | `[1, 4, 10, 19, 29, 37, 40, 37, 29, 19, 10, 4, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |
| gentle_6_4_nearby_cycle_killed | `alpha_beta,beta_delta,delta_beta,gamma_delta` | ok | 10 | 144 | `[1, 4, 10, 18, 25, 28, 25, 18, 10, 4, 1]` | yes | yes | `normalized_matching` | `peck_by_normalized_matching` |

## Normality Failures Resolved Exactly

| family | relations | failures | exact Peck method | Peck |
|---|---|---|---|---|
| section_7_6_nearby | `beta_delta` | 6->7 (violation 2), 8->9 (violation 4) | `greene_kleitman` | yes |
| section_7_6_nearby | `delta_beta` | 4->5 (violation 1), 5->6 (violation 3) | `greene_kleitman` | yes |
