# The fourth layer of the primary localization window

The four-layer homogeneous window has root and bulk labels at each level. Its ordinary degree-zero quotient has dimension 10,614. The only negative cohomology between the outer layers is a one-dimensional bulk-to-bulk group in degree minus one. The [linear-pencil calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-170451-translated-linear-primary-pencils-generate-the-positive-boundary-classes.md) explains the two cellular matrices and the period-two boundary maps.

Run from the repository root:

```sh
uv run python experiments/gorenstein-symmetry-counterexample/four_layer_primary_window.py
```

The input is the full six-vertex chart in `data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json`, SHA-256 `baabf5d7e427092e22cdc35217e8073c5acd5233f0a07d3e6375e2d986fdf5c4`. The [window manifest](../auslander-reiten-counterexample/six-vertex-odd-cycle-windows.md) supplies its generation command. The third interval repeats the linear arrows and the final adjacent layer translates the quadratic relations. Paths multiply in QPA's chronological order, with target rows and source columns in the displayed cohomology matrices. The computation is deterministic over ℚ, using qpa-rust 0.2.1 for the quotient and its canonical basis, Python 3.12.11 and SymPy 1.14.0 for the integer cellular calculation. Both the native free-letter matrix and relation-cell matrix are stored in the output. At outer weight three there are no two-cell products; the dimension of the kernel in degree minus one follows from the ordinary quotient dimension and Euler characteristic at each ordered pair. Output `data/gorenstein-symmetry-counterexample/four_layer_primary_window.json` has SHA-256 `f87a966154cd5e0f6a8a99499c48c96104d58d6a9db5942f6dff62d43ec4ecfe`.
