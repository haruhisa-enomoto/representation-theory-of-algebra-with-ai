# APR reflection obstruction probe

Date: 2026-07-11T18:28:58+09:00

Command: `bash tools/uv-run python experiments/op-invariance/apr_reflection_obstruction_probe.py`

Field and conventions: `GF(2)`, right modules, relations written
left-to-right.  Fac uses all Hom-image spans (quotients of finite direct
sums); Sub uses the independent joint-kernel criterion.  Every selected
`TrD` replacement is checked by QPA to be a tilting module of projective
dimension at most one.

| case | #ind A | #ind APR(A) | outside Hom(T,-) sector | mixed indecs | #closed A | #closed APR(A) |
|---|---:|---:|---:|---:|---:|---:|
| A2_hereditary | 3 | 3 | 1 | 0 | 6 | 6 |
| A3_hereditary | 6 | 6 | 1 | 0 | 24 | 24 |
| A3_radical_square_zero | 5 | 6 | 2 | 1 | 18 | 24 |
| D4_hereditary | 12 | 12 | 1 | 0 | 192 | 192 |
| lollipop_source_dual | 7 | 11 | 5 | 4 | 20 | 42 |
| crossing | 13 | 14 | 2 | 1 | 504 | 600 |

Here “outside Hom(T,-) sector” is `#ind APR(A) - (#ind A - 1)`.  The APR
torsion class coming from the deleted simple contributes one new simple, so
the remaining number is the mixed-indecomposable count.  It is zero in the
hereditary controls, one for radical-square-zero A3 and crossing, and four for
the dual lollipop reflection.

## State-dependent saturation defects

- `A3_radical_square_zero`: 9 residual states; defects `{'0': 6, '1': 3}`; the mixed module is forced in 3 states.  The expected rank-shift profile is `[0, 1, 2, 3, 2, 1, 0]`, whereas ambient Fac saturation gives `[0, 1, 2, 2, 2, 1, 1]`.
- `crossing`: 252 residual states; defects `{'0': 96, '1': 156}`; the mixed module is forced in 156 states.  The expected rank-shift profile is `[0, 1, 4, 10, 20, 31, 40, 43, 39, 30, 19, 10, 4, 1, 0]`, whereas ambient Fac saturation gives `[0, 1, 4, 9, 16, 24, 31, 36, 37, 34, 27, 18, 10, 4, 1]`.

The radical-square-zero A3 source and its APR target already lie inside the
representation-directed triangular finite-type class.  Thus the changed
number of indecomposables and the nonconstant saturation defect are an exact
obstruction to a rank-preserving full-module APR correspondence beyond the
hereditary/free-sink setting.  The crossing calculation shows the same defect
on a non-palindromic mandatory control, rather than only on a tiny chain.
