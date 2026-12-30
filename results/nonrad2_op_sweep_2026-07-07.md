# Non-radical-square-zero OP sweep

Date: 2026-07-07
Time: 13:45 JST

Script: `scripts/python/nonrad2_op_sweep.py`

Machine-readable output:
`data/nonrad2_op_sweep_2026-07-07-batch1.json`

## Scope

This sweep explicitly excludes radical-square-zero examples.  Every generated
case has at least one surviving length-2 path, recorded as
`surviving_length2_paths` in the JSON.

All completed cases in this batch have a loop, so they are not quotients of
acyclic Dynkin path algebras.  They are also genuinely non-special-biserial by
valency at the loop vertex.

All computations are over `GF(2)` using the QPA AR-knitting backend.

## Results

Successful matched cases: 9.

Every successful row satisfies:

```text
profile_Q(A) = profile_Q(A^op) = profile_S(A).
```

| case | indecs | profile sum | surviving length-2 paths |
| --- | ---: | ---: | ---: |
| `loop_p3_e2_tails00_nocut` | 17 | 320 | 1 |
| `loop_p4_e2_tails00_nocut` | 24 | 960 | 1 |
| `loop_p5_e2_tails00_nocut` | 32 | 2688 | 1 |
| `loop_p3_e2_tails10_nocut` | 33 | 8640 | 2 |
| `loop_p3_e2_tails10_cuts0` | 19 | 960 | 1 |
| `loop_p4_e2_tails10_cuts0` | 26 | 2880 | 1 |
| `loop_p2_e2_tails10_nocut` | 19 | 960 | 1 |
| `loop_p2_e2_tails20_nocut` | 29 | 11520 | 2 |
| `loop_p2_e2_tails20_cuts0` | 16 | 1152 | 1 |

Largest successful case: 33 indecomposables.

Largest profile sum: 11520.

## Skipped / slow

Four generated rows hit the guard/timeout and are not counted:

- `loop_p3_e3_tails000_nocut`
- `loop_p4_e3_tails000_nocut`
- `loop_p5_e3_tails000_nocut`
- `loop_p4_e2_tails10_nocut`

The next tail-length-3 case was interrupted after the checkpointed rows above.
No mismatch was observed.

## Takeaway

The current non-Dynkin evidence is no longer only radical-square-zero:
non-rad2 loop/exit algebras with surviving length-2 paths give 9 additional
matches, including cases with 32-33 indecomposables.
