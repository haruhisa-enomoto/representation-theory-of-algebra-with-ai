# Existing-profile Fac-minimal shape audit

Date: 2026-07-30T22:28:12+09:00
Agent: Codex
Command: `bash tools/uv-run python experiments/fac-minimal-polynomial/existing_profile_shape_audit.py`
Source: `data/op-invariance/extreme_point_bivariate_profile.json`

This is a derived audit of an existing certified computation; it does not rerun QPA or recompute any module category.

For `a_k` equal to the number of basic normal modules with `k` indecomposable summands, ultra-log-concavity means

```text
(a_k / binom(N,k))^2
  >= (a_(k-1) / binom(N,k-1)) (a_(k+1) / binom(N,k+1)).
```

All 38 side profiles (19 algebras, normal and conormal sides) are log-concave: **true**.
All 38 side profiles are ultra-log-concave: **true**.

The exact scope remains the source scope: right modules over `GF(2)` for the nineteen named fixed algebras.  This is bounded evidence, not a proof for all representation-finite algebras.

| case | side | `N` | coefficient sequence |
|---|---|---:|---|
| A2_linear | normal | 3 | `[1, 3, 2]` |
| A2_linear | conormal | 3 | `[1, 3, 2]` |
| A3_linear | normal | 6 | `[1, 6, 11, 6]` |
| A3_linear | conormal | 6 | `[1, 6, 11, 6]` |
| A3_zigzag | normal | 6 | `[1, 6, 11, 6]` |
| A3_zigzag | conormal | 6 | `[1, 6, 10, 6, 1]` |
| A4_linear | normal | 10 | `[1, 10, 35, 50, 24]` |
| A4_linear | conormal | 10 | `[1, 10, 35, 50, 24]` |
| Auslander_kx3 | normal | 21 | `[1, 21, 149, 382, 161, 23, 1]` |
| Auslander_kx3 | conormal | 21 | `[1, 21, 149, 382, 161, 23, 1]` |
| C3_nakayama_rad2 | normal | 6 | `[1, 6, 12, 8]` |
| C3_nakayama_rad2 | conormal | 6 | `[1, 6, 12, 8]` |
| C3_nakayama_rad3 | normal | 9 | `[1, 9, 27, 27]` |
| C3_nakayama_rad3 | conormal | 9 | `[1, 9, 27, 27]` |
| D4_hereditary | normal | 12 | `[1, 12, 42, 66, 51, 18, 2]` |
| D4_hereditary | conormal | 12 | `[1, 12, 47, 78, 48, 6]` |
| D5_hereditary | normal | 20 | `[1, 20, 124, 364, 579, 518, 252, 58, 4]` |
| D5_hereditary | conormal | 20 | `[1, 20, 141, 452, 706, 482, 112, 6]` |
| bowtie | normal | 11 | `[1, 11, 42, 59, 13]` |
| bowtie | conormal | 11 | `[1, 11, 42, 59, 13]` |
| comm_square | normal | 11 | `[1, 11, 42, 67, 41, 6]` |
| comm_square | conormal | 11 | `[1, 11, 42, 67, 41, 6]` |
| crossing | normal | 13 | `[1, 13, 65, 154, 173, 85, 13]` |
| crossing | conormal | 13 | `[1, 13, 65, 154, 173, 85, 13]` |
| kx2_selfinj | normal | 2 | `[1, 2]` |
| kx2_selfinj | conormal | 2 | `[1, 2]` |
| lollipop_r3 | normal | 7 | `[1, 7, 12]` |
| lollipop_r3 | conormal | 7 | `[1, 7, 9, 3]` |
| loop_two_exits | normal | 11 | `[1, 11, 31, 35, 16, 2]` |
| loop_two_exits | conormal | 11 | `[1, 11, 36, 42, 6]` |
| nak_A4_rad2 | normal | 7 | `[1, 7, 18, 20, 8]` |
| nak_A4_rad2 | conormal | 7 | `[1, 7, 18, 20, 8]` |
| res7_k2 | normal | 6 | `[1, 6, 9]` |
| res7_k2 | conormal | 6 | `[1, 6, 9]` |
| star_tail | normal | 14 | `[1, 14, 66, 150, 183, 120, 38, 4]` |
| star_tail | conormal | 14 | `[1, 14, 71, 172, 204, 102, 12]` |
| string_cycle_beta_delta | normal | 11 | `[1, 11, 37, 41, 6]` |
| string_cycle_beta_delta | conormal | 11 | `[1, 11, 36, 36, 11, 1]` |

The JSON output records every ordinary and cleared-denominator ultra-log-concavity slack exactly.
