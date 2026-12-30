# Dimension-31 profile-D `e2/f3/e_a0/s0/r7` binary closure

Date: 2026-07-25T03:57:51+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle implication);
verified-computationally (complete finite census and QPA target checks)

## Result

In the binary dimension-31 profile-D frontier of Claim 125, the complete
invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,3,0,0,7)
```

contains 70 cubic types. Every compatible algebra in this stratum has
infinite global dimension.

Together with Claims 126--127, 135, and 138, this raises the closed
profile-D total from 128 to 198 of the 252 cubic types. Exactly 54 remain.

## Exact census

The complete maintained capacity scan gives

```text
cubic types                                  70
raw quadratic pairs                  7,063,350
pairs containing the forced space           46
capacity-valid pairs                         46
labeled homogeneous flags                    46.
```

Twenty-four cubic types admit no compatible homogeneous flag. Each of the
other 46 admits exactly one, and their stabilizers merge none. Every flag
has ten tail slots and arrow-lift gauge rank five, hence 32 tail-gauge
classes and 1,472 classes in total.

The preliminary top-socle screen marks 598 classes and leaves 874 for the
exact gate. Exhaustive maintained two-sided ideal construction through
degree five checks all 1,472 classes and leaves exactly 46 dimension-31
quotients: one zero-tail class for each flag. Every survivor has the
quadratic top-socle recurrence; no residual class survives.

Untruncated QPA reconstruction accepts all 46 survivors. Each is admissible,
has dimension 31, Loewy length six, and repository Cartan matrix
`[[6,5],[11,9]]`; none is rejected or changes target. The top-socle
recurrence makes a simple split from a second syzygy for the algebra or its
opposite, so all 46 genuine algebras have infinite global dimension.

No PBW or leading-monomial shortcut enters this closure.

## Computation record

The machine-readable evidence uses the prefix
`rank-two-dimension31-profile-d-e2-f3-ea0-s0-r7-gf2` under
`data/cartan-determinant-counterexample`.
It consists of the
`capacity`,
`homogeneous`,
`top-socle`,
`direct-validity`,
and
`QPA-filter`
artifacts.

The stratum-specific capacity census and verifier are in
[`rank-two-dimension31-profile-d-e2-f3-ea0-s0-r7-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f3-ea0-s0-r7-gf2/).
The middle stages reuse maintained experiment programs. Run from the
repository root:

```text
BOX=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f3-ea0-s0-r7-gf2
HOM=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f1-ea1-s0-r5-gf2/homogeneous.py
TOP=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f3-gf2/top_socle.py
GENERIC=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2
DATA=data/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f3-ea0-s0-r7-gf2

uv run python $BOX/capacity.py \
  --stratum e2-f3-ea0-s0-r7 --workers 8 \
  --output ${DATA}-capacity.json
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
uv run python $BOX/verify.py
```

The QPA gate uses the Python `qpa` package / `qpa-rust 0.1.0` over `GF(2)`;
it performs quotient and Cartan checks rather than module computations.
Paths use the repository left-to-right convention. QPA preflight, Ruff,
byte-compilation, and the cross-artifact verifier pass.

## Remaining scope

Exactly 54 profile-D cubic types remain in the binary `gldim<=4` search:
the two remaining `dim e=dim f=2` strata contain 15 and 32 types, and seven
types have `dim e=1`. Other coefficient fields remain separate scopes.
