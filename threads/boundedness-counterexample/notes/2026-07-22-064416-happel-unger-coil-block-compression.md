# Happel--Unger coil block compression stops at the reduced rank

Date: 2026-07-22T06:44:16+09:00
Agent: codex

## Construction

The Happel--Unger coil algebra used here is the rank-seven, dimension-21
`GF(2)`-algebra with arrows

```text
a:1->2, b:2->3, g:3->4, d:5->3, e:3->6, n:6->7
```

and relations

```text
abg=0, den=0, aben=0.
```

It has global dimension two.  The published indecomposable module `Z` has
dimension vector `(1,2,3,1,1,2,1)`, endomorphism dimension two, projective
dimension two, and is self-orthogonal.

For a set partition `pi` of the seven vertices define

```text
B_pi = (direct sum over blocks C of GF(2) * sum_{i in C} e_i) + J(A).
```

This unital subalgebra has rank equal to the number of blocks and dimension
`rank+14`.  It is presented with the same six arrows, whose endpoints are now
the blocks, the three original relations, and every spurious length-two
composition introduced by identifying two formerly distinct vertices.  The
QPA homomorphism sends each block vertex to the corresponding idempotent sum
and each arrow to itself.  Its image has dimension `rank+14`, equal to the
checked target dimension, so this presentation is the claimed subalgebra.

## Fixed-source sweep

Four self-orthogonal source modules were restricted along every proper vertex
partition:

1. `Z`;
2. the regular module, the sum of the seven indecomposable projectives;
3. the injective cogenerator, the sum of the seven indecomposable injectives;
4. the basic seven-summand sum
   `Z + P1 + P2 + P6 + I7 + M13 + M17`, where the last two labels refer to
   QPA's deterministic enumeration through total dimension four.

The 876 proper partitions split by target rank as follows.

| target rank | partitions | result for the four sources |
|---:|---:|---|
| 6 | 21 | `Z`: 6 certified, 15 rejected; regular: 1/20; injective cogenerator: 1/20; seven-summand sum: 0/21 |
| 5 | 140 | all rejected |
| 4 | 350 | all rejected |
| 3 | 301 | all rejected |
| 2 | 63 | all rejected |
| 1 | 1 | all rejected |

At rank six the largest certified basic restriction of either seven-summand
standard source has six summands.  Thus no fixed source becomes oversized.
There are no unresolved closures.

## Exact rank-six compatibility graphs

The one-pair identifications were then tested against a broader source pool:
`Z`, every indecomposable projective and injective, and every certified
self-orthogonal indecomposable enumerated through total dimension four.
Deduplication gives 32 source types.  In each of the 21 targets their
restrictions give 32 occurrences and 31 isomorphism types.

Between 22 and 26 restricted types certify as self-orthogonal.  Mutual
all-degree orthogonality gives between 102 and 152 compatibility edges.  An
exact maximum-clique computation returns six for every target, equal to the
target rank.  No closure is unresolved and no clique has size seven.

For the all-degree step, `self_orthogonal_closure` decomposes successive first
syzygies and closes their indecomposable isomorphism types.  It checks
`Ext^1` from the original module and every closure type to the target module.
Dimension shifting therefore covers every positive degree.  Cross-Ext edges
use the two certified closures in both directions.

## Reproducibility

The exact programs are
[`probe.py`](../../../experiments/boundedness-counterexample/happel-unger-coil/probe.py),
[`block_compression.py`](../../../experiments/boundedness-counterexample/happel-unger-coil/block_compression.py),
and
[`block_compression_clique.py`](../../../experiments/boundedness-counterexample/happel-unger-coil/block_compression_clique.py).
The complete aggregate and 21 case rows are in
`happel-unger-coil-block-compression-gf2.json`.

The QPA preflight passed before the computation.  The backend was `qpa-rust`
0.1.0 through its Python binding, Python 3.12.11, and Rust 1.88.0.  The field
was `GF(2)` and all modules were right modules.

## Canonical implications

- All proper block-idempotent restrictions of these four coil source sums are
  closed negatively.
- Every one-pair restriction compatibility graph from the 32-type source pool
  reaches rank six but does not exceed it.  Further work should change the
  Ext mechanism rather than repeat vertex identification on this source.
