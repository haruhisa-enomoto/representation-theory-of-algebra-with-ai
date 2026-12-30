# Current Profile/Route-1 benchmark frontier

Date: 2026-07-30T00:23:13+09:00

Agent: codex

Status: verified-computationally

## Fixed workload

The fixture is every profile with a one- or two-arrow direction in the
complete dimension-29 binary rank-two determinant-`-1` census at
`gldim<=6`: exactly `6,004` profiles. It is a complete natural cover, not a
sample.

Run the production baseline:

```bash
tools/benchmark_cartan_route1_frontier.sh --output RUN.json
```

Software and conventions:

```text
Python 3.12.11
swiglpk 5.0.13 / GLPK 5.0 exact rational LP
Z3 5.0.0 QF_LIA fallback
field GF(2), rank 2, determinant -1, algebra dimension 29
global-dimension bound 6
current Route-1 schema v16
```

## Last full measured production baseline

| Measurement | D29/G6 |
|---|---:|
| Census | 17.200 s |
| Route-1 screen | 14.083 s |
| Profiles | 6,004 |
| Prescreen calls | 1,197 |
| Solver calls | 1,129 |
| Exact infeasibility audits | 265 |
| Survivors | 101 |

These timing, solver-work, and full outcome-partition measurements are the
schema-v13 baseline. Schemas v14 through v16 add the two constant-time
cyclic-defect screens and the tensor-ceiling cyclic-core screen, but have not
been retimed while the autonomous production hunt is using the same machine.

The exact outcome partition is:

```text
closed                                      170
rank-two-all-degree-line-child              789
rank-two-all-degree-tensor-saturation-gap     1
rank-two-backward-tensor-saturation          85
rank-two-cubic-overlap-dimension             72
rank-two-cubic-quartic-contraction         1,269
rank-two-degree-one-simple-free              67
rank-two-filtered-rank-split                 10
rank-two-opposite-cubic-line-quartic         27
rank-two-quadratic-cubic-transversality     856
rank-two-quadratic-hh0-dimension          2,064
rank-two-saturated-quartic-hh0                3
rank-two-three-by-two-quartic-capacity       39
rank-two-unique-arrow-hh0-propagation       311
uniform-projective-loewy-length             140
survives                                    101
```

The ignored machine-readable baseline is:

```text
data/cartan-determinant-counterexample/
  cartan-route1-d29-g6-syzygy-socle-disabled.json
```

The timing was collected while the autonomous stable hunt was also active.
Use the exact population, outcome partition, and solver-work counts as the
primary baseline invariants; wall time is a local comparison measure.

## Current schema-v16 residual

Claim 53's odd line-parent cyclic-defect refinement replays the exact
101-profile schema-v13 residual and closes five profiles, leaving 96. The
even line-parent companion then closes four more, leaving 92. Claim 51's
tensor-ceiling cyclic-core transition closes three more, leaving 89. All
three replays are formula-only and do not rerun the numerical solvers:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_line_parent_cyclic_defect.py

PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_even_line_cyclic_defect.py

PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_tensor_ceiling_cyclic_core.py
```

Their exact scopes and closure identifiers are recorded in
[`rank-two-odd-line-cyclic-defect.md`](rank-two-odd-line-cyclic-defect.md)
and
[`rank-two-even-line-cyclic-defect.md`](rank-two-even-line-cyclic-defect.md).
The succeeding cyclic-core replay is recorded in
[`rank-two-tensor-ceiling-cyclic-core.md`](rank-two-tensor-ceiling-cyclic-core.md).

## Current opt-in theorem comparison

Claim 42's all-degree syzygy-socle incidence inequalities close one additional
profile, P757. It is disjoint from the nine cyclic-defect and three
tensor-ceiling closures, so its joint schema-v16 residual would be `88`.
Its eager schema-v13 comparison
raised Route-1 screening from `14.083` to `19.099` seconds and exact audits
from `265` to `266`; production therefore keeps the stage disabled.

Reproduce the paired experimental row:

```bash
uv run python -m tools.benchmark_cartan_route1_frontier \
  --syzygy-socle-incidence \
  --output \
  data/cartan-determinant-counterexample/cartan-route1-d29-g6-syzygy-socle-enabled.json
```

The proof, complete uncapped D29 residual audit, saved D36 subset audit, and
production decision are recorded in
[`2026-07-29-182325-all-degree-syzygy-socle-incidence.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-182325-all-degree-syzygy-socle-incidence.md)
and
[`rank-two-syzygy-socle-incidence.md`](rank-two-syzygy-socle-incidence.md).

## Benchmark advancement policy

Keep this file present-facing. Replace the fixture only when a newly
integrated theorem acts before the current fixture begins, or when the
optimized workload has become too short to exercise its intended Route-1
stages. Choose the smallest complete natural census near the target runtime;
do not enlarge a fixture by duplication or sampling. Preserve prior
comparisons in their own result records and Git history rather than appending
optimization chronology here.

The current fixture remains appropriate: it exercises the structural screens,
coupled feasibility, and exact audit fallback, and its production screen is
still materially nontrivial.
