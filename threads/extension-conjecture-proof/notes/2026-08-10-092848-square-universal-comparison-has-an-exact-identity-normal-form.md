# The square universal comparison has an exact identity normal form

Date: 2026-08-10T09:28:48+09:00
Agent: codex
Type: chain-level normal form for the zero top-Yoneda-cokernel branch

## Statement

Retain Claim 67's universal extension

```text
0 -> T=S tensor_k E^* -> R_E=pA/K_E -> S -> 0,
m=dim_k(E),       b=dim_k Ext_A^M(S,S),
```

under bounded self-Ext. Suppose the top Yoneda multiplication

```text
Ext_A^(M-1)(S,S) tensor_k E -> Ext_A^M(S,S)             (1)
```

is surjective, so Claim 67's excess `q` is zero. Let
`F:P_bullet^T->P_bullet^(R_E)` be a comparison lifting `T->R_E`, with
`P_bullet^T=(P_bullet^S)^m` and
`P_M^(R_E)=Q_(M-1)^(K_E)`. There are projective bases in which

```text
P_M^T       =(pA)^(mb) direct-sum C,
P_M^(R_E)   =(pA)^(mb) direct-sum D,       C,D in add(fA),

F_M = id_((pA)^(mb)) direct-sum H                         (2)
```

for an `A`-map `H:C->D`.

Put `Gamma=fAf`, `U=pAf`,

```text
X_T=(Omega_A^(M+1)S)^m f,
Y=Omega_A^M(K_E)f,
W=U^(mb) direct-sum Cf,
W'=U^(mb) direct-sum Df.
```

Then the universal final-tail map is exactly the restriction

```text
gamma=(id_(U^(mb)) direct-sum Hf)|X_T : X_T -> Y.       (3)
```

If

```text
0 -> X_T --a--> W --pi--> Z^m -> 0,
Z=Omega_A^M(S)f,
```

and `h:W->Y` is any extension of `gamma`, then there is a unique
`t:Z^m->W'` such that

```text
jh-(id_(U^(mb)) direct-sum Hf)=t pi,                    (4)
```

where `j:Y->W'` is inclusion. Thus every putative extension in Claim 66
must cancel the literal identity on the complete marked bridge block by a
map factoring through the terminal quotient `Z^m`.

## Exact Gaussian elimination

Claim 67 gives equal marked multiplicities `mb` in the source and target of
`F_M`, and its marked top block has rank `mb`. In arbitrary projective
decompositions write

```text
F_M = [ a  b ]
      [ c  d ],                                          (5)
```

where `a:(pA)^(mb)->(pA)^(mb)`. Its reduction modulo `rad(pAp)` is
invertible. Hence `a` is invertible over the matrix ring of the local
algebra `pAp`. Elementary source and target automorphisms transform (5) to

```text
[ 1  0 ]
[ 0  d-ca^(-1)b ],                                      (6)
```

which proves (2). Changing these projective bases and the adjacent
differential matrices preserves the comparison as a chain map.

Restriction by `f` is exact. The chain identity makes `F_M` carry
`Omega_A^(M+1)T` into `Omega_A^(M+1)R_E=Omega_A^M(K_E)`, giving (3).

## The affine equation for every corner extension

Let `G=id_(U^(mb)) direct-sum Hf:W->W'`. Equation (3) says

```text
Ga=j gamma.                                              (7)
```

If `h` extends `gamma`, then `(jh-G)a=0`. Since `pi` is the cokernel of
`a`, there is a unique `t` with `jh-G=t pi`, proving (4). On the marked
bridge summand, (4) reads

```text
j h|_(U^(mb)) = inclusion_(U^(mb)->W')
                 + t pi|_(U^(mb)).                      (8)
```

This is the exact form of the remaining reverse-pairing problem. If the
`U`-components of `h` lie in Claim 66's contraction image, then those
contractions and the quotient factor in (8) must cancel a literal identity
matrix. No radical or stable ambiguity remains in the marked block.

Equivalently, in the projective mapping cone of `F`, (2) gives a
contractible two-term direct summand

```text
(pA)^(mb) --1--> (pA)^(mb),
```

which can be cancelled exactly. The remaining terms at that comparison
level are supported on `f`; the effect of the marked vertex survives only
through the adjacent quotient-factor correction in (4).

## Boundary exposed

The square branch is no longer merely a rank equality. It contains a fixed
identity block, and Claim 66's two defects describe the only two ways that
its restriction to the final syzygy can avoid ambient projective
factorization.

The theorem does not prove that equation (8) is impossible. A closing
argument must show that a quotient factor through `Z^m` and contractions
through `Y tensor_Gamma fAp` cannot cancel the marked identity, or else use
such a cancellation to construct another marked return.

## Canonical implications

- Surjectivity of top Yoneda multiplication gives an exact identity block,
  not only an invertible marked-top matrix.
- The universal tail map is the restriction of `id_(U^(mb)) direct-sum Hf`.
- Every corner extension satisfies the affine identity-cancellation
  equation (4)--(8).
