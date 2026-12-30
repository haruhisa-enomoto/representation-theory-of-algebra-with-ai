# Auslander–Reiten duality turns the relation class into an endpoint functional

Date: 2026-08-25T12:32:29+09:00
Agent: codex

## Purpose

The kernel functor `K_ξ` can be read directly in the stable factorization
category. This identifies the precise point at which a mesh-category basis
could replace contour calculations.

## The endpoint functional

Let `Ω=Ω¹_B(s)` and discard any projective direct summand of `Ω`, which does
not affect `Ext¹_B(Ω,-)`. Auslander–Reiten duality gives functorial perfect
pairings

`Ext¹_B(Ω,X) × overlineHom_B(X,τΩ) → k`,

where `overlineHom` denotes morphisms modulo those factoring through
injectives.

The class `ξ∈Ext¹_B(Ω,t)` therefore determines a linear functional

`ℓ_ξ:overlineHom_B(t,τΩ)→k`

by pairing with `ξ`.

### Proposition 46

For every `B`-module `X`,

`K_ξ(X)={f:t→X | ℓ_ξ(gf)=0 for every g:X→τΩ}`,

where `gf` is taken in the injectively stable category. Thus `K_ξ` is the
right factorization annihilator of the endpoint functional `ℓ_ξ`.

**Status:** `proved/agent`, using the standard Auslander–Reiten formula.

### Proof

By Claim 39, `f∈K_ξ(X)` exactly when the pushout class

`f_*ξ∈Ext¹_B(Ω,X)`

vanishes. The Auslander–Reiten pairing is perfect, so this happens exactly
when its pairing with every stable map `g:X→τΩ` is zero. Functoriality of the
pairing in the second Ext variable gives

`⟨f_*ξ,g⟩=⟨ξ,gf⟩=ℓ_ξ(gf)`.

This is the stated condition.

For a checkable statement of the Auslander–Reiten formulas, see Jan Schröer,
*Atlas of Finite-Dimensional Algebras*, Theorem 14.13, in the local derivative
`references/derived/text/schroer-fd-atlas-2023.txt`, lines 12490–12500. The
pairing identity used above is its functoriality.

## Mesh-category normal-form target

Suppose one has a composition-compatible path or mesh basis of the stable
category between `t` and `τΩ`. Then `ℓ_ξ` is a row vector on the endpoint path
basis, and `K_ξ(X)` consists of the intermediate paths whose every continuation
is annihilated by that row.

The desired pointed lift would follow from the following finite-hammock
normal-form statement:

> If the factorization annihilator of a nonzero endpoint functional is
> finitely spaced, then compatible changes of mesh/path representatives make
> the functional coordinate, except for the isolated order-two loop-square
> fold.

This statement remains open. It is more structured than the original contour
orbit problem:

- the endpoint space is fixed: `overlineHom(t,τΩ)`;
- all tests of the functional are compositions through vertices in its finite
  hammock;
- the hammock values are bounded by three and satisfy Claim 45's mesh
  recurrence; and
- a failed coordinate normalization is a closed factorization holonomy, the
  same obstruction isolated earlier in Claims 15–17.

## Relation to the two notions of standardness

This formula explains why an algebra multiplicative basis and a mesh-category
equivalence are related but not identical inputs.

- Claim 44 needs a normed basis for multiplication in `B` and a pointed lift
  of one projective radical.
- Proposition 46 says that the obstruction can instead be observed through
  compositions in the stable category of indecomposable `B`-modules.
- To use a mesh equivalence as a proof device, one must prove that its chosen
  path representatives are compatible with the inductive algebra basis; a
  bare equivalence of categories does not provide that compatibility.

Thus the mesh route can organize the proof, but it cannot be inserted as an
independent black box unless this transport is audited.

## Canonical implications

- The scalar relation class is an endpoint functional on stable paths, and
  `K_ξ` records its vanishing on every factorization through an intermediate
  module.
- The pointed-lift theorem may be attacked as a finite mesh-holonomy theorem.
- A certified computation should enumerate stable path factorizations and the
  induced annihilator spaces, not merely the integer hammock values.
