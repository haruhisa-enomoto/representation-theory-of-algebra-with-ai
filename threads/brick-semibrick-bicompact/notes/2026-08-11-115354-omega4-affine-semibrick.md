# An affine-line semibrick for Wang's `Omega_4`

Date: 2026-08-11T11:53:54+09:00

Agent: codex

Status: proved/agent

## Statement

Let `k` be algebraically closed and

```text
Omega_4 = kQ/(beta_1^3,beta_2^2,beta_2 beta_1,
              mu beta_2,beta_1^2 beta_2),

Q: 1 --mu--> 2, with loops beta_1,beta_2 at 2.
```

Then `mod Omega_4` contains an affine-line semibrick of dimension vector
`(1,3)`.

This is the remaining minimal tau-tilting-infinite algebra constructed in
Wang's *tau-tilting finiteness of two-point algebras II* that was not already
covered by claims 58--60.

## Construction

For `t in k`, let `M_t(1)=k` and
`M_t(2)=k e_1 direct-sum k e_2 direct-sum k e_3`. Define

```text
mu(1)=e_1,

beta_1(e_1)=e_2,   beta_1(e_2)=e_3,   beta_1(e_3)=0,
beta_2(e_1)=0,     beta_2(e_2)=t e_3, beta_2(e_3)=0.
```

All five relations are immediate. In particular, `beta_2 beta_1=0` in the
right-module path convention because the image of `beta_2` lies in
`k e_3`, which `beta_1` kills; `mu beta_2=0` because `beta_2(e_1)=0`.

Let `(a,F):M_t->M_s` be a homomorphism. The `beta_1` equation says that `F`
commutes with one size-three Jordan block `N`, so

```text
F=pI+qN+rN^2.
```

The `mu` equation `F(e_1)=a e_1` forces `p=a` and `q=r=0`. Hence `F=aI`.
The remaining `beta_2` equation is

```text
a t beta_2,1 = a s beta_2,1,
```

where `beta_2,1` is the fixed nonzero map `e_2->e_3`; equivalently,
`(t-s)a=0`. Therefore

```text
End_Omega_4(M_t)=k,
Hom_Omega_4(M_t,M_s)=0  for t!=s.
```

Since `k` is infinite, the modules `M_t` form an infinite semibrick.

## Significance

Claims 58--60 and this construction give concrete module-level infinite
semibricks for every minimal tau-tilting-infinite algebra
`Omega_1,...,Omega_5` constructed in Wang's paper. The present family is
smaller than the `Omega_1` family and uses a general reusable pattern: a loop
with a cyclic framed Jordan block reduces its centralizer to scalars, after
which a second-loop parameter enforces cross-Hom orthogonality.

## Canonical implications

- `Omega_4` and `Omega_4^op` satisfy Enomoto's implication, with explicit
  infinite semibricks of dimensions `(1,3)` and `(3,1)`.
- All five Wang-II minimal examples now have explicit infinite semibricks.
- Any algebra with `Omega_4` or `Omega_4^op` as a quotient satisfies
  Enomoto's implication.

## References

- Qi Wang, *tau-tilting finiteness of two-point algebras II*,
  arXiv:2206.00239v2. Proposition `Omega-4` and its presentation at source
  lines 1732--1740.
