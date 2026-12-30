# Rank-two dimension-24 P142 binary closure

Date: 2026-07-25T05:19:46+09:00
Agent: codex
Status: proved/agent (grading, Saorin, and syzygy-cycle implications);
verified-computationally (complete finite presentation cover)

## Result

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-140 profile

```text
D24-S04-(2,2)-P142
C=[[5,6],[6,7]]
layers=(2,2);(4,2);(4,4);(0,4)
```

has infinite global dimension.

## Exact cover

The 35 homogeneous quotient-dual flags form five exact
`GL(2,2) x GL(2,2)` arrow-change orbits. Their tail-gauge covers have sizes

```text
64, 64, 4, 4, 4,
```

for a total of 140 classes.

This is the complete filtered-tail boundary, not only a heuristic
one-jump screen. The profile has nonzero layers only through degree four.
Its minimal relations occur in degrees two and four, so the only possible
higher same-endpoint terms are degree-four tails on the quadratic
relations. The maintained tail slots include exactly these terms, and
cubic arrow lifts give the full arrow-lift gauge.

Full QPA reconstruction gives:

```text
quotient dimension 24    138
quotient dimension 40      2.
```

Every dimension-24 quotient is admissible, has Loewy length five, and has
the target Cartan matrix. The exclusive target partition is:

| Certificate | Classes |
|---|---:|
| Path-length grading | 5 |
| Other positive integral grading | 128 |
| Recursive Saorin guard only | 2 |
| QPA residual | 3 |

The first three rows close 135 classes. For each of the three residuals,
QPA finds a reachable length-two cycle of indecomposable syzygy summands.
Every access edge and cycle edge is recomputed and verified as a direct
summand, proving infinite projective dimension. Thus the complete 140-class
cover has no residual.

## Computation record

The canonical artifacts are:

- `homogeneous.json`;
- `census.json`; and
- `qpa-audit.json`.

The specialized census, QPA cycle audit, and cross-artifact verifier are in
[`p142`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim5/p142/).
The homogeneous stage uses the maintained dimension-parameterized
[`gf2_cost.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/gf2_cost.py).
Exact commands are recorded in the artifacts.

Run the final verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-gldim5/p142/verify.py \
  --homogeneous data/cartan-determinant-counterexample/\
rank-two-dimension24-p142-gf2-homogeneous.json \
  --census data/cartan-determinant-counterexample/\
rank-two-dimension24-p142-gf2-census.json \
  --cycles data/cartan-determinant-counterexample/\
rank-two-dimension24-p142-gf2-qpa-audit.json
```

The run used Python 3.12.11 and `qpa-rust 0.1.0` over `GF(2)`, with
left-to-right path multiplication and right modules. QPA preflight had
already passed in this session; the verifier, Ruff, and byte-compilation
pass.
