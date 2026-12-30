# Nonstandard representation-finite selfinjective OP probe

Date: `2026-07-11T16:49:51+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/nonstandard_rfsi_op_probe.py`

Conventions: right modules over `GF(2)`; relation words are written in left-to-right path order.  Fac uses all Hom-image spans (quotients of finite direct sums), and Sub uses the independent joint-kernel criterion.

This is one theoretically selected characteristic-two test, not a census.

- Algebra: Asashiba's nonstandard RFS representative `Lambda(2)`, type `(D_6,1/3,1)`.
- Indecomposables: `20`.
- Quotient-closed, submodule-closed, and opposite quotient profiles: exact match.
- Number of closed subcategories: `214` on each side.
- Palindromic: `False`.

Profile:

`[1, 2, 4, 7, 10, 13, 16, 18, 19, 20, 20, 18, 16, 14, 12, 8, 6, 4, 3, 2, 1]`

Polynomial:

`1 + 2*q + 4*q^2 + 7*q^3 + 10*q^4 + 13*q^5 + 16*q^6 + 18*q^7 + 19*q^8 + 20*q^9 + 20*q^10 + 18*q^11 + 16*q^12 + 14*q^13 + 12*q^14 + 8*q^15 + 6*q^16 + 4*q^17 + 3*q^18 + 2*q^19 + q^20`

Interpretation: OP survives the smallest nonstandard representation-finite selfinjective algebra.  The profile is nonpalindromic, so this is not a consequence of rank reversal.  No claim is made for the full nonstandard family `Lambda(m)`.
