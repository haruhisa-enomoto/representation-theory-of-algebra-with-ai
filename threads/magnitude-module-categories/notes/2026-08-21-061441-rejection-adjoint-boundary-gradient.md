# Rejection adjoints give the exact boundary gradient

Date: 2026-08-21T06:14:41+09:00
Agent: Codex (GPT-5)

## Setup

Retain the representation-directed primitive-deletion setup of Claims 3--5:
`B=A/AeA`, `H=H_E`, and

```text
delta_E=c_E-r_E.
```

Work with finitely generated left modules, as in the source paper, and let
`j:B-mod -> A-mod` be the inclusion.  Its left and right adjoints are

```text
L(X)=X/(AeA)X,             R(X)={x in X | (AeA)x=0}.
```

For an object in either module category, write `|X|_oplus` for its number of
indecomposable direct summands, with multiplicity, and put

```text
lambda(X)=|L(X)|_oplus,     rho(X)=|R(X)|_oplus.
```

Both functions equal one on an indecomposable `B`-module.

Split the crossing arrows as in Claim 4:

```text
X_in ={M -> Y | M in B, Y in H},
X_out={Y -> M | Y in H, M in B}.
```

## Source-map rejection identity

For `M in ind(B)`, let

```text
f_A:M -> theta_A^+(M)
```

be the minimal left almost-split (source) morphism in `A-mod`, with cokernel
`tau_A^-(M)`; use zero for the translate at the injective boundary.  Applying
the right-exact functor `L` gives

```text
M -> L(theta_A^+(M)) -> L(tau_A^-(M)) -> 0.       (1)
```

The first map in (1) is left almost split in `B-mod`.  Indeed, a nonsection
from `M` to a `B`-module is a nonsection in `A-mod`, hence factors through
`f_A`; adjunction makes the factorization pass uniquely through `L(f_A)`.
Moreover `L(f_A)` cannot be a section, since a left inverse would correspond
under adjunction to a left inverse of `f_A`.

Minimalize `L(f_A)`.  The standard Krull--Schmidt minimalization lemma gives a
`B`-module `W_M` such that

```text
L(theta_A^+(M)) = theta_B^+(M) direct_sum W_M,
L(tau_A^-(M))   = tau_B^-(M)   direct_sum W_M.    (2)
```

The second isomorphism follows by taking cokernels in (1); it also covers the
injective boundary under the zero-translate convention.  Hence, in the split
Grothendieck group of `B-mod`,

```text
[theta_B^+(M)]-[tau_B^-(M)]
  =L([theta_A^+(M)]-[tau_A^-(M)]).                (3)
```

This is the Artin-algebra version of the source-map rejection formula in
Iyama's rejection theory.  Iyama II, Theorem 6.3 and 6.3.1--6.3.3, give the
general rejective-subcategory minimalization; the explicit virtual source-map
formula appears as 5.5.1 in *A generalization of Rejection Lemma of
Drozd--Kirichenko*.

## Summing (3)

Apply the summand-count augmentation to (3) and sum over `M in ind(B)`.
The left side is `A_B-E_B`, the number of `B`-arrows minus the number of
`B`-meshes.  On the right side, an internal arrow `M->X` contributes
`lambda(X)=1`, while an arrow `M->Y` entering `H` contributes `lambda(Y)`.
Similarly, an ambient translate `tau_A^-(M)` in `B` contributes one, while a
translate in `H` contributes its `lambda` value.

Write `A_0,E_0` for the old arrows and meshes wholly in the complement of
`H`.  Claim 5's crossing-mesh bijection pairs every `M->Y` in `X_in` with the
crossing mesh starting at `M` and ending at `tau_A^-(M)`.  Therefore (3) sums
to

```text
(A_0+c_E)-(E_0+r_E)
 =A_0-E_0
  +sum_{M->Y in X_in}(lambda(Y)-lambda(tau_A^-(M))).
```

Cancellation gives

```text
c_E-r_E
 =sum_{M->Y in X_in}(lambda(Y)-lambda(tau_A^-(M))).  (4)
```

## Dual formula

Apply the left-exact right adjoint `R` to minimal right almost-split (sink)
morphisms.  The dual factorization and minimalization argument gives

```text
[theta_B^-(M)]-[tau_B(M)]
  =R([theta_A^-(M)]-[tau_A(M)]).
```

Summing over targets and using the dual crossing-mesh bijection yields

```text
c_E-r_E
 =sum_{Y->M in X_out}(rho(Y)-rho(tau_A(M))).       (5)
```

Equations (4)--(5) are two adjoint boundary gradients for the same Schur
correction.  Individual summands can be negative, and even the corresponding
split-Grothendieck vector difference need not be positive; the remaining sign
problem is genuinely the total finite-hammock boundary pairing.

## Canonical implications

- Record (4)--(5) as a proved claim.
- Replace the informal rejection-adjoint route by these exact formulas.
- Keep `c_E>=r_E`, and hence the magnitude conjecture, open.
