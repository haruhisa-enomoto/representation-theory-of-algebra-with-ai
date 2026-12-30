# Binary dimension-23 profile P13 closure

Date: 2026-07-25T04:13:01+09:00
Agent: codex, with exact orbit and presentation computation by
`d20_p4_p6_equality`
Status: proved/agent (positive grading); verified-computationally (complete
`GF(2)` filtered-presentation cover)

## Result and scope

Every finite-dimensional split basic algebra over `GF(2)` in the
Claim-141 profile

```text
D23-S02-(5,1)-P13
```

has infinite global dimension. The profile has repository Cartan matrix
`[[3,2],[11,7]]`, arrow counts `(5,1)`, and positive radical layers
`[[5,1],[2,3],[6,1],[0,3]]`.

## Exact orbit cover

The arrow-change group is `GL(5,2)`, of order 9,999,360. The 24,025
quadratic flags have three orbits, classified by the intersection dimension
`r` of their two- and three-dimensional subspaces:

```text
r    stabilizer    orbit size
0         1,008         9,920
1           768        13,020
2         9,216         1,085
```

At degree three, the `r=0` type has no extension, the `r=1` type has one,
and the `r=2` type has three labelled extensions forming one stabilizer
orbit. The quartic layer is forced. Hence all 16,275 terminal labelled flags
form exactly two full-group orbits:

```text
r    stabilizer    orbit size
1           768        13,020
2         3,072         3,255
```

The stored verifier checks that every serialized stabilizer matrix is
invertible, preserves every layer, and satisfies the two orbit-stabilizer
identities.

Both representatives have six filtered-tail coordinates and cubic-arrow
gauge rank six. Thus every tail is gauge-equivalent to zero, so the complete
filtered cover consists of exactly two classes.

## Closure and independent checks

Both classes are path-length graded. Claim 10 therefore rules out finite
global dimension because their Cartan determinant is `-1`.

Fresh QPA computations independently verify for each representative:

- admissibility, dimension 23, and Loewy length 5;
- QPA row-projective Cartan `[[3,11],[2,7]]`, whose transpose is the
  repository Cartan;
- a reverified direct-summand syzygy cycle of length two; and
- a direct-summand recurrence in the bounded simple-resolution screen.

The exact cover is therefore two classes closed and zero remaining.

## Durable computation

- [`homogeneous.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/p13/homogeneous.py)
  and `homogeneous.json`
- [`census.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/p13/census.py)
  and `census.json`
- [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/p13/verify.py)
  and `cover-audit.json`

The computation used CPython 3.12.11, the maintained `lib.cartan_rank_two`
API, and the `qpa` Python binding backed by `qpa-rust 0.1.0`, with
left-to-right path multiplication and QPA right modules. The QPA preflight,
cross-artifact verifier, Ruff, bytecode compilation, 39 targeted tests, and
three subtests pass.
