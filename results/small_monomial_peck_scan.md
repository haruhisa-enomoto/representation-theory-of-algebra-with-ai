# Small Monomial Peck Scan

This is a targeted exact scan near the failed section 7.6 candidate and the verified gentle section 6.4 candidate.

The scan treats rank-symmetry, rank-unimodality, and exact Sperner width failures as genuine non-Peck evidence.
Normalized-matching failures are recorded separately because they do not by themselves prove non-Peck.

## Summary

- Total cases attempted: `11`
- Genuine non-Peck candidates found: `0`
- Normality-only failures: `2`

## Cases

| family | relations | status | indecs | closed | rank polynomial | width=max rank | normal | interest |
|---|---|---|---:|---:|---|---|---|---|
| section_7_6_nearby | `alpha_beta` | skip |  |  | `` | = |  | `not_finite_dimensional` |
| section_7_6_nearby | `beta_delta` | ok | 11 | 96 | `[1, 3, 6, 10, 13, 15, 15, 13, 10, 6, 3, 1]` | 15=15 | False | `normality_failure_only` |
| section_7_6_nearby | `alpha_beta,beta_delta` | ok | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | 10=10 | True | `peck_certified` |
| section_7_6_nearby | `delta_beta` | ok | 12 | 120 | `[1, 3, 6, 10, 14, 17, 18, 17, 14, 10, 6, 3, 1]` | 18=18 | False | `normality_failure_only` |
| section_7_6_nearby | `alpha_beta,delta_beta` | ok | 9 | 60 | `[1, 3, 6, 9, 11, 11, 9, 6, 3, 1]` | 11=11 | True | `peck_certified` |
| section_7_6_nearby | `beta_delta,delta_beta` | ok | 8 | 48 | `[1, 3, 6, 9, 10, 9, 6, 3, 1]` | 10=10 | True | `peck_certified` |
| section_7_6_nearby | `alpha_beta,beta_delta,delta_beta` | ok | 7 | 36 | `[1, 3, 6, 8, 8, 6, 3, 1]` | 8=8 | True | `peck_certified` |
| gentle_6_4_nearby_cycle_killed | `beta_delta,delta_beta` | ok | 14 | 400 | `[1, 4, 10, 20, 33, 46, 56, 60, 56, 46, 33, 20, 10, 4, 1]` | 60=60 | True | `peck_certified` |
| gentle_6_4_nearby_cycle_killed | `alpha_beta,beta_delta,delta_beta` | ok | 12 | 240 | `[1, 4, 10, 19, 29, 37, 40, 37, 29, 19, 10, 4, 1]` | 40=40 | True | `peck_certified` |
| gentle_6_4_nearby_cycle_killed | `beta_delta,delta_beta,gamma_delta` | ok | 12 | 240 | `[1, 4, 10, 19, 29, 37, 40, 37, 29, 19, 10, 4, 1]` | 40=40 | True | `peck_certified` |
| gentle_6_4_nearby_cycle_killed | `alpha_beta,beta_delta,delta_beta,gamma_delta` | ok | 10 | 144 | `[1, 4, 10, 18, 25, 28, 25, 18, 10, 4, 1]` | 28=28 | True | `peck_certified` |
