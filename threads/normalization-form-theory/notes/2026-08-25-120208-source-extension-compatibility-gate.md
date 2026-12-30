# Source extensions and the same-basis compatibility gate

Date: 2026-08-25T12:02:08+09:00
Agent: codex

## Purpose

The finitely spaced module theorem gives a multiplicative **action** basis.
This note determines exactly what that theorem supplies for a one-point
extension and isolates the extra assertion needed for an algebra
multiplicative basis. No conclusion of BGRS is used.

Throughout, `B` is a basic finite-dimensional algebra, `N` is a finite left
`B`-module, and

`A = [[k,0],[N,B]]`.

Thus the new vertex is a source and the old full subcategory is `B`.

## The source-extension equivalence

### Proposition 34

Put `H(X)=Hom_B(N,X)` on `mod B`.

1. There is an equivalence `mod A ≃ H^k`, where `H^k` is the category of
   spaces on `H`.
2. If `A` is representation-finite, then `B` is representation-finite and
   `H` is finitely spaced.
3. Let `𝒞=(mod B)/Ann(H)` and discard its zero objects. Then `H` factors as a
   faithful finitely spaced module `Ḣ` on `𝒞`. Claim 33 supplies a
   multiplicative action basis for `(Ḣ,𝒞)`.
4. Write `J=ann_B(N)`. Restricting this action basis to the injective
   cogenerator `I=D(B_B)` gives a vector-space basis `𝔈` of `B/J` and a basis
   `𝒩` of `N` such that every `e∈𝔈` sends every `n∈𝒩` to zero or to an element
   of `𝒩`. The nonidentity operators in this basis have rank at most two.

In item 4, `𝔈` is not asserted to be closed under multiplication.

**Status:** `proved/agent`, conditional only on the independently audited
literature theorem in Claim 33 for item 3 and the basis assertion in item 4.

### Proof

For a left `A`-module `X`, put `V=e_*X` and `Y=(1-e_*)X`. The action of the
lower-left corner is a `B`-linear map

`N⊗_k V → Y`,

or, by adjunction, a linear map

`f:V → Hom_B(N,Y)`.

An `A`-map is exactly a pair `(φ,g)` with

`f′φ=Hom_B(N,g)f`.

This is the definition of a morphism between spaces on `H`, proving item 1.
The quotient `A/Ae_*A` is `B`, so representation-finiteness of `A` implies
that of `B`. The equivalence then says exactly that `H^k` has a finite
spectroid, which is finite spacing. Quotienting by the annihilator of `H`
makes the module faithful without changing its nonzero space problem. This
proves items 2 and 3.

For item 4, use the natural isomorphism

`Hom_B(N,D(B_B)) ≅ DN`,

which sends `g` to the functional `n ↦ g(n)(1)`. Right multiplication on
`D(B_B)` identifies

`End_B(D(B_B)) ≅ B^op`.

Under these identifications, the endomorphism belonging to `b∈B` acts on
`DN` by

`φ ↦ (n ↦ φ(bn))`.

Its action is zero exactly when `bN=0`. Therefore

`End_𝒞(I) ≅ (B/J)^op`.

Apply the action basis of Claim 33 to the indecomposable summands of `I` and
take their direct sum. It gives a basis of `End_𝒞(I)` acting by partial
permutation matrices on the displayed basis of `DN`. Passing through the
anti-isomorphism and taking dual bases transposes those matrices. Hence the
corresponding basis of `B/J` acts on `N` by partial permutations, still with
rank at most two. This proves item 4.

## Exact gluing criterion

Call a normed basis `𝔅` of `B` **`N`-compatible** if `N` has a basis `𝒩`,
respecting its vertex decomposition, such that

`b n ∈ 𝒩 ∪ {0}`

for every `b∈𝔅` and `n∈𝒩`.

### Proposition 35

The source extension `A` has a normed multiplicative basis if and only if `B`
has an `N`-compatible normed basis. In that case the basis of `A` is exactly
the union of the new identity, the old normed basis, and the compatible basis
of `N`.

**Status:** `proved/agent`.

### Proof

Suppose first that `𝔅` and `𝒩` are compatible. The vector-space decomposition
of the source extension is

`A=k e_* ⊕ B ⊕ N`.

Products inside `B` are zero or basis elements, products `bn` are zero or
elements of `𝒩`, products of two elements of `N` vanish, and all remaining
products are forced by the vertex identities. Hence

`{e_*} ∪ 𝔅 ∪ 𝒩`

is multiplicatively closed up to zero. Its nonidentity elements form a basis
of `rad A=rad B⊕N`, so it is normed.

Conversely, restrict any normed basis of `A` to the old full subcategory and
to the morphism spaces from the new source. The first restriction is a normed
basis of `B`, the second is a basis of `N`, and closure of the original basis
under composition gives `bn∈𝒩∪{0}`. Thus the old basis is `N`-compatible.

## What Claim 33 does not prove

Propositions 34 and 35 expose a same-basis problem.

- Induction may give some normed basis `𝔅_ind` of `B`, but it need not act
  monomially on `N`.
- Claim 33 gives some action-monomial vector basis `𝔈_RS` of `B/ann_B(N)`, but
  it does not say that products of elements of `𝔈_RS` are zero or elements of
  `𝔈_RS`.
- If `ann_B(N)≠0`, the action theorem also does not choose a compatible lift
  through that ideal.

Consequently the finitely spaced module theorem is a genuine local input but
does not formally complete even the source-deletion induction. The exact new
gate is:

> **Source compatibility theorem.** For every representation-finite source
> extension `B[N]`, the old algebra `B` possesses a normed basis that is
> simultaneously monomial on `N`.

This theorem is weaker than the full campaign only in the presence of a
source-deletion order; for algebras with oriented cycles a separate block or
socle-extension reduction is still necessary.

## Canonical implications

- Claim 33 can be used without ambiguity in source-extension arguments only
  through Proposition 34.
- The gap between module multiplicativity and algebra multiplicativity is not
  merely radical compatibility; it is the need to choose the **same** old
  basis for internal multiplication and for the action on the extension
  module.
- A conceptual source-induction proof should target this simultaneous
  selection theorem, not cite the finitely spaced module theorem as though it
  already supplied a normed algebra basis.
