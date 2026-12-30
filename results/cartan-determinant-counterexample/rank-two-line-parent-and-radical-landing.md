# D29/G6 line-parent and radical-landing comparison

Date: 2026-07-29T00:02:15+09:00

Agent: codex

Status: verified-computationally

## Question and scope

This compares two new characteristic-free profile restrictions on the
complete Profile/Route-1 fixture:

```text
field label                         GF(2)
rank                               2
Cartan determinant                -1
algebra dimension                 29
global-dimension bound             6
profile condition                  at least one arrow direction <=2
profiles                        6,004
```

The population is a complete natural cover, not a sample. The comparison
asks how Claim 54's source-oriented line-parent two-step cap and Claim 43's
arrow-family radical-landing inequalities change the exact Route-1
residual.

## Conventions and encoding

Profiles use source-indexed quotient-dual radical-layer dimensions.
Strict-kernel right-module certificates enrich Route-1 left systems, and
left-module certificates enrich Route-1 right systems. On each fixed module
side, one binary selector enforces both the filtered `kappa` condition and
the radical-landing condition for the same absent cross summand.

The line-parent certificate distinguishes one-step violation coordinates
from source-oriented two-step parent coordinates. Its exact `uv` statement
describes a full universal overlap space, not an actual radical layer.

## Implementation

- Program: `tools/benchmark_cartan_route1_frontier.py`
- Maintained libraries: `lib/cartan_rank_two/commutators.py`,
  `lib/cartan_rank_two/unique_arrow.py`, and
  `lib/cartan_campaign/route1.py`
- Route-1 schema: `cartan-campaign-route1-v7`
- Python: `3.12.11`
- Exact rational backend: `swiglpk 5.0.13`, GLPK `5.0`
- Integer audit/fallback: `z3-solver 5.0.0.0`
- Nondeterminism: none

Commands from the repository root:

```text
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-line-parent-radical-landing-production.json

PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-line-parent-two-step \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-pre-line-parent-two-step.json

PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-radical-landing \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-pre-radical-landing.json
```

## Output

The three machine-readable artifacts are the paths named in the commands
above. They are local under ignored `data/`; this manifest records their
decisive invariants. No hash is needed for these small deterministic
summaries.

| Mode | Survivors | Prescreens | Solver calls | Exact audits |
|---|---:|---:|---:|---:|
| two-step disabled, radical landing enabled | 180 | 3,577 | 3,404 | 1,402 |
| two-step enabled, radical landing disabled | 155 | 2,901 | 2,751 | 1,095 |
| both enabled | 150 | 2,897 | 2,743 | 1,129 |

The production outcome partition is:

```text
closed                                      191
rank-two-all-degree-line-child              843
rank-two-all-degree-tensor-saturation-gap     1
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
uniform-projective-loewy-length             178
survives                                    150
```

The independent production hunt was active during all three runs. Their
screen times (`34.259`, `38.342`, and `32.968` seconds in command order)
are therefore load-affected diagnostics, not comparative performance
evidence.

## Result

Relative to the prior `185`-profile post-relay residual, the line-parent
two-step theorem removes `30` profiles and radical landing removes `5`.
Their final-residual closures are disjoint, leaving exactly `150`.

The five radical-landing closures are:

```text
D29-S004-(4,2)-P34
D29-S019-(4,2)-P181
D29-S019-(4,2)-P197
D29-S019-(4,2)-P255
D29-S043-(4,2)-P657
```

An exact retained-profile pass gives the current residual distribution:

```text
Cartan [[7,5],[10,7]]                         134
Cartan [[4,5],[9,11]]                          16
one surviving terminal tuple                  147
two surviving terminal tuples                   3
arrows (4,2), (3,2), (5,2), (6,2), (7,2)
counts  70,    39,    30,     9,     2
```

The line-parent theorem materially reduces calls to the numerical stages.
Radical landing is mathematically stronger and reduces the residual, but on
this fixture it does not establish a timing gain: it adds exact
infeasibility audits even while avoiding a few solver calls.

## Canonical implications

- The current complete D29/G6 one/two-arrow Route-1 residual is `150`.
- Claims 43 and 54 are strengthened by their linked arbitrary-field proofs.
- This is an operational residual, not a no-counterexample frontier and not
  evidence that any surviving profile is realizable.
