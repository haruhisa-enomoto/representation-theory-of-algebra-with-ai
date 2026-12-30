# Extensions over the sixteen-dimensional projective-line algebra

Take right modules over ℚ. Write N for the four-dimensional module in the [bound-quiver replay](../../experiments/auslander-reiten-counterexample/projective_line_16.py). Its construction places the Kronecker points of slopes 3 and 3/4 in the two layers connected by the section of O(1). The two projectives have dimension vectors (4,7) and (1,4).

| Module | Dimension | Degrees of positive self-Ext through 12 | Degrees of positive Ext into each projective through 12 |
| --- | ---: | --- | --- |
| N | 4 | 3 | 1, 3 |
| ΩN | 7 | none | 2 |
| Ω³N | 7 | 1 | none |

Each listed group is one-dimensional. The [point resolution and its comparison with singular Hom](../../threads/auslander-reiten-counterexample/notes/2026-12-06-081221-two-seven-dimensional-syzygies-on-the-projective-line.md) give the all-degree conclusions. The exact rational computation used qpa-rust 0.2.1 and records the twelve separate ranks at each projective. To replay it, run

    uv run python experiments/auslander-reiten-counterexample/projective_line_16.py --output data/auslander-reiten-counterexample/projective-line-16.json
