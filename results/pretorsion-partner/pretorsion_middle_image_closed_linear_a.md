# Image-closed middles for equioriented type A

Generated: 2026-07-12T08:26:14+09:00

Conventions: `A = k(1 -> 2 -> ... -> n)` and indecomposables are
intervals `M[a,b]`. Computation is field-independent interval
combinatorics; stored pretorsion censuses used for comparison were
computed in QPA over GF(2).

Exact command:
`bash tools/uv-run python experiments/pretorsion-partner/pretorsion_middle_image_closed_linear_a.py`

| n | indecs | additive subcats | image-closed | realized middles | construction | census equality | extremal halves |
|---:|---:|---:|---:|---:|---|---|---|
| 1 | 1 | 2 | 2 | — | pass | — | — |
| 2 | 3 | 8 | 8 | 8 | pass | pass | pass |
| 3 | 6 | 64 | 56 | 56 | pass | pass | pass |
| 4 | 10 | 1024 | 608 | 608 | pass | pass | pass |
| 5 | 15 | 32768 | 9440 | 9440 | pass | pass | pass |

The construction column checks `Z <= T^+(Z)`, closure under
submodules lying in `T^+(Z)`, and `Z0(T^+(Z)) <= Z` for every
image-closed mask. The last two columns independently compare
against every stored pretorsion pair for linear A2--A5. The
extremal check covers both the maximal quotient-closed first half
and its dual, the maximal submodule-closed second half.
