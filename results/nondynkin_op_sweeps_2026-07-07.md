# Non-Dynkin OP sweeps

Date: 2026-07-07
Time: 12:49 JST

Scripts:

- `scripts/python/nondynkin_op_sweep.py`
- `scripts/python/nondynkin_rad2_cycle_sweep.py`

Machine-readable outputs:

- `data/nondynkin_op_sweep_2026-07-07-batch1.json`
- `data/nondynkin_op_sweep_2026-07-07-cycles.json`
- `data/nondynkin_rad2_cycle_sweep_n8_2026-07-07.json`
- `data/nondynkin_rad2_cycle_light_n5_n10_2026-07-07.json`

## Scope

These examples have loops or oriented cycles, so they are not quotients of
acyclic Dynkin path algebras.  They are also genuinely non-special-biserial by
valency: at least one vertex has out-degree at least 3.

All computations are over `GF(2)` using the QPA AR-knitting backend.  Counts
below are generated configurations, not isomorphism classes.

## Successful generated configurations

Total successful generated configurations: 29.

Every successful row satisfies the triple equality

```text
profile_Q(A) = profile_Q(A^op) = profile_S(A).
```

Breakdown:

| family | successful | skipped/error | largest indecs | largest profile sum |
| --- | ---: | ---: | ---: | ---: |
| loop-exit checkpoint | 3 | 0 | 19 | 960 |
| cycle/two-cycle mixed batch | 9 | 6 | 20 | 10368 |
| systematic rad2 cycle full prefix | 13 | 0 | 26 | 82944 |
| systematic rad2 cycle light extension | 5 | 0 | 24 | 93312 |

The union of successful generated configurations across these files has 29
raw configurations.  Some small cases are visibly related by relabeling, so
this should not be quoted as 29 non-isomorphic algebras without a separate
isomorphism-deduplication pass.

## Largest successful cases

- `rad2_cycle6_v0e2_v3e1`: 24 indecomposables, profile sum 93312.
- `rad2_cycle4_v0e2_v1e2`: 26 indecomposables, profile sum 82944.
- `rad2_cycle4_v0e2_v2e2`: 26 indecomposables, profile sum 82944.
- `rad2_cycle7_v0e2`: 23 indecomposables, profile sum 69984.

## Skips and limits

The radical-cube cycle/two-cycle cases in
`data/nondynkin_op_sweep_2026-07-07-cycles.json` returned `A_error` under the
guard and are not counted as evidence.  Slow cases were interrupted before
negative evidence appeared:

- `loop_p2_e2_tails11_nocut`
- `rad2_cycle5_v0e2_v1e2`
- `rad2_cycle7_v0e2_v3e1`
- `rad2_cycle8_v0e2`

These need checkpointed per-case continuation or a faster closure algorithm.

## Takeaway

The evidence now extends beyond Dynkin quotients: loop and oriented-cycle
quivers give 29 successful generated non-Dynkin configurations with no OP
mismatch observed.
