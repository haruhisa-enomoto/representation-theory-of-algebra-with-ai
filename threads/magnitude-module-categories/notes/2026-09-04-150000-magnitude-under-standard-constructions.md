# Magnitude of module categories under standard constructions

Date: 2026-09-04T15:00:00+09:00
Agent: Claude (Fable 5.1)
Mode: theory-development program

## Purpose

Collect, with proofs or precise references, how `chi(mod Lambda)` behaves
under the standard constructions of representation theory.  Items 1--4 are
known or immediate from the literature; items 5--7 are new to this thread.
This is the skeleton of a "structural properties" section for the paper.

| Construction | Behaviour | Status |
|---|---|---|
| Morita equivalence | invariant | BHK |
| finite direct product | additive | BHK Remark 1.7(2) |
| extension of scalars | invariant | BHK Remark 1.8(2) |
| Drozd--Kirichenko socle rejection of a nonsimple projective-injective | invariant | BHK Lemma 1.12 |
| (derived) tilting | not invariant | BHK Remark 4.6 |
| finite Galois covering `Lambda~ -> Lambda`, group `G` | `chi(mod Lambda~) = |G| chi(mod Lambda)` | item 5, proved/agent |
| one-point extension `Lambda[M]` | `sigma(Lambda[M]) >= sigma(Lambda)`; equality forces thinness at the extension vertex | item 6, from Claim 21 |
| idempotent recollement `mod A/AeA -> mod A -> mod eAe` | conjecturally superadditive (Claim 114); `mod eAe` is a full subcategory of `mod A` | item 7 |
| arbitrary ground field | valued count; `chi(mod Lambda) = (h-1) chi(Lambda)` for hereditary | Claims 110--111 |

## 5. Finite Galois coverings

Let `Lambda~` be a finite-dimensional algebra (or finite locally bounded
category) on which a finite group `G` acts freely on objects, and let
`F: Lambda~ -> Lambda = Lambda~/G` be the Galois covering.  Suppose
`Lambda~` is representation-finite.

**Proposition 5.1.**  `chi(mod Lambda~) = |G| chi(mod Lambda)`; in
particular `sigma(Lambda~) = |G| sigma(Lambda)`.

*Proof.*  By Gabriel's covering theorem (locally representation-finite
`Lambda~`; `Lambda~` finite here), the push-down `F_lambda` is dense, `G`
acts freely on `ind Lambda~`, `F_lambda` induces a bijection
`(ind Lambda~)/G -> ind Lambda`, and it carries almost split sequences to
almost split sequences and irreducible maps to irreducible maps with the
same multiplicities.  Hence the AR quiver of `Lambda` is the quotient of the
AR quiver of `Lambda~` by the free `G`-action, and vertices, arrows (with
multiplicity), meshes, and projectives are all divided by `|G|`.  Apply
`chi = N - A + E` and `n(Lambda~) = |G| n(Lambda)`.  ∎

This is the mechanism behind the covering average in the proof of
Conjecture A (`sigma(A_0) = nu sigma(Abar)` there), and it explains the
self-injective formula `chi = 2r - n` of BHK: the stable AR quiver
`Z T/<sigma tau^{-r}>` is an `s`-fold quotient of `Z T/<tau^{-sr}>`.

## 6. One-point extensions

For a representation-finite one-point extension `Lambda[M]` with extension
vertex `omega`, `Lambda = Lambda[M]/(omega)`, so the deletion theorem gives
`sigma(Lambda[M]) >= sigma(Lambda)`, i.e. `chi(mod Lambda[M]) >= chi(mod Lambda) + 1`,
and (when `Lambda[M]` is directed) equality forces every indecomposable
`Lambda[M]`-module to have dimension at most one at `omega`.  Dually for
coextensions.  So magnitude is monotone along one-point (co)extensions,
with the increment `1 = chi(mod k)` of the added vertex as the minimum.

## 7. Idempotent recollements and full subcategories

Let `e` be an idempotent of a representation-finite `A`.

**Lemma 7.1.**  The functor `Ae (x)_{eAe} - : mod eAe -> mod A` is fully
faithful, and its essential image `U` consists of the indecomposable
`A`-modules of the form `Ae (x)_{eAe} Y`; every object of `U` satisfies
`eZ != 0`.  The subcategory `T = mod A/AeA` of modules with `eZ = 0`
satisfies `Hom_A(U, T) = 0`.

*Proof.*  `Ae (x)_{eAe} -` is left adjoint to `e(-) = Hom_A(Ae, -)`, and the
unit `Y -> e(Ae (x) Y) = eAe (x)_{eAe} Y = Y` is an isomorphism; a left
adjoint with invertible unit is fully faithful.  For `Z` with `eZ = 0`,
`Hom_A(Ae (x) Y, Z) = Hom_{eAe}(Y, eZ) = 0`.  ∎

Consequently `chi(mod eAe)` is the magnitude of the full subcategory `U` of
`ind A`, computed from the principal submatrix of the Hom matrix of
`ind A` on `U`, and `chi(mod A/AeA)` is the magnitude of the full
subcategory `T`.  `T` and `U` are disjoint, and in general they do not
exhaust `ind A` (for `A = kA_3` linear and `e = e_2`, `U = {P_2}`,
`T = {S_1, S_3}`, and three indecomposables lie in neither).  Conjecture RS
therefore reads:

```text
chi(ind A) >= chi(U) + chi(T)     for the two disjoint full subcategories U, T with Hom(U, T) = 0.
```

Since `Hom(U, T) = 0`, the Hom matrix of `T u U` is block triangular, and
the magnitude of the full subcategory `T u U` is
`chi(T) + chi(U) - 1^T H_TT^{-1} H_TU H_UU^{-1} 1`.  Whether the correction
term has a sign, and how the remaining objects of `ind A` restore at least
`chi(T) + chi(U)`, is the matrix-theoretic content of RS; not pursued.

**Remark 7.2 (directedness).**  Because `ind eAe` embeds fully faithfully
into `ind A`, `eAe` is representation-directed whenever `A` is.  So the
directed-deletion theorem applies inside `eAe`, and Conjecture LM in the
directed case compares the deletion identity `Delta_x = epsilon + c - r` of
`A` with that of `fAf`, where the strict `tau`-factor of `fAf` at `x` is a
full subcategory of the strict `tau`-factor of `A` at `x` (both are
quotients of full subcategories of `mod A` by the modules vanishing at
`x`).  This is the natural entry point for a proof of LM in the directed
case.

## Not done

- Skew group algebras `Lambda * G` (`|G|` invertible): Reiten--Riedtmann
  (J. Algebra 92, 1985; derivative
  `references/derived/text/reiten-riedtmann-skew-group-algebras.txt`)
  give the orbit-level correspondence of AR quivers (their Lemmas 4.1,
  4.2, Theorem 4.3) but not the vertex multiplicities at orbits with
  nontrivial stabilizer.  A formula of the shape
  `chi(mod Lambda*G) = p chi_f + (chi - chi_f)/p - A_h (1 - 1/p)` for `G`
  cyclic of prime order `p` (with `chi_f` the AR-Euler characteristic of the
  fixed subquiver and `A_h` the number of arrows with exactly one fixed
  endpoint) is consistent with `kA_{2m+1} * Z/2 ~ kD_{m+2}`, `kD_4 * Z/3 ~ kD_4`,
  `k * Z/p`, and `k[x]/(x^2) * Z/2`, but is `unverified` and not recorded as
  a claim.
