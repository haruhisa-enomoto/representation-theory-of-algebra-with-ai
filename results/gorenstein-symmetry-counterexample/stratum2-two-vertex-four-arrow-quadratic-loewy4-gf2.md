# Stratum GS-2: two-vertex four-arrow quadratic-generated Loewy-4 GF(2) sieve

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding), package version 0.1.0, right
modules, path products left to right, field GF(2).
Program: `experiments/gorenstein-symmetry-counterexample/stratum1-two-vertex-three-arrow-loewy4-gf2.py`
Invocation (per quiver, sharded):
`uv run python ... --quiver {2L|LT|LL|DD|3T} --quadratic --bound 8 --cap 200 --shard-index i --shard-count n ...`
Data: `data/gorenstein-symmetry-counterexample/stratum2-quiver-*-quadratic-loewy4-gf2.json`

## Question

Does any two-vertex four-arrow GF(2) algebra `kQ/(I_2 + J^4)`, with `I_2` a
space of quadratic relations whose generated ideal leaves Loewy length
exactly 4, have exactly one finite self-injective dimension?

## Scope

The five four-arrow two-vertex quiver classes with arrows in both
directions between the vertices (required for a viable counterexample; see
the thread ledger):

- `[2L]` two loops at vertex 1 plus two-cycle `a: 1->2`, `b: 2->1`
- `[LT]` loop at 1, double arrow `1->2`, return `2->1` (mirror class covered
  through the opposite algebra: GSC(A) fails iff GSC(A^op) fails)
- `[LL]` loop at each vertex plus two-cycle
- `[DD]` double arrow `1->2` plus double arrow `2->1`
- `[3T]` triple arrow `1->2` plus return `2->1`

Ideals: every GF(2) subspace `I_2` of the degree-2 path space (component by
component), ideal `= <I_2> + J^4`, degree-3 part the generated one
`D_3(I_2)`. Not covered here: degree-3 relation choices strictly above
`D_3(I_2)` (recorded as a later opportunity). Exclusions as in GS-1:
opposite-algebra folding where the class is self-opposite, Loewy length
below 4, visibly monomial presentations. No GL(2, F_2) generator folding:
the case list is raw on purpose and GL-redundant entries are recomputed
(exact counts stay exact; redundancy only costs time).

Method identical to GS-1 (bounded minimal syzygy iteration on both sides,
Zaks equality as decision step), bound 8, dimension cap 200.

## Counts

| quiver | enumerated | op-folded | Loewy-excluded | monomial-excluded | computed | Gorenstein | undecided | candidates |
|---|---|---|---|---|---|---|---|---|
| `[3T]` | 256 | 105 | 31 | 28 | 92 | 25 | 67 | 0 |
| `[LL]` | 625 | 223 | 63 | 152 | 187 | 8 | 179 | 0 |
| `[LT]` | 800 | — | 103 | 231 | 466 | 3 | 463 | 0 |
| `[DD]` | 4489 | 1506 | 1057 | 134 | 1792 | 106 | 1686 | 0 |
| `[2L]` | 18700 | 7806 | 1969 | 556 | 8369 | 30 | 8339 | 0 |

Gorenstein self-injective dimension values: `[3T]` 25 rows all id 3;
`[LL]` ids 0 (2 rows), 2 (6 rows); `[LT]` id 2 (3 rows); `[DD]` 106 rows
all id 3; `[2L]` 30 rows all id 0 (self-injective, symmetric by
construction, not candidates).

`[2L]` is split by algebra dimension (exact histogram computed in advance:
8369 computed rows, 7502 of dimension <= 21, 867 of dimension >= 22): the
main part runs at cap 200 (12 shards, data file
`stratum2-quiver-2L-main-dim-le21-...`), the tail (near-free ideals,
dimensions 22--35, termination-undecidable in practice) at cap 80.

## Outcome (closed)

No counterexample candidate anywhere in GS-2: 10,906 computed
presentations across the five classes, 172 Iwanaga--Gorenstein, 10,734
undecided (no side terminating within its bound/cap), 0 candidates. The
`[2L]` main part contributed 7,502 computed rows (30 Gorenstein, all
self-injective) and the tail 867 (all undecided).

## Escalation E-2

Program: `escalate-undecided.py` (bound 18, cap 400,
`--exclude-double-capped`).
Data: `data/gorenstein-symmetry-counterexample/escalation2-quiver-{3T,LL,LT,DD}-bound18-cap400.json`

All 617 undecided rows of the four closed classes whose bound-8 run did not
cap both sides (`[3T]` 18, `[LL]` 47, `[LT]` 153, `[DD]` 399) were rerun at
bound 18 / cap 400. This includes the 11 mixed-profile rows (one side small
through 8 steps, other side capped), the sharpest near-candidates in the
data. All 617 remained undecided; no side terminated; 0 candidates. The
small sides carry small bounded syzygies through 18 steps (dimensions
2--20), consistent with eventual periodicity, i.e. both self-injective
dimensions infinite.
