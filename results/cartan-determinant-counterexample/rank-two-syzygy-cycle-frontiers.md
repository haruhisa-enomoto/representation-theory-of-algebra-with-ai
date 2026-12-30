# Computation: rank-two syzygy-cycle frontiers

Date: 2026-07-23T04:21:34+09:00
Last updated: 2026-07-23T10:40:15+09:00
Agent: codex
Status: verified-computationally

## Outcome

No counterexample occurs in the finite scopes below.  Every admissible
determinant-`-1` parameter point, and every determinant-negative monomial
representative, has a directed cycle among reachable nonprojective
indecomposable syzygy summands.  QPA verifies the cycle for both the algebra
and its opposite, so every recorded algebra has infinite global dimension.

The ambient counts are raw coefficient assignments, not counts of distinct
algebras.  Fixed-tip status, changed-tip status, and actual inhomogeneity refer
to QPA's completely reduced Gröbner basis at the parameter point.

## Certificate

Starting at each nonprojective simple right module, the verifier repeatedly
computes the first syzygy, decomposes it into indecomposable summands, discards
projective summands, and interns the remaining modules using QPA isomorphism
tests.  An edge `M -> N` records that QPA found a module isomorphic to `N`
as a direct summand of `Omega(M)`.  Access edges are thereby established by
decomposition and isomorphism tests.  Every displayed cycle edge is rechecked
with QPA's direct-summand predicate; the `(2,3),(3,3)` `c=7,8` verifier
also independently rechecks every retained access edge.

A reachable directed cycle forces infinite projective dimension: finite
projective dimension would strictly decrease across every edge and could not
return to its starting module.  The searches are bounded in the programs, but
no recorded case reaches a bound.

The `c=5,6` artifact is compact.  It serializes the access and cycle node
dimension vectors and edge discovery counts, while its exact command
regenerates the modules and independently rechecks all retained edges.

## Monomial representatives over GF(2)

| Package | Representatives | Direct cycles | Opposite cycles | Unresolved |
|---|---:|---:|---:|---:|
| Previously recorded `(1,2),(1,3),(1,4),(2,2)` seeds | 148 | 148 | 148 | 0 |
| Omitted `(2,3)` and `(3,3)` representatives | 931 | 931 | 931 | 0 |
| **Total** | **1,079** | **1,079** | **1,079** | **0** |

The omitted enumeration is exact for these stated universes:

- `(2,3)`: all finite factorial normal-path languages of total dimension at
  most 16, filtered to determinant `-1`, give 347 representatives up to
  parallel-arrow symmetry, vertex/opposite symmetry as applicable;
- `(3,3)`: the dimension-16 target Cartan matrices `[[3,4],[4,5]]` and its
  vertex swap give 584 representatives under the same normalization.

The 931 monomial presentations were reconstructed in QPA; all cycle
certificates occur within nine interned module classes.

## Ambient coefficient boxes over GF(2)

| Disjoint package | Cells | Ambient | Admissible | `det=-1` | Fixed | Changed | Actually inhomogeneous |
|---|---:|---:|---:|---:|---:|---:|---:|
| `(1,2),(1,3),(1,4),(2,2)`, `c=1..6` | 42 | 1,128 | 952 | 306 | 178 | 128 | 55 |
| Dimension-16 `(2,3)`, `c=1..4` | 41 | 478 | 416 | 316 | 290 | 26 | 18 |
| Dimension-16 `(3,3)`, `c=1..4` | 48 | 586 | 541 | 433 | 433 | 0 | 22 |
| Dimension-16 `(2,3),(3,3)`, `c=5,6` | 140 | 6,944 | 6,428 | 3,755 | 3,552 | 203 | 296 |
| `(1,2),(1,3),(2,2)`, `c=7..12` | 75 | 76,800 | 70,938 | 13,859 | 943 | 12,916 | 1,420 |
| `(2,2)`, `c=13` | 10 | 81,920 | 78,080 | 6,448 | 244 | 6,204 | 751 |
| `(2,2)`, `c=14` | 11 | 180,224 | 169,984 | 14,584 | 520 | 14,064 | 1,708 |
| `(2,2)`, `c=15` | 4 | 131,072 | 125,472 | 26,264 | 168 | 26,096 | 1,236 |
| `(2,2)`, `c=16` | 2 | 131,072 | 124,928 | 5,836 | 44 | 5,792 | 227 |
| `(2,2)`, `c=18` | 2 | 524,288 | 506,944 | 165,032 | 376 | 164,656 | 7,496 |
| `(2,2)`, `c=19` | 1 | 524,288 | 507,904 | 40,640 | 40 | 40,600 | 206 |
| `(2,2)`, `c=21` | 1 | 2,097,152 | 2,064,384 | 163,372 | 132 | 163,240 | 1,300 |
| Dimension-16 `(2,3),(3,3)`, `c=7,8` | 200 | 39,040 | 36,252 | 14,416 | 13,156 | 1,260 | 2,465 |
| **Total** | **577** | **3,794,992** | **3,693,223** | **455,261** | **20,076** | **435,185** | **17,200** |

