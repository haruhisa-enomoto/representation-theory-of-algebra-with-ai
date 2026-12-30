# Dismantling all-fiber obstruction

Date: 2026-07-12

Command: `bash tools/uv-run python experiments/incidence-op/dismantling_all_fiber_obstruction.py`

Over `GF(2)`, the asymmetric E8-grid deletion has 47 indecomposables
and 1,059,840 states on each side.  At each of its three doubly
irreducible points, the lower-Q and upper-S base intersections recover
the independently computed full base families, but their aggregate
fiber polynomials differ at every base rank:

| point | base indecs | base states | genuine heart | differing ranks |
|---|---:|---:|---:|---|
| `(0, 3)` | 27 | 17,280 | 5 | `0..27` |
| `(1, 0)` | 28 | 23,040 | 5 | `0..28` |
| `(1, 2)` | 29 | 28,920 | 5 | `0..29` |

For the five-point diamond-plus-leaf specimen, the common `im(h)`
embedding recovers all 120 base states on each side.  Its rank-zero
fiber aggregate agrees, but every nonzero base rank differs.  In every
case diagonal specialization recovers the already verified equal full
graded profiles; the obstruction concerns same-rank dismantling, not OP.

The JSON records the exact row-zero aggregates, genuine-heart dimension
vectors, full profiles, and SHA-256 hashes of every bivariate matrix.
