# Dimension-twelve three-simple closure and rank-two c=14 closure

Date: 2026-07-23T06:41:05+09:00
Agent: codex
Status: proved/agent (dimension-12 theorem); verified-computationally (finite enumerations)

## Exactly three simples in dimension 12

Let `A` be split basic over an arbitrary field, with exactly three simple
modules, finite global dimension, and `det C(A)=-1`.  Then

```text
dim_k A >= 13.
```

The exact dimension-12 necessary enumeration begins with all nonnegative
`3 x 3` Cartan matrices of total dimension 12 and determinant `-1`, and all
loopless strongly connected arrow matrices bounded by their radical corners.
It then imposes nonnegative left and right second-syzygy vectors and the
radical-corner capacity needed for `J^3!=0`.  The labeled count chain is

```text
24,310 Cartan compositions
   576 determinant-minus-one Cartan matrices
 4,044 strongly connected (C,R) pairs
 1,308 after left/right Omega^2 nonnegativity
   324 after J^3 radical-corner capacity.
```

Up to simultaneous vertex relabeling and opposite algebra, the last set has
exactly 28 pair orbits and six Cartan orbits.  The first field-independent
filters divide them as follows:

```text
12  force a pure self second syzygy for A or A^op
 4  cannot support the radical power required by claim 19
 6  admit a positive radical grading
 6  require a coefficient-cell audit.
```

The six remaining zero-based pair indices are `0,5,8,9,14,17` in the JSON
certificate.

### Exhaustion of all normal languages

For a fixed `(C,R)`, put `B=dim J^2`, the number of normal paths above the
arrows.  If a normal word has length `L`, factoriality supplies a distinct
normal contiguous word at each length `2,...,L`.  Therefore

```text
L-1 <= B.
```

This gives an all-length cutoff for each row.  Exhaustive recursion through
that cutoff gives exactly 28 fixed-label normal-language cells, distributed
over the six rows as

```text
1, 1, 4, 4, 12, 6.
```

Their tail-coordinate distribution is

```text
c=0:5,  c=1:9,  c=2:9,  c=3:4,  c=4:1,
```

so there are 107 zero/nonzero coordinate-support patterns.

The overlap calculation is over the integer polynomial ring.  Before
primitive normalization, every nonzero load-bearing remainder is a signed
monomial with unit coefficient.  Only two cells have nonzero overlap ideals:

```text
row 5, cell 0: x0=0,
row 8, cell 3: x0*x1=0.
```

Exact rational feasibility finds positive integral arrow weights for 104 of
the 107 support patterns.  The three exceptions are precisely

```text
row 0: x0 nonzero,
row 5: x0 nonzero,
row 8: x0 and x1 both nonzero.
```

The last two violate the displayed characteristic-independent overlap
equations.  In row 0, write `u=a3*a1`.  The exceptional relation is
`u^2=x0*u`, with `u` a nonzero normal path.  If `x0` is nonzero then
`x0^(-1)u` is a nonzero idempotent in the arrow ideal, contradicting
admissibility.  Equivalently, no power of `u` vanishes.

For row 5 one may also see the overlap directly.  The sole deformation is

```text
a0*a3*a1*a3 = x0*(a0*a3),
```

and the monomial relation `a1*a3*a1=0` forces, after the corresponding
overlap reduction, `x0*(a0*a3*a1)=0`.  The latter path is normal and nonzero,
so `x0=0` over every field.

Every allowed support therefore has a positive weight making its completely
reduced relations homogeneous.  The positive-degree part is the radical, so
Wilson's theorem excludes determinant `-1` at finite global dimension.  This
proves the arbitrary-field dimension lower bound 13.

The QPA `GF(2)` audit is a corroborating finite computation, not a field
restriction on the proof.  Among all 107 binary assignments, 105 retain the
prescribed tips, one of those is nonadmissible, and two acquire extra tips.
All 104 admissible fixed-tip points are positively weight-graded; 63 are
already path-length homogeneous and 41 are genuinely path-length
inhomogeneous.

## Original rank-two c=14 stratum over GF(2)

The original source has eleven `c=14` cells, all on the `2 x 2` arrow quiver.
The complete deterministic run examined all

```text
11*2^14 = 180,224
```

coefficient assignments.  Exactly 169,984 are admissible and 14,584 have
Cartan determinant `-1`.  Of those, 520 retain the source tips and 14,064
change tips; 1,708 have an actually inhomogeneous completely reduced basis.

Every determinant-`-1` point has a QPA-verified reachable directed cycle
among nonprojective indecomposable syzygy summands for both `A` and `A^op`.
There are no bound hits and no survivors.  Across the 29,168 orientation
checks, cycle lengths have distribution

```text
length 1:8,  length 2:29,124,  length 3:8,
length 4:24, length 5:4.
```

Certification used at most ten interned nodes, eight expansions, and
discovery depth three.  The per-cell determinant-negative counts are

```text
64, 40, 144, 520, 368, 112, 336, 5008, 5248, 1376, 1368.
```

The completely reduced relations fall into 544 arrow-count support patterns.
Exact certificates split the 14,584 points as follows:

```text
12,876  ordinary path-length homogeneous
13,630  homogeneous for some positive integral arrow weight
   343  additional recursive Saorin-guard certificates
   611  neither grading certificate.
```

Thus 13,973 points have a sufficient Wilson or Saorin grading exclusion, and
only the remaining 611 rely essentially on the syzygy-cycle computation.
All points have cycles independently of this classification.  The recursive
guard theorem and its literature bridge are proved in
[`2026-07-23-063955-recursive-guard-and-grading-obstruction.md`](2026-07-23-063955-recursive-guard-and-grading-obstruction.md).

## Reproduction and audit

The dimension-12 artifacts are:

- [`three-simple-dimension12-structural-exclusion.py`](../../../experiments/cartan-determinant-counterexample/three-simple-dimension12-structural-exclusion.py)
  and its JSON;
- [`three-simple-dimension12-complete-gf2-python-qpa.py`](../../../experiments/cartan-determinant-counterexample/three-simple-dimension12-complete-gf2-python-qpa.py)
  and its JSON.

The rank-two artifacts are:

- the extended [`two-point-original-ambient-c7-c12-gf2-python-qpa.py`](../../../experiments/cartan-determinant-counterexample/two-point-original-ambient-c7-c12-gf2-python-qpa.py)
  and the compact `c=14` JSON;
- [`two-point-original-c14-weight-guards-gf2-python-qpa.py`](../../../experiments/cartan-determinant-counterexample/two-point-original-c14-weight-guards-gf2-python-qpa.py),
  its certificate JSON,
  and the small [certificate checker](../../../experiments/cartan-determinant-counterexample/verify-two-point-original-c14-weight-guards.py).

The QPA computations use the `qpa-rust` Python binding 0.1.0, `GF(2)`,
left-to-right path products, and right modules for `A` and `A^op` in the
syzygy computation.  QPA preflight passed.  The dimension-12 enumerator was
independently compared with the maintained `stratum(12)` implementation.  A
separate audit reproduced all 28 pair orbits and all 107 binary points and
checked the row-0, row-5, and row-8 arbitrary-field arguments.

## Canonical implications

- Every split basic exactly-three-simple counterexample has dimension at least
  13 over an arbitrary field.
- The original recorded rank-two source frontier is closed through `c=14`
  over `GF(2)`.
- The recorded rank-two `GF(2)` total rises to 567 cells, 387,120 raw
  assignments, 363,591 admissible assignments, and 54,117 determinant-`-1`
  points, all cycle-certified in both orientations.
