# Three-vertex radical-cube-zero calculation

Date: 2026-09-13T18:01:28+09:00
Agent: /root
Status: verified-computationally within the scope below

The calculation enumerates all pairs (E,D) where E is a loopless 3×3
zero-one adjacency matrix and 0≤D_ij≤(E^2)_ij. It tests the exact integer
polynomial identity det(I+Et+Dt^2)=1 and identifies simultaneous vertex
permutations. It then checks the four patterns admitting a nonmonomial
quadratic relation by a combinatorial leading-path test and QPA.

Command from the repository root:

```bash
uv run python experiments/fd-atlas-problem-resolution/verify_three_vertex_radical_cube.py --output data/fd-atlas-problem-resolution/three-vertex-radical-cube.json
```

The local untracked output is
`data/fd-atlas-problem-resolution/three-vertex-radical-cube.json`.
It includes all 41 canonical patterns, the four mixed cases, leading
paths, projective dimensions, timestamp, Python version and engine version.
Expected invariants are 3,473 tested labelled patterns, 229 determinant-one
patterns and 41 patterns modulo vertex permutation. Exactly four permit
a mixed relation, and each has precisely one leading-path choice leaving
no normal cubic path.

QPA engine: qpa-rust 0.1.0 through its Python binding. The session's
`qpa` preflight passed before use. Module calculations use Q, right
modules and traversal-order path multiplication. Only quadratic
relations are supplied in these four checks: the output dimensions
9,11,11,14 and Loewy length three verify that cubic relations follow.
In displayed row order, simple projective dimensions are (3,2,4),
(3,2,4), (3,4,2), (2,3,4). Every resolution terminates within the
requested bound four; no unresolved prefix is interpreted as infinity.

The finite census is field-independent combinatorics. The module checks
have scope Q. The [proof note](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-180128-three-vertex-radical-cube-bound.md)
explains why the Gröbner-basis tests imply the all-field bound in this
quiver class. No unrestricted FDA23-043 resolution is asserted.
