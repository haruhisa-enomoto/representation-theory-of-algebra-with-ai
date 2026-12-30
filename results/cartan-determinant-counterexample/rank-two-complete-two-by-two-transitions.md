# Rank-two complete two-by-two transition benchmark

Date: 2026-07-28T04:10:42+09:00

Agent: codex

Status: verified-computationally

## Scope

This is the paired Profile/Route-1 measurement of the two extensions proved
in
[`2026-07-28-041042-complete-two-by-two-quartic-transitions.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-041042-complete-two-by-two-quartic-transitions.md):

- quartic caps after a proper cubic child of a transverse two-by-two
  quadratic pair; and
- termination through degree seven after a proper quartic child of the
  saturated cubic pair.

The fixture is every profile in the complete dimension-28 census over
`GF(2)` with at least one arrow direction of dimension at most two, screened
for global dimension at most six. It contains 2,626 profiles.

## Commands

Control:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --dimension 28 \
  --pre-cubic-quartic-contraction \
  --pre-saturated-quartic-propagation \
  --pre-nonsaturated-quartic-transition \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-two-by-two-transitions-control.json
```

Production:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --dimension 28 \
  --pre-cubic-quartic-contraction \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-two-by-two-transitions-production.json
```

The Python environment is the repository `uv` environment. The exact
infeasibility audit uses `swiglpk 5.0.13 / GLPK 5.0` over the rationals,
followed when necessary by `Z3 5.0.0 QF_LIA`.

## Result

| Quantity | Control | Production | Difference |
|---|---:|---:|---:|
| profile screen | 33.345 s | 32.144 s | -1.201 s |
| survivors | 268 | 258 | -10 |
| prescreen calls | 3,656 | 3,551 | -105 |
| solver calls | 2,802 | 2,720 | -82 |
| exact infeasibility audits | 999 | 975 | -24 |

Production intercepts 33 profiles:

```text
22  post-saturation proper-quartic transitions,
11  nonsaturated proper-cubic transitions.
```

Relative to the control outcome partition, these replace:

```text
11  overlap-infeasible outcomes,
11  uniform-projective-Loewy outcomes,
 1  generic Route-1 closure,
10  survivors.
```

The exact work reduction is the stable comparison; the small wall-time
difference is process-sensitive.

## Artifacts

The ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-two-by-two-transitions-control.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-two-by-two-transitions-production.json
```

The control records both new transition modes as `disabled-control`; the
production artifact records both as `production`. All other mathematical
and solver modes agree.
