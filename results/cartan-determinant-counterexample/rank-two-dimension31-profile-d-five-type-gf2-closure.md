# Dimension-31 profile-D five-type binary closure

Date: 2026-07-25T00:59:43+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle implication);
verified-computationally (complete finite presentation census)

## Question and scope

This closes the complete `GF(2)` profile-D cubic invariant stratum

```text
C=[[6,5],[11,9]], arrows=(2,4),
layers=(2,4);(4,6);(7,1);(1,2);(2,0),
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,3,1,1,6).
```

The notation and fixed quartic factor line are those of Claim 125. The
stratum has exactly five cubic orbits.

## Exact census

For each cubic representative, the computation enumerates all compatible
quadratic quotient-dual spaces and all seven-dimensional other cubic spaces,
then quotients the homogeneous flags by the stabilizer of the fixed pair
`(a,q)`. The exact counts are

```text
cubic orbits                                               5
raw quadratic pairs                                  504,525
capacity-valid quadratic pairs                            28
homogeneous flags before stabilizers                      84
homogeneous flag orbits                                   70
tail classes modulo cubic arrow lifts                  4,480.
```

One cubic type has no compatible flag. Every one of the 70 live flags has ten
tail slots and arrow-lift gauge rank four. The exact degree-five PBW system
has rank five on every flag, leaving two valid classes per flag and 140 valid
classes in total. The linear PBW criterion agrees with the maintained exact
truncated ideal on 730 targeted tails.

All 140 valid classes have an arrow-lift-saturated quadratic top-socle
witness. The resulting same-simple summand in a second syzygy over the
algebra or its opposite forces infinite projective dimension. QPA 0.1.0
also checks all 140 representatives as admissible dimension-31 quotients of
Loewy length six with repository Cartan matrix `[[6,5],[11,9]]`.

Therefore every algebra in this five-type box has infinite global dimension.
Together with Claim 126, 107 of the 252 profile-D cubic types are closed.
Exactly 145 remain: seven of `e`-rank one and 138 of `e`-rank two.

## Computation record

The machine-readable artifacts are

- `homogeneous.json`;
- `top-socle.json`;
- `validity.json`; and
- `qpa.json`.

Run the tracked programs from the repository root:

```text
DIR=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f3-gf2
CUBIC=data/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-gf2-cubic-types.json

uv run python $DIR/homogeneous_s1_r6.py \
  --cubic $CUBIC --output <homogeneous.json>
uv run python $DIR/top_socle.py \
  --flags <homogeneous.json> --output <top-socle.json>
uv run python $DIR/validity.py \
  --flags <homogeneous.json> --top-socle <top-socle.json> \
  --output <validity.json>
uv run python tools/research_preflight.py --profile qpa
uv run python $DIR/qpa_audit.py \
  --flags <homogeneous.json> --validity <validity.json> \
  --output <qpa.json>
```

Python 3.12.11 and `qpa` 0.1.0 were used over `GF(2)`. Paths use the
repository left-to-right convention. QPA performs quotient and Cartan checks,
so module side is not applicable. The computation is deterministic.

## Remaining scope

The next measured profile-D box is the four-type stratum `(2,3,1,2,5)`.
This result says nothing about profile D over another field.
