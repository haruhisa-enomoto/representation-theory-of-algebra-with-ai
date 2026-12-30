# Rank-two injective cubic-to-quartic contraction benchmark

Date: 2026-07-28T04:51:13+09:00

Agent: codex

Status: verified-computationally

## Scope

This is the paired Profile/Route-1 measurement of the arbitrary-field
contraction theorem proved in
[`2026-07-28-045113-injective-cubic-quartic-contraction.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-045113-injective-cubic-quartic-contraction.md).

The comparison fixture is every profile in the complete dimension-28 binary
rank-two census with at least one arrow direction of dimension at most two,
screened for global dimension at most six. It contains 2,626 profiles.

## Commands

Control:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --dimension 28 \
  --pre-cubic-quartic-contraction \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-cubic-quartic-contraction-control.json
```

Production:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --dimension 28 \
  --pre-opposite-cubic-line-quartic \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-cubic-quartic-contraction-production.json
```

The explicit dimension override preserves the archived comparison after the
maintained default advances from D28/G6 to D29/G6. The Python environment is
the repository `uv` environment. Exact infeasibility auditing uses
`swiglpk 5.0.13 / GLPK 5.0` over the rationals, followed when necessary by
`Z3 5.0.0 QF_LIA`.

## Result

| Quantity | Control | Production | Difference |
|---|---:|---:|---:|
| profile screen | 32.582 s | 20.371 s | -12.211 s |
| survivors | 258 | 158 | -100 |
| prescreen calls | 3,551 | 2,374 | -1,177 |
| solver calls | 2,720 | 1,809 | -911 |
| exact infeasibility audits | 975 | 680 | -295 |

Production intercepts 354 profiles. Relative to the control outcome
partition, these replace:

```text
100  survivors,
 93  uniform-projective-Loewy closures,
 80  overlap-infeasible outcomes,
 39  saturated two-by-two closures,
 31  generic Route-1 closures,
 11  nonsaturated two-by-two closures.
```

The exact work reduction is the primary comparison. The measured screen wall
also falls by 37.5 percent on this run.

## New current baseline

The maintained benchmark advances to the smallest harder natural cover:
the corresponding complete D29/G6 fixture. Its first production baseline is:

| Quantity | D29/G6 baseline |
|---|---:|
| profiles | 6,004 |
| census | 18.293 s |
| profile screen | 63.436 s |
| contraction closures | 711 |
| survivors | 353 |
| prescreen calls | 7,752 |
| solver calls | 6,008 |
| exact infeasibility audits | 2,353 |

This first baseline is historical. The complementary opposite-cubic-line
extension and current D29 baseline are recorded in
[`rank-two-opposite-cubic-line-quartic-bound.md`](rank-two-opposite-cubic-line-quartic-bound.md).

## Artifacts

The ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-cubic-quartic-contraction-control.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-cubic-quartic-contraction-production.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-cubic-quartic-baseline.json
```

The control records `cubic_quartic_contraction_mode` as
`disabled-control`; both production artifacts record it as `production`.
