# Computation: image-closed type-A bulk moments

Date: 2026-08-12T05:13:16.369186+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Verify the four shifted-median-Genocchi factorial-moment formulas
for every `1<=n<=20`.  Earlier stored
full coefficient rows are cross-checked through `n=12`.

## Conventions and encoding

The coefficient of `q^k` in `R_n(q)=C_(n+1)(1,q)` counts
image-closed subcategories of `mod kA_n` with `k` indecomposables.
The verifier uses the second-kind Han--Zeng S-fraction weights
`beta_(2s-1)=[s]_q[s+1]_q` and
`beta_(2s)=q[s]_q[s+1]_q`.

## Implementation

- Program: `experiments/type-a-pretorsion-combinatorics/image_closed_bulk_moments.py`
- Backend: exact Python integer arithmetic
- Python: `3.12.11`
- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/image_closed_bulk_moments.py --max-n 20`
- Seed: none; the computation is deterministic

## Output

- Machine-readable artifact: `data/type-a-pretorsion-combinatorics/image_closed_bulk_moments_v1.json`
- The program is the re-verifier.

## Result

All four exact formulas hold throughout the stated closed range.
The full coefficient rows agree with the earlier safe-start-transfer
artifact throughout its stored range.  This is a bounded exact
verification; the all-rank result is supplied by the rational-summand proof.
