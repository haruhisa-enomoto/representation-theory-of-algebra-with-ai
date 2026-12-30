# Mixed triples containing rank-four GF(2) pools

Date: 2026-07-22T15:31:38+09:00
Agent: codex
Status: verified-computationally

## Scope

Start with the eleven recorded pools of algebra rank at most four:

- eight rank-three hereditary pools;
- the complete rank-three Nakayama pool `[5,6,6]`; and
- the complete rank-four Nakayama pools `[3,4,4,4]` and `[3,4,3,4]`.

Claim 26 closes the 84 triples using only rank-three factors.  The present
calculation covers every remaining unordered triple of distinct pools, so
every row contains at least one of the two rank-four pools.  All factors are
split `GF(2)` algebras, their inherited all-degree syzygy closures are
resolved, and every elementary End-residue is split.

## Result

There are 81 rank-four-containing triples:

- 72 have product rank 36; and
- nine contain both rank-four pools and have product rank 48.

Their unrestricted tensor-word graphs range from 576 to 1,680 vertices.
Every graph has exact maximum clique equal to its product rank.  The lower
bound is supplied by tensor products of indecomposable projectives.  The
unrestricted graphs impose no isomorphism filter and therefore overcount
possible basic tensor summands, so none yields a boundedness counterexample.

Together with claim 26, all `binomial(11,3)=165` triples of distinct pools
among the eleven rank-at-most-four pools stop exactly at product rank.

## Computation

Run from the repository root:

```text
uv run python experiments/boundedness-counterexample/tensor-word-capacity/mixed_rank4_containing_triple_scan.py --solver .research-scratch/boundedness-counterexample/tensor-word-capacity/MoMC --output data/boundedness-counterexample/mixed-rank4-containing-triple-capacity-gf2.json --workers 4 --timeout 60
```

The factor Hom and Ext relations are inherited from the QPA relation tables
used in claims 22, 23, and 25.  The exact graph solver is MoMC2016 by Chu-Min
Li and Hua Jiang, using the authors' revised 2019 source at
`https://www.mis.u-picardie.fr/~cli/MoMC2016.c`, SHA-256
`ffe9251b95853997e43426a401c0c8e0d4eb8488375d9e753286bd60aebd3ccd`,
compiled with GCC 11.4.0 by

```text
gcc -O3 -DNDEBUG -DMOMC MoMC2016.c -o MoMC -lm
```

All 81 exact decisions completed without a timeout.  The machine-readable
output records every triple, graph size, edge count, exact maximum, and
solver status.

## Limitations

This covers triples of three distinct pools among the eleven displayed
rank-at-most-four pools.  It does not cover repeated factors, arbitrary
modules, the rank-six Nakayama or coil pools, or four and more factors.  A
broader pilot reached exact product rank in several rank-six rows but hit a
five-minute timeout in the first hard coil row, so no rank-six triple scope
is claimed.

## Canonical implications

No pairwise-to-triple capacity break occurs anywhere in the complete
recorded rank-at-most-four mixed scope.  Rank-six triples require a new
symmetry reduction or a construction-level reason to expect a break, rather
than a blanket enlargement.
