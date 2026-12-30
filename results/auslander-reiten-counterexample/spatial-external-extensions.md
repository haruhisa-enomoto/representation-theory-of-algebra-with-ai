# Two nonsplit extensions of the spatial algebra

On December 6, 2026, the smaller-core sprint agent constructed two seven-vertex algebras over F₁₀₁ by taking a scalar-source extension of the 80-dimensional spatial algebra and changing its multiplication by an external bimodule two-extension. The full construction and its singular comparison are in the [coefficient note](../../threads/auslander-reiten-counterexample/notes/2026-12-06-062158-singular-comparison-for-a-nonsplit-external-coefficient.md). Each marked module W is the original eight-dimensional spatial mark with zero space at the added source. Both are bricks.

The following ranks are verified-computationally over F₁₀₁ with qpa-rust 0.2.1, for right modules and paths listed in traversal order. All six groups Extⁱ(W,W), 1≤i≤6, are zero. The second and third columns below give every nonzero Ext to the regular algebra in degrees one through five, with one entry per indecomposable projective in vertex order. In both examples the third and fourth syzygies have self-Ext ranks (1,0,0,0,0,0) in degrees one through six.

| Dimension | Ext² to projectives | Ext³ to projectives | Dimension vector of Ω³W |
| ---: | --- | --- | --- |
| 113 | (2,2,1,1,3,1,2) | 0 | (16,40,1,1,2,6,0) |
| 121 | (2,2,2,2,1,1,1) | (0,0,0,0,1,1,0) | (20,40,4,4,1,3,2) |

The [replay program](../../experiments/auslander-reiten-counterexample/spatial_external_extensions.py) specifies each algebra by its changes to the reduced relations of the 80-dimensional quotient. It reads `data/auslander-reiten-counterexample/arc-192-presentation.json` from the [six-vertex presentation](arc-192-presentation.md). From the repository root, run

```sh
uv run python experiments/auslander-reiten-counterexample/spatial_external_extensions.py --output data/auslander-reiten-counterexample/spatial-external-extensions.json
```

The output includes the full bound quivers, all six marked self-Ext tests, the five regular-target rows and the second, third and fourth syzygy tests. Its SHA-256 is `c3fc2afa42bd745f789b390eb85c3c0d031689a0029ed2306fd2f785a6193406`.
