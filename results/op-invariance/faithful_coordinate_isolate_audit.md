# Faithful coordinate-isolate audit

- Date: 2026-07-13
- Script: `experiments/op-invariance/faithful_coordinate_isolate_audit.py`
- Data: `data/op-invariance/faithful_coordinate_isolate_audit.json`
- Command: `bash tools/uv-run python experiments/op-invariance/faithful_coordinate_isolate_audit.py`
- Imported scope: right modules over `GF(2)` with exact trace/joint-kernel certificates

An isolate means a vertex incident with no singleton-generation relation. In every unary certified system, the script verifies that Q isolates are exactly the addable noninjective projective outsiders, and S isolates are exactly the addable nonprojective injective outsiders.

| case | r | unary two-level Q/S | isolates Q/S | endpoint roots Q/S | star degrees Q | star degrees S |
|---|---:|---|---:|---:|---|---|
| A3_zigzag | 3 | yes/yes | 3/3 | 3/3 | [0, 0, 0] | [0, 0, 0] |
| D4_hereditary | 8 | no/no | 3/4 | 4/4 | — | — |
| comm_square | 6 | no/no | 1/1 | 3/3 | — | — |
| lollipop_r3 | 3 | yes/yes | 1/1 | 2/2 | [0, 1] | [0, 1] |
| loop_two_exits | 7 | no/no | 2/3 | 3/3 | — | — |
| star_tail | 8 | no/no | 3/4 | 4/4 | — | — |
| bowtie | 4 | no/no | 0/0 | 1/1 | — | — |
| string_cycle_beta_delta | 7 | no/no | 0/2 | 3/3 | — | — |
| Auslander_kx3 | 14 | no/no | 0/0 | 2/2 | — | — |
| A4_linear | 6 | no/no | 1/1 | 3/3 | — | — |
| A5_linear | 10 | no/no | 1/1 | 4/4 | — | — |
| A4_zigzag | 6 | no/no | 4/4 | 4/4 | — | — |
| nak_A4_rad2 | 1 | yes/yes | 1/1 | 1/1 | [0] | [0] |
| D5_hereditary | 15 | no/no | 3/4 | 5/5 | — | — |
| crossing | 6 | no/no | 2/2 | 3/3 | — | — |
| res7_k2 | 0 | yes/yes | 0/0 | 0/0 | [] | [] |
| nak_A5_rad3 | 3 | yes/yes | 1/1 | 2/2 | [0, 1] | [0, 1] |
| comm_square_tail | 12 | no/no | 1/1 | 4/4 | — | — |
| crossing_tail | 10 | no/no | 2/2 | 4/4 | — | — |
| sb_cycle_pendant | 3 | yes/yes | 1/1 | 2/2 | [0, 1] | [0, 1] |
| comm_square_tail2 | 20 | no/no | 1/1 | 5/5 | — | — |
| grid_2x3 | 20 | no/no | 1/1 | 5/5 | — | — |
| crossing_two_tails | 15 | no/no | 2/2 | 5/5 | — | — |

General isolate balance is false outside the unary two-level hypothesis (for example hereditary `D4` has `3/4`), so the equality is not a pointwise-coordinate artifact.

## Six-vertex star catalog

For root degrees `d_i`, the order-ideal polynomial is `prod_i((1+q)^(d_i)+q^(d_i+1))`. The catalog exhausts `p+sum d_i=6`.

| p=a5 | degrees | z | a1 | a2 | profile |
|---:|---|---:|---:|---:|---|
| 1 | `[5]` | 0 | 5 | 10 | `[1, 5, 10, 10, 5, 1, 1]` |
| 2 | `[0, 4]` | 1 | 5 | 10 | `[1, 5, 10, 10, 5, 2, 1]` |
| 2 | `[1, 3]` | 0 | 4 | 7 | `[1, 4, 7, 7, 5, 2, 1]` |
| 2 | `[2, 2]` | 0 | 4 | 6 | `[1, 4, 6, 6, 5, 2, 1]` |
| 3 | `[0, 0, 3]` | 2 | 5 | 10 | `[1, 5, 10, 10, 6, 3, 1]` |
| 3 | `[0, 1, 2]` | 1 | 4 | 7 | `[1, 4, 7, 8, 6, 3, 1]` |
| 3 | `[1, 1, 1]` | 0 | 3 | 6 | `[1, 3, 6, 7, 6, 3, 1]` |
| 4 | `[0, 0, 0, 2]` | 3 | 5 | 10 | `[1, 5, 10, 11, 8, 4, 1]` |
| 4 | `[0, 0, 1, 1]` | 2 | 4 | 8 | `[1, 4, 8, 10, 8, 4, 1]` |
| 5 | `[0, 0, 0, 0, 1]` | 4 | 5 | 11 | `[1, 5, 11, 14, 11, 5, 1]` |
| 6 | `[0, 0, 0, 0, 0, 0]` | 6 | 6 | 15 | `[1, 6, 15, 20, 15, 6, 1]` |

For fixed `p`, the displayed `a2` values determine `z`; hence `(a5,a2)` determines `a1=(6-p)+z`. This is the finite combinatorial gate used in the six-outsider unary two-level theorem.

## Limit of the corank-four star argument

Exhaustive integer-partition search finds no star-forest collision through `r=17`. The first collision is at `r=18`, `p=4`:

```text
degrees (0,3,4,7): [1, 15, 105, 455, 1366, 3016, 5082, 6710, 7096, 6136, 4425, 2703, 1407, 622, 234, 76, 20, 4, 1]
degrees (1,1,6,6): [1, 14, 93, 390, 1158, 2586, 4499, 6228, 6946, 6286, 4639, 2812, 1422, 616, 234, 76, 20, 4, 1]
```

Both reversed profiles begin `[1,4,20,76,234]`, so their coefficients in coranks `0,...,4` agree, but their isolate counts are `1` and `0` and their singleton coefficients are `15` and `14`. They first differ from the top in corank five (`622` versus `616`). Equivalently, their degree multisets have the same first three power sums `(14,74,434)` but different fourth power sums.
