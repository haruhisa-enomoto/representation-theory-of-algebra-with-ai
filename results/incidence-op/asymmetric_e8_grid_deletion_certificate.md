# Asymmetric seven-point E8-grid deletion certificate

Date: 2026-07-12T14:03:43+09:00

Command: `bash tools/uv-run python experiments/incidence-op/asymmetric_e8_grid_deletion_certificate.py`

The specimen is the induced subposet of `[2] x [4]` obtained by
deleting `(0,2)`. It is not self-dual: the Hasse degrees of the two
upper covers of its unique minimum are `{3,2}`, whereas those of the
two lower covers of its unique maximum are `{2,2}`. The parent Tits
Gram matrix has leading principal
minors `[2, 3, 4, 5, 6, 4, 2, 1]`, hence is positive definite with determinant
one; Loupias subtraction certifies finite type for the deletion.

The generated incidence presentation has `8` Hasse
arrows and `5` path-equality relations. QPA over `GF(2)`
finds `47` indecomposables. Exact Horn enumeration gives
`1,059,840` closed states and verifies coefficientwise

```text
R_Q(A;q) = R_S(A;q) = R_Q(A^op;q).
```

The common coefficient list is `[1, 7, 29, 91, 237, 537, 1090, 2022, 3476, 5596, 8506, 12287, 16955, 22446, 28610, 35214, 41957, 48495, 54471, 59546, 63430, 65907, 66851, 66234, 64126, 60685, 56140, 50770, 44879, 38769, 32717, 26958, 21673, 16984, 12956, 9604, 6902, 4794, 3205, 2051, 1247, 713, 378, 182, 77, 27, 7, 1]`.

It is not palindromic. Thus this hard positive test cannot be explained
by rank reversal inside one closure lattice. It is evidence only, not a
proof of Incidence OP.
