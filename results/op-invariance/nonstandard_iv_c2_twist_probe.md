# Ivanov--Volkov nonstandard RFS C2 contact

Date: `2026-07-12T00:16:06+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/nonstandard_iv_c2_twist_probe.py`

Conventions: right modules over `GF(2)`; relation words use left-to-right
path order.  Fac uses spans of all Hom images from arbitrary selected direct
sums, and Sub uses the independent joint-kernel criterion.

This is the smallest (`n=2`) Ivanov--Volkov characteristic-two representative
derived equivalent to the nonstandard RFS type.  It is not Asashiba's
different `Lambda(2)` presentation and not a census.

- Indecomposables: `19`.
- Closed subcategories: `182` on each side.
- Exact equality: `R_Q(A;q)=R_S(A;q)=R_Q(A^op;q)`.
- Palindromic: `False`.
- Common profile: `[1, 2, 4, 7, 10, 12, 15, 16, 17, 17, 17, 15, 13, 11, 9, 6, 4, 3, 2, 1]`.

The order-two outer map `x -> x+x^2+x^3` lies in the connected subgroup
`x -> x+u*x^2+v*x^3`.  The accompanying proof note shows that its quadratic
semilinear twist is an explicit Lang/Artin--Schreier coboundary, so the fixed
algebra is this split `GF(2)` algebra.  The computation therefore certifies OP
for the one descended first contact; it does not assert OP for all nonstandard
representatives.
