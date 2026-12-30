# Computation: a finite canonical-boundary pool for the Weyl encoding

Date: 2026-09-23T00:04:07+09:00
Agent: /root
Status: verified-computationally

## Question and scope

Test all ordered pairs of semibricks in the specified 20-module pool
for necessary conditions on the canonical boundary of an Asai
counterexample. This is a complete search in that pool, not an
enumeration of all bricks or all bicompact classes of the algebra.

The algebra is the 24-dimensional four-vertex Weyl encoding with
relations and conventions in the
[mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-09-23-000407-common-support-and-the-weyl-boundary-pool.md).
Use right modules, row matrices and traversal-order paths. Computation
is over Q. Hom and Ext dimensions, and these split-algebra translations,
commute with algebraically closed characteristic-zero extension.

## Exact pool

| Module | Dimension vector |
|---|---|
| S1, S2, S3, S4 | the four unit vectors |
| P1 | (1,2,4,6) |
| P2 | (0,1,2,4) |
| P3 | (0,0,1,2) |
| I2 | (2,1,0,0) |
| I3 | (4,2,1,0) |
| I4 | (6,4,2,1) |
| tau S1 | (3,2,0,0) |
| tau S2 | (6,3,2,0) |
| tau^-1 S2 | (2,3,6,8) |
| tau S3 | (8,6,3,2) |
| tau^-1 S3 | (0,2,3,6) |
| tau^-1 S4 | (0,0,2,3) |
| tau^-1 P2 | (0,3,12,20) |
| tau^-1 P3 | (0,2,7,12) |
| tau I2 | (12,7,2,0) |
| tau I3 | (20,12,3,0) |

Every pool module has endomorphism dimension one and self-Ext^1
dimension zero. The program records both full 20-by-20 matrices.

## Implementation and replay

Backend: source-faithful QPA Rust engine 0.1.0, through its Python
`qpa` binding. The QPA preflight passed. There are no random choices
in the pool construction or finite combinatorial search.

Program:
[verify_weyl_boundary_pool.py](../../experiments/brick-semibrick-bicompact/verify_weyl_boundary_pool.py).

Full regeneration from the repository root:

```text
uv run python experiments/brick-semibrick-bicompact/verify_weyl_boundary_pool.py --generate
```

Check the finite classification using the saved matrices:

```text
uv run python experiments/brick-semibrick-bicompact/verify_weyl_boundary_pool.py
```

The latter command checks dimensions of the recorded arrays, diagonal
brick/rigidity values, all semibricks, all cross-compatible pairs,
the individual common-orthogonal witnesses, the support classification,
and the separator arithmetic. It does not independently recompute the
Hom and Ext matrices. The full regeneration command does recompute them
with QPA.

The full regeneration command completed successfully and reproduced the
classification obtained in the exploratory run. The recorded matrices
and witnesses come from that completed durable-program run.

## Output and exact result

Local output: `data/brick-semibrick-bicompact/weyl-boundary-pool.json`.
It contains module names and dimensions, both computed matrices, one
witness for each rejected pair, and all surviving pairs. This data
file is ignored by Git; the program regenerates it.

There are 96 semibricks, distributed by size as 1,20,48,26,1.
Exactly 698 ordered pairs satisfy the cross Hom--Ext^1 vanishings.
For 659, a nonzero pool module belongs to the common Hom-orthogonal.
Among the 39 survivors, 38 have proper common support. The sole
remaining pair is

```text
D={I2,tau^-1 S4},    U={P3,tau S1}.
```

The accompanying note excludes all 39 survivors as counterexamples:
proper vertex quotients are hereditary, and the remaining pair has
separator (3,-5,5,-3). Whether each survivor actually defines a
torsion pair was not needed or certified. The computation and this
argument exclude counterexamples only with both canonical boundaries
contained in the displayed pool.
