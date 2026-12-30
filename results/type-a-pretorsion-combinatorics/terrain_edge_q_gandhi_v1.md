# Terrain edge rank and right-covered q-Gandhi verification

The closed verifier checks all terrain-like graphs on `[r]` through `r=6`.
For every graph it checks the edge-rank formula on the Froese--Renken
permutation and runs the inverse `Gamma` algorithm, checking that every
accepted swap lowers the rank by one and that the selected edges recover the
input graph exactly.

For every right-covered terrain graph it also checks

```text
|E(G)|-(r-1)+ine(theta(G))
  = sum_i floor(h_i/2),
```

where `theta(G)` is the reduced Han--Zeng permutation and `h_i` are its Dyck
path heights.  In every individual Dyck-path fiber, both the excess-edge and
`ine` generating polynomials equal the Han--Zeng product from Lemma 7.

| r | all terrain graphs | right-covered | q-coefficients by excess edges |
|---:|---:|---:|:---|
| 1 | 1 | 1 | `1` |
| 2 | 2 | 1 | `1` |
| 3 | 8 | 3 | `2, 1` |
| 4 | 56 | 17 | `5, 7, 4, 1` |
| 5 | 608 | 155 | `14, 36, 45, 35, 18, 6, 1` |
| 6 | 9440 | 2073 | `42, 165, 330, 440, 433, 330, 198, 93, 33, 8, 1` |

The last column equals the coefficients of `B_(r-1)(1,q)` in every checked
rank.

Exact command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_edge_q_gandhi.py --max-r 6
```

Machine-readable output:
`data/type-a-pretorsion-combinatorics/terrain_edge_q_gandhi_v1.json`.
