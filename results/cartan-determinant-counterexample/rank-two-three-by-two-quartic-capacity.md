# Rank-two three-by-two quartic-capacity benchmark

Date: 2026-07-28T06:04:40+09:00

Agent: codex

Status: verified-computationally

## Scope

This is the paired Profile/Route-1 measurement of the sharp all-field
three-by-two cubic hyperplane theorem proved in
[`2026-07-28-060440-three-by-two-quartic-capacity.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-060440-three-by-two-quartic-capacity.md).

The comparison fixture is every profile in the complete dimension-28 binary
rank-two census with at least one arrow direction of dimension at most two,
screened for global dimension at most six. It contains 2,626 profiles. The
control retains every preceding production screen and disables only the new
three-by-two capacity bound.

## Commands

Control:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --dimension 28 \
  --pre-opposite-cubic-line-saturation \
  --pre-three-by-two-quartic-capacity \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-three-by-two-quartic-control.json
```

Production:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --dimension 28 \
  --pre-opposite-cubic-line-saturation \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-three-by-two-quartic-production.json
```

The Python environment is the repository `uv` environment. Exact
infeasibility auditing uses `swiglpk 5.0.13 / GLPK 5.0` over the rationals,
followed when necessary by `Z3 5.0.0 QF_LIA`.

## Result

| Quantity | Control | Production | Difference |
|---|---:|---:|---:|
| profile screen | 15.082 s | 13.592 s | -1.490 s |
| survivors | 122 | 107 | -15 |
| prescreen calls | 1,700 | 1,427 | -273 |
| solver calls | 1,305 | 1,098 | -207 |
| exact infeasibility audits | 476 | 389 | -87 |

Production intercepts 50 profiles. Relative to the control outcome partition,
these replace:

```text
17  generic Route-1 closures,
 2  overlap-infeasible outcomes,
16  uniform-projective-Loewy closures,
15  survivors.
```

The exact work reduction is the primary comparison. The timing was collected
while an independent hunt was running in another worktree and is therefore
retained as a load-affected observation rather than a machine-speed claim.

## Historical baseline

At this checkpoint the maintained D29/G6 benchmark remained in its intended
timing range. Its then-current production baseline was:

| Quantity | D29/G6 baseline |
|---|---:|
| profiles | 6,004 |
| census | 18.288 s |
| profile screen | 57.675 s |
| three-by-two capacity closures | 44 |
| survivors | 325 |
| prescreen calls | 7,008 |
| solver calls | 5,441 |
| exact infeasibility audits | 2,082 |

Reproduce it with:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-opposite-cubic-line-saturation \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-three-by-two-quartic-baseline.json
```

The D29 timing was also collected under concurrent load. The complete fixed
profile population and exact outcome/work counts, rather than the wall time,
are the durable historical invariants. The current baseline is recorded in
[`rank-two-opposite-cubic-line-saturation.md`](rank-two-opposite-cubic-line-saturation.md).

## Artifacts

The ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-three-by-two-quartic-control.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-three-by-two-quartic-production.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-three-by-two-quartic-baseline.json
```

The control records `three_by_two_quartic_capacity_mode` as
`disabled-control`; both production artifacts record it as `production`.