Every one of the 455,261 determinant-`-1` points has a cycle certificate in
both orientations. Thus there are 910,522 certified orientation tests, zero
bound hits, and zero survivors.

For `(2,3)`, the boxes use each source orbit's stored representative chosen
to retain a long deformable tip.  For `(3,3)`, each canonical signature is
renormalized to minimize all tail coordinates.  Accordingly `c` describes
the coordinate count of the recorded representative; it is not an invariant
of an algebra.

For the new `c=5,6` package alone, the determinant-`-1` points split as 203 of
dimension 12 and 3,552 of dimension 16.  Across its 7,510 orientation
certificates the cycle-length distribution is

```text
length 1: 499,   length 2: 6246,   length 3: 636,   length 4: 129.
```

Certification used at most 12 interned nodes, eight expansions, and discovery
depth three, below the recorded limits of 256 nodes and 256 expansions.

The original four-quiver source frontier is completely closed through its
maximum coordinate count 21, with no `c=17` or `c=20` cell. Its nonempty
`c=7,...,21` layers have 106 cells and 3,746,816 assignments; all 436,035
admissible determinant-`-1` points cycle on both sides. The source has no
`(1,4)` cell in this coordinate range, and all
`c=13,14,15,16,18,19,21` cells are on the `(2,2)` quiver.

The `c=14` layer alone has 11 cells and 180,224 assignments.  Its 14,584
determinant-`-1` points include 1,708 whose actual completely reduced basis
is inhomogeneous.  Across both orientations, the cycle-length distribution is

```text
length 1: 8,   length 2: 29124,   length 3: 8,
length 4: 24,  length 5: 4.
```

Certification uses at most ten nodes, eight expansions, and depth three.
Separately, exact arrow-count certificates show that 13,630 points admit a
positive integral arrow weight and another 343 admit a recursive Saorin
guard sequence.  The remaining 611 points rely on the cycle computation;
all 14,584 have cycles independently of this grading classification.

The `c=15` layer has four cells and 131,072 assignments.  Its 26,264
determinant-`-1` points include 1,236 whose actual completely reduced basis
is inhomogeneous.  Across both orientations, cycle lengths have distribution

```text
length 1: 21,   length 2: 52489,   length 3: 2,   length 4: 16.
```

Certification uses at most 12 nodes, eight expansions, and depth three.
Positive integral arrow weights exclude 25,878 points structurally, and
recursive Saorin guards add 102; only 284 rely on the cycle computation.
Again every point has a cycle independently of this classification.

The `c=16` layer has two cells and 131,072 assignments.  Its 5,836
determinant-`-1` points include 227 whose actual completely reduced basis is
inhomogeneous.  All 11,672 orientation cycles have length two; certification
uses at most seven nodes, six expansions, and depth three.  Positive integral
arrow weights exclude 5,630 points structurally, recursive Saorin guards add
98, and 108 rely on the cycle computation.  There is no `c=17` source cell;
the next nonempty layer is `c=18`, with two cells.

The `c=18` layer has two cells and 524,288 assignments. Its 165,032
determinant-`-1` points include 7,496 whose actual completely reduced basis
is inhomogeneous. Across both orientations, cycle lengths have distribution

```text
length 2: 329996,   length 4: 60,   length 6: 8.
```

Certification uses at most 13 nodes, ten expansions, and depth four.
Positive integral arrow weights exclude 161,001 points structurally and
recursive Saorin guards add 1,274; only 2,757 rely on the cycle computation.
Again every point has cycles independently of this classification. The next
nonempty original-source layer is the one-cell `c=19` layer.

The `c=19` layer has one cell and 524,288 assignments. Its 40,640
determinant-`-1` points include 206 whose actual completely reduced basis is
inhomogeneous. All 81,280 orientation certificates are two-cycles;
certification uses at most six nodes, four expansions, and depth two.
Positive integral arrow weights exclude 40,453 points structurally,
recursive Saorin guards add 89, and 98 rely on the cycle computation. Every
point has cycles independently of this classification. There is no `c=20`
cell.

The final `c=21` layer has one cell and 2,097,152 assignments. Its 163,372
determinant-`-1` points include 1,300 whose actual completely reduced basis
is inhomogeneous. All 326,744 orientation certificates are two-cycles;
certification uses at most seven nodes, four expansions, and depth two.
Positive integral arrow weights exclude 162,266 points structurally and
recursive Saorin guards add 457; 649 rely on the cycle computation. The
source contains no coordinate layer above 21.

