# Split radical-square-zero canonicality reduction

Date: 2026-08-07T08:26:44+09:00
Last checked: 2026-08-07T08:39:16+09:00
Agent: codex

## Status and correction

This note does **not** prove canonicality, even in the split
radical-square-zero case. An earlier draft claimed that it did. Rechecking
the draft against the independent audit exposed the same kind of gap that
invalidated the general proof claim: one component of Keller's derived
bimodule action was identified with the published Chen--Li--Wang cochain by
assertion rather than construction.

What survives is a useful reduction of the split case to one explicit
arity-one formula. Its evidence status is `open`; no special-case theorem is
admitted from this note.

## Setup

Let `Q` be a finite quiver without sinks and put

```text
Lambda=kQ/(kQ_1)^2,       E=kQ_0,       A=Lambda^op,
M=kQ_1,                   L=L(Q).
```

Use Keller's right-`A` convention, equivalently left `Lambda`-modules. At
bidegree `(m,p)`, Chen--Li--Wang identify a relative singular cochain with a
sum of parallel-path elements of the two forms

```text
x=(gamma,beta_p...beta_1),
y=s^-1(gamma,beta_p...beta_0).
```

Their strict intermediate map is

```text
rho(x)=beta_1^*...beta_p^* gamma,
rho(y)=s^-1 u,
u=beta_0^*beta_1^*...beta_p^* gamma.
```

These are the formulas at Chen--Li--Wang, arXiv:2007.06895v3, TeX lines
3201--3213 and 3487--3509.

## The part that is justified

Wang's finite-stage comparison sends a singular cocycle to a bimodule map
between bar syzygies; see arXiv:1801.07990v1, TeX lines 497--518. Keller's
functor `H=F^!G^*` sends the identity bimodule to the identity category
bimodule, and a bimodule morphism acts by derived tensor product; see
arXiv:1809.05121v10, TeX lines 627--664. Consequently, on an object `X` the
finite-stage map has the expected tensor-action component

```text
z tensor x |-> f(z) tensor_Lambda x.
```

After restricting to the singular-Yoneda generator `E`, the `E`-output
cochain `x` therefore gives the degree-zero value

```text
beta_1^*...beta_p^* gamma=rho(x),
```

using CKWW's explicit signed identification
`L -> End_SY(E)^op` (arXiv:2109.11278v3, TeX lines 1621--1693). The radical
output of `y` annihilates `E`, so its degree-zero value is zero. This checks
only the object component of the action.

## Exact missing component

Let `P -> L` be Chen--Li--Wang's two-term projective `L`-bimodule resolution.
Their injection into the normalized relative bar resolution is

```text
iota(1 tensor s tensor 1)
  = - sum_(alpha:s(alpha)=i) alpha^* tensor_E s alpha tensor_E 1
```

at vertex `i`; see TeX lines 1667--1674. Hence, if `h_f` is an actual
normalized Hochschild representative of Keller's restricted derived
bimodule action, its value on the suspended generator is necessarily

```text
- sum_(alpha:s(alpha)=i) alpha^* h_(f,1)(s alpha).          (1)
```

The desired comparison with `rho(y)=s^-1u` would follow from the single
formula

```text
h_(f,1)(s alpha)=-alpha u.                                 (2)
```

Indeed, substituting (2) into (1) gives

```text
sum_alpha alpha^* alpha u=u
```

by the Cuntz--Krieger relation. Formula (2) is also exactly the arity-one
formula for the **Chen--Li--Wang** cochain
`Hom(pi,L)(s^-1u)` (TeX lines 3806--3812 and 3843--3881).

That agreement does not prove (2) for Keller's map. CKWW's composition and
stabilization formulas describe morphisms in the singular Yoneda category,
but they do not construct the higher/naturality component of the morphism of
category bimodules produced by Keller's right-adjoint model. Using the
Chen--Li--Wang formula itself to supply that component would assume the
canonicality square that must be proved.

Thus a valid repair must first construct a bar or cofibrant-bimodule
representative of Keller's `H` followed by `p^*`, and only then derive (2).
The small-resolution calculation reduces the comparison to that task; it
does not perform it.

## Scope boundary

Even a proof of (2) would settle only the split, undeformed,
radical-square-zero base case. The arbitrary-separable transport and the
nonzero-radical-multiplication deformation comparison identified in the
audit response would remain open.

## Canonical implications

- No split radical-square-zero canonicality theorem is currently proved in
  this thread.
- In the split base case, the unresolved canonical-action square is reduced
  to constructing Keller's restricted Hochschild representative and checking
  its arity-one value (2).
