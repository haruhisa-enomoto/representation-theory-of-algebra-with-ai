# Rank-two dimension-23 global-dimension-five frontier and binary P6 closure

Date: 2026-07-25T03:52:23+09:00
Agent: codex, with exact computation by `d20_p4_p6_equality`
Status: proved/agent (filtration, tensor, grading, top-socle, and
syzygy-cycle implications); verified-computationally (exact finite censuses)

Subsequent update: Claim 169 closes all five arbitrary-field profiles at
`gldim<=5` by all-degree left/right Ext transpose, including zero-padding
for the shorter P6 resolution. The frontier reduction and binary conclusions
below retain their original scope; see the
[`Ext-duality closure`](rank-two-dimension21-dimension23-ext-duality-closure.md).

## Arbitrary-field frontier

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=23, det C(A)=-1, gldim(A)<=5.
```

Up to opposition and simultaneous vertex exchange, its Cartan matrix,
opposite arrow multiplicities, and source-indexed radical-layer profile are
one of the following five:

```text
D23-S02-(5,1)-P13
  C=[[3,2],[11,7]]
  layers=(5,1);(2,3);(6,1);(0,3)

D23-S08-(3,2)-P4
  C=[[3,4],[7,9]]
  layers=(3,2);(1,4);(2,1);(1,2);(2,1);(0,2)

D23-S08-(3,2)-P6
  C=[[3,4],[7,9]]
  layers=(3,2);(1,4);(2,2);(1,4);(2,0)

D23-S08-(3,2)-P24
  C=[[3,4],[7,9]]
  layers=(3,2);(2,3);(4,2);(0,5)

D23-S08-(3,2)-P25
  C=[[3,4],[7,9]]
  layers=(3,2);(2,4);(4,2);(0,4).
```

These are necessary numerical profiles, not known realizable presentations.

The exact census begins with 20 labeled Cartan matrices in five vertex-swap
orbits, 15 normalized Cartan/arrow states, and 196 radical profiles. On both
module sides, both simples, and terminal projective dimensions one through
five, it gives

```text
filtration systems                 3,920
fixed-part preinfeasible             784
solver calls                       3,136
  infeasible                       2,901
  feasible                           235
left profile survivors                36
right profile survivors               16
two-sided filtration survivors        10
odd-overlap survivors                  6
all-degree-overlap survivors            5
three-factor window survivors           5.
```

Since `dim J(A)=21`, the exhaustive nilpotence cap is `J^22=0`. The
normalized profile set stabilizes at radical cap seven and remains exactly
196 through cap 22. Independent generic enumeration gives the same set, and
zero-padding every profile through degree 21 reproduces all 3,920 statuses.
GLPK and CBC agree on every paired solver call.

This run exposed and fixed a maintained parser boundary: GLPK can describe
integer infeasibility by `PROBLEM HAS NO FEASIBLE SOLUTION` with status
`INTEGER EMPTY`. A regression fixture now covers an actual dimension-23
system with this output. The canonical rerun records no fallback markers.

## Complete P6 closure over `GF(2)`

For profile `D23-S08-(3,2)-P6`, exact homogeneous quotient-dual flag
enumeration gives 483 flags in five `GL(3,2) x GL(2,2)` arrow-change orbits.
The complete same-parity filtered-tail cover—quadratic-to-quartic and
cubic-to-quintic tails modulo cubic arrow lifts—has 2,304 gauge classes:

```text
quotient dimension 21             1,032
quotient dimension 22             1,092
quotient dimension 23               180.
```

The 180 flat classes split exclusively as

```text
path-length graded                    5
quadratic top-socle                  104
positive integral weight             38
Saorin guard only                      1
QPA residual                         32.
```

All 32 residuals lie over homogeneous orbit 2, whose homogeneous stabilizer
has order 16. Its exact action identifies 25 residual gauge classes with
already covered structural classes. The remaining seven form three filtered
isomorphism orbits of weights 4, 1, and 2, represented by tail coordinates
580, 4676, and 7236.

QPA verifies all three representatives as admissible dimension-23 quotients
of Loewy length six. Its right-projective Cartan matrix is
`[[3,7],[4,9]]`, whose transpose is the repository matrix
`[[3,4],[7,9]]`. Each representative has a reverified
indecomposable-syzygy-summand cycle of length two. Thus all seven residual
cover classes have infinite projective dimension.

The exact cover partition is

```text
dimension below 23                 2,124
structural before stabilizer         148
closed by stabilizer                  25
closed by QPA cycles                   7
total                              2,304
remaining                              0.
```

Consequently every split-basic dimension-23 algebra over `GF(2)` with the P6
profile has infinite global dimension. Four numerical profiles remain in the
binary `gldim<=5` search; the whole dimension-23 box is not yet closed.

## Artifacts and commands

The arbitrary-field artifacts are

- `frontier.json`;
- `overlap.json`; and
- `audit.json`.

The P6 artifacts are

- `homogeneous-orbits.json`;
- `census.json`;
- `stabilizer.json`;
- `qpa-audit.json`; and
- `cover-audit.json`.

The programs are in
[`rank-two-dimension23-gldim5`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/).
Run from the repository root:

```text
DIR=experiments/cartan-determinant-counterexample/\
rank-two-dimension23-gldim5
DATA=data/cartan-determinant-counterexample

