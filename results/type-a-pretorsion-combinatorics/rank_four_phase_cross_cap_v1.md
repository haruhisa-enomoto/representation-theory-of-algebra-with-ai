# Rank-four phase-cross cap certificate

- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_phase_cross_cap.py`
- Python: `3.12.11`.
- Scope: all endpoint lengths in {1,2}^2, every phase-parity chamber, and every interior phase count from three through six.
- Coefficient stream SHA-256: `7b44de33e120056a47c53231944b7d209de1658bde9b2198e93ca2575cabbe8b`.

| interior phases | chambers | negative coefficients | positive constants |
|---:|---:|---:|---:|
| 3 | 32 | 0 | 24 |
| 4 | 64 | 0 | 64 |
| 5 | 128 | 0 | 128 |
| 6 | 256 | 0 | 256 |

Every chamber difference from the formal same-length symmetric-cap polynomial has nonnegative ordinary monomial coefficients.
Whenever the cap exists (`L>=5`), three-phase equality occurs only at phase lengths `(2,L-4,2)`; four through six phases are strict.
Every unsharpened cap cross is strictly positive.
Within the certified three-through-six-phase strata, the sharpened cross first fails in the cap family with endpoint lengths `(1,1)` and interior phases `(2,275,2)`: its exact value is `-229970`, while the unsharpened cross is `56552801`.
