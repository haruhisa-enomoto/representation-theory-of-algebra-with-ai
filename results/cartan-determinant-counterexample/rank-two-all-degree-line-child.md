# Rank-two all-degree line-child benchmark

Date: 2026-07-28T08:58:44+09:00

Agent: codex

Status: verified-computationally

## Scope

This is the paired Profile/Route-1 measurement of the characteristic-free
all-degree line-child theorem proved in
[`2026-07-28-085844-all-degree-line-child-bounds.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-085844-all-degree-line-child-bounds.md).

The fixture is every profile in the complete dimension-29 binary rank-two
census with at least one arrow direction of dimension at most two, screened
for global dimension at most six. It contains 6,004 profiles. The control
keeps every other production screen and disables only the all-degree
line-child stage.

## Commands

Control:

```text
tools/benchmark_cartan_route1_frontier.sh \
  --pre-all-degree-line-child \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-all-degree-line-child-control.json
```

Production:

```text
tools/benchmark_cartan_route1_frontier.sh \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-all-degree-line-child-production.json
```

The repository `uv` environment uses Python 3.12.11,
`swiglpk 5.0.13 / GLPK 5.0` exact rational LP, and Z3 5.0.0 QF_LIA
fallback. The field is `GF(2)`; the theorem screen itself is
characteristic-free and precedes presentation construction.

## Result

| Quantity | Control | Production | Difference |
|---|---:|---:|---:|
| profile screen | 41.137 s | 36.707 s | -4.430 s |
| survivors | 237 | 213 | -24 |
| prescreen calls | 5,179 | 4,832 | -347 |
| solver calls | 4,039 | 3,759 | -280 |
| exact infeasibility audits | 1,580 | 1,488 | -92 |

Production intercepts 671 profiles. Relative to the control partition, these
replace eight generic Route-1 closures, 408 overlap-infeasible outcomes, one
filtered-rank closure, 230 uniform-Loewy closures, and 24 survivors.

The exact production partition is:

```text
closed                                      244
rank-two-all-degree-line-child              671
rank-two-cubic-overlap-dimension             72
rank-two-cubic-quartic-contraction          711
rank-two-filtered-rank-split                 11
rank-two-opposite-cubic-line-quartic         69
rank-two-opposite-cubic-line-saturation     449
rank-two-quadratic-cubic-transversality     868
rank-two-quadratic-hh0-dimension          2,086
rank-two-saturated-quartic-hh0                3
rank-two-three-by-two-quartic-capacity       44
rank-two-unique-arrow-hh0-propagation       328
uniform-projective-loewy-length             235
survives                                    213
```

The exact population and work counts, rather than the load-sensitive wall
time, are the durable comparison invariants.

## Artifacts

The ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-all-degree-line-child-control.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-all-degree-line-child-production.json
```

The control records `all_degree_line_child_mode` as `disabled-control`;
production records it as `production`. Every other theorem mode is
`production` in both runs.
