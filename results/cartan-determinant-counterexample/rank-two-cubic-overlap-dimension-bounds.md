# Rank-two full cubic-overlap benchmark

Date: 2026-07-28

Agent: codex

Status: verified-computationally

## Scope

The benchmark covers every binary determinant-minus-one rank-two profile
with a one- or two-arrow direction in the complete dimension-28 census at
global-dimension bound six. There are exactly `2,626` profiles. This is a
complete natural profile cover, not a sample.

The control retains the preceding generalized contraction theorem and
disables only the full opposite-cubic, outer-wedge, and special `(2,3,2)`
bounds:

```bash
tools/benchmark_cartan_route1_frontier.sh \
  --dimension 28 \
  --pre-cubic-overlap-dimension \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-cubic-overlap-control.json

tools/benchmark_cartan_route1_frontier.sh \
  --dimension 28 \
  --pre-cubic-quartic-contraction \
  --pre-saturated-quartic-hh0 \
  --pre-nonsaturated-quartic-transition \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-cubic-overlap-production.json
```

## Software and conventions

```text
Python 3.12.11
swiglpk 5.0.13 / GLPK 5.0 exact rational LP
Z3 5.0.0 QF_LIA fallback
field GF(2)
right-module Route-1 convention with exact Ext-transpose coupling
rank 2, determinant -1, algebra dimension 28, gldim<=6
```

## Exact comparison

| Measurement | Control | Production |
|---|---:|---:|
| Profile screen | 40.273974 s | 32.116329 s |
| Cubic-overlap closures | 0 | 225 |
| Survivors | 342 | 281 |
| Prescreen calls | 4,725 | 3,813 |
| Prescreen infeasibilities | 1,098 | 894 |
| Solver calls | 3,627 | 2,919 |
| Exact infeasibility audits | 1,302 | 1,035 |
| Rational-LP closures | 1,297 | 1,032 |
| Z3 fallbacks | 5 | 3 |

The 225 early closures replace 42 later generic closures, 43 overlap
infeasibilities, 79 uniform-Loewy closures, and 61 previous survivors. Thus
the new theorem avoids 912 prescreens, 708 solver calls, and 267 exact
audits, and reduces measured profile-screen time by about 20.3%.

The production outcome partition is:

```text
closed                                      147
overlap-infeasible                          307
rank-two-cubic-overlap-dimension            225
rank-two-quadratic-cubic-transversality     312
rank-two-quadratic-hh0-dimension            926
rank-two-unique-arrow-hh0-propagation       102
survives                                    281
uniform-projective-loewy-length             326
```

Solver wall timings can vary with process state; the exact outcome and
call-count changes are the primary comparison evidence. The benchmark
produces no algebra candidate.

The proof, stress-test scope, runner integration, and falsified alternatives
are recorded in
[`2026-07-28-025324-full-dimensional-cubic-overlap-bounds.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-025324-full-dimensional-cubic-overlap-bounds.md).
