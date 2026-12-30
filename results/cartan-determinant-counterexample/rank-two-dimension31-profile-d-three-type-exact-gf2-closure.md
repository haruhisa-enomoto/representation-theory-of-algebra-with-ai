# Dimension-31 profile-D three-type exact `GF(2)` closure

Date: 2026-07-25T02:15:51+09:00
Agent: codex, with exact computation by `d31_profile_d_next5`
Status: proved/agent (top-socle and grading implications);
verified-computationally (complete finite presentation census)

## Result and scope

In the binary dimension-31 profile-D cubic frontier of Claim 125, the
complete invariant stratum

```text
(dim e,dim f,dim E_a,s,forced-P dimension)=(2,2,2,2,4)
```

contains three cubic orbits, represented by

```text
q=132096, 132608, 263680.
```

Every compatible filtered algebra in this stratum has infinite global
dimension. This closes three more of the 252 cubic types. Together with the
earlier profile-D results, 117 types are closed and 135 remain.

## Exact census

The complete quadratic-capacity and stabilizer calculation gives

```text
raw quadratic pairs                            1,271,403
pairs containing the forced cubic space           68,355
capacity-valid quadratic pairs                     3,651
labeled homogeneous flags                          9,405
homogeneous flag orbits                              391
tail classes modulo cubic arrow lifts             30,784.
```

The maintained exact truncated two-sided ideal leaves 1,688 valid classes.
The untruncated QPA quotient filter then separates them as

```text
target Cartan [[6,5],[11,9]]                        776
nontarget Cartan [[7,5],[10,9]]                     912.
```

Among the 776 target classes, 768 have an arrow-lift-saturated quadratic
top-socle recurrence. The remaining eight have zero-tail representatives
and positive path-length gradings. The established top-socle and positive
grading criteria therefore force infinite global dimension in every target
case.

## PBW-scope correction

The linear degree-five PBW shortcut used in the earlier `dim f=3` strata is
not valid in this `dim f=2` stratum. For cubic type `q=132096`, homogeneous
flag 58 with zero tail passes that shortcut but has exact truncated quotient
dimension 34 rather than 31. The complete closure above therefore uses the
maintained exact two-sided ideal on all 30,784 gauge classes, followed by
the untruncated QPA Cartan filter. Earlier strata remain valid because their
surviving representatives were independently checked in QPA; this result
only narrows the safe scope of the shortcut.

## Computation record

The machine-readable records are

- `capacity census`;
- `homogeneous flags`;
- `top-socle census`;
- `PBW-scope witness`;
- `exact validity census`;
- `QPA Cartan filter`; and
- `residual gradings`.

The maintained programs are in
[`rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2/).
The top-socle stage uses the shared
[`top_socle.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension31-profile-d-e2-f3-gf2/top_socle.py).

Run the exact stages from the repository root as

```text
BOX=experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2
DATA=data/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2

uv run python $BOX/capacity.py
uv run python $BOX/homogeneous.py
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension31-profile-d-e2-f3-gf2/top_socle.py \
  --flags ${DATA}-homogeneous.json --output ${DATA}-top-socle.json
uv run python $BOX/direct_validity.py --workers 8
uv run python tools/research_preflight.py --profile qpa
uv run python $BOX/qpa_filter.py
uv run python $BOX/residual_gradings.py
```

The run used Python 3.12.11 and the Python binding to `qpa` 0.1.0 over
`GF(2)`. Paths use the repository left-to-right convention. QPA performs
quotient and Cartan checks here, so module side is not applicable.

## Remaining scope

Exactly 135 profile-D cubic types remain over `GF(2)`: seven with
`dim e=1` and 128 with `dim e=2`. Other fields remain separate scopes.
