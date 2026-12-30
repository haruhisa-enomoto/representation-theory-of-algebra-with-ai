# Enomoto for Wang's radical-fifth-power two-point class

Date: 2026-08-11T11:44:00+09:00

Agent: codex

Status: proved/agent

## Statement

Let `k` be algebraically closed. Let `Lambda=kQ/I` be monomial with
`rad^5 Lambda=0`, where `Q` has vertices `1,2`, loops `alpha,beta` at the
respective vertices, and arrows `mu:1->2`, `nu:2->1`. If `Lambda` is
brick-infinite, then `mod Lambda` contains an infinite semibrick.

Thus Enomoto's conjecture holds for the whole class in Wang's Theorem
`result-Q(1111)`.

## The remaining minimal quotient

Wang's theorem says that `Lambda` is tau-tilting infinite exactly when it has
one of `Omega_1`, `Omega_2`, `Omega_5` and their opposite algebras as a
quotient (arXiv:2206.00239v2, source lines 2107--2117). Claim 59 already
handles `Omega_1`, its opposite, and the gentle algebra `Omega_2`; duality
handles `Omega_2^op`. It remains to treat

```text
Omega_5 = kQ'/(beta^3, beta nu, nu mu nu, nu mu beta^2),

Q': 1 --mu--> 2 --nu--> 1, with a loop beta at 2.
```

This presentation is at source lines 1957--1963.

## An affine-line semibrick for `Omega_5`

For `t in k`, define `M_t` with

```text
M_t(1)=k u_1 direct-sum k u_2,
M_t(2)=k e_1 direct-sum k e_2 direct-sum k e_3,

mu(u_1)=e_1,       mu(u_2)=e_2,
nu(e_1)=u_2,        nu(e_2)=nu(e_3)=0,
beta_t(e_1)=t e_2,  beta_t(e_2)=e_3,  beta_t(e_3)=0.
```

The four relations hold directly: `beta_t^3=0`, the image of `beta_t` is
killed by `nu`, `nu mu nu=0`, and `nu mu beta_t^2=0`.

Let `(A,F):M_t->M_s` be a homomorphism. Since `mu` is the fixed inclusion of
`span(u_1,u_2)` as `U=span(e_1,e_2)`, the equation for `mu` says that
`F(U) subset U` and determines `A=F|_U`. Write an arbitrary such `F`, and
then impose `A nu=nu F`. The result has the form

```text
F(e_1)=a e_1+b e_2,
F(e_2)=a e_2,
F(e_3)=q e_2+r e_3,

A(u_1)=a u_1+b u_2,
A(u_2)=a u_2.
```

The equation `F beta_t=beta_s F`, evaluated successively on
`e_3,e_2,e_1`, gives

```text
q=0,       r=a,       b=0,       (t-s)a=0.
```

Therefore `End_Omega_5(M_t)=k`, while
`Hom_Omega_5(M_t,M_s)=0` for `t!=s`. Since `k` is infinite, the family
`{M_t | t in k}` is an infinite semibrick. Vector-space duality supplies the
same conclusion for `Omega_5^op`.

If the original `Lambda` is brick-infinite, the
brick-finite/tau-tilting-finite equivalence and Wang's quotient theorem now
give one of the six listed quotients. Inflating the corresponding infinite
semibrick along that quotient proves the statement.

## Significance

This removes both finite global dimension and the radical-cube-zero bound in
a class allowing loops and arrows in both directions. Together with claims
58--59, every minimal tau-tilting-infinite quotient appearing in Wang's
principal two-point monomial classifications now has a concrete module-level
infinite semibrick.

## Canonical implications

- Enomoto's conjecture holds for Wang's monomial `Q(1,1,1,1)` class with
  radical fifth power zero.
- `Omega_5` and `Omega_5^op` have explicit affine-line semibricks, of
  dimension vectors `(2,3)` and `(3,2)` respectively.
- Any finite-dimensional algebra having `Omega_5` or `Omega_5^op` as a
  quotient satisfies Enomoto's implication.

## References

- Qi Wang, *tau-tilting finiteness of two-point algebras II*,
  arXiv:2206.00239v2. `Omega_5` at source lines 1957--1963 and Theorem
  `result-Q(1111)` at lines 2107--2117.
