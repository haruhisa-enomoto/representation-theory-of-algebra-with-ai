# The preferred parity input has forced Gabriel loops

Date: 2026-08-18T11:11:45+09:00

Agent: codex; forced-loop attack supplied by internal agent
`counterexample_compiler` and independently audited by lead codex

## Status

The forced-loop criterion and its application to the preferred Claim-101
input are proved/agent.  The screen of all 135 cap-one corrections is
verified-computationally by exact integer arithmetic.  The corrected Saorin
presentation test is proved/agent and verified with the `qpa` Python package
`0.1.0` over `Q`, using right modules and QPA path-order conventions.  The
parity-cover compiler remains valid, but its preferred input is impossible.

## A local graded no-loop criterion

Let `B=B_0 direct_sum B_1` be split basic and `Z/2`-graded over a field of
characteristic different from two, with homogeneous even primitive
idempotents.  Put

```text
E_ij=dim e_i B_0 e_j,       O_ij=dim e_i B_1 e_j.
```

Suppose at a vertex `i` that

```text
E_ii=2,       O_ii=1,                                  (1)
```

and, for every `k!=i`,

```text
O_ik E_ki + E_ik O_ki=0.                               (2)
```

Then the ordinary Gabriel quiver of `B` has a loop at `i`.

Indeed, the parity automorphism preserves `J=rad B`.  Since `B/J` contributes
only the even scalar idempotent at `i`, condition (1) gives

```text
(e_iJe_i)_0=ky,       (e_iJe_i)_1=kx
```

for radical elements `x,y`.  A relation `yx=lambda x` would imply
`y^n x=lambda^n x` for every `n`, contrary to nilpotence unless `lambda=0`;
similarly `xy=0`.  Thus the odd part of `(e_iJe_i)^2` is zero.  Condition (2)
rules out every external odd two-step return through another vertex, so

```text
(e_iJ^2e_i)_1=0.
```

The nonzero class of `x` therefore survives in `e_iJ e_i/e_iJ^2e_i`, which is
a loop.  The strong no-loop theorem then forbids finite global dimension.

## Claim 101's dimension-46 input

For the preferred odd matrix in Claim 101,

```text
O = [0 0 1 0 0 0]
    [0 1 0 0 0 1]
    [0 0 0 0 0 1]
    [0 0 0 0 0 1]
    [0 0 1 0 1 0]
    [0 0 1 0 0 0],
```

with `E=C+O`, conditions (1)--(2) hold at vertices `1` and `4`.  At vertex
`1`, the only nonzero ordinary corner spaces in both directions are through
vertices `2,3`, and all four relevant odd dimensions vanish.  At vertex `4`,
the corresponding vertices are `0,5`, again with no odd direction.  Every
graded algebra with exactly this `(E,O)` therefore has loops at both vertices
and infinite global dimension.  No choice of relations or noncellular
presentation can realize the missing Claim-101 input.

The same exact test on all 135 cap-one corrections gives

```text
10 forced-loop targets,       125 survivors.
```

Both targets whose unsigned inverse-transpose diagonal is identically one
are among the ten closed targets, with forced loops at vertices `1,4`.  The
smallest survivor has unsigned dimension `34`; the screen does not assert
that any survivor is realizable.

The maintained verifier is

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/asymmetric-descent-target/verify_parity_cover.py
```

## The corrected Saorin presentation has only coboundary arrow gradings

As a separate test, assign parities `p_1,...,p_8` to the arrows in the
corrected four-vertex Saorin presentation and require every displayed
relation to be homogeneous.  The five independent binomial conditions reduce
exactly to

```text
p_1=p_2,       p_4=p_5,       p_7=p_8,
p_3=p_1+p_4,   p_6=p_4+p_7                 in Z/2.     (3)
```

Thus there are eight compatible arrow assignments.  They are precisely the
vertex coboundaries

```text
p(a:u->v)=s_u+s_v.
```

For a coboundary grading, every path from `u` to `v` has parity `s_u+s_v`, so
the super-Cartan matrix is `D C D` for a diagonal sign matrix `D`.  Its
determinant equals the ordinary Cartan determinant.  QPA verifies for this
presentation

```text
dimension 41,       gldim 3,       det C=1,
8 compatible arrow gradings,       every super determinant=1.
```

Reproduce with

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/asymmetric-descent-target/verify_saorin_parity.py
```

This last statement concerns gradings of the fixed arrow presentation; it is
not a classification of every abstract grading after arbitrary changes of
radical generators.

## Canonical implications

- The exact dimension-46 parity input in Claim 101 is impossible, and must be
  removed from the live construction target.
- The parity-cover theorem survives only as a compiler awaiting a different
  graded input.  Neither numerically preferred Euler-diagonal-one cap-one
  target survives the no-loop gate.
- The corrected Saorin presentation supplies no super-Cartan sign defect by
  assigning degrees to its displayed arrows.