uv run python $DIR/frontier.py \
  --output $DATA/rank-two-dimension23-gldim5-frontier.json
uv run python $DIR/overlap.py \
  --frontier $DATA/rank-two-dimension23-gldim5-frontier.json \
  --output $DATA/rank-two-dimension23-gldim5-overlap.json
uv run python $DIR/audit.py \
  --frontier $DATA/rank-two-dimension23-gldim5-frontier.json \
  --output $DATA/rank-two-dimension23-gldim5-audit.json

uv run python $DIR/gf2_cost.py \
  --overlap $DATA/rank-two-dimension23-gldim5-overlap.json \
  --output $DATA/rank-two-dimension23-p6-gf2-homogeneous-orbits.json \
  --include-label 'D23-S08-(3,2)-P6'
uv run python $DIR/p6_census.py \
  --cost $DATA/rank-two-dimension23-p6-gf2-homogeneous-orbits.json \
  --output $DATA/rank-two-dimension23-p6-gf2-census.json

uv run python tools/research_preflight.py --profile qpa
uv run python $DIR/p6-qpa/stabilizer.py \
  --cost $DATA/rank-two-dimension23-p6-gf2-homogeneous-orbits.json \
  --census $DATA/rank-two-dimension23-p6-gf2-census.json \
  --output $DATA/rank-two-dimension23-p6-gf2-stabilizer.json
uv run python $DIR/p6-qpa/qpa_audit.py \
  --cost $DATA/rank-two-dimension23-p6-gf2-homogeneous-orbits.json \
  --census $DATA/rank-two-dimension23-p6-gf2-census.json \
  --stabilizer $DATA/rank-two-dimension23-p6-gf2-stabilizer.json \
  --output $DATA/rank-two-dimension23-p6-gf2-qpa-audit.json
uv run python $DIR/p6-qpa/verify.py \
  --census $DATA/rank-two-dimension23-p6-gf2-census.json \
  --stabilizer $DATA/rank-two-dimension23-p6-gf2-stabilizer.json \
  --qpa $DATA/rank-two-dimension23-p6-gf2-qpa-audit.json \
  --output $DATA/rank-two-dimension23-p6-gf2-cover-audit.json
```

The run used Python 3.12.11, GLPK 5.0, CBC 2.10.7, and `qpa-rust 0.1.0`.
The P6 QPA convention is `GF(2)`, left-to-right path multiplication, and
right modules. The maintained tests report 54 passes and three subtests.
