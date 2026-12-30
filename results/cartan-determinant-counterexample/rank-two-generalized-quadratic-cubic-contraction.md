# Generalized quadratic-to-cubic contraction benchmark

Date: 2026-07-28

Agent: codex

Status: verified-computationally for the exact benchmark; the arbitrary-field
theorem is proved/agent in the linked note

## Scope

The benchmark is the complete fixed D27/G9 Profile/Route-1 cover: all `1,142`
binary rank-two determinant-minus-one numerical profiles with a one- or
two-arrow direction. It performs no presentation construction and no QPA
calculation.

The control retains the former Claim-47 dimension-two special case. The
production run uses the general two-sided contraction theorem. Both runs use
the quadratic `HH_0` screen and then the unique-arrow theorem before the
cubic screen.

## Commands

Run from the repository root:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-generalized-quadratic-cubic-transversality \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d27-g9-general-cubic-control.json

PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d27-g9-general-cubic-production.json
```

Software:

```text
Python 3.12.11
swiglpk 5.0.13 / GLPK 5.0 exact rational LP
Z3 5.0.0 QF_LIA fallback
```

The field is `GF(2)` only because the benchmark profile census is binary.
The screen being measured is valid over arbitrary fields.

## Exact comparison

| Measurement | Former special case | General theorem |
|---|---:|---:|
| Profile-screen time | 64.881 s | 55.667 s |
| Prescreen calls | 4,000 | 3,430 |
| Prescreen infeasible | 1,762 | 1,512 |
| Solver calls | 2,238 | 1,918 |
| Exact infeasibility audits | 718 | 581 |
| Rational-LP closures | 713 | 577 |
| Z3 fallbacks | 5 | 4 |
| Route-1 survivors | 91 | 82 |

The production outcome partition is:

```text
closed                                      19
overlap-infeasible                          56
rank-two-filtered-rank-split                29
rank-two-quadratic-cubic-transversality     65
rank-two-quadratic-hh0-dimension           370
rank-two-unique-arrow-hh0-propagation      481
uniform-projective-loewy-length             40
survives                                    82
```

Relative to the former special case, the general theorem creates 34 genuine
new early closures. Twenty-five had later numerical closures and nine were
former survivors. It avoids 570 prescreens, 320 solver calls, and 137 exact
audits. Solver wall times vary between processes, so these exact counts are
the primary performance evidence.

The two machine-readable outputs are local under:

```text
data/cartan-determinant-counterexample/
  cartan-route1-benchmark-d27-g9-general-cubic-control.json
  cartan-route1-benchmark-d27-g9-general-cubic-production.json
```

They are intentionally ignored by Git. No hash is required.

The theorem, proof, frontier consequences, cache policy, and finite stress
tests are recorded in
[`2026-07-28-015022-two-sided-cubic-contraction-bound.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-015022-two-sided-cubic-contraction-bound.md).
