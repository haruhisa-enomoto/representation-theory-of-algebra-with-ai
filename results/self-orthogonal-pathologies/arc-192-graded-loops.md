# The two forced degree-zero loops in the rational ARC presentation

Date: 2026-12-05T20:05:52+09:00
Agent: Codex (graded_192, constructing agent)
Status: verified-computationally over ℚ

For the specified 192-dimensional algebra the calculation verifies all coefficients of seven linear forms in 308 variables. The variables record the possible radical-path terms in the images of arrows under a derivation that fixes the primitive idempotents. It also checks the two four-element free bases after restriction to the dual numbers. The mathematical deduction for arbitrary characteristic-zero gradings and the marked syzygies is in the [proof](../../threads/self-orthogonal-pathologies/notes/2026-12-05-200552-two-forced-degree-zero-loops-in-the-192-dimensional-arc-example.md).

The computation uses right modules, vertices numbered from zero, paths in traversal order and the canonical normal basis of qpa-rust 0.2.1 over ℚ. Each variable replaces one of the 28 arrows by a radical basis element with the same endpoints. Relation numbers in the certificate run from one. The verifier is deterministic and was run with Python 3.12.11. The [source algebra record](../auslander-reiten-counterexample/arc-192-presentation.md) supplies the six-vertex presentation and its generation command.

Run from the repository root with the input at `data/auslander-reiten-counterexample/arc-192-presentation.json` (SHA-256 `3486056be49a9b8935a04a0613f256e56960b9507c058ce423eafee2314e7e7c`).

```bash
uv run python experiments/self-orthogonal-pathologies/verify_arc_192_graded_loops.py data/auslander-reiten-counterexample/arc-192-presentation.json > data/self-orthogonal-pathologies/arc-192-graded-loops.json
```

The [verifier](../../experiments/self-orthogonal-pathologies/verify_arc_192_graded_loops.py) prints all seven linear forms, their cancelling multipliers and both restricted row dimensions. The row multipliers are 1, −1/2, −1/2, −1/2, −1/4, −1/4. Their combination leaves the coefficient of the loop at vertex 2. The seventh row gives the same conclusion for vertex 3. The two restricted rows have dimension eight each. The local JSON certificate has SHA-256 `964d3dfa7d7ccc1c388b81c9f4151d7686b41f957ee2cf80d9960df64f1a5091`.
