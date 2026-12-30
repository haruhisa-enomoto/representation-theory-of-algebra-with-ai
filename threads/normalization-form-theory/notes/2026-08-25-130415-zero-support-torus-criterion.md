# Exact scalar normalization of the zero support

Date: 2026-08-25T13:04:15+09:00
Agent: codex

## Purpose

Proposition 51 separates the socle-extension problem into collision
coordinates and zero-product coordinates. Once the collision coordinates
vanish, the remaining coefficients are governed by an algebraic torus. This
note gives the exact integral obstruction and proves that it is the only
scalar obstruction over an algebraically closed field, in every
characteristic.

## The universal rescaling group

Let `𝔅` be a normed basis of a finite-dimensional basic category `B`. Define
the abelian group `G_𝔅` by one generator `g_b` for every nonidentity basis
element `b∈𝔅` and the relations

`g_b+g_d=g_v`

for every nonzero product `bd=v` in `𝔅`. Identities have weight zero.

### Lemma 52.1 — Characters are normed rescalings

Characters `χ:G_𝔅→k×` are in bijection with scalar rescalings of `𝔅` that
preserve every coefficient-one nonzero product. The rescaling belonging to
`χ` is

`b↦χ(g_b)b`.

#### Proof

For `bd=v≠0`, the rescaled product is coefficient one exactly when

`χ(g_b)χ(g_d)=χ(g_v)`.

These are precisely the defining relations of `G_𝔅`. ∎

## Weights of zero products

Retain the minimal socle extension and the binary defect functional of
Proposition 51. Assume that all collision coordinates vanish. After clearing
the nonzero-output corrections, let `Z` be the set of zero generators
`z=[b|u]` on which

`φ(z)=c_z≠0`.

Thus the corresponding product in the extension is

`bũ=c_zω`.

Introduce a generator `g_ω` recording an independent rescaling of the socle
vector and define

`W:ℤ^Z→G_𝔅⊕ℤg_ω`,

`W(e_z)=g_b+g_u-g_ω` for `z=[b|u]`.

Here `g_u` is available because `u∈𝔅`. A character on the target rescales
`𝔅` and `ω` simultaneously. The new coefficient at `z` is one exactly when
the character takes `W(e_z)` to `c_z⁻¹`.

### Proposition 52 — Zero-support torus criterion

All nonzero zero-product coefficients can be normalized simultaneously to
one, without changing the coefficient-one multiplication law of `𝔅`, if and
only if

`∏_{z∈Z} c_z^{n_z}=1`

for every integer vector `n=(n_z)∈ker W`.

In particular, normalization is automatic when `W` is injective. The
criterion is valid in every characteristic.

#### Proof

Necessity is immediate. If a character `χ̃:G_𝔅⊕ℤg_ω→k×` normalizes the
coefficients, then

`χ̃(W(e_z))=c_z⁻¹`.

For `n∈ker W`, multiplication of these equalities to the powers `n_z` gives
the asserted holonomy identity.

Conversely, suppose every kernel vector has trivial holonomy. Define on the
subgroup `im W` the function

`ψ(W(n))=∏_{z∈Z}c_z^{-n_z}`.

The kernel condition makes this well defined, and it is plainly a character.
The multiplicative group `k×` of an algebraically closed field is divisible,
hence injective as an abelian group. Therefore `ψ` extends to a character

`χ̃:G_𝔅⊕ℤg_ω→k×`.

Its restriction to `G_𝔅` gives a normed rescaling by Lemma 52.1, and its
value on `g_ω` gives the socle rescaling. By construction every new
coefficient is one. ∎

## Separation of the two hard gates

Propositions 51 and 52 give an exact decomposition for a fixed quotient base
law.

1. **Additive/base-law gate:** choose a normed quotient basis for which the
   binary functional vanishes on collisions.
2. **Scalar gate:** prove trivial holonomy on `ker W` for the surviving zero
   support.

The second gate contains no characteristic-two exception of its own:
divisibility of `k×` is valid in every characteristic. A characteristic-two
exception must therefore arise while changing the base law in the first gate,
as expected for a loop-square penny fold.

The remaining representation-theoretic target is now precise. From a
nontrivial kernel vector with nontrivial holonomy, construct a bounded closed
factorization configuration and then a one-parameter family of indecomposable
spaces. This is the zero-support analogue of the alternating-tie circuit in
the finitely spaced action theorem.

## Canonical implications

- Once collisions vanish, scalar normalization is an exact character-extension
  problem, not a further basis-lifting problem.
- The only scalar obstruction is holonomy on `ker W`; an injective weight map
  settles the scalar part immediately.
- Computer assistance, if needed, should certify the integral kernel and the
  bounded representation-infinite witness, not search over field elements.
