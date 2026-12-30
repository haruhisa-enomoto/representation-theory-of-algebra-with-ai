# Rank-two dimension-23 P4 binary closure

Date: 2026-07-25T04:01:34+09:00
Agent: codex, with exact computation by `d20_p4_p6_equality`
Status: proved/agent (grading and top-socle implications);
verified-computationally (complete finite presentation cover)

## Result

Every finite-dimensional split basic algebra over `GF(2)` with exactly two
simple modules and the Claim-141 profile

```text
D23-S08-(3,2)-P4
C=[[3,4],[7,9]]
layers=(3,2);(1,4);(2,1);(1,2);(2,1);(0,2)
```

has infinite global dimension.

## Exact census

The homogeneous quotient-dual flag counts after degrees two through six are

```text
41,013 -> 4,977 -> 2,205 -> 2,205 -> 2,205.
```

The final 2,205 labeled flags form ten exact
`GL(3,2) x GL(2,2)` arrow-change orbits. Every orbit has cubic-arrow gauge
rank four. Their tail-gauge quotient dimensions are five for four orbits,
six for three, seven for two, and eight for one. Thus the complete filtered
cover has

```text
4*2^5 + 3*2^6 + 2*2^7 + 2^8 = 832
```

gauge classes. Relation degrees two, three, and four and the terminal degree
seven are included. The exact homogeneous audit finds no minimal
degree-four relation in any orbit, so this tail boundary is exhaustive.

Full QPA quotient construction gives

```text
quotient dimension 18       376
quotient dimension 19       294
quotient dimension 20        18
quotient dimension 21       122
quotient dimension 23        22.
```

Every dimension-23 quotient is admissible, has Loewy length seven, and has
the target Cartan matrix. The 22 flat classes split as

```text
path-length graded           10
quadratic top-socle          12
residual                      0.
```

The positive-grading determinant criterion excludes finite global dimension
for the first ten. In the other twelve, a simple splits from a second
syzygy. The audited complete partition is therefore

```text
dimension below 23          810
path-length graded           10
quadratic top-socle          12
total                       832
remaining                     0.
```

## Computation record

The exact artifacts are

- `homogeneous.json`;
- `census.json`; and
- `cover-audit.json`.

The programs are in
[`p4`](../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim5/p4/).
Run from the repository root:

```text
BOX=experiments/cartan-determinant-counterexample/\
rank-two-dimension23-gldim5/p4
DATA=data/cartan-determinant-counterexample/rank-two-dimension23-p4-gf2

uv run python $BOX/homogeneous.py --output ${DATA}-homogeneous.json
uv run python tools/research_preflight.py --profile qpa
uv run python $BOX/census.py \
  --homogeneous ${DATA}-homogeneous.json \
  --output ${DATA}-census.json
uv run python $BOX/verify.py \
  --homogeneous ${DATA}-homogeneous.json \
  --census ${DATA}-census.json \
  --output ${DATA}-cover-audit.json
```

The run used Python 3.12.11 and `qpa-rust 0.1.0` over `GF(2)`, with
left-to-right path multiplication. QPA computes quotient dimensions and
Cartan data here; no module-side calculation is used. Ruff, byte-compilation,
and the exact cover audit pass.

## Remaining scope

Claims 142 and 144 close P6 and P4 over `GF(2)`. The binary dimension-23
`gldim<=5` frontier now consists of P13, P24, and P25. All five Claim-141
profiles remain open over arbitrary fields.
