# Ambient AR Euler principal-cone probe

Date: 2026-07-12

Command:

```bash
bash tools/uv-run python experiments/op-invariance/ar_principal_cone_probe.py
```

Conventions: basic right modules over the split fields of the committed
mesh battery; `Phi=I-Theta^++Tau^+`; `alpha` and `beta` are the old
projective/injective wall indicators.  Quotient closure uses Theorem L's
factor-dependent truncated ladder, hence includes direct-sum generation.

## Battery result

- Meshes: 13
- Subset-side checks: 37664
- Fixed-principal mismatches: 0
- Accepted nonunimodular blocks: 0
- Q/S profile mismatches: 0
- Q/S determinant-refined mismatches: 0

| mesh | n | subsets/side | singular principal blocks | total closed sets |
|---|---:|---:|---:|---:|
| A3_fork | 6 | 64 | 0 | 24 |
| A3_line | 6 | 64 | 0 | 24 |
| A3_rad2 | 5 | 32 | 0 | 18 |
| D4_star | 12 | 4096 | 0 | 192 |
| lollipop_dual | 7 | 128 | 0 | 20 |
| crossing | 13 | 8192 | 0 | 504 |
| kx4 | 4 | 16 | 0 | 5 |
| kx5 | 5 | 32 | 0 | 6 |
| nak2c3 | 6 | 64 | 5 | 16 |
| loop_two_exits | 11 | 2048 | 104 | 96 |
| comm_square | 11 | 2048 | 0 | 168 |
| A4_line | 10 | 1024 | 0 | 120 |
| A4_mixed | 10 | 1024 | 0 | 120 |

Every accepted principal block has determinant one.  Thus the
determinant refinement is exact here but supplies no multiplicity
weight: strict factor categories force unimodularity.

The ordinary complementary-cone/LCP strengthening is already too
small.  On the A3 fork, 11 of the 24 accepted Q states have mixed
signs in the complementary residual (and likewise on the S side).
Requiring the residual to have one sign recovers only the familiar
bi-closed/Gaussian locus, not the one-sided family whose profile OP
compares.

## Scope barriers certified

The first abstract matrix has determinant one, nonnegative integral
inverse, every principal minor equal to one, positive wall balance,
and equal wall-support sizes, but its Q/S principal-cone profiles are
`[1, 2, 2, 2, 1]` and
`[1, 2, 3, 1, 1]`.
The second even has a permutation Coxeter matrix, but violates the
AR mesh sign pattern and still fails.  Hence a proof must use the full
translation-mesh structure, not generic inverse positivity, P-matrix
properties, principal unimodularity, or a monomial Coxeter transform.

The termination witness also distinguishes early wall coverage from
artinianity: with empty tau and a directed 3-cycle every subset is
accepted immediately at an old wall, while the theta ladder is periodic.
