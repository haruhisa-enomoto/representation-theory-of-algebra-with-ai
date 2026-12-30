# A pencil of bricks over the 630-dimensional corner

Date: 2026-12-02T08:19:32+09:00

Seven single coordinate restorations, native relative resolutions, stable Hom dimensions, and the graded Cartan blocks determining the rational pencil. The uniform conclusion for any finite number of points uses the Schur-complement argument in the proof. The singleton algebras have dimensions 645, 643 or 649 according to type. SymPy 1.14.0 is used for the finite linear algebra. The inputs in the verifier are deterministic, over ℚ with native qpa-rust 0.2.1. [Proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-081932-a-pencil-of-bricks-in-the-630-dimensional-algebra.md) · [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_singular_pencil.py) · Local certificate

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_singular_pencil.py --output data/gorenstein-symmetry-counterexample/singular-pencil.json
```
