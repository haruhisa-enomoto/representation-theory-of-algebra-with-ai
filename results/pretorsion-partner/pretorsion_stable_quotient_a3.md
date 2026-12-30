# A pretorsion stable quotient that is not preabelian

Conventions: `A = k(1 -> 2 -> 3)`; quotient by maps factoring
through `Z = add(M13)`. The calculation is field-independent.

Exact command:
`bash tools/uv-run python experiments/pretorsion-partner/pretorsion_stable_quotient_a3.py`

Stored-QPA pretorsion-pair check: **pass**.

Quotient Hom dimensions (rows are sources, columns are targets):

| | M11 | M12 | M22 | M23 | M33 |
|---|---:|---:|---:|---:|---:|
| M11 | 1 | 0 | 0 | 0 | 0 |
| M12 | 1 | 1 | 0 | 0 | 0 |
| M22 | 0 | 1 | 1 | 0 | 0 |
| M23 | 0 | 0 | 1 | 1 | 0 |
| M33 | 0 | 0 | 0 | 1 | 1 |

For `p: M12 -> M11`, the pointwise dimension vector of its
kernel functor is `(0, 0, 1, 0, 0)`.
The columns of the table are the indecomposable representable
vectors, and no nonnegative sum of them equals this vector.
Representable: **False**.
Thus `p` has no kernel in the ideal quotient, so the quotient
is not preabelian.
