Date: 2026-08-07T09:11:15+09:00
Agent: codex
Type: proof

# Relative higher evaluation and finite-level Gorenstein-bimodule purity

## Setup

Let `Lambda` and `Gamma` be Artin algebras and let
`_Lambda U_Gamma` be a faithfully balanced selforthogonal bimodule.  For a
finitely generated left `Lambda`-module `X` and a finitely generated right
`Gamma`-module `Y`, write

```text
D_U(X)  = RHom_Lambda(X,U),
D'_U(Y) = RHom_Gamma(Y,U).
```

The Hom--Hom currying isomorphism makes `D_U` and `D'_U` a contravariant
derived adjunction.  Denote its biduality units by

```text
delta_X  : X -> D'_U D_U X,
delta'_Y : Y -> D_U D'_U Y.
```

They satisfy the triangle identity

```text
D_U(delta_X) delta'_{D_U X} = id_{D_U X}.
```

For a module of `U`-grade at least `n`, define its degree-`n` relative
higher evaluation `sigma^U_n` to be the bottom-cohomology edge map of the
corresponding derived unit.  This specializes to Gelinas's higher
evaluation when `Lambda=Gamma` and `U=Lambda`.

## Relative triangle theorem

Let `M` be a left `Lambda`-module of `U`-grade `n` and put

```text
N = Ext_Lambda^n(M,U).
```

Assume that the `U`-grade of the right `Gamma`-module `N` is at least `n`.
Then

```text
Ext_Lambda^n(sigma^U_n(M),U) sigma^U_n(N) = id_N.       (1)
```

The proof of [`paper-conjecture-resolutions:2`](../../paper-conjecture-resolutions/CLAIMS.md)
uses only the formal derived triangle identity, naturality, and the two
bottom-cohomology edge identifications.  Replacing the regular bimodule by
`_Lambda U_Gamma` changes none of those steps: the grade hypotheses isolate
the same degree-`n` edge terms on the two sides, and taking `H^n` in the
relative derived triangle gives (1).

## Relative Ext-host theorem

Let `0 != L <= N` be a right `Gamma`-submodule of `U`-grade at least `n`.
Then

```text
sigma^U_n(L): L -> Ext_Lambda^n(Ext_Gamma^n(L,U),U)
```

is a monomorphism, and `L` has `U`-grade exactly `n`.

Indeed, (1) makes `sigma^U_n(N)` a split monomorphism.  Naturality for the
inclusion `i:L -> N` gives

```text
Ext_Lambda^n(Ext_Gamma^n(i,U),U) sigma^U_n(L)
    = sigma^U_n(N) i.
```

The right side is monic, hence `sigma^U_n(L)` is monic.  Its target would
be zero if `Ext_Gamma^n(L,U)=0`; since `L` is nonzero, this is impossible.
The assumed lower bound on the grade is therefore an equality.

## Finite-level relative purity

Assume now that `_Lambda U_Gamma` is an `n`-Gorenstein bimodule in the
sense of Huang.  The defining strong-grade conditions on both sides imply
that `N=Ext_Lambda^n(M,U)` and every nonzero submodule `L <= N` have
`U`-grade at least `n`.  The relative Ext-host theorem therefore shows:

> If `M` has `U`-grade `n`, then `Ext_Lambda^n(M,U)` is either zero or is
> `U`-pure of grade `n`.

The symmetric statement holds for right `Gamma`-modules.

This is a finite-level endpoint result.  Huang,
*k-Gorenstein Modules*, arXiv:math/0409177v2, Corollary 3.8 (TeX lines
819--842), shows that the `n`-Gorenstein condition is equivalent to the
double-Ext functors preserving all monomorphisms only in degrees
`0,...,n-1`.  The result here does not claim preservation of arbitrary
monomorphisms in degree `n`; it proves instead that degree-`n` evaluation
is monic for submodules hosted inside the first degree-`n` Ext image.  That
is sufficient for relative purity and is not supplied by the lower-degree
preservation theorem.

There is a second nearby result which separates old and new content more
precisely.  Huang's Lemma 2.2 (source lines 257--266), together with the
strong-grade condition in Proposition 3.5 (lines 666--719), already implies
that the whole nonzero module `N=Ext_Lambda^n(M,U)` has `U`-grade exactly
`n`: if its grade were at least `n+1`, Lemma 2.2 would force `N=0`.
This does not give exact grade for a nonzero submodule `L<=N`, since the
strong-grade hypothesis provides only the lower bound `grade_U L>=n`.
The relative triangle theorem supplies the missing nonvanishing
`Ext_Gamma^n(L,U)!=0`, and hence upgrades exact grade of the whole Ext module
to endpoint purity of all its nonzero submodules.

Huang's Theorem 4.1 (source lines 916--987) obtains relative degree-`g`
duality under a Gorenstein bimodule and finite injective-dimension
hypotheses.  The present purity statement is local in the single degree
`n` and uses neither Gorensteinness in all degrees nor finite injective
dimension.

A bounded local-corpus and web search on 2026-08-07 found Huang's paper and
relative Auslander--Bridger work on semidualizing modules, but no statement
of this finite-level endpoint submodule-purity theorem.  Its novelty remains
`unverified` beyond that bounded check.

## Canonical implications

- The higher triangle mechanism extends from the regular bimodule to a
  two-ring faithfully balanced selforthogonal bimodule.
- An `n`-Gorenstein bimodule has finite-level relative purity at the
  endpoint degree `n`, complementing Huang's lower-degree monomorphism
  preservation theorem.
- The regular-bimodule specialization recovers the exact-grade part of
  [`higher-double-ext-duality:1`](../LEDGER.md); the latter retains the
  additional delooping conclusion.
