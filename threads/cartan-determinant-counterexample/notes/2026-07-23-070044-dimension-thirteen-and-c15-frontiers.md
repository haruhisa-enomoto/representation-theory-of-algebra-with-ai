# Dimension-thirteen irreducible frontier and rank-two c=15 closure

Date: 2026-07-23T07:00:44+09:00
Agent: codex
Status: proved/agent (structural exclusions); verified-computationally (finite enumerations)

## Dimension 13 with exactly three simples

The genuinely new split-basic three-simple frontier at dimension 13 is the
strongly connected, or irreducible, frontier.  A reducible
finite-global-dimension algebra with determinant `-1` has a determinant-`-1`
two-simple diagonal block.  Claim 15 makes that block at least
12-dimensional; the remaining singleton block has dimension one.  At total
dimension 13 every off-diagonal corner must therefore vanish.  Hence the
reducible case is exactly

```text
B direct_product k,
```

where `B` is a dimension-12 two-simple determinant-`-1` candidate.  It is the
inherited rank-two problem, not a new irreducible three-simple case.

### Exact irreducible enumeration

For strongly connected loopless quivers, exhaustive enumeration gives

```text
43,758 Cartan compositions
 -> 1,362 labeled determinant-minus-one Cartan matrices
 -> 20,370 labeled strongly connected (C,R) pairs
 -> 5,802 after left/right Omega^2 nonnegativity
 -> 1,764 after J^3 radical-corner capacity
 -> 148 pair orbits and 31 Cartan orbits.
```

Orbit sizes provide an exact checksum:

```text
146*12 + 2*6 = 1,764.
```

The 148 representatives have respectively `2,46,76,24` pair orbits with
`4,5,6,7` arrows.  An earlier independent implementation in the maintained
low-dimensional frontier produced exactly the same canonical pair set.

### Field-independent structural pruning

In disjoint order, the 148 pair orbits split as

```text
49  pure-self second-syzygy exclusions,
24  further claim-19 radical-support exclusions,
60  further support-forced positive-weight exclusions,
15  residual pair orbits.
```

The positive-weight filter is universal for the recorded `(C,R)`, not a
finite-field coefficient sample.  Put

```text
H_ts = C_ts - delta_ts - R_st = dim e_t J^2 e_s.
```

Every nonzero path has positive `H` for each contiguous subpath of length at
least two.  Here `dim J=10`, so `J^11=0`.  The verifier enumerates every
vertex walk of lengths 2 through 10 that passes this support condition and
finds positive integral weights on directed arrow types such that all
supported walks in each fixed endpoint corner have one total weight.

For any admissible ideal, unsupported paths and paths of length at least 11
already belong individually to the ideal.  Every remaining term in one
endpoint corner has the recorded common weight.  Endpoint decomposition uses
degree-zero vertex idempotents, so every relation splits into homogeneous
relations.  Thus the ideal is homogeneous over any field, its positive-degree
part is the radical, and Wilson excludes determinant `-1` at finite global
dimension.

All 129 stored positive-weight certificates were independently rechecked by
a separate exact rational feasibility implementation.  The 15 residual
zero-based pair indices are

```text
24, 26, 27, 32, 33, 43, 48, 61, 62, 75, 76, 79, 88, 143, 144.
```

Eleven have no support-compatible path beyond length three and are the first
targets for radical-layer/transvection arguments.  Rows 43 and 48 allow
length four but not five.  Rows 24 and 27 retain a coarse alternating
two-cycle and require a presentation-level or sharper radical-layer attack.
Failure of the directed-arrow-type weight test does not assert that these 15
rows have no other positive grading.

## Original rank-two c=15 stratum over GF(2)

The original source has four `c=15` cells, all on the `2 x 2` arrow quiver.
The complete pass examined

```text
4*2^15 = 131,072
```

assignments.  Exactly 125,472 are admissible and 26,264 have determinant
`-1`; 168 retain the source tips, 26,096 change tips, and 1,236 have an
actually inhomogeneous completely reduced basis.

Every determinant-`-1` point has a QPA syzygy-summand cycle for both `A` and
`A^op`, with no bound hit.  The per-cell determinant-negative counts are

```text
10,192, 2,728, 10,584, 2,760.
```

Across 52,528 orientation checks, cycle lengths have distribution

```text
length 1:21,  length 2:52,489,  length 3:2,  length 4:16.
```

Certification uses at most 12 nodes, eight expansions, and discovery depth
three.  There are 352 literal completely reduced presentation groups.

The separate structural classification gives

```text
25,028  ordinary path-length homogeneous,
25,878  homogeneous for a positive integral arrow weight,
   102  additional recursive Saorin-guard certificates,
   284  neither structural certificate.
```

Thus 25,980 points have a grading/monoid exclusion, and only 284 rely
essentially on the cycle computation.  All 26,264 have cycles independently
of the structural classification.  The 213 relation-support patterns split
as 156 positive-weight, 14 guard-only, and 43 neither.

## Artifacts and audit

The dimension-13 verifier and certificate are

- [`three-simple-dimension13-structural-exclusion.py`](../../../experiments/cartan-determinant-counterexample/three-simple-dimension13-structural-exclusion.py);
- `three-simple-dimension13-structural-exclusion.json`.

The rank-two artifacts are

- the extended [`two-point-original-ambient-c7-c12-gf2-python-qpa.py`](../../../experiments/cartan-determinant-counterexample/two-point-original-ambient-c7-c12-gf2-python-qpa.py)
  and `c=15` cycle manifest;
- the extended [`weight/guard classifier`](../../../experiments/cartan-determinant-counterexample/two-point-original-c14-weight-guards-gf2-python-qpa.py),
  its `c=15` certificates,
  and the [certificate checker](../../../experiments/cartan-determinant-counterexample/verify-two-point-original-c14-weight-guards.py).

The QPA computation uses the `qpa-rust` Python binding 0.1.0 over `GF(2)`,
left-to-right path products, and right modules for `A` and `A^op`.  QPA
preflight passed.  The deterministic cycle pass took 384.32 seconds
internally; the weight/guard pass took 140.58 seconds.  The compact artifacts
record the completed scratch hashes and current reproduction commands.

An independent read-only audit reimplemented the dimension-13 enumeration
and rational weight feasibility, reproduced all counts and the exact 15
survivors, and checked every stored certificate.  The stored c=15 guard
certificate checker recomputed every active pairwise monoid relation.

## Canonical implications

- A dimension-13 exactly-three-simple counterexample is either inherited as
  `B x k` from a dimension-12 rank-two counterexample or lies in one of 15
  irreducible `(C,R)` pair orbits.
- The original recorded rank-two source frontier is closed through `c=15`
  over `GF(2)`.
- The recorded rank-two `GF(2)` total rises to 571 cells, 518,192 raw
  assignments, 489,063 admissible assignments, and 80,381 determinant-`-1`
  points, all cycle-certified in both orientations.
