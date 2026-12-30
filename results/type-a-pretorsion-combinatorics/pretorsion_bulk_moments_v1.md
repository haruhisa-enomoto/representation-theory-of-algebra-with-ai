# Computation: type-A pretorsion bulk moments

Date: 2026-08-12T04:54:39.544536+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Verify the exact first four factorial-moment formulas for
`H_n(q)=B_(n+1)(1,q)` for every quiver rank
`1<=n<=20`.  Full stored coefficient rows
were independently cross-checked through `n=12`.

## Conventions and encoding

The coefficient of `q^k` counts pretorsion theories with middle size
`k`, conditional on the established type-A q-Gandhi identification.
The verifier constructs the polynomial by the Han--Zeng weighted
Dyck-path transfer, with down-step weights
`alpha_(2s-1)=[s]_q^2` and `alpha_(2s)=[s]_q[s+1]_q`.

## Implementation

- Program: `experiments/type-a-pretorsion-combinatorics/pretorsion_bulk_moments.py`
- Backend: exact Python integer arithmetic
- Python: `3.12.11`
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_bulk_moments.py --max-n 20`
- Seed: none; the computation is deterministic

## Output

- Machine-readable artifact: `data/type-a-pretorsion-combinatorics/pretorsion_bulk_moments_v1.json`
- The program is the re-verifier.

## Result

For every rank in the stated closed range, the exact Dyck-path rows
satisfy, with `T_n=|G_(2n+4)|`,

```text
H_n'(1)  = (T_(n+1)-(2n+3)T_n)/2,
H_n''(1) = (3T_(n+2)-(14n+31)T_(n+1)
              +(12n^2+46n+42)T_n)/12.
H_n'''(1) and H_n''''(1) equal the formulas recorded in Claim 17.
```

This is a bounded exact verification, not the all-rank proof.
