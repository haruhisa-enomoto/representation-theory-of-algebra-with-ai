# Rank-two saturated quartic HH0 benchmark

Date: 2026-07-28

Agent: codex

Status: verified-computationally

## Scope

The benchmark covers every binary determinant-minus-one rank-two profile
with a one- or two-arrow direction in the complete dimension-28 census at
global-dimension bound six: exactly `2,626` profiles. This is a complete
natural profile cover, not a sample.

The control retains all preceding screens, including Claim 47's full cubic
overlap bounds, and disables only Claim 52:

```bash
tools/benchmark_cartan_route1_frontier.sh \
  --dimension 28 \
  --pre-cubic-quartic-contraction \
  --pre-saturated-quartic-hh0 \
  --pre-nonsaturated-quartic-transition \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-saturated-quartic-control.json

tools/benchmark_cartan_route1_frontier.sh \
  --dimension 28 \
  --pre-cubic-quartic-contraction \
  --pre-saturated-quartic-propagation \
  --pre-nonsaturated-quartic-transition \
  --output data/cartan-determinant-counterexample/cartan-route1-benchmark-d28-g6-saturated-quartic-production.json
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
| Profile screen | 31.199530 s | 30.097835 s |
| Saturated-quartic closures | 0 | 48 |
| Survivors | 281 | 268 |
| Prescreen calls | 3,813 | 3,656 |
| Prescreen infeasibilities | 894 | 854 |
| Solver calls | 2,919 | 2,802 |
| Exact infeasibility audits | 1,035 | 999 |
| Rational-LP closures | 1,032 | 996 |
| Z3 fallbacks | 3 | 3 |

Of the 48 early closures, 39 violate the new universal quartic capacity and
nine force the common fixed trace line. They replace three later generic
closures, twelve overlap infeasibilities, twenty uniform-Loewy closures, and
thirteen previous survivors. Thus the theorem avoids 157 prescreens, 117
solver calls, and 36 exact audits.

The production outcome partition is:

```text
closed                                      144
overlap-infeasible                          295
rank-two-cubic-overlap-dimension            225
rank-two-quadratic-cubic-transversality     312
rank-two-quadratic-hh0-dimension            926
rank-two-saturated-quartic-hh0               48
rank-two-unique-arrow-hh0-propagation       102
survives                                    268
uniform-projective-loewy-length             306
```

Solver wall timings vary with process state; the exact outcome and call-count
changes are the primary comparison evidence. The benchmark produces no
algebra candidate.

The arbitrary-field theorem, proof, finite stress scope, and runner
integration are recorded in
[`2026-07-28-033201-two-by-two-quartic-saturation.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-28-033201-two-by-two-quartic-saturation.md).
