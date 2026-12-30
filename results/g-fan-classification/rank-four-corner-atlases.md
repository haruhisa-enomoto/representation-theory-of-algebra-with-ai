# Compatible rank-four corner collections

Date: 2026-09-06T08:09:54+09:00
Agent: Codex
Status: verified-computationally

The [mathematical reduction](../../threads/g-fan-classification/notes/2026-09-06-080954-corner-atlases-and-exact-completion.md)
explains why every target fan occurs among the surviving collections.
The exact input is the 61 source fans from arXiv:2508.18678v1, already
reconstructed in `data/g-fan-classification/rank-four-products.json`, and
the necessary ray universe in `rank-four-corner-bound.json`.

```sh
uv run python experiments/g-fan-classification/rank_four_corner_atlases.py --out data/g-fan-classification/rank-four-corner-atlases.json
uv run python experiments/g-fan-classification/verify_corner_atlases.py --out data/g-fan-classification/rank-four-corner-atlases-verification.json
```

Backend: Python 3.12.11, NumPy 2.5.1, SymPy 1.14.0; exact bounded integer
arithmetic. The deterministic generator completed on 2026-09-06 at
07:53:55+09:00 in 7.24 seconds; verification completed at 08:07:27+09:00.

| Finite set or filter | Count |
|---|---:|
| Labelled rank-three fans | 486 |
| Compatible labelled four-corner collections | 557,779 |
| Orbits under `S₄ × {±1}` | 12,419 |
| Orbits excluded by a corner facet with no supporting ternary lift | 10,314 |
| Passing orbits | 2,105 |
| Passing connected-support orbits | 2,017 |
| Passing decomposable-support orbits | 88 |

Orbit sizes 1,2,3,4,6,8,12,16,24,48 occur respectively
2,1,3,4,17,23,112,19,1317,10921 times. Their weighted sum is 557,779.
The 88 decomposable collections divide into 54 of block type 3+1,
27 of type 2+2, six of type 2+1+1, and one of type 1+1+1+1.
Their set agrees exactly with the boundary collections of the previously
classified 88 product fans.

The verifier checks every labelled fan's source representative and symmetry,
counts compatibility independently by a six-index tensor contraction,
checks overlap agreement and disjoint orbit coverage, and verifies every
normal-lift exclusion with three explicit violating rays. Its output stores
those witnesses. Passing the normal test is only a necessary condition.

Both JSON files are local ignored outputs. Indices are zero-based;
`corners[j]` omits global coordinate `j`, and remaining coordinates are
in increasing order. The atlas output stores all fans, source-table and
symmetry provenance, all orbit representatives and sizes, normal obstructions,
and candidate-ray counts for passing collections. No algebraic computation
or field specialization enters this census.
