# Finite-D Bruhat interval battery for incidence algebras

Date: 2026-07-12

Exact command:

```bash
bash tools/uv-run python experiments/incidence-op/finite_d_bruhat_interval_battery.py
```

Input field: GF(2). Conventions: right modules, quotient closure under
`Fac(add C)`. The Bruhat polynomial uses Coxeter length, hence it is
compared with the reverse of the subcategory-size profile.

| case | type | indec. | Q states | exhaustive hits | hit pattern | root embeddings per hit |
|---|---|---:|---:|---:|---|---|
| diamond | D4 | 11 | 168 | 3 | w0*(1), w0*(3), w0*(4) | 4, 4, 4 |
| poset_n5_01_02_03_04_13_23 | D5 | 18 | 1536 | 2 | w0*(2 1), w0*(1 2) | 2, 2 |
| poset_n5_01_02_03_04_13_14_23 | D5 | 19 | 1800 | 2 | w0*(5), w0*(4) | 2, 2 |

Every row exhausts the entire finite Weyl group. For every hit, an
explicit integral basis sends the incidence Tits Gram matrix to the
standard `D_n` root lattice and sends all indecomposable dimension
vectors bijectively onto the inversion roots of the displayed word.
The JSON gives every hit, reduced word, basis, inversion root, and
module-to-root correspondence.

The exact Poincare-complement identities are:

- `diamond`: `P_D4(q) - P_[e,w](q) = q^6 P_A3(q)`.
- `poset_n5_01_02_03_04_13_23`: `P_D5(q) - P_[e,w](q) = q^7 (1+q) P_D4(q)`.
- `poset_n5_01_02_03_04_13_14_23`: `P_D5(q) - P_[e,w](q) = q^10 P_A4(q)`.

## Boundary of the certificate

This proves a root-set statement and a coefficientwise length-profile
identity for the three fixed algebras. It does **not** identify the
quotient-closed inclusion lattice with Bruhat order, and it does not
supply a statewise sorting-word bijection. Those stronger assertions
must be proved separately before the pattern becomes a class theorem.