The omitted `(2,3),(3,3)` frontier is now closed through coordinate count
eight.  Its `c=7,8` layers have 200 cells and 39,040 assignments; all 14,416
admissible determinant-`-1` points cycle on both sides.  Six changed-tip
`c=8` points have dimension 11, but each has a two-cycle in both
orientations and hence infinite global dimension.

## Cross-field audit over GF(3)

The 23 combinatorial cells selected in the earlier four-quiver frontier have
coordinate distribution

```text
c=1: 4,       c=2: 4,       c=3: 4,       c=4: 11.
```

Their complete `GF(3)` boxes contain 1,047 assignments.  QPA rebuilt every
presentation over the prime field with coefficient representatives `0,1,2`:

| Ambient | Admissible | `det=-1` | Fixed | Changed | Actually inhomogeneous | Both-orientation cycles |
|---:|---:|---:|---:|---:|---:|---:|
| 1,047 | 847 | 283 | 157 | 126 | 36 | 283 |

The admissible determinant distribution is

```text
-4: 2,   -2: 36,   -1: 283,   0: 220,   1: 54,   2: 150,   3: 102.
```

All 566 orientation tests have cycles, with no bound hit.  This is exhaustive
inside the 23 recorded cells only; it is not a classification of all
two-simple presentations over `GF(3)`.

## Implementation and artifacts

Backend: `qpa-rust` Python binding `0.1.0`.  Path products are read left to
right.  The module calculations use right modules for both `A` and `A^op`.
The computations are deterministic.

Monomial-cycle artifacts:

- [`two-point-monomial-seed-syzygy-cycles-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-monomial-seed-syzygy-cycles-gf2-python-qpa.py)
  and `two-point-monomial-seed-syzygy-cycles-gf2.json`;
- [`omitted-two-point-monomial-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/omitted-two-point-monomial-gf2-python-qpa.py)
  and `omitted-two-point-monomial-gf2.json`.

Ambient artifacts:

- [`two-point-ambient-c1-c6-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-ambient-c1-c6-gf2-python-qpa.py)
  and `two-point-ambient-c1-c6-gf2.json`;
- [`two-point-2x3-dim16-c1-c4-ambient-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-2x3-dim16-c1-c4-ambient-gf2-python-qpa.py)
  and `two-point-2x3-dim16-c1-c4-ambient-gf2.json`;
- [`three-by-three-dim16-ambient-c1-c4-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/three-by-three-dim16-ambient-c1-c4-gf2-python-qpa.py)
  and `three-by-three-dim16-ambient-c1-c4-gf2.json`;
- [`two-point-dim16-ambient-c5-c6-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-dim16-ambient-c5-c6-gf2-python-qpa.py)
  and `two-point-dim16-ambient-c5-c6-gf2.json`;
- [`two-point-original-ambient-c7-c12-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-original-ambient-c7-c12-gf2-python-qpa.py)
  with the `c=7,...,12` manifest
  and the `c=13`
  `c=14`,
  `c=15`,
  `c=16`,
  `c=18`,
  `c=19`,
  and `c=21`
  manifests;
- [`two-point-original-c14-weight-guards-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-original-c14-weight-guards-gf2-python-qpa.py),
  its `c=14` grading certificates,
  the `c=15` grading certificates,
  the `c=16` grading certificates,
  the `c=18` grading certificates,
  the `c=19` grading certificates,
  the `c=21` grading certificates,
  and the [small certificate checker](../../experiments/cartan-determinant-counterexample/verify-two-point-original-c14-weight-guards.py);
- [`two-point-dim16-ambient-c7-c8-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-dim16-ambient-c7-c8-gf2-python-qpa.py)
  and `two-point-dim16-ambient-c7-c8-gf2.json`;
- [`two-point-ambient-c1-c4-gf3-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-ambient-c1-c4-gf3-python-qpa.py)
  and `two-point-ambient-c1-c4-gf3.json`.

The per-run JSON artifacts record exact reproduction commands, coefficient
field, module side, path conventions, scope, and search bounds.  The new
higher-coordinate compact manifests additionally preserve the completed full
output hashes and storage paths, distinguish compact aggregate regeneration
from full-certificate regeneration, and hash the promoted verifier.

## Canonical implications

The syzygy-cycle filter closes every recorded source cell through the maximum
`c=21` layer in the original `(1,2),(1,3),(1,4),(2,2)` frontier and through
`c=8` in the omitted `(2,3),(3,3)` frontier over `GF(2)`, together with the first
cross-field `c<=4` audit over `GF(3)`.  This does not exclude
higher-coordinate charts, different combinatorial cells, other fields,
non-split algebras, or algebras with more than two simples.
