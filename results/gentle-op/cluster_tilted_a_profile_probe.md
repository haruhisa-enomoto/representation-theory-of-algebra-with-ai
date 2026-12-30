# Cluster-tilted type A terminal-ear profile probe

Date: 2026-07-12 JST

Script: `experiments/gentle-op/cluster_tilted_a_profile_probe.py`

Command:

```text
bash tools/uv-run python experiments/gentle-op/cluster_tilted_a_profile_probe.py
```

Conventions: right modules over `GF(2)`; quotient closure means
`Fac(add C)` and submodule closure means `Sub(add C)`.  The backend computes
all Hom images and joint kernels in QPA, extracts the exact direct-sum Horn
systems, and enumerates their closed sets.

Both cases are cluster-tilted algebras of type `A_5`: one oriented 3-cycle,
all three successive length-two paths on it zero, and two additional ear
vertices.  The quivers are not isomorphic to their opposites.  The string
certificate gives 15 indecomposables and no band in each case.

| case | profile factorization | closed sets | Q/S |
|---|---|---:|---|
| ears on two cycle vertices | `[3][4]^3[5]` | 960 | match |
| two-edge arm ending at a sink | `[3]^2[4][5]^2` | 900 | match |

The exact profile vectors are respectively

```text
[1,5,15,34,62,95,125,143,143,125,95,62,34,15,5,1]
[1,5,15,33,59,89,116,132,132,116,89,59,33,15,5,1].
```

Thus the Dynkin rank and number of oriented 3-cycles do not determine the
quotient profile, even within cluster-tilted type A.  In particular, neither
the derived-equivalence invariant “number of 3-cycles” nor a scalar
terminal-triangle recurrence based only on the smaller unmarked profile can
prove OP.  This is not an OP counterexample: both graded Q/S comparisons
match exactly.

Machine-readable certificate:
`data/gentle-op/cluster_tilted_a_profile_probe.json`.
