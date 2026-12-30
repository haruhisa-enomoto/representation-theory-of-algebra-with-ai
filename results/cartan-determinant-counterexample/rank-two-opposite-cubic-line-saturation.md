# Rank-two opposite-cubic-line saturation benchmark

Date: 2026-07-28T06:53:12+09:00

Agent: codex

Status: verified-computationally

## Scope

This is the paired Profile/Route-1 measurement of the all-field
opposite-cubic-line component, total, and equality-saturation theorem proved
in
[`2026-07-28-065312-opposite-cubic-line-saturation.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-065312-opposite-cubic-line-saturation.md).

The fixture is every profile in the complete dimension-29 binary rank-two
census with at least one arrow direction of dimension at most two, screened
for global dimension at most six. It contains 6,004 profiles. The control
retains every preceding and following production screen and disables only
the new coupled opposite-line stage.

## Commands

Control:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-opposite-cubic-line-saturation \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-opposite-line-saturation-control.json
```

Production:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-opposite-line-saturation-production.json
```

The repository `uv` environment uses Python 3.12.11,
`swiglpk 5.0.13 / GLPK 5.0` exact rational LP, and Z3 5.0.0 QF_LIA
fallback. The field is `GF(2)`; the theorem screen itself is
characteristic-free and runs before any presentation construction.

## Result

| Quantity | Control | Production | Difference |
|---|---:|---:|---:|
| profile screen | 58.283 s | 41.867 s | -16.416 s |
| survivors | 325 | 237 | -88 |
| prescreen calls | 7,008 | 5,179 | -1,829 |
| solver calls | 5,441 | 4,039 | -1,402 |
| exact infeasibility audits | 2,082 | 1,580 | -502 |

Production intercepts 449 profiles. Relative to the control outcome
partition, these replace:

```text
 85  generic Route-1 closures,
112  overlap-infeasible outcomes,
  1  filtered-rank closure,
163  uniform-projective-Loewy closures,
 88  survivors.
```

The current exact production partition is:

```text
closed                                      252
overlap-infeasible                          408
rank-two-cubic-overlap-dimension             72
rank-two-cubic-quartic-contraction          711
rank-two-filtered-rank-split                 12
rank-two-opposite-cubic-line-quartic         69
rank-two-opposite-cubic-line-saturation     449
rank-two-quadratic-cubic-transversality     868
rank-two-quadratic-hh0-dimension          2,086
rank-two-saturated-quartic-hh0                3
rank-two-three-by-two-quartic-capacity       44
rank-two-unique-arrow-hh0-propagation       328
uniform-projective-loewy-length             465
survives                                    237
```

The screen remains in the maintained benchmark range, so D29/G6 is retained
rather than advancing the fixture. Timing was collected while an independent
hunt was running in another worktree and is a load-affected observation. The
complete profile population and exact work counts are the durable invariants.

As a secondary exact frontier check, the current D28/G6 production screen
has 2,626 profiles, 17 closures at the new stage, 100 survivors, and
1,361/1,047/375 prescreens, solver calls, and exact audits. Its
load-affected profile-screen time is 12.146 seconds.

## Artifacts

The ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-opposite-line-saturation-control.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d29-g6-opposite-line-saturation-production.json
data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-opposite-line-saturation-production.json
```

The control records `opposite_cubic_line_saturation_mode` as
`disabled-control`; production records it as `production`. The older
opposite-line and three-by-two modes remain `production` in both runs.
