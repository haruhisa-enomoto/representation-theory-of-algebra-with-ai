# Rank-two tensor saturation-relay benchmark

Date: 2026-07-28T22:36:18+09:00

Agent: codex

Status: verified-computationally

## Scope

This is the paired Profile/Route-1 measurement of the characteristic-free
two-step saturation-relay theorem proved in
[`2026-07-28-223534-tensor-saturation-relay.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-223534-tensor-saturation-relay.md).

The fixture is every profile in the complete dimension-29 binary rank-two
determinant-`-1` census with at least one arrow direction of dimension at
most two, screened for global dimension at most six. It contains 6,004
profiles. The control retains the older Claim-14 saturation-gap screen and
disables only its new two-step relay.

## Commands

Control:

```text
tools/benchmark_cartan_route1_frontier.sh \
  --pre-tensor-saturation-relay \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-tensor-saturation-relay-control.json
```

Production:

```text
tools/benchmark_cartan_route1_frontier.sh \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-tensor-saturation-relay-production.json
```

The repository environment used Python 3.12.11,
`swiglpk 5.0.13 / GLPK 5.0` exact rational LP, and Z3 5.0.0 QF_LIA
fallback. The field is `GF(2)`; the theorem itself is characteristic-free
and runs before presentation construction.

## Result

| Quantity | Control | Production | Difference |
|---|---:|---:|---:|
| profile screen | 43.267 s | 39.183 s | -4.084 s |
| survivors | 208 | 185 | -23 |
| prescreen calls | 3,836 | 3,581 | -255 |
| solver calls | 3,663 | 3,412 | -251 |
| exact infeasibility audits | 1,431 | 1,361 | -70 |

Production intercepts 41 profiles. Relative to the control partition, these
replace six generic closures, twelve uniform-Loewy closures, and 23
survivors.

The exact production partition is:

```text
closed                                      237
rank-two-all-degree-line-child              671
rank-two-all-degree-tensor-saturation-gap    54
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
uniform-projective-loewy-length             216
survives                                    185
```

The exact population and work counts, rather than the load-sensitive wall
time, are the durable comparison invariants.

## Artifacts

The ignored machine-readable outputs are:

```text
data/cartan-determinant-counterexample/
  cartan-route1-benchmark-d29-g6-tensor-saturation-relay-control.json
  cartan-route1-benchmark-d29-g6-tensor-saturation-relay-production.json
```

They respectively record `tensor_saturation_relay_mode` as
`disabled-control` and `production`. Every other theorem mode is production
in both runs.
