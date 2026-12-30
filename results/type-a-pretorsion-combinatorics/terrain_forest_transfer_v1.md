# Last-vertex ancestor-forest transfer and sparse critical candidates

The verifier checks the last-vertex forest description for every
path-edge-free terrain graph on `[n]` through `n=8`.  Legal neighbor sets of
a new last vertex agree exactly with the ideals of the rightmost-neighbor
ancestor forest.  Their rank polynomials satisfy

```text
J_T(q)=1+q product_(C child of the root) J_C(q),
```

and their alternating sums are always `0` or `1`.  When the new vertex is
even, prescribed even neighbors and alternating odd neighbors are checked
against the boundary-conditioned two-state tree recursion for every boundary
assignment through `n=7`.

| n | path-edge-free terrains | total legal extensions | factor 0 | factor 1 |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 | 1 |
| 2 | 1 | 2 | 1 | 0 |
| 3 | 2 | 7 | 1 | 1 |
| 4 | 7 | 38 | 5 | 2 |
| 5 | 38 | 295 | 19 | 19 |
| 6 | 295 | 3098 | 179 | 116 |
| 7 | 3098 | 42271 | 1531 | 1567 |
| 8 | 42271 | 726734 | 23777 | 18494 |

The same verifier checks every right-covered terrain graph through `r=7`
against the sparse lift

```text
{i,j} -> {2i,2j},
{i,j} -> {2i,2j-1} also when j is not i's nearest right neighbor.
```

Every lift is a path-edge-free terrain graph with the prescribed even
projection, and

```text
|E(lift(H))|=2|E(H)|-(r-1)
            =(r-1)+2(|E(H)|-(r-1)).
```

Thus it has the parity required of a critical object in the signed fiber.
The largest checked class is all `38227` right-covered graphs on `[7]`.

Exact command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/terrain_forest_transfer.py --max-n 8 --max-r 7
```

Machine-readable output:
`data/type-a-pretorsion-combinatorics/terrain_forest_transfer_v1.json`.
