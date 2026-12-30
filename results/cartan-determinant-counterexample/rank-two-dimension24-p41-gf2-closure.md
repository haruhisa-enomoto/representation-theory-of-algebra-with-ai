# Rank-two dimension-24 P41 binary closure

Date: 2026-07-25T05:33:34+09:00
Agent: codex
Status: proved/agent (grading and top-socle implications);
verified-computationally (complete finite presentation cover and QPA audit)

## Result

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and Claim-140 profile

```text
D24-S04-(2,2)-P41
C=[[5,6],[6,7]]
layers=(2,2);(2,2);(2,4);(2,4);(2,0)
```

has infinite global dimension.

## Exact cover

The 105 homogeneous quotient-dual flags form ten exact
`GL(2,2) x GL(2,2)` arrow-change orbits. Each has 12 filtered tail
coordinates and cubic-arrow gauge rank two, hence 1,024 tail-gauge classes.
The complete cover therefore has 10,240 classes.

This is the full target tail boundary. The profile has nonzero layers only
through degree five. After fixing its homogeneous flag, only degree-four
tails on quadratic relations can be nonzero in a target algebra; any later
same-endpoint tail lies in `J^6=0`. Cubic arrow lifts give the effective
arrow-lift gauge. The exact two-sided ideal calculation through degree six
checks all 10,240 classes and finds dimension 24 in every case, including
vanishing degree-six layer.

Four disjoint QPA shards independently reconstruct every class. All 10,240
quotients are admissible, have dimension 24 and Loewy length six, and have
repository Cartan matrix `[[5,6],[6,7]]`.

The exclusive structural partition is:

| Certificate | Classes |
|---|---:|
| Path-length grading | 10 |
| Other positive integral grading | 9,693 |
| Quadratic top-socle recurrence | 537 |

Thus 9,703 classes have positive gradings and the other 537 have a
same-simple top-socle summand in a second syzygy. No residual remains.

## Computation record

The canonical artifacts are:

- `homogeneous.json`;
- `direct.json`; and
- `qpa-audit.json`.

The exact-ideal census, QPA shard driver, merge audit, and cross-artifact
verifier are in
[`p41`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim5/p41/).
The homogeneous stage uses the maintained dimension-parameterized
[`gf2_cost.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/gf2_cost.py).

The QPA replay uses the inclusive ranges `1--3`, `4--6`, `7--8`, and
`9--10`. Each shard runs:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-gldim5/p41/qpa_filter.py \
  --direct data/cartan-determinant-counterexample/\
rank-two-dimension24-p41-gf2-direct.json \
  --orbit-start START --orbit-stop STOP \
  --output .research-scratch/cartan-determinant-counterexample/\
rank-two-dimension24-gldim5/p41/replay/qpa-shard-NN.json
```

Merge and verify from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-gldim5/p41/merge.py \
  --direct data/cartan-determinant-counterexample/\
rank-two-dimension24-p41-gf2-direct.json \
  --shard-dir .research-scratch/cartan-determinant-counterexample/\
rank-two-dimension24-gldim5/p41/replay \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension24-p41-gf2-qpa-audit.json

uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-gldim5/p41/verify.py \
  --homogeneous data/cartan-determinant-counterexample/\
rank-two-dimension24-p41-gf2-homogeneous.json \
  --direct data/cartan-determinant-counterexample/\
rank-two-dimension24-p41-gf2-direct.json \
  --qpa data/cartan-determinant-counterexample/\
rank-two-dimension24-p41-gf2-qpa-audit.json
```

The run used Python 3.12.11 and `qpa-rust 0.1.0` over `GF(2)`, with
left-to-right path multiplication. QPA preflight had already passed in this
session; the verifier, Ruff, and byte-compilation pass.
