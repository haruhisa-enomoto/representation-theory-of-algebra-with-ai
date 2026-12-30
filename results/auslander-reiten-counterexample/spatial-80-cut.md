# The spatial quotients of dimensions 80 and 96

The [verification program](../../experiments/auslander-reiten-counterexample/spatial_80_cut.py) uses the rational [six-vertex presentation](arc-192-presentation.md), right modules, row vectors and path multiplication in traversal order. Both quotients retain the eight-dimensional mark N. In the 96-dimensional case set a0, a4, a10, a11, a22 and a23 to zero. For dimension 80 also set a25 and a26 to zero. The scalar field is ℚ and the engine is qpa-rust 0.2.1.

| Algebra dimension | Main, tip, arm dimensions | dim Ω³N | dim Ext¹, Ext², Ext³ of Ω³N against itself |
|---:|---|---:|---|
| 80 | 56, 8, 16 | 54 | 0, 0, 1 |
| 96 | 56, 8, 32 | 82 | 0, 0, 1 |

For both marks End(N) is one-dimensional and the ordinary self-Ext dimensions in degrees one through six are 0, 0, 1, 0, 0, 0. The degree-three vectors of Ext to the six indecomposable projectives are (0,0,0,0,1,1) and (2,2,1,1,3,3) respectively. Both vectors vanish in degrees four through six. The all-degree assertion for dimension 80 follows from the [two-tip proof](../../threads/auslander-reiten-counterexample/notes/2026-12-06-032550-an-eighty-dimensional-algebra-with-a-single-singular-cubic.md).

Run from the repository root with the original data present.

```bash
uv run python experiments/auslander-reiten-counterexample/spatial_80_cut.py --output data/auslander-reiten-counterexample/spatial-80-cut.json
```

The local output includes all projective vectors and the two full six-degree tables. Its SHA-256 is `54c95cda64902db9fd2c085035021678e9d62f01ca3519ab24c3b69245b8e5ea`.
