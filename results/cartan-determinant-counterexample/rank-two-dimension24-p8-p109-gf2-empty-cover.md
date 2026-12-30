# Binary dimension-24 profiles P8 and P109 are nonrealizable

Date: 2026-07-25T04:31:41+09:00
Agent: codex
Status: proved/agent (universal-layer obstruction);
verified-computationally (complete homogeneous flag covers)

## Result and scope

There is no finite-dimensional split basic algebra over `GF(2)` with either
of the following Claim-140 profiles:

```text
D24-S04-(2,2)-P8
D24-S04-(2,2)-P109.
```

Both have repository Cartan matrix `[[5,6],[6,7]]` and two arrows in each
direction.

## Exact empty covers

For P8 the positive radical-layer dimensions are

```text
(2,2);(1,2);(2,2);(1,3);(1,1);(1,1);(1,1);(1,0).
```

There are 525 labelled quadratic flags. For every one, the universal cubic
layer has dimensions among

```text
(0,0),(0,1),(1,0),(1,1),(1,2),(2,1),
```

never the required `(2,2)`. Thus the exact degree-three extension count is
zero.

For P109 the positive radical-layer dimensions are

```text
(2,2);(3,2);(2,2);(1,2);(2,2);(0,2).
```

The complete stage counts are

```text
degree                         1    2      3      4    5
labelled compatible flags      1  525  9,885  4,113    0.
```

At degree five, the 4,113 universal layers have dimensions among
`(0,0),(0,1),(1,0),(1,1),(1,2),(2,1)`, again never the required `(2,2)`.
No homogeneous flag reaches the terminal layer. Hence both filtered covers
are empty, and no QPA computation is needed.

## Durable computation

The exact flag data are in
`rank-two-dimension24-p8-p109-gf2-empty-cover.json`.
The reusable cost enumerator is
[`gf2_cost.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/gf2_cost.py),
and the exact empty-cover audit is
[`verify_gf2_empty.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim5/verify_gf2_empty.py).

The canonical enumeration and independent audit pass, as do Ruff and
bytecode compilation.
