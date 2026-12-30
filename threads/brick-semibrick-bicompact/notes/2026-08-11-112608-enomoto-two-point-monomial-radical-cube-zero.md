# Enomoto for two-point monomial algebras with radical cube zero

Date: 2026-08-11T11:26:08+09:00

Agent: codex

Status: proved/agent

## Statement

Let `k` be an algebraically closed field and let `Lambda` be a connected
two-point monomial `k`-algebra with `rad^3 Lambda=0`. If `Lambda` is
brick-infinite, then `mod Lambda` contains an infinite semibrick.

Thus Enomoto's infinite-semibrick conjecture holds for this class, without a
finite-global-dimension hypothesis.

## The minimal quotient supplied by Wang

Qi Wang proves that such a `Lambda` is tau-tilting finite if and only if it
has no quotient isomorphic to the Kronecker algebra, `Omega_3`, or
`Omega_3^op`, where

```text
Omega_3 = kQ/(beta_1^2,beta_2^2,beta_1 beta_2,beta_2 beta_1),

Q: 1 --mu--> 2, with two loops beta_1,beta_2 at 2.
```

The presentation is at arXiv:2206.00239v2, source lines 86--96 and
638--642; the quotient classification is Theorem `result-rad-cube-zero`,
source lines 810--817.

Since brick-finiteness is equivalent to tau-tilting finiteness, a
brick-infinite `Lambda` therefore has one of these three algebras as a
quotient. It remains only to exhibit infinite semibricks in the three
minimal quotients.

## An explicit affine-line semibrick for `Omega_3`

For `t in k`, define the right `Omega_3`-module `M_t` by

```text
M_t(1)=k,                 M_t(2)=k e_1 direct-sum k e_2,
mu(1)=e_1,
beta_1=E,                beta_2=tE,
E(e_1)=e_2,              E(e_2)=0.
```

All four defining relations hold because `E^2=0`.

Let `(a,F):M_t->M_s` be a homomorphism, with `a in k` its component at
vertex 1 and `F in End_k(k^2)` its component at vertex 2. The arrow and loop
equations are

```text
F e_1 = a e_1,       FE=EF,       tFE=sEF.
```

The centralizer of `E` consists of the matrices `p I+rE`. The first equation
then forces `p=a` and `r=0` whenever `s=t`, so
`End_Omega_3(M_t)=k`. If `s!=t`, the last two equations give `FE=0`, hence
`p=0`; the first equation then forces `a=r=0`. Consequently

```text
Hom_Omega_3(M_t,M_s) = 0  for t!=s,
End_Omega_3(M_t) = k.
```

Because an algebraically closed field is infinite, `{M_t | t in k}` is an
infinite semibrick. Applying vector-space duality gives an infinite
semibrick for `Omega_3^op`.

For completeness, the Kronecker algebra has its usual affine-line
semibrick: take dimension vector `(1,1)` and let its two arrows act as
`1,t`. The same two scalar equations give bricks and zero Hom between
distinct parameters.

Finally, restriction of scalars along a quotient map
`Lambda ->> Gamma` identifies `mod Gamma` with a full subcategory of
`mod Lambda`. It therefore preserves bricks and all Hom spaces. Inflating
the appropriate family proves the statement.

## Significance and boundary

The theorem is a genuine infinite-global-dimension extension of the earlier
rank-two result: `Omega_3` has loops and infinite global dimension. It also
shows that Wang's radical-cube-zero minimal-quotient classification is already
strong enough to force the geometric object required by Enomoto's conjecture,
not merely tau-tilting infinitude.

The argument currently uses Wang's algebraically closed-field hypothesis and
does not classify arbitrary two-point algebras.

## Canonical implications

- Enomoto's conjecture holds for connected two-point monomial algebras with
  radical cube zero over an algebraically closed field.
- In Wang's minimal list, the non-biserial algebra `Omega_3` itself carries
  an explicit affine-line semibrick of dimension vector `(1,2)`.
- Any finite-dimensional algebra having the Kronecker algebra, `Omega_3`, or
  `Omega_3^op` as a quotient satisfies Enomoto's implication.

## References

- Qi Wang, *tau-tilting finiteness of two-point algebras II*,
  arXiv:2206.00239v2. Presentation and main-result summary at source lines
  86--119; `Omega_3` at lines 638--642; radical-cube-zero classification at
  lines 810--817.
