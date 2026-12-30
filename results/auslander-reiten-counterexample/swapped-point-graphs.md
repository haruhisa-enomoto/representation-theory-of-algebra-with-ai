# Rational ranks at the two swapped Kronecker points

The 85- and 139-dimensional algebras use a periodic module and a second quantum point to construct an ordinary self-orthogonal graph. The 165-dimensional algebra changes the rows of the 85-dimensional construction. The [construction and proof](../../threads/auslander-reiten-counterexample/notes/2026-12-06-071743-two-graph-modules-on-the-swapped-kronecker-points.md) give the all-degree conclusions for the first two algebras. The table records exact rational computations using right modules and paths written in travel order.

| Algebra dimension | Mark dimension | Dimension of the second syzygy | Stable endomorphism dimension of the second syzygy | Its self-Ext dimensions in degrees 1–4 |
| ---: | ---: | ---: | ---: | --- |
| 85 | 4 | 17 | 2 | 1, 0, 0, 0 |
| 139 | 4 | 37 | 3 | 1, 0, 0, 0 |
| 165 | 4 | 33 | 2 | 1, 0, 0, 0 |

In all three presentations, the mark has zero self-Ext in degrees one through four, and the second syzygy has zero Ext into each indecomposable projective in those degrees. All ranks are computed from the displayed quiver relations and mark matrices in the [replay](../../experiments/auslander-reiten-counterexample/swapped_point_graphs.py). To reproduce the per-projective results in QPA 0.2.1, run

    uv run python experiments/auslander-reiten-counterexample/swapped_point_graphs.py --output data/auslander-reiten-counterexample/swapped-point-graphs.json
