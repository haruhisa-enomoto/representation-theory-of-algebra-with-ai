# Raw-current and maximal-endpoint rank obstruction at corank five

Date: `2026-07-14T19:15:40+09:00`

Command:

```text
uv run python experiments/op-invariance/c5_maximal_endpoint_rank_obstruction.py
```

Conventions: right modules over `GF(2)`; FAC uses joint direct-sum traces and SUB uses joint kernels. For each five-support, the script records both its unreduced localized current and its total curvature placed at the unique maximal good base of the induced deleted-set antimatroid. This is a mechanism discriminator on existing controls, not a census extension.

| case | n | total Q=S | unequal maximal bases | maximal-endpoint rank deltas | raw-current rank deltas |
|---|---:|---:|---:|---|---|
| `D4_hereditary` | 12 | 196 | 123 | 4:-3/2, 5:3/2 | 1:10, 2:-18, 3:6, 4:2 |
| `comm_square` | 11 | 168 | 106 | none | none |
| `loop_two_exits` | 11 | 205/2 | 71 | 4:1/2, 5:-1/2 | 1:11/2, 2:-19/2, 3:4 |
| `star_tail` | 14 | 3031/6 | 265 | 3:1/2, 4:-9, 5:17/2 | 1:31/2, 2:-51/2, 4:10 |

Within each of the last two columns, `r:d` means Q-minus-S charge `d` at the indicated base cardinality `r`. Hereditary `D4` already moves `3/2` of maximal-endpoint charge from rank four to rank five; `loop_two_exits` and `star_tail` give independent rank-mixing controls. Equal total curvature is retained in every case.

The unreduced localized current also fails to match by base rank in the same three controls. Thus merely avoiding maximal-endpoint reduction does not permit a same-rank cross-support matching. The global claimant complex must retain rank-changing Hasse/contact incidence together with the support-labelled bridges.
