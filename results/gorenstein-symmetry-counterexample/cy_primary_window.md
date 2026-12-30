# The ordinary Calabi–Yau window and its divisor

Over ℚ, simplifying the affine presentation leaves 27 generating arrows and 26 relation cells. The four-layer compactification is ordinary, with eight vertices and dimension 43,241. After adjoining the ordinary two-arrow Kronecker auxiliary its dimension is 172,964. The three-layer divisor window is ordinary of dimension 1,548. Adding a fourth layer of the divisor gives an ordinary quotient of dimension 41,655 and a degree-minus-one cohomology group of dimension 21 between the outside layers. The [construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-173137-an-ordinary-compactification-of-dimension-43241-with-invariant-primary-kernel.md) gives the cellular Euler matrices and the graded-window argument.

Run from the repository root:

```sh
uv run python experiments/gorenstein-symmetry-counterexample/cy_primary_window.py
```

Input `data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json` has SHA-256 `baabf5d7e427092e22cdc35217e8073c5acd5233f0a07d3e6375e2d986fdf5c4`. Its [manifest](../auslander-reiten-counterexample/six-vertex-odd-cycle-windows.md) supplies the input generation command. The experiment performs rational generator elimination, uses QPA's chronological path convention to compute the ordinary quotient at each ordered vertex pair, and compares its dimensions with the finite cellular Euler matrices. Target labels index rows and source labels index columns. The calculation uses qpa-rust 0.2.1, Python 3.12.11 and SymPy 1.14.0. Its ranks certify these rational presentations. The field-uniform proper dg construction has a separate proof.

Output `data/gorenstein-symmetry-counterexample/cy_primary_window.json` has SHA-256 `899e70a53ced8398a27bba419c11df2fc225fefdb8dc35e38d1d2ea13b30af26`.
