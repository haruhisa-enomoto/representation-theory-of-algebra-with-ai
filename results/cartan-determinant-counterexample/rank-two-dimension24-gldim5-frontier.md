# Rank-two dimension-24 global-dimension-five frontier

Date: 2026-07-25T03:38:48+09:00
Agent: codex, with exact computation by `d24_gldim5_frontier`
Status: proved/agent (filtration and tensor necessities);
verified-computationally (exact finite arithmetic)

Subsequent status: Claims 149, 154--155, 158, 162, and 164 eliminate eight
of the 51 profile boxes over `GF(2)`, leaving at most 43. The arbitrary-field
numerical frontier in this report is unchanged.

## Result

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=24, det C(A)=-1, gldim(A)<=5.
```

Up to opposition and simultaneous vertex exchange, its Cartan matrix,
opposite arrow multiplicities, and source-indexed radical-layer profile
belong to an explicit list of 51 profiles in
`overlap.json`.
These are necessary numerical profiles, not known realizable algebra
presentations.

The exact Cartan/arrow frontier has 13 states:

```text
C=[[2,5],[5,12]]: arrows=(3,3),(3,4),(4,4)

C=[[5,6],[6,7]]: arrows=(2,2),(2,3),(2,4),(2,5),(3,3),
                          (3,4),(3,5),(4,4),(4,5),(5,5).
```

The third Cartan representative `[[1,4],[4,15]]` has no arrow pair satisfying
the Claim-14 inequalities. The final 51 profiles occur in five states:

```text
C=[[2,5],[5,12]], arrows=(3,3):  1
C=[[5,6],[6,7]],  arrows=(2,2): 21
C=[[5,6],[6,7]],  arrows=(2,3): 21
C=[[5,6],[6,7]],  arrows=(2,4):  6
C=[[5,6],[6,7]],  arrows=(3,3):  2.
```

## Exact reduction

Since `dim J(A)=22`, the exhaustive nilpotence cap is `J^23=0`. After
terminal zero layers are removed, the normalized profile count for radical
caps 5 through 11 is

```text
138, 360, 600, 679, 714, 721, 722
```

and remains 722 for every cap through 23. The largest nonzero radical degree
is ten. The complete filtration and overlap census is

```text
normalized profiles                         722
filtration systems                       14,440
fixed-part preinfeasible                   2,888
solver calls                              11,552
  infeasible                              10,376
  feasible                                 1,176
left profile survivors                       173
right profile survivors                      187
two-sided filtration survivors               143

odd-overlap survivors                        111
all-degree structural impossibilities         44
all-degree-overlap survivors                   67
three-factor window-overlap survivors          51.
```

The first stage applies the maintained all-stage radical-filtration system
on both module sides, both simples, and terminal projective dimensions one
through five. The later stages apply the odd-degree, all-degree, and
three-factor tensor-overlap necessities.

## Exhaustiveness and checks

The independent generic profile enumerator produced 840 raw profiles with a
nonzero degree-four layer and the same 722 normalized profile orbits as the
capped bipartite enumerator. Dimension 24 has nontrivial state stabilizers:
profile canonicalization removes 118 duplicate representatives, distributed
as 64, 46, and 8 in states S04, S08, and S11.

GLPK and CBC agree on all 11,552 base solver calls and all 995 overlap-stage
solver calls. The audit recomputes 642 overlap capacities and window tests.
It also pads 63 deterministic profiles through degree 22—every final
survivor and at least one profile in every state—and reproduces all 1,260
filtration statuses.

The focused maintained-library suite passes:

```text
PYTHONPATH=. uv run pytest -q \
  tests/test_cartan_rank_two_frontier.py \
  tests/test_cartan_search_profiles.py \
  tests/test_cartan_search_finite_pd.py

26 passed
```

## Computation record

The exact artifacts are

- `frontier.json`;
- `overlap.json`; and
- `audit.json`.

The programs are in
[`rank-two-dimension24-gldim5`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim5/).
Run from the repository root:

```text
DIR=experiments/cartan-determinant-counterexample/\
rank-two-dimension24-gldim5
DATA=data/cartan-determinant-counterexample/\
rank-two-dimension24-gldim5

uv run python $DIR/frontier.py --output ${DATA}-frontier.json
uv run python $DIR/overlap.py \
  --frontier ${DATA}-frontier.json --output ${DATA}-overlap.json
uv run python $DIR/audit.py \
  --frontier ${DATA}-frontier.json \
  --overlap ${DATA}-overlap.json \
  --output ${DATA}-audit.json
```

The canonical run used Python 3.12.11, GLPK 5.0, and CBC 2.10.7. It is
deterministic and field-independent at the recorded numerical-necessity
level; no coefficient-field enumeration or QPA presentation computation is
part of this frontier.

## Remaining scope

The 51 profiles are the complete residual of the current numerical screens.
They still require realizability analysis or stronger field-independent
obstructions. This result does not close dimension 24 and does not exhibit a
counterexample.
