# Exact rational Route-1 infeasibility audit

Date: 2026-07-27T17:21:24+09:00

Agent: codex

Status: verified-computationally on the complete D27/G8 benchmark cover;
solver-policy soundness checked from the exact API contract and regression
tests

## Result

Route 1 now audits a closure-producing GLPK mixed-integer infeasibility by
first solving the continuous relaxation with GLPK's GMP-backed exact rational
simplex. An exact rational infeasibility is already an integer
infeasibility, so it closes the row without invoking Z3. Rationally feasible,
unsupported, or failed exact-LP calls continue to the persistent exact Z3
`QF_LIA` fallback.

The production policy accepts a rational closure only when:

```text
glp_exact return code = 0
and exact primal status = GLP_NOFEAS.
```

The floating simplex is only a basis warm start; its status never closes a
row. Every matrix coefficient and bound is an actual Python integer and must
round-trip exactly through GLPK's binary64 interface. An inexact encoding,
noninteger value, solver exception, nonzero exact return, or any other exact
status falls back to Z3.

Route-1 schema v4 records the method, binding and runtime solver versions,
encoding guard, floating and exact codes and statuses, optional migration
audit, Z3 fallback, and timings for every audited row. The validator
reconciles those rows with the aggregate method counts. Existing schema-v3
Z3 artifacts remain reusable under their original semantics; v1/v2 numerical
closures remain invalidated by the earlier module-side correction.

## Complete D27/G8 comparison

Both runs used the complete fixed cover of 1,142 dimension-27 profiles with a
one- or two-arrow direction at `gldim <= 8`, with `PYTHONHASHSEED=0`.

```bash
/usr/bin/time -f 'external_seconds=%e max_rss_kib=%M' \
  tools/benchmark_cartan_route1_frontier.sh \
  --pre-exact-rational-lp-audit --output CONTROL.json

/usr/bin/time -f 'external_seconds=%e max_rss_kib=%M' \
  tools/benchmark_cartan_route1_frontier.sh --output OPTIMIZED.json
```

| Quantity | Z3-only control | Exact LP then Z3 |
|---|---:|---:|
| External wall | 75.16 s | 42.57 s |
| Profile screening | 65.825 s | 36.663 s |
| Infeasibility audit | 31.082 s | 2.588 s |
| Exact rational calls | 0 | 882 |
| Rational closures | 0 | 876 |
| Z3 fallback calls | 882 | 6 |
| Peak RSS | 88,852 KiB | 79,068 KiB |

All 3,200 prescreen results, 2,143 GLPK calls, 882 audited
infeasibilities, 92 survivors, and the complete outcome partition agree.
The external wall fell by 32.59 seconds (`43.36%`), profile-screen time by
29.162 seconds (`44.30%`), and exact-audit time by 28.495 seconds
(`91.67%`). Exact rational LP discharged `99.32%` of the audit calls.

The optimized 42.57-second fixture is slightly below the nominal 45--90
second band but remains above the approximate 40-second advancement
threshold, so D27/G8 remains the Profile/Route-1 benchmark.

## One-time migration audit

The migration command added `--audit-exact-rational-lp`, which reran Z3 on
all rational closures:

```text
rational calls                       882
rational closures                    876
Z3 confirmations of those closures  876
genuine Z3 fallbacks                   6
disagreements                          0
```

The migration run took 85.52 seconds externally and 72.714 seconds in profile
screening. The rational stage used 5.197 seconds, its 876 Z3 confirmations
32.050 seconds, and the six production fallbacks 0.428 seconds.

Permanent regression tests include all constraint senses, the
rationally-feasible but integer-infeasible system `2x=1`, binary64 boundary
values, noninteger rejection, mocked solver failures, cache tampering, and
random small-system differential checks against Z3.

Machine-readable comparison and frontier records are
`cartan-route1-benchmark-d27-g8-exact-rational-audit-completed.json`
and
`cartan-route1-benchmark-frontier.json`.

## Canonical implications

- Production Route 1 uses exact rational LP before exact integer Z3 for every
  GLPK-infeasible row.
- A rational miss or operational failure is nonclosing and always falls back
  to Z3.
- The mathematical Route-1 survivor set is unchanged.
- D27/G8 remains the current Profile/Route-1 benchmark.
