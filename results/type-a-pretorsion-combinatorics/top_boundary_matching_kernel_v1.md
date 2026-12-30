# Top-boundary perfect-matching kernel through rank seven

Exact source/sink-cover computation on every perfect matching of
`[2r]`; no sampling is used.

| r | matchings | linear closed | bipartite closed | binary-safe | ternary correction | >3 correction |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| 2 | 3 | 2 | 3 | 3 | 0 | 0 |
| 3 | 15 | 5 | 12 | 12 | 0 | 0 |
| 4 | 105 | 14 | 56 | 56 | 0 | 0 |
| 5 | 945 | 42 | 289 | 291 | 2 | 0 |
| 6 | 10395 | 132 | 1600 | 1640 | 40 | 0 |
| 7 | 135135 | 429 | 9330 | 9850 | 520 | 0 |

The linear column equals the Catalan number `C_r` in every row.
The ternary column counts bipartite nonclosure missed by Claim 58's
binary crossing criterion but detected by a three-premise subset.
The final column checks whether any remaining matching first fails
at circuit size at least four.

Command:

`bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/top_boundary_matching_kernel.py`
