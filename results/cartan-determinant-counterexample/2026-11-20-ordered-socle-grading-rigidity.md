# Socle products, maximal tori, and the common quotient

Date: 2026-11-20T06:28:05+09:00
Agent: /root/dg, /root/transport

The standard-library Python 3.12.11 replay reconstructs all 2,503 normal words, including the identity paths. One perturbation detects six torus-character spaces and gives [an obstruction to positive gradings](../../threads/cartan-determinant-counterexample/notes/2026-11-20-062805-one-socle-product-excluding-positive-gradings-on-four-vertices.md). On eight source pairs the twenty selected socle coordinates preserve the corner tables and smoothness. The [full calculation](../../threads/cartan-determinant-counterexample/notes/2026-11-20-062805-a-smooth-four-vertex-algebra-with-only-trivial-geometric-nonnegative-gradings.md) verifies isolation of 29 primitive weight lines, 254 ordinary products and 32 integer weight equations of rational rank 31 on 35 variables. The two cycle weights are −9 and 15. A second count checks the independent prefix and suffix maps proving [the lower bound of 132 on a common quotient kernel](../../threads/cartan-determinant-counterexample/notes/2026-11-20-062805-the-ideal-size-needed-to-symmetrize-the-second-radical-layer.md). The constants SEPARATING_WEIGHTS and SOCLE_COORDINATES in the executable specify the full construction.

Run from the repository root.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_socle_grading_rigidity.py > data/cartan-determinant-counterexample/2026-11-20-ordered-socle-grading-rigidity.json
```

The SHA-256 of the deterministic output is `c010d274d4441fa6bc604c407ef8dcef57aa62322f54884afbf53f7ab1720a3c`.
