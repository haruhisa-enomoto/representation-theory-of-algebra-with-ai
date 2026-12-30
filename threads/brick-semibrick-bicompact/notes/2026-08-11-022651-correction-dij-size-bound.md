# Correction: the DIJ quotient has no established relative size bound

Date: 2026-08-11T02:26:51+09:00
Agent: codex

## Correction

The earlier version of claim 33 asserted that, for

```text
E=End_A(T),       J=rad E,       B=T/JT,
```

one has

```text
dim E <= dim B dim T.                                         (1)
```

The argument was invalid.  Lifts `t_1,...,t_r` of a basis of `T/JT`
generate `T` as an `E`-module by Nakayama's lemma, but an element of `E`
acting on `T` is not an `E`-linear endomorphism for that same action.  Thus
its values on those module generators do not determine its values on their
`E`-multiples.

The failure of the inference is already visible for a faithful module over
a local matrix algebra.  Let `V=k^d` with standard basis and let

```text
E = k 1 + N subset End_k(V),
```

where `N` is the algebra of all strictly upper-triangular matrices.  Then
`E` is local, `rad E=N`, `V/NV` is one-dimensional, and `e_d` generates
`V` as an `E`-module.  Nevertheless

```text
dim E = 1+d(d-1)/2 > d = dim(V/NV) dim V
```

for `d>=3`.  Indeed, the proposed evaluation map
`E -> V`, `f |-> f(e_d)`, has the nonzero kernel consisting of strictly
upper-triangular matrices with zero last column.  This example is a
counterexample to the module-theoretic inference used in the proof; it is
not asserted to realize `E` as the full endomorphism algebra of an
`A`-module of dimension `d`.

Consequently, the campaign presently has no proof that
`dim B/dim T` stays away from zero.  That assertion has been removed from
claim 33.  In claim 34, the normalized limit `beta` of the DIJ brick vectors
must now be allowed to vanish.

## Surviving statements

The correction does not affect the following arguments.

- The Mousavand--Paquette quadratic lower bound
  `dim End_A(T)>=epsilon ||g_T||_1^2>=c(dim T)^2` in a minimal Enomoto
  counterexample.
- The DIJ properties that `B` is a faithful brick along the tail,
  `T(B)=Fac(T)`, and distinct tau-rigid modules give distinct `B`.
- The minimum-rank brick contraction, its square-zero and semibrick
  properties, and the factorization `B ->> im f`.
- The exact identities `Hom_A(T,B)=k`, `Ext^1_A(T,B)=0`, and
  `g_T dot dimvec B=1`.
- The normalized equations

  ```text
  C_A gamma=beta+rho,        beta,rho>=0,
  gamma dot beta=0,          gamma dot rho=gamma^t C_A gamma>0,
  ```

  now explicitly including the possible case `beta=0`.

## Canonical implications

- Any future use of a relatively large DIJ quotient requires a new argument;
  it cannot be deduced from Nakayama generation over `End_A(T)`.
- The residual centralizer route remains valid, but its hardest escape now
  includes quadratic local endomorphism algebras whose DIJ tops are
  asymptotically negligible.
