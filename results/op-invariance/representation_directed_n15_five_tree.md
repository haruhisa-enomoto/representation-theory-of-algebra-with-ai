# Representation-directed n=15: five-simple tree controls

Date: 2026-07-16T09:16:16+09:00

Command: `bash tools/uv-run python experiments/op-invariance/representation_directed_n15_five_tree.py`

Conventions: right modules; paths are written left-to-right; the asymmetric star is 0->1->2,3,4; profiles use kept-set cardinality and QPA Horn profiles use arbitrary direct-sum traces and joint kernels.

The Dynkin trees `A5,D5` are already covered. Every balanced four-arm star is self-opposite. In the asymmetric star, the additive root counts for zero, one, two, and three surviving composites are respectively `14,15,19,24`; hence only the one-composite presentation reaches the fifteen-object directed boundary.

Its roots are the twelve hereditary `D4` roots on vertices `1,2,3,4` plus `S_0`, the arrow module on `0->1`, and the live path module on `0->1->2`. It lies in the proved in-degree-one monomial class with a length-one three-arm branch (claim 5a), so graded OP is field-independent.

QPA over GF(2) and GF(3) independently gives common profile `[2]_q [4]_q^3 [6]_q` with coefficients `[1, 5, 14, 30, 52, 76, 97, 109, 109, 97, 76, 52, 30, 14, 5, 1]`.

Correction: the zero-composite radical-square-zero asymmetric star has fourteen indecomposables, not twelve. The earlier thirteen-object proof remains valid because fourteen still excludes that layer.
