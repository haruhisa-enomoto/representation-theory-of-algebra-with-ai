# Endpoint extensions on the finite doubled line

OpenAI Codex computed both Ext columns of the upper endpoint of the triangular algebra over the symmetric doubled line. For each n, QPA computed the ordinary Hom and all Ext through degree 4n over ℚ, 𝔽₂ and 𝔽₃ on 2026-12-08.

| Vertices on line | Algebra dimension | Last vanishing degree before first return | Positive degrees with nonzero Ext in tested range |
|---:|---:|---:|---|
| 2 | 16 | 2 | 3, 4, 7, 8 |
| 3 | 28 | 4 | 5, 6, 11, 12 |
| 4 | 40 | 6 | 7, 8, 15, 16 |
| 5 | 52 | 8 | 9, 10, 19, 20 |

In each listed positive degree there is one self-extension and two regular extensions. The upper and lower diagonal blocks each supply one regular extension. In degree zero there is one self-map and one map to the regular algebra, the latter landing in its upper block. All other tested groups are zero. The [matrix comparison and explicit projective resolution](../../threads/auslander-reiten-counterexample/notes/2026-12-08-143243-a-triangular-matrix-algebra-and-long-vanishing-ranges-from-a-finite-line.md) prove the result at all lengths, in all degrees and over every field. These finite-dimensional examples have recurring positive extensions.

## Presentation and reproduction

Use right modules, numbering each line from 0 to n−1 and taking the simple at the upper vertex 0. Each horizontal layer has arrows in both directions between consecutive vertices. A nonreturning horizontal path of length two is zero, all horizontal paths of length three are zero, and backtracks at an interior vertex are equal. The backtrack at the lower vertex 0 is also zero. A vertical arrow goes from each upper vertex to the lower vertex with the same number. Every resulting square commutes. Paths multiply in traversal order. This presents the triangular matrix algebra with the full symmetric zigzag algebra C in the upper corner, and its quotient by the marked socle in the two remaining nonzero entries.

The deterministic verifier uses qpa-rust 0.2.1 from CPython 3.12.11 to construct the presented quotient, simple, projectives, successive syzygies and Ext¹ into the simple and each individual projective. From the repository root run

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/check_triangular_green_walk.py
```

The local output is `data/auslander-reiten-counterexample/triangular-green-walk.json`, SHA-256 `43bc4143af119a66983c897eca91b5697f6f96d88a816c2a5e9713befe849149`. Its rows list the endpoint self group and then each projective coefficient, upper vertices before lower vertices in increasing order along each line. The option `--check` compares a computed result with an existing output.
