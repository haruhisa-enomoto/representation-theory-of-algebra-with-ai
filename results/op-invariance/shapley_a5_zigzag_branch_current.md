# Exact asymmetric Shapley branch current on zigzag A5

Date: `2026-07-17`

Scope: exact full bounded-harmonic box on the fixed hereditary zigzag A5 control; mechanism discriminator, not census.

Conventions: pair the Q factor at `y` with the S factor at `sigma(y)`, where `sigma` extends `tau` by the Nakayama projective-injective pairing; take the canonical Shapley order-average at `q=1`; a projective-radical boundary has coefficient `-r` at a projective with `r` radical summand occurrences and coefficient `+1` at each occurrence.

Script: `experiments/op-invariance/shapley_a5_zigzag_branch_current.py`

Command: `SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/shapley_a5_zigzag_branch_current.py`.

The full `24,883,200`-state bounded-harmonic box was enumerated exactly at `q=1`. The weak totals are `720 = 720`.

On the three extended-translation cycles `[[0, 5, 14, 4, 9, 10], [1, 6, 13, 3, 8, 11], [2, 7, 12]]`, the canonical cycle current is `['-78190813/180180', '127822949/180180', '-12408034/45045']`.

It has the verified positive projective-radical decomposition

`78190813/180180 * [-1, 1, 0] + 6204017/45045 * [0, 2, -2]`.

The two boundary vectors come respectively from `rad P_0 = [1]` and `rad P_2 = [3,1]`. This asymmetric two-branch control supports the local mesh-boundary target beyond the one-branch and symmetric D4 cases. It does not prove weak OP or the universal branch decomposition.
