# Marked Betti intervals in the finite cyclic socle quotients

For the cycle on n vertices, kill every path of length n+1 and the length-n path starting at 0. For each indecomposable, QPA computed the projective dimension and the dimensions of Hom and all positive Ext into the simple at 0 up to one degree beyond that projective dimension. The inputs were all uniserials of lengths 1 through the length of their projective cover, with every possible starting vertex. Computations use right modules and row action.

| n | Modules per field | Global dimension | Nonempty intervals |
|---|---|---|---|
| 2 | 5 | 2 | 4 |
| 3 | 11 | 4 | 9 |
| 4 | 19 | 6 | 16 |
| 5 | 29 | 8 | 25 |
| 6 | 41 | 10 | 36 |

Over each of ℚ, 𝔽₂ and 𝔽₃, every nonempty support occurred exactly once, with multiplicity one at each degree. The supports were all the intervals of step two inside the indicated range. The n−1 indecomposable projectives away from the mark had empty support. In every range of projective dimensions from 0 to d the count was n−1+floor((d+2)²/4). The procedure checked 315 modules in 15 field/size cases using qpa-rust 0.2.1. The mathematical proof supplies the arbitrary-field and arbitrary-symmetric-algebra conclusions.

```sh
uv run python experiments/auslander-reiten-counterexample/marked_betti_intervals.py --output data/auslander-reiten-counterexample/marked-betti-intervals.json
```

The [program](../../experiments/auslander-reiten-counterexample/marked_betti_intervals.py) constructs the ordinary arrow matrices and calls QPA for Hom, syzygies, Ext¹ and projective dimension. A full rerun reproduced the local output `data/auslander-reiten-counterexample/marked-betti-intervals.json` with SHA-256 `a2544b3a3b090197d0de5484e9d7c8e69f16a587b53bd74ced219f015d279f68`.
