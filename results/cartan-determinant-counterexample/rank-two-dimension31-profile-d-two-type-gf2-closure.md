# Dimension-31 profile-D two-type binary closure

Date: 2026-07-25T01:27:21+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle implication);
verified-computationally (complete finite presentation census)

## Question and scope

This closes the complete `GF(2)` profile-D cubic invariant stratum

```text
C=[[6,5],[11,9]], arrows=(2,4),
layers=(2,4);(4,6);(7,1);(1,2);(2,0),
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,2,2,1,5).
```

The notation and fixed quartic factor line are those of Claim 125. The
stratum consists of the two cubic orbits represented by `q=66048` and
`q=66560`.

## Exact census

For both cubic representatives, the computation exhausts all compatible
quadratic quotient-dual spaces and all seven-dimensional other cubic
spaces, then quotients homogeneous flags by the full stabilizer of the
fixed pair `(a,q)`. The exact counts are

```text
cubic orbits                                               2
raw quadratic pairs                                  847,602
pairs whose universal cubic space contains the forced
  five-plane                                              434
capacity-valid quadratic pairs                            50
homogeneous flags before stabilizers                     134
homogeneous flag orbits                                   75
tail classes modulo cubic arrow lifts                  5,472.
```

Exact degree-five PBW flatness has rank four on 15 flag orbits and rank five
on 60. It leaves 180 valid tail classes:

```text
24 flags with one valid class,
24 flags with two valid classes,
27 flags with four valid classes.
```

The PBW equations agree with the maintained exact truncated ideal on 758
targeted tails. Every one of the 180 valid classes has an
arrow-lift-saturated quadratic top-socle witness. The resulting same-simple
summand in a second syzygy over the algebra or its opposite forces infinite
projective dimension.

The source-faithful Python QPA engine (`qpa` 0.1.0) checks all 180
representatives as admissible dimension-31 quotients of Loewy length six
with repository Cartan matrix `[[6,5],[11,9]]` (QPA raw matrix
`[[6,11],[5,9]]`).

Therefore every algebra in this two-type box has infinite global dimension.
Together with Claims 126--127, 114 of the 252 profile-D cubic types are
closed. Exactly 138 remain: seven of `e`-rank one and 131 of `e`-rank two.

## Computation record

The machine-readable artifacts are

- `homogeneous.json`;
- `top-socle.json`;
- `validity.json`; and
- `qpa.json`.

The capacity and homogeneous programs are in
[`rank-two-dimension31-profile-d-e2-f2-ea2-s1-r5-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea2-s1-r5-gf2/).
The shared top-socle, PBW-validity, and QPA stages are in
[`rank-two-dimension31-profile-d-e2-f3-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f3-gf2/).

Run the complete calculation from the repository root as

```text
BOX=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f2-ea2-s1-r5-gf2
SHARED=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f3-gf2
CUBIC=data/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-gf2-cubic-types.json

uv run python $BOX/capacity.py --cubic $CUBIC --output <capacity.json>
uv run python $BOX/homogeneous.py \
  --capacity <capacity.json> --output <homogeneous.json>
uv run python $SHARED/top_socle.py \
  --flags <homogeneous.json> --output <top-socle.json>
uv run python $SHARED/validity.py \
  --flags <homogeneous.json> --top-socle <top-socle.json> \
  --output <validity.json>
uv run python tools/research_preflight.py --profile qpa
uv run python $SHARED/qpa_audit.py \
  --flags <homogeneous.json> --validity <validity.json> \
  --output <qpa.json>
```

The computation uses Python 3.12.11 and `qpa` 0.1.0 over `GF(2)`. Paths use
the repository left-to-right convention. QPA performs quotient and Cartan
checks only, so module side is not applicable. All enumerations are
deterministic.

## Remaining scope

Exactly 138 profile-D cubic types remain over `GF(2)`. Other coefficient
fields remain separate scopes.
