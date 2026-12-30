# Dimension-16 two-point monomial frontier

Date: 2026-07-23T02:33:23+09:00
Agent: codex

## Finite universe

Consider alternating two-point quivers with `p` arrows in one direction and
`q` in the other, for

```text
(p,q)=(1,2),(1,3),(1,4),(2,2).
```

A finite-dimensional monomial quotient is determined by its factorial
language of normal paths.  The enumeration starts with a nonempty set of
normal quadratic paths; radical-square-zero algebras are already excluded by
the source-checked radical-cube-zero theorem and have no long deformable tip.
Once the normal paths of length `l` are fixed, a
path of length `l+1` can be normal only if its prefix and suffix of length `l`
are normal.  Conversely, any subset of these overlap joins extends the
factorial language, and every omitted join is a new minimal monomial tip.
Recursive subset enumeration under the total-dimension bound 16 is therefore
complete within this scope.

After retaining determinant-`-1` seeds with a possible lower tail on a long
tip and reducing by parallel-arrow permutations, vertex interchange where
available, and opposite algebra, exactly 148 seed orbits remain.  The exact
counts and verification package are in
[`two-point-monomial-seed-frontier-gf2.md`](../../../results/cartan-determinant-counterexample/two-point-monomial-seed-frontier-gf2.md).

## Homological filter and its scope

For each seed, QPA decomposed the second syzygies of both simple right modules
for the seed and its opposite.  In 146 of the 148 orbits, at least one
orientation has a simple `S` satisfying

```text
S | Omega^2(S).
```

This certifies infinite global dimension for the monomial seed.  It is only a
coefficient-cell prioritization rule: a nonmonomial deformation need not
preserve the decomposition.

The two seeds surviving the filter have minimum coefficient count eight.
Their full 512 ambient `GF(2)` assignments contain eight admissible fixed-tip
points.  Every one is homogeneous, so the source-checked graded-algebra
theorem excludes finite global dimension at determinant `-1`.  Thus neither
surviving seed supplies a live inhomogeneous point.

## Closed lowest-coordinate layer

There are exactly twelve seed cells with minimum coefficient count at most
three.  Their 56 ambient assignments contain 28 admissible fixed-tip points.
Only one point is genuinely inhomogeneous, and QPA finds a same-simple second
syzygy summand in it and its opposite.  The complete `c<=3` layer has no
survivor.

This closes a natural finite stratum without extrapolating to the remaining
`c>=4` cells.  The next layer, `c=4`, consists of eleven cells and 176 ambient
assignments.

## Canonical implications

- [`cartan-determinant-counterexample:7`](../CLAIMS.md#7-dimension-16-two-point-negative-monomial-seed-frontier)
  records the exact 148-orbit seed enumeration.
- [`cartan-determinant-counterexample:8`](../CLAIMS.md#8-low-coordinate-fixed-tip-closure-over-gf2)
  records the closed coefficient strata.
- The campaign remains active at coefficient count four; no counterexample is
  established.
