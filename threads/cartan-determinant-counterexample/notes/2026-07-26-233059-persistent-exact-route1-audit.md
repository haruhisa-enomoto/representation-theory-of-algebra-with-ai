# Persistent exact Route-1 infeasibility audit

Date: 2026-07-26T23:30:59+09:00  
Agent: codex

## Result

Route 1 now uses GLPK as its primary integral-feasibility solver and checks
every closure-producing GLPK infeasibility with one persistent in-process Z3
`QF_LIA` session per lead runner. Interval/gcd contradictions remain exact
short-circuits. Legacy CBC-audited cached artifacts remain valid, while new
schema-v2 artifacts record and validate the exact audit on every numerical
row that needs one.

The maintained solver boundary maps arbitrary source variable names to short
SMT symbols, resets the session between systems, treats `unknown` as an
operational error, and exactly rechecks every returned integral witness in
Python. A solver instance is not shared by concurrent callers.

No new dependency was needed: `z3-solver` was already declared. A pilot also
tested HiGHS, but its extra dependency and dispatch complexity did not improve
the measured policy enough to retain it.

## Fixed-cover benchmark

Command:

```bash
tools/benchmark_cartan_route1_frontier.sh
```

Scope: all `1,142` profiles having a one- or two-arrow direction in the
complete dimension-`27`, `GF(2)`, `gldim<=6` Profile/Route-1 cover.

| Quantity | Terminal-Loewy/CBC checkpoint | Persistent Z3 |
|---|---:|---:|
| Constructed systems | 2,202 | 2,202 |
| Exact prescreen closures | 607 | 607 |
| GLPK calls | 1,595 | 1,595 |
| Infeasibility audits | 894 | 894 |
| Route-1 survivors | 59 | 59 |
| Wall time | 27.460 s | 18.580 s |

Thus the exact-audit change preserved the full outcome partition and reduced
this measured checkpoint by `32.3%`.

## Differential audit

Command:

```bash
tools/benchmark_cartan_route1_frontier.sh --audit-prescreen
```

The audit ran GLPK on all `2,202` systems and Z3 on all `1,501` systems found
infeasible, including the `607` interval/gcd prescreen closures. It retained
the same `59` survivors and raised no status disagreement. The run took
`23.480` seconds with Z3 `5.0.0` in `QF_LIA` mode.

The reusable-code regression completed with `322` tests and `18` subtests
passing. Targeted Ruff checks and `git diff --check` also passed.

Machine-readable current and historical benchmark rows are in
`cartan-route1-benchmark-frontier.json`;
the owner-facing comparison is in
[`cartan-route1-benchmark-frontier.md`](../../../results/cartan-determinant-counterexample/cartan-route1-benchmark-frontier.md).

## Canonical implications

- The autonomous rank-two campaign should use persistent exact Z3 audits for
  new Route-1 work.
- CBC remains a supported legacy/fallback boundary, not the production audit
  path.
- The Profile/Route-1 benchmark frontier advances to the persistent-Z3 row;
  the mathematical survivor set remains unchanged.
