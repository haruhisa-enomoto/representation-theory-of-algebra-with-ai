# Dimension-19 direct-`(3,1)` closure

Date: 2026-07-24T01:12:52+09:00
Agent: codex
Status: proved/agent; independently audited

## Result

There is no split basic finite-dimensional algebra over any field with

```text
C=[[4,3],[7,5]],       direct arrows (3,1),
det C=-1,              finite global dimension.
```

The exact layer arithmetic has `23` profiles.  They close as follows:

| Mechanism | Profiles |
|---|---:|
| tensor-capacity contradictions | 7 |
| direct or opposite filtered simple splits | 8 |
| explicit relation-top simple splits | 2 |
| tail gauge followed by positive grading | 2 |
| path-length grading | 1 |
| split-or-weighted-grading dichotomy | 3 |
| **Total** | **23** |

The last three profiles, `P9--P11`, split according to whether their two
quadratic relation lines coincide.  Coincident lines force
`S1 | Omega^2(S1)`.  For independent lines, a field-independent
upper-triangular normal-form classification and unitriangular tail removal
give a positive arrow grading.  Two independent audits verified the finite
normal-form tables and all lift side effects.

The complete proof is in
[`2026-07-24-011252-dimension19-direct-3x1-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-011252-dimension19-direct-3x1-closure.md).

## Exact binary cross-check

The finite-field-first screen treated the `20` profiles left by the first
structural pass.

```text
5 profiles empty over GF(2),
15 profiles realized,
2,680 projected tail records in the six targeted cells.
```

Support gradings, recursive guards, and exact short-profile arrow gauge
triaged those records.  A final narrow QPA check covered `30` residual
presentations:

```text
19 recurrence-certified,
11 structurally outside the target,
0 bounded unresolved.
```

This binary calculation checks the theorem but does not determine its
arbitrary-field scope.

## Reproduction

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-3x1-homogeneous-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-3x1-homogeneous-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-3x1-six-profile-gradings-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-3x1-six-profile-gradings-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-3x1-five-short-arrow-gauge-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-3x1-five-short-arrow-gauge-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-two-dimension19-3x1-gf2.py
```

The targeted QPA runner and aggregate outputs record the exact coefficient
field, conventions, package version, structural checks, and recurrence
traces.
