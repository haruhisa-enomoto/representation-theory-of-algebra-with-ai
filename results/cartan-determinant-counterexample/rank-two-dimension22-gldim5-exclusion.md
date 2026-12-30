# Rank-two dimension-22 global-dimension-five exclusion

Date: 2026-07-25T02:39:26+09:00
Agent: codex, with exact computation by `d20_p4_p6_equality`
Status: proved/agent (filtration necessity);
verified-computationally (exact finite arithmetic)

## Result

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly two simple modules,

```text
dim A=22, det C(A)=-1
```

satisfies `gldim(A)>5`.

Up to opposition and simultaneous vertex exchange, the Cartan and arrow
necessities leave only

```text
C=[[2,3],[7,10]],  arrows=(4,2),(5,2),(6,2).
```

Exact radical-profile enumeration gives respectively four, four, and two
profiles. The maintained all-stage filtration screen applies to both
algebra orientations, both simples, and terminal projective dimensions one
through five. Its exact census is

```text
profiles                         10
filtration systems              200
fixed-part preinfeasible         40
solver infeasible               156
solver feasible                   4
left profile survivors            0
right profile survivors           2
two-sided profile survivors       0.
```

GLPK and CBC agree on all 160 solver calls. Consequently no presentation
enumeration, over `GF(2)` or another field, is needed in this box.

## Exhaustiveness and independent checks

Since `dim J=20`, the exhaustive nilpotence cap is `J^21=0`. Enumerating
every cap from five through 21 returns the same ten profiles after terminal
zero layers are removed; all ten end in degree four. The independent
rank-generic profile enumerator gives the same list. Padding each profile
with zero layers through degree 20 changes none of the 200 filtration
statuses.

The tensor-overlap screen independently reduces ten profiles to six, but
the two-sided filtration result is already empty.

## Computation record

The exact data are

- `frontier.json`;
- `overlap.json`; and
- `audit.json`.

The programs are in
[`rank-two-dimension22-gldim5`](../../experiments/cartan-determinant-counterexample/rank-two-dimension22-gldim5/).
Run from the repository root:

```text
DIR=experiments/cartan-determinant-counterexample/\
rank-two-dimension22-gldim5
DATA=data/cartan-determinant-counterexample/\
rank-two-dimension22-gldim5

uv run python $DIR/frontier.py --output ${DATA}-frontier.json
uv run python $DIR/overlap.py \
  --frontier ${DATA}-frontier.json --output ${DATA}-overlap.json
uv run python $DIR/audit.py \
  --frontier ${DATA}-frontier.json --output ${DATA}-audit.json
```

The run used Python 3.12.11, GLPK 5.0, and CBC 2.10.7. It is deterministic
and field-independent at the recorded numerical-necessity level.
