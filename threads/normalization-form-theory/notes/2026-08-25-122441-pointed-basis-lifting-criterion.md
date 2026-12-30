# A pointed basis-lifting criterion for socle extensions

Date: 2026-08-25T12:24:41+09:00
Agent: codex

## Purpose

Claims 42–43 identify the local representation-theoretic object. This note
states the exact algebra-level basis condition on that object. It is the socle
counterpart of the source same-basis criterion in Claim 35.

## Setup

Let `S=kω⊂rad²A` be a minimal ideal, put `B=A/S`, and write
`S=e_ySe_x`. Let `P_A=Ae_x` and `P_B=Be_x`. Fix a normed basis `𝔅` of `B` and
write

`𝔅_x^+=𝔅∩rad P_B`.

By Claim 43,

`0→S→rad P_A→rad P_B→0`

is an exact sequence of left `B`-modules. The action is well defined because
`S·rad A=0`: changing a lift of an element of `B` by a scalar multiple of
`ω` does not change its action on `rad P_A`.

Call a basis `𝔈` of `rad P_A` a **pointed `𝔅`-lift** if:

1. `ω∈𝔈`;
2. projection sends `𝔈\{ω}` bijectively onto `𝔅_x^+`; and
3. `b e∈𝔈∪{0}` for every `b∈𝔅` and `e∈𝔈`.

### Proposition 44

There is a normed basis of `A` containing `ω` and projecting to the fixed
normed basis `𝔅` of `B` if and only if `rad P_A` has a pointed `𝔅`-lift.

**Status:** `proved/agent`.

### Proof

Suppose first that `𝔈` is a pointed lift. For every basis morphism of `B` whose
source is not `x`, take its unique lift in the corresponding hom space of `A`;
only the component `A(x,y)→B(x,y)` has a kernel, namely `S`. For every radical
basis morphism with source `x`, use the corresponding element of
`𝔈\{ω}`. Add all vertex identities and `ω`.

The resulting set is a vector-space basis of `A`, and its nonidentity elements
form a basis of `rad A`. Products whose right factor has source different from
`x` cannot acquire an `S`-component, because their total source differs from
the right endpoint of `S`. Their products are therefore governed by the
normed basis `𝔅`. Products whose right factor is a radical morphism with source
`x` are exactly the left `B`-action on `rad P_A`; condition 3 makes them zero
or basis elements. Products involving `ω` and a radical factor vanish by
Claim 4, and identity products are automatic. Hence the constructed basis is
normed.

Conversely, let a normed basis of `A` contain `ω` and project to `𝔅`. Its
intersection with `rad P_A` is a basis containing `ω`; after projection, its
remaining elements give exactly `𝔅_x^+`. Closure under multiplication says
that this basis is monomial under every element of `𝔅`. It is therefore a
pointed `𝔅`-lift.

## Coordinate meaning

In a normed quiver presentation of `B`, `𝔅_x^+` is represented by the nonzero
path classes starting at `x`. A pointed lift chooses representatives of those
classes in `A` such that left composition is again a representative, zero, or
`ω`. Therefore:

- contour differences have zero `ω`-coordinate whenever their two products
  lift to the same basis element;
- a quotient-zero path may lift to `ω`, recording a nonzero coordinate of the
  minimal-relation functional; and
- all nonzero coefficients are already one.

Thus Proposition 44 is exactly the coordinate/product bridge missing from
Claims 39–43. It does not prove that the pointed lift exists; it identifies the
single simultaneous-basis theorem that must be extracted from the finite
hammock `K_ξ`.

## Canonical implications

- No global multiplication check remains once a pointed lift is found: every
  possible socle correction is visible in the one module `rad P_A`.
- The central induction theorem can be stated cleanly: a representation-finite
  pointed radical admits a pointed lift over some inductively normed basis of
  `B`.
- Claim 33 supplies a multiplicative action basis for the hammock `K_ξ`, not
  yet the pointed lift of `rad P_A`; proving that passage is now the exact
  unresolved compatibility step.
