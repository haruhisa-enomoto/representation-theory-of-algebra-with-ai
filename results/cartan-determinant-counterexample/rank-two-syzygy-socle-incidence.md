# Rank-two all-degree syzygy-socle incidence audit

Date: 2026-07-29T18:23:25+09:00

Agent: codex

Status: verified-computationally in the exact scopes below

## Question and conventions

The audit asks whether the characteristic-free syzygy-socle incidence
inequalities of Claim 42 remove profiles that survive the production
rank-two Route-1 screen. The campaign census is over `GF(2)`, with two
simples, determinant `-1`, right-module conventions in the maintained
profile code, and the left side obtained from the opposite profile.

The inequalities themselves use only integer radical-layer data and are
field-independent. The finite census statements below retain their stated
`GF(2)` campaign scope.

## Complete D29/G6 residual

The uncapped dimension-29 census contains exactly `8,266` profiles. Production
Route 1 closes `8,121` and leaves `145`. Enabling the new inequalities on all
`145` survivors closes exactly one:

```text
D29-S043-(4,2)-P757
layers ((4,2),(3,5),(5,3),(3,1),(1,0))
terminal tuple (6,5,5,6)
```

The strengthened coupled system has `148` variables and `1,071` constraints.
Its sole baseline-surviving terminal tuple is infeasible by the maintained
exact Z3 QF_LIA fallback; the rational-LP precursor is feasible and supplies
no closure. Thus the exact residual becomes `144`.

Machine-readable output:

```text
data/cartan-determinant-counterexample/
  rank-two-syzygy-socle-d29-g6.json
```

Reproduce from the repository root:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/audit-syzygy-socle-incidence.py \
  --dimension 29 \
  --global-dimension 6 \
  --output data/cartan-determinant-counterexample/rank-two-syzygy-socle-d29-g6.json
```

Expected invariants are `profile_count=8266`,
`baseline_survivor_count=145`, `new_closure_count=1`, and the profile ID
above.

## Saved D36/G5 subset

The second scope is exactly the `146` Route-1 survivors copied from the
`100,401` dimension-36 profile artifacts processed by the live hunter at the
snapshot time. The complete numerical D36 census has `202,271` profiles, so
this is not a complete D36 frontier statement.

The inequalities close exactly these ten saved rows:

```text
D36-S041-(2,3)-P9522
D36-S041-(2,3)-P9670
D36-S041-(2,3)-P9673
D36-S042-(2,4)-P4020
D36-S042-(2,4)-P4035
D36-S042-(2,4)-P4595
D36-S042-(2,4)-P5358
D36-S042-(2,4)-P5691
D36-S042-(2,4)-P6301
D36-S042-(2,4)-P6440
```

Six final infeasibilities are certified by exact rational GLPK and four by
the exact Z3 QF_LIA fallback. Each row has exactly one surviving terminal
tuple before the new contradiction.

Local input and output:

```text
data/cartan-determinant-counterexample/
  rank-two-syzygy-socle-d36-g5-saved-input.json
  rank-two-syzygy-socle-d36-g5-saved.json
```

Reproduce the saved-subset audit:

```bash
uv run python \
  experiments/cartan-determinant-counterexample/audit-syzygy-socle-incidence.py \
  --input \
  data/cartan-determinant-counterexample/rank-two-syzygy-socle-d36-g5-saved-input.json \
  --global-dimension 5 \
  --output \
  data/cartan-determinant-counterexample/rank-two-syzygy-socle-d36-g5-saved.json
```

Expected invariants are `profile_count=146`,
`baseline_survivor_count=146`, `new_closure_count=10`, and the ten IDs above.

## Production decision and paired benchmark

The natural 6,004-profile D29/G6 one/two-arrow benchmark gives:

| Mode | Route-1 screen | Exact audits | Survivors |
|---|---:|---:|---:|
| production, inequalities disabled | 14.083 s | 265 | 101 |
| eager experimental enablement | 19.099 s | 266 | 100 |

This paired run was under concurrent load, so the exact population and outcome
counts are primary; the wall times diagnose the direction of the overhead.
Eager enablement adds about five seconds to close one profile. The theorem is
therefore available as an opt-in Route-1 experiment but is disabled in the
production hunter. No speedup is claimed.

Benchmark outputs:

```text
data/cartan-determinant-counterexample/
  cartan-route1-d29-g6-syzygy-socle-disabled.json
  cartan-route1-d29-g6-syzygy-socle-enabled.json
```

Commands:

```bash
uv run python -m tools.benchmark_cartan_route1_frontier \
  --output \
  data/cartan-determinant-counterexample/cartan-route1-d29-g6-syzygy-socle-disabled.json

uv run python -m tools.benchmark_cartan_route1_frontier \
  --syzygy-socle-incidence \
  --output \
  data/cartan-determinant-counterexample/cartan-route1-d29-g6-syzygy-socle-enabled.json
```

## Software

```text
Python 3.12.11
swiglpk 5.0.13 / GLPK 5.0 exact rational LP
Z3 5.0.0 QF_LIA fallback
Route-1 schema v13
```

The reusable profile certificate is
`lib/cartan_rank_two/syzygy_socle.py`; the opt-in constraint translation is
tested through the maintained Route-1 API.
