# Representation-directed n=15: seven-simple controls

Date: 2026-07-16T08:23:51+09:00

Command: `bash tools/uv-run python experiments/op-invariance/representation_directed_n15_seven_simple.py`

Conventions: right modules; bound-quiver paths are written left-to-right; profiles use kept-set cardinality; quotient closure uses arbitrary direct-sum traces and submodule closure uses joint kernels; each positive root in the boundary cases is a zero-one vector and its thin module has identity maps on every induced arrow.

The four presentations up to graph automorphism/opposite contain respectively `14,15,15,16` explicit zero-one roots. The sixteen-root case is eliminated. Of the two fifteen-object cases, the cross-center Tits form is positive definite and an exact inverse-Tits coordinate bound proves its root list exhaustive; the internal-arm case is covered by the branch-separated theorem. The radical-square-zero presentation belongs to the fourteen-object layer rather than the present boundary.

| fifteen-object presentation | Hom graph | common Q/S profile | GF(2)/GF(3) |
|---|---|---|---|
| `cross_center` | acyclic | `[2]_q [3]_q^4 [4]_q^2` | exact match |
| `incoming_arm_internal` | acyclic | `[2]_q [3]_q^4 [4]_q^2` | exact match |

Their coefficient profile is `[1, 7, 27, 73, 152, 256, 358, 422, 422, 358, 256, 152, 73, 27, 7, 1]`.

Every positive root is a zero-one vector supporting a connected thin module which avoids every zero relation. Naturality therefore gives only scalar equality/zero constraints, so the Hom-cycle and direct-sum-safe trace/joint-kernel calculations are field-independent. QPA over GF(2) and GF(3) independently reproduces the fifteen distinct dimension vectors and both profiles.
