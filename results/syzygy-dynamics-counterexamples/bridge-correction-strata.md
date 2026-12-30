# Bridge-correction strata verification

Date: 2026-09-01T15:36:51+09:00
Agent: codex

## Scope

This computation checks two finite `GF(2)` presentation strata. Products are
in traversal order, modules are right modules, and every algebra is truncated
by all paths of length seven.

The first stratum keeps the two-vertex Xi funnel and adds
`c*a+u*c=0`, where `u` runs through all 32 elements of the radical of the Xi
corner. The ordered radical basis is

```text
x0, x1, x2, x2*x0, x2*x1.
```

The second stratum starts from the degree-three escape packet and adds
`c:2->3`, `z:3->3`, and `d:3->1`. It imposes

```text
x*x+a*b, x*a+a*y, y*y, b*a, a*c, y*c, c*z, z*z
```

and varies the nonzero relation

```text
c*d+alpha*y*b*x+beta*b*x+gamma*y*b
```

over all seven nonzero coefficient triples. Independently it chooses either
`z*d=d*x` or `z*d=d*x=0`, and either imposes or omits `d*a=0`. This gives 28
cases.

## Result

For the 32 full-radical reverse transports, the marked profiles through degree
seven are exactly

```text
1,1,1,1,1,1,1,1       in  8 cases,
1,1,1,1,2,2,2,3       in 12 cases,
1,1,1,2,5,8,13,25     in 12 cases.
```

Thus the minimum degree-four marked multiplicity is one.

For the 28 radicalized-return absorbers, the marked multiplicity is positive
in every degree zero through eight in every case. The degreewise minimum is

```text
1,1,1,1,1,1,1,1,1.
```

These are bounded closed strata, not no-go theorems for arbitrary transports
or auxiliary-vertex splices.

## Reproduction

Run from the repository root:

```text
uv run python \
  experiments/syzygy-dynamics-counterexamples/verify_bridge_correction_strata.py
```

The program uses the `qpa` Python binding backed by `qpa-rust` version 0.1.0.
The ignored machine-readable output is
`data/syzygy-dynamics-counterexamples/bridge-correction-strata.json`.
Expected profile distributions are embedded as assertions.

Program:
[`verify_bridge_correction_strata.py`](../../experiments/syzygy-dynamics-counterexamples/verify_bridge_correction_strata.py)
