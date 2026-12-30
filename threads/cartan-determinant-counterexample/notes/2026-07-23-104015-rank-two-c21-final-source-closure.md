# Rank-two `c=21` final original-source closure over `GF(2)`

Date: 2026-07-23T10:40:15+09:00
Agent: codex
Status: verified-computationally

## Outcome and exact scope

The original 148-seed rank-two source has exactly one cell with 21 tail
coordinates and no cell with more.  It is source seed index 50 on the `(2,2)`
quiver, with source Cartan matrix `[[5,4],[4,3]]`, dimension 16, Loewy length
four, and 11 minimal tips.

All `2^21=2,097,152` coefficient assignments over `GF(2)` were enumerated:

```text
2,064,384 admissible
  163,372 admissible with Cartan determinant -1
      132 fixed-tip
  163,240 changed-tip
    1,300 actually inhomogeneous
```

Every determinant-`-1` point has a QPA-verified reachable cycle of
nonprojective indecomposable syzygy summands for right modules over both `A`
and `A^op`.  All 326,744 orientation certificates are two-cycles.  No search
hit its bounds of 128 nodes or 128 expansions; the observed maxima were seven
nodes, four expansions, and discovery depth two.

There are 186 literal completely reduced presentation groups, with
multiplicity distribution

```text
1: 132 groups,  28: 30 groups,  56: 20 groups,  40320: 4 groups.
```

These counts are parameter points and literal reduced presentations, not
isomorphism classes of algebras.

## Structural partition

The exact arrow-count-support classification of the 163,372 points is

```text
162,266 positive integral arrow weight
    457 recursive Saorin guard only
    649 neither stored structural certificate
```

Ordinary path length grades 162,072 points; general positive arrow weights add
194.  The 154 support patterns divide as 46 positive-weight, 16 guard-only,
and 92 neither.  The largest stored weight component is seven.  The QPA cycle
closure is independent of this structural partition.

## Cumulative closure

With this layer included, the exact disjoint totals are

| Package | Cells | Ambient | Admissible | `det=-1` | Fixed | Changed | Actually inhomogeneous |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original-source nonempty `c=7,...,21` | 106 | 3,746,816 | 3,648,634 | 436,035 | 2,467 | 433,568 | 14,344 |
| Higher-coordinate total including omitted `(2,3),(3,3)` `c=7,8` | 306 | 3,785,856 | 3,684,886 | 450,451 | 15,623 | 434,828 | 16,809 |
| All recorded `GF(2)` ambient boxes | 577 | 3,794,992 | 3,693,223 | 455,261 | 20,076 | 435,185 | 17,200 |

All 910,522 orientation tests are cycle-certified.  The source has no
`c=17` or `c=20` cell and no coordinate count above 21, so this is the final
original-source layer, not merely a checkpoint through a chosen cutoff.

## Computation and evidence boundary

The QPA preflight passed.  The exhaustive cycle and structural computations
were partitioned into the eight disjoint assignment-index ranges
`i*262144,(i+1)*262144)`, `i=0,...,7`.  Assignment indices use big-endian
binary order, exactly matching `itertools.product((0,1),repeat=21)`.

The cycle chunks had a sum of elapsed times of 6,266.20 seconds and a maximum
single-chunk time of 806.74 seconds.  The structural chunks had a sum of
elapsed times of 3,446.27 seconds and a maximum of 453.93 seconds.  These are
elapsed wall-time measurements summed across chunks, not CPU-time claims.

The canonical compact artifacts are

- [`two-point-original-ambient-c21-gf2.json`;
- `two-point-original-c21-weight-guards-gf2.json`.

The first is an aggregate: its per-point cycle records were omitted only after
the partitioned QPA runs had verified them.  It preserves every chunk path,
range, and hash, together with the core-program hash and aggregate arithmetic.
The structural artifact preserves all 154 support certificates and the same
partition provenance.  The scratch aggregate checker reopened and hashed all
16 chunks, checked exact contiguous coverage, presentation multiplicities,
cross-artifact arithmetic, every positive weight, and every recursive-guard
step.  It passed on the canonicalized artifacts.  The maintained small
[`weight checker`](../../../experiments/cartan-determinant-counterexample/verify-two-point-original-c14-weight-guards.py)
also passed directly on the canonical structural artifact.

The actual partitioned run used the following exact core hashes:

```text
0662e276f880416b2e7b264b37ac133f35db13cb9ecdf7f9ad0245e8a2248da7  cycle core
79df3cf79c421e97d001c0319f97cabac7bf8d1778b49b7157523c9a6507aee7  structural core
dc40eb923549681f0e743acb32cf4652c1d2d147144e1a68aac38af179faaa88  precanonical merged cycle artifact
64b921519bf216767dcdcbfa115a0c3fda5579b7879fc461c359fa8f1979a658  precanonical merged structural artifact
```

After adding `c=21` assertions and canonicalization metadata, the tracked
hashes are

```text
4b45128c838556e44ef719b2a2014cc832374f68eaaae3041b757397ff4958fb  maintained cycle program
125f896f169cc976a8045108f213dd86125c2d7204a5837f922f3dce21d1d3c6  maintained structural program
821c6d33a00aec818b6963abb0ccc8e311c72bd10aa684a3b212aa3f3d8bdb22  maintained structural checker
ed5d32fecbe5f407cb990aec39460b2354db4f66b15b0f9c36302916674ef52b  canonical cycle aggregate
ec968af3d5f58d54120157ae67cc20da0247f761f7aa340824a09d3afa3172f1  canonical structural artifact
```

Software and conventions: Python 3.12.11, `qpa-rust` Python package 0.1.0,
`GF(2)`, left-to-right path products, and QPA right modules for both `A` and
`A^op`.  The internal `rank2_c21` agent performed the partitioned computation;
`c21_checkpoint_audit` independently checked the manifests and arithmetic;
the lead verified and canonicalized both returns.

No literature lookup was needed.  The standing literature route remains the
local catalog followed immediately by the Benson archive when the needed
source is absent or public retrieval is troublesome.

## Canonical implications

- Extend claim 21 through `c=21` and mark the entire original-source `GF(2)`
  frontier closed.
- Remove `c=21` from the live opportunities.
- Continue at the arbitrary-field dimension-16 structural frontier; this
  finite `GF(2)` coefficient closure supplies no counterexample and does not
  classify other charts or fields.
