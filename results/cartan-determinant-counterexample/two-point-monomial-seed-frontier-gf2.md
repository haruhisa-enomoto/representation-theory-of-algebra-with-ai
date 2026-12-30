# Computation: dimension-16 two-point monomial-seed frontier

Date: 2026-07-23T02:33:23+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For each alternating two-point quiver with `p` arrows `v0->v1` and `q`
arrows `v1->v0`, where

```text
(p,q) in {(1,2),(1,3),(1,4),(2,2)},
```

the computation enumerates every finite monomial algebra of total dimension
at most 16 whose normal language contains a quadratic path, through its
factorial language of normal paths.  The omitted radical-square-zero boundary
is already excluded by the radical-cube-zero theorem and cannot have a long
deformable tip.  The computation retains the
seeds with Cartan determinant `-1` for which some minimal tip of length at
least three has a lower parallel normal path under a length-left-lexicographic
order.  Such a seed has at least one possible degree-lowering fixed-tip
coefficient.

Seeds are reduced by permutations of parallel arrows, vertex interchange
when `p=q`, and passage to the opposite algebra.  QPA then verifies every
retained seed.  Two coefficient strata are exhausted over `GF(2)`:

- every seed whose minimum ambient coordinate count `c` is at most three;
- the full coefficient boxes of every seed that evades the same-simple
  second-syzygy filter in both orientations.

This is an exact finite statement for the displayed quivers, dimension bound,
path order, and `GF(2)` coefficient strata.  Cells with `c>=4` other than the
two specified survivor cells remain outside this computation.

## Conventions and enumeration

Path products are read left to right.  QPA computes right modules.  If `N_l`
is the set of normal paths of length `l`, then the possible normal paths of
length `l+1` are exactly the overlap joins whose length-`l` prefix and suffix
both lie in `N_l`.  The program recursively chooses every subset of those
paths until the dimension budget is exhausted.  A missing path whose prefix
and suffix are normal is recorded as a minimal monomial tip.  This recursion
enumerates each finite factorial normal language with a nonempty quadratic
layer exactly once.

For a fixed ordered seed, the ambient coordinate count is

```text
c = sum over minimal tips t of
    #{normal n: len(n)>=2, n has the same endpoints as t, n<t}.
```

Within each symmetry-and-opposite orbit, the program chooses a representative
with minimum `c`, subject to retaining a lower tail on a tip of length at
least three.  A coefficient assignment is accepted only when QPA's completely
reduced Gröbner basis has exactly the seed tips and nontips and the quotient is
admissible.

For each seed and selected coefficient point, QPA decomposes `Omega^2` of
both simple right modules, both for the algebra and for its opposite.  A
same-simple direct summand is checked by module isomorphism.

## Implementation

- Program:
  [`two-point-monomial-seed-frontier-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-monomial-seed-frontier-gf2-python-qpa.py)
- Backend and version: `qpa-rust` Python binding `0.1.0`
- Field and module side: `GF(2)`, right modules
- Exact command:

```text
uv run python -u experiments/cartan-determinant-counterexample/two-point-monomial-seed-frontier-gf2-python-qpa.py --output data/cartan-determinant-counterexample/two-point-monomial-seed-frontier-gf2.json
```

- Nondeterminism: none

## Output

- Machine-readable artifact:
  `two-point-monomial-seed-frontier-gf2.json`
- The program is the verifier.  It asserts the labeled, determinant-negative,
  eligible, isomorphism-orbit, and opposite-orbit counts; all QPA seed
  invariants; the exact coefficient-cell counts; and every recorded syzygy
  certificate.

## Seed enumeration

| Quiver | Labeled languages | `det=-1` | Eligible labeled | Isomorphism orbits | Up to opposite |
|---|---:|---:|---:|---:|---:|
| `1x2` | 678 | 8 | 8 | 4 | 3 |
| `1x3` | 6,166 | 93 | 87 | 15 | 10 |
| `1x4` | 21,349 | 200 | 164 | 11 | 8 |
| `2x2` | 25,467 | 1,780 | 1,748 | 229 | 127 |
| **Total** | **53,660** | **2,081** | **2,007** | **259** | **148** |

QPA verifies all 148 seed representatives as admissible monomial algebras of
dimension at most 16 with determinant `-1`.

## Second-syzygy seed filter

| Quiver | Seeds | Direct recurrence | Opposite recurrence | Killed in either orientation | Survive both |
|---|---:|---:|---:|---:|---:|
| `1x2` | 3 | 3 | 3 | 3 | 0 |
| `1x3` | 10 | 10 | 10 | 10 | 0 |
| `1x4` | 8 | 8 | 8 | 8 | 0 |
| `2x2` | 127 | 125 | 122 | 125 | 2 |

This is a seed-selection filter, not a closure of all 148 deformation cells:
a deformation can change a syzygy decomposition.

The two seeds surviving in both orientations have dimension 16, Loewy length
five, Cartan matrix `[[3,4],[4,5]]`, and `c=8`.  Their two 256-point
coefficient boxes contain 20 exact fixed-tip points, only eight of them
admissible.  All eight admissible points are homogeneous.  Thus none can be a
counterexample: Wilson's theorem gives determinant one whenever such a
positively graded algebra has finite global dimension, whereas their
determinant is `-1`.

## Complete `c<=3` coefficient stratum

| Quiver | Cells | Ambient points | Exact fixed-tip | Exact and admissible | Inhomogeneous |
|---|---:|---:|---:|---:|---:|
| `1x3` | 2 | 10 | 4 | 3 | 0 |
| `1x4` | 5 | 26 | 18 | 15 | 1 |
| `2x2` | 5 | 20 | 18 | 10 | 0 |
| **Total** | **12** | **56** | **40** | **28** | **1** |

All 28 admissible fixed-tip points have a same-simple direct summand in the
second syzygy in both orientations.  The unique inhomogeneous point is, up to
the recorded symmetry normalization, the algebra on

```text
a:v0->v1;  b,c,d,e:v1->v0
```

with ideal

```text
(ab, ac, ba, ca, da, ead, aeae+ad).
```

It has dimension 13, Loewy length five, Cartan matrix
`[[3,2],[5,3]]`, and

```text
Omega^2(S0) = M direct-sum S0 direct-sum S0,
dimvec(M)=(1,1).
```

The opposite algebra has the corresponding recurrence as well.  Hence the
`c<=3` coefficient stratum contains no counterexample and no unresolved
inhomogeneous point.

## Canonical implications

The dimension-16 monomial seed universe for these four quivers is now exact.
The next systematic fixed-tip layer is `c=4`: eleven seed cells and 176 raw
`GF(2)` coefficient assignments.  A stronger filter should track cycles among
arbitrary indecomposable syzygy summands, because a monomial algebra can have
infinite projective dimension without a same-simple recurrence.
