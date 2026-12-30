# Mixed three-factor capacity across nine rank-three GF(2) pools

Date: 2026-07-22T15:12:40+09:00
Agent: codex
Status: verified-computationally

## Scope and motivation

Exact-rank capacity for every pair of directed Ext geometries does not
formally imply exact-rank capacity for a product of three; clique capacity can
be nonmultiplicative.  This computation tests that possible higher-factor
amplification for every unordered triple of distinct pools among:

- the eight recorded rank-three hereditary pools, with the `(2,2,0)` and
  `(2,2,1)` profiles taken through module dimension five and the other six
  through dimension four; and
- the complete ten-letter Nakayama pool for Kupisch series `[5,6,6]`.

All nine pools are over `GF(2)`, all inherited syzygy closures are resolved,
and every elementary endomorphism residue is split.

## Result

There are `binomial(9,3)=84` unordered triples.  Their unrestricted
three-factor word graphs have between 576 and 1,848 vertices.  Every graph
has exact maximum clique

```text
27 = 3 * 3 * 3,
```

attained by the tensor products of the three sets of indecomposable
projectives.  Since the unrestricted graphs impose no isomorphism filter,
they overcount possible basic tensor summands.  None of these 84 mixed
three-factor word families yields a boundedness counterexample.

## Computation

Run from the repository root:

```text
uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_rank3_triple_scan.py --solver .research-scratch/boundedness-counterexample/tensor-word-capacity/MoMC --output data/boundedness-counterexample/mixed-rank3-triple-capacity-gf2.json --workers 4 --timeout 240
```

The factor Hom and Ext relations are inherited from the durable QPA tables
named in claim 25.  The exact graph solver is MoMC2016 by Chu-Min Li and Hua
Jiang, using the authors' revised 2019 source at
`https://www.mis.u-picardie.fr/~cli/MoMC2016.c`, SHA-256
`ffe9251b95853997e43426a401c0c8e0d4eb8488375d9e753286bd60aebd3ccd`,
compiled with GCC 11.4.0 by

```text
gcc -O3 -DNDEBUG -DMOMC MoMC2016.c -o MoMC -lm
```

All 84 exact decisions completed without a timeout.  The machine-readable
output records the pool triple, graph size, edge count, exact maximum, and
solver status for every row.

## Limitations

This covers triples of three distinct pools in the displayed rank-three
list.  It does not cover repeated factors, arbitrary modules, the rank-four
or rank-six pools, or four and more tensor factors.

## Canonical implications

The first plausible Shannon-capacity-style escape from the pairwise
exact-rank boundary is absent throughout the complete recorded rank-three
mixed-triple scope.  A higher-factor continuation now needs new directed
geometry rather than another combination of these nine pools.
