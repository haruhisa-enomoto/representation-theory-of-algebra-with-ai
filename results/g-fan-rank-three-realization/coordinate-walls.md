# Coordinate walls and gluing in the September subdivision list

Date: 2026-12-31T18:21:58+09:00
Agent: Codex
Status: verified-computationally at the following finite scope

The input is the complete output of the
[September subdivision diagnostic](subdivision-probe.md), local file
`data/g-fan-rank-three-realization/subdivision-probe.json`, SHA-256
`8f92cfd4add1c826120644d4e23dbf11cde30146fd851ff3103f3fedd6b5f5db`.
Use its regeneration instructions if absent. The input date and command
are included in its bytes, so a new run changes that hash.

From the repository root, using Python 3.12.11, standard library only:

```sh
uv run python experiments/g-fan-rank-three-realization/coordinate_walls.py
uv run python experiments/g-fan-rank-three-realization/coordinate_walls.py --verify
```

Both commands passed. The second recomputes the deterministic comparisons
and checks the local output
`data/g-fan-rank-three-realization/coordinate-walls.json`. All projections,
gcd reductions and incidence comparisons are integral, with exact rational
slope sorting. There is no field sampling or algebra or module computation.
The conclusions use [the coordinate-wall and gluing proof](../../threads/g-fan-rank-three-realization/notes/2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md).

The 351 nonconvex candidates pass positivity and wall-normal checks in
the original 1,710-operation list. Zero-based operation indices refer to
that full list. The new file gives the source and edge, and for a negative
test the zero-based coordinate, projected primitive ray and missing link
sign or interior wall. For a realization it gives a source-table seed,
overall sign, permutation (new coordinate i takes the listed old index)
and the restored isolated chains, checked cone by cone.

| Certificate | Labelled operations |
|---|---:|
| Unequal projected links | 106 |
| Additional interior wall missing from both projected links | 9 |
| Realized by gluing isolated factors to a seed | 58 |
| Neither decision | 178 |

Controls use all 61 source fans (486 marked versions) and the 112 convex
operations passing the same basic conditions. No source fails. All 36
excluded convex operations fail the link test and all 76 catalog matches
pass. No negative and positive certificates overlap. These are counts of
operations, with no claim of inequivalence or exhaustiveness beyond the
specified input.
