# Rank-two opposite-cubic-line quartic benchmark

Date: 2026-07-28T05:24:58+09:00

Agent: codex

Status: verified-computationally

## Scope

This is the paired Profile/Route-1 measurement of the all-field
opposite-cubic-line theorem proved in
[`2026-07-28-052458-opposite-cubic-line-quartic-bound.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-052458-opposite-cubic-line-quartic-bound.md).

The comparison fixture is every profile in the complete dimension-28 binary
rank-two census with at least one arrow direction of dimension at most two,
screened for global dimension at most six. It contains 2,626 profiles. The
control retains every preceding production screen and disables only the new
opposite-line bound.

## Commands

Control:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --dimension 28 \
  --pre-opposite-cubic-line-quartic \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-opposite-cubic-line-control.json
```

Production:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --dimension 28 \
  --pre-opposite-cubic-line-saturation \
  --pre-three-by-two-quartic-capacity \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-opposite-cubic-line-production.json
```

The Python environment is the repository `uv` environment. Exact
infeasibility auditing uses `swiglpk 5.0.13 / GLPK 5.0` over the rationals,
followed when necessary by `Z3 5.0.0 QF_LIA`.

## Result

| Quantity | Control | Production | Difference |
|---|---:|---:|---:|
| profile screen | 21.161 s | 14.758 s | -6.404 s |
| survivors | 158 | 122 | -36 |
| prescreen calls | 2,374 | 1,700 | -674 |
| solver calls | 1,809 | 1,305 | -504 |
| exact infeasibility audits | 680 | 476 | -204 |

Production intercepts 154 profiles. Relative to the control outcome
partition, these replace:

```text
 43  generic Route-1 closures,
 23  overlap-infeasible outcomes,
 52  uniform-projective-Loewy closures,
 36  survivors.
```

Exactly 153 interceptions use a two-arrow source. The all-`p` theorem also
intercepts `D28-S011-(2,3)-P192` at its three-arrow source; that profile was
later overlap-infeasible in the control and required no solver work. The
exact work reduction is the primary comparison.

## Historical baseline

At this checkpoint the maintained D29/G6 benchmark remained in its intended
timing range. Its then-current production baseline was:

| Quantity | D29/G6 baseline |
|---|---:|
| profiles | 6,004 |
| census | 18.263 s |
| profile screen | 55.340 s |
| opposite-line closures | 69 |
| survivors | 337 |
| prescreen calls | 7,345 |
| solver calls | 5,694 |
| exact infeasibility audits | 2,219 |

Reproduce it with:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-opposite-cubic-line-saturation \
  --pre-three-by-two-quartic-capacity \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-opposite-cubic-line-baseline.json
```

This baseline was later superseded by the three-by-two and coupled
opposite-line screens; the current baseline is recorded in
[`rank-two-opposite-cubic-line-saturation.md`](rank-two-opposite-cubic-line-saturation.md).

## Artifacts

The ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-opposite-cubic-line-control.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-opposite-cubic-line-production.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-opposite-cubic-line-baseline.json
```

The control records `opposite_cubic_line_quartic_mode` as
`disabled-control`; both production artifacts record it as `production`.
