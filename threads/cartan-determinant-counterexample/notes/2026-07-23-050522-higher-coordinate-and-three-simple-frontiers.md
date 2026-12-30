# Higher-coordinate rank-two and dimension-eleven three-simple frontiers

Date: 2026-07-23T05:05:22+09:00
Agent: codex

## Scope and outcome

This checkpoint closes two exact higher-coordinate `GF(2)` rank-two packages
and establishes the first exact three-simple dimension frontier.  It produces
no counterexample.

Every one of the 28,275 newly tested admissible rank-two determinant-`-1`
parameter points has a reachable syzygy-summand cycle for both the algebra and
its opposite.  Independently, a necessary-condition enumeration proves that a
split basic three-simple counterexample has dimension at least 11.  The 20
monomial realizations of its dimension-11 necessary patterns are also
cycle-certified on both sides over `GF(2)`.

## Original rank-two coefficient cells at c=7,...,12

The source is the 148-orbit four-quiver frontier from claim 7.  All recorded
cells with coordinate count from 7 through 12 were exhausted:

| `c` | Cells | Ambient | Admissible | `det=-1` | Fixed | Changed | Actually inhomogeneous `det=-1` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 14 | 1,792 | 1,602 | 376 | 118 | 258 | 23 |
| 8 | 15 | 3,840 | 3,396 | 813 | 129 | 684 | 88 |
| 9 | 17 | 8,704 | 7,648 | 1,614 | 216 | 1,398 | 230 |
| 10 | 15 | 15,360 | 14,116 | 3,876 | 232 | 3,644 | 434 |
| 11 | 5 | 10,240 | 9,672 | 2,292 | 100 | 2,192 | 224 |
| 12 | 9 | 36,864 | 34,504 | 4,888 | 148 | 4,740 | 421 |
| **Total** | **75** | **76,800** | **70,938** | **13,859** | **943** | **12,916** | **1,420** |

These layers contain cells only on the `(1,2)`, `(1,3)`, and `(2,2)`
alternating quivers; the source frontier has no `(1,4)` cell in this
coordinate range.  All 13,859 determinant-`-1` points have cycles in both
orientations, with no bound hit.  The maximum search use was 11 nodes, 10
expansions, and depth five.

The compact manifest is
two-point-original-ambient-c7-c12-gf2.json;
the promoted verifier is
[two-point-original-ambient-c7-c12-gf2-python-qpa.py](../../../experiments/cartan-determinant-counterexample/two-point-original-ambient-c7-c12-gf2-python-qpa.py).

## Omitted dimension-16 quivers at c=7,8

The `(2,3)` and `(3,3)` dimension-16 source frontiers were exhausted at
coordinate counts seven and eight:

| `c` | Cells | Ambient | Admissible | `det=-1` | Fixed | Changed | Actually inhomogeneous `det=-1` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 95 | 12,160 | 11,068 | 4,958 | 4,528 | 430 | 714 |
| 8 | 105 | 26,880 | 25,184 | 9,458 | 8,628 | 830 | 1,751 |
| **Total** | **200** | **39,040** | **36,252** | **14,416** | **13,156** | **1,260** | **2,465** |

All 14,416 points have independently rechecked access-path and cycle edges in
both orientations.  No search hit its 256-node or 256-expansion bound.  The
maximum actual use was 11 nodes, eight expansions, and depth three.

The determinant-`-1` dimension distribution is

```text
dimension 11: 6,   dimension 12: 1,254,   dimension 16: 13,156.
```

The six dimension-11 points are changed-tip points in one `(2,3)` cell and
all have two-cycles on both sides; they do not contradict the rank-two
dimension lower bound because their global dimension is infinite.

The compact manifest is
two-point-dim16-ambient-c7-c8-gf2.json;
the promoted verifier is
[two-point-dim16-ambient-c7-c8-gf2-python-qpa.py](../../../experiments/cartan-determinant-counterexample/two-point-dim16-ambient-c7-c8-gf2-python-qpa.py).

## Combined recorded rank-two closure

Adding these packages to claim 17, the recorded `GF(2)` ambient boxes now
contain

```text
546 cells,
124,976 raw assignments,
115,527 admissible assignments,
33,085 admissible determinant-minus-one assignments,
4,276 actually inhomogeneous determinant-minus-one assignments.
```

Every determinant-`-1` point has a cycle in both orientations.  These are
raw parameter counts, not counts of distinct algebras.  The original
`(1,2),(1,3),(1,4),(2,2)` source cells are closed through `c=12`; the
`(2,3),(3,3)` source cells are closed through `c=8`.  Higher-coordinate
source cells and unrecorded combinatorial charts remain open.

For the original package, access edges are established by the QPA
decomposition and isomorphism tests and every displayed cycle edge is
independently rechecked.  For the omitted package, every retained access and
cycle edge is independently rechecked.  In either case the directed cycle is
a valid infinite-projective-dimension certificate.

## Three-simple dimension frontier

For a split basic algebra with exactly three simples, finite global dimension,
and determinant `-1`, exact enumeration gives no compatible Cartan/quiver
pair through dimension 10.  At dimension 11 it gives 120 labeled pairs and 13
orbits under vertex relabeling and opposite, representing six Cartan orbits.

The reduction to strongly connected quivers uses the convex SCC triangular
decomposition: finite global dimension passes to its diagonal blocks, and a
reducible determinant-`-1` case of total dimension at most 11 would contain
a two-simple determinant-negative block of dimension at most 10, contrary to
claim 15.  The remaining filters are the strong no-loop theorem, nonnegative
left and right second-syzygy dimension vectors, and the necessary corner
capacity for `J^3 != 0`.

Exactly 12 of the 13 dimension-11 representatives admit monomial normal-path
languages.  There are 20 fixed-label languages and 13 conservative safe
symmetry orbits.  QPA checks all 20 over `GF(2)` and finds cycles for the
algebra and opposite in every case.  The exact matrices, algorithms, and
limitations are in
[three-simple-dimension-eleven-frontier.md](../../../results/cartan-determinant-counterexample/three-simple-dimension-eleven-frontier.md).

The general dimension-11 nonmonomial frontier remains open.

## Software and conventions

The exact QPA runs used the `qpa-rust` Python binding 0.1.0 over `GF(2)`.
Paths multiply left-to-right.  Module calculations use right modules for
`A` and `A^op`.  QPA preflight passed.  The compact manifests preserve the
completed full-output hashes and storage paths; the tracked programs contain
recorded-result assertions and commands for compact or full regeneration.

## Canonical implications

- The recorded rank-two `GF(2)` ambient closure extends to `c<=12` on the
  original source frontier and `c<=8` on the omitted `(2,3),(3,3)`
  frontier.
- A split basic three-simple counterexample has dimension at least 11; its
  dimension-11 Cartan/quiver necessary frontier consists of 13 pair orbits
  and six Cartan orbits.
- Every dimension-11 monomial realization is excluded; nonmonomial
  deformations of the 13 necessary patterns are now the lowest-dimensional
  three-simple split-basic frontier.
