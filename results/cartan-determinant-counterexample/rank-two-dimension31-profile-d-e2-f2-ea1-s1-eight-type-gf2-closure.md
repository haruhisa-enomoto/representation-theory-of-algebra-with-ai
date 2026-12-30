# Dimension-31 profile-D `e2/f2/e_a1/s1` eight-type `GF(2)` closure

Date: 2026-07-25T03:05:00+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle and grading implications);
verified-computationally (complete finite census and QPA target checks)

## Result and scope

In the binary dimension-31 profile-D frontier of Claim 125, the complete
invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,2,1,1,5)
```

contains eight cubic types. Every compatible algebra in the stratum has
infinite global dimension. This raises the profile-D total to 128 of 252
cubic types and leaves 124.

The eight cubic representatives are

```text
q=135168,139520,140288,147456,
  147968,266240,270336,286720.
```

## Exact census and target gate

The complete capacity, stabilizer, and tail census is

```text
raw quadratic pairs                         3,390,408
capacity-valid pairs                            2,140
labeled homogeneous flags                       3,856
homogeneous flag orbits                            879
tail classes modulo arrow lifts                63,664.
```

No inherited linear PBW shortcut is used. The maintained exact truncated
two-sided ideal leaves 3,652 dimension-31 presentations. Rebuilding every
one as an untruncated QPA quotient gives 1,468 target classes with repository
Cartan matrix `[[6,5],[11,9]]`; the other 2,184 have
`[[7,5],[10,9]]`.

The target classes split as

```text
quadratic top-socle recurrence              1,453
path-length positive grading                   15.
```

For the first group, a simple splits from a second syzygy for the algebra or
its opposite. Every residual presentation has zero tail and is homogeneous
for ordinary path length; the positive-grading determinant criterion then
excludes finite global dimension. Thus all 1,468 target classes have
infinite global dimension.

## Computation record

The machine-readable evidence uses the prefix
`rank-two-dimension31-profile-d-e2-f2-ea1-s1-r5-gf2` under
`data/cartan-determinant-counterexample`.
The stratum-specific capacity census and verifier are in
[`rank-two-dimension31-profile-d-e2-f2-ea1-s1-r5-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea1-s1-r5-gf2/).
The homogeneous-orbit, top-socle, exact-validity, QPA-filter, and grading
stages are shared maintained programs.

Run from the repository root:

```text
BOX=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f2-ea1-s1-r5-gf2
HOM=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2/homogeneous.py
TOP=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f3-gf2/top_socle.py
GENERIC=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2
DATA=data/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f2-ea1-s1-r5-gf2

uv run python $BOX/capacity.py --workers 8
uv run python $HOM \
  --capacity ${DATA}-capacity.json --output ${DATA}-homogeneous.json
uv run python $TOP \
  --flags ${DATA}-homogeneous.json --output ${DATA}-top-socle.json
uv run python $GENERIC/direct_validity.py \
  --flags ${DATA}-homogeneous.json \
  --top-socle ${DATA}-top-socle.json --workers 8 \
  --output ${DATA}-direct-validity.json
uv run python tools/research_preflight.py --profile qpa
uv run python $GENERIC/qpa_filter.py \
  --flags ${DATA}-homogeneous.json \
  --validity ${DATA}-direct-validity.json \
  --output ${DATA}-qpa-filter.json
uv run python $GENERIC/residual_gradings.py \
  --flags ${DATA}-homogeneous.json \
  --validity ${DATA}-qpa-filter.json \
  --output ${DATA}-residual-gradings.json
uv run python $BOX/verify.py
```

The QPA stage uses the Python `qpa` binding / `qpa-rust` 0.1.0 over
`GF(2)`. Paths multiply left-to-right. The exact cross-artifact verifier
passes.

## Remaining scope

Exactly 124 profile-D cubic types remain in the binary `gldim<=4` search.
Other coefficient fields remain separate scopes.
