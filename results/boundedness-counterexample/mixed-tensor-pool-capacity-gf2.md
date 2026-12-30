# Mixed tensor capacity across 13 certified GF(2) pools

Date: 2026-07-22T15:05:30+09:00
Agent: codex
Status: verified-computationally

## Scope

For two different split `GF(2)` algebras with certified elementary
self-orthogonal pools, claim 20 gives the exact positive-Ext criterion for
the mixed words `M_i tensor N_j`.  This computation applies that criterion
to every unordered pair among these 13 recorded pools:

- eight rank-three hereditary pools, with the `(2,2,0)` and `(2,2,1)`
  profiles taken through module dimension five and the other six through
  dimension four;
- the four complete cyclic Nakayama pools with Kupisch series `[5,6,6]`,
  `[3,4,4,4]`, `[3,4,3,4]`, and `[5,6,5,6,6,6]`; and
- the 26-letter rank-six Happel--Unger compression pool obtained by merging
  vertices 4 and 5.

All 13 factor pools have resolved all-degree syzygy closures and split
endomorphism residues.  The mixed word graphs are unrestricted: they impose
no isomorphism filter and therefore overcount possible basic tensor
summands.

## Result

| product type | rows | exact unrestricted outcome |
|:--|--:|:--|
| hereditary x hereditary | 28 | maximum = `3*3 = 9` in every row |
| hereditary x Nakayama | 32 | maximum = product rank in every row |
| hereditary x coil | 8 | maximum = `3*6 = 18` in every row |
| Nakayama x Nakayama | 6 | maximum = product rank in every row |
| Nakayama x coil | 4 | maximum = product rank in every row |

Thus all 78 unrestricted mixed graphs have maximum clique exactly equal to
the product rank.  In particular, none has a clique of size
`rank(A) rank(B)+1`.  Any dimension- or strong-separation graph is a subgraph,
so none of these mixed word families gives a boundedness counterexample.

The largest row is the product of the 20-letter rank-six Nakayama pool with
the 26-letter coil pool: its 520-word graph has maximum clique 36.

## Computation

Run from the repository root:

```text
uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_pool_scan.py --solver .research-scratch/boundedness-counterexample/tensor-word-capacity/MoMC --output data/boundedness-counterexample/mixed-tensor-pool-capacity-gf2.json --workers 4 --timeout 180
```

The factor Hom and Ext relations are inherited from the durable QPA relation
tables named in the output.  Actual algebra, module, Hom, Ext, and syzygy
computations in those tables use the source-faithful QPA Rust engine through
the Python `qpa` API, for right modules over `GF(2)`.

The exact graph solver is MoMC2016 by Chu-Min Li and Hua Jiang, using the
authors' revised 2019 source at
`https://www.mis.u-picardie.fr/~cli/MoMC2016.c`, SHA-256
`ffe9251b95853997e43426a401c0c8e0d4eb8488375d9e753286bd60aebd3ccd`,
compiled on `x86_64` with GCC 11.4.0 by

```text
gcc -O3 -DNDEBUG -DMOMC MoMC2016.c -o MoMC -lm
```

The machine-readable output records every pool, pair, vertex and edge count,
exact maximum, and solver status.  All 78 rows completed; none timed out.

## Limitations

This is a finite pool statement.  It does not cover arbitrary modules over
the factor or tensor-product algebras, two copies of the same pool, pools not
listed above, or tensor words with three or more different factors.

## Canonical implications

Combining two different recorded directed Ext geometries does not break the
exact-rank boundary.  Repeating pairwise products among these 13 pools has no
expected value; a mixed continuation needs a new factor pool or a predicted
higher-factor mechanism.
