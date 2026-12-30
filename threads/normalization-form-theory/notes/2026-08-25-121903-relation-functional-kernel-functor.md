# The relation functional is the Ext-kernel transgression

Date: 2026-08-25T12:19:03+09:00
Agent: codex

## Purpose

Claims 4 and 36 introduced two descriptions of a minimal-ideal extension:

- a functional on the quotient algebra's minimal-relation space; and
- the flagged Ext module
  `Ext¹_A(e,-)⊃Ext¹_Ā(e,-)`.

They are the same datum. Their quotient is the kernel functor of the Ext²
class dual to the relation functional.

Module-side conventions interchange the two endpoints. We fix the convention
below; passing to the opposite algebra gives the other convention and changes
none of the campaign targets.

## Change of rings

Let `S=kω⊂rad²A` be a minimal ideal, put `B=A/S`, and choose the simple
`B`-module `s` at the endpoint for which

`t:=S⊗_A s`

is nonzero. Then `t` is the simple module at the other endpoint of `S`.
Every simple module is annihilated by `S`, so `B⊗_A s≅s`.

### Proposition 39

For every `B`-module `X` there is a natural exact sequence

`0 → Ext¹_B(s,X) → Ext¹_A(s,X) → Hom_B(t,X)`

`  →^{δ_X} Ext²_B(s,X) → Ext²_A(s,X)`.

There is a unique class

`ξ=δ_t(1_t) ∈ Ext²_B(s,t)`

such that

`δ_X(f)=f_*ξ`

for every `f:t→X`. Consequently

`Ext¹_A(s,X)/Ext¹_B(s,X) ≅ ker(f↦f_*ξ)`.

**Status:** `proved/agent`.

### Proof

The change-of-rings spectral sequence for `A→B` has

`E₂^{p,q}=Ext^p_B(Tor_q^A(B,s),X)`

and converges to `Ext^{p+q}_A(s,X)`. Its five-term exact sequence gives the
displayed sequence once

`Tor_1^A(B,s)≅t`

is identified.

To see that identification, tensor

`0→S→A→B→0`

with `s`. Both `A⊗_A s→B⊗_A s` and its target identification with `s` are
isomorphisms because `S` annihilates `s`; the map
`S⊗_A s→A⊗_A s` is zero for the same reason. Exactness therefore gives

`Tor_1^A(B,s)≅S⊗_A s=t`.

The transgression `δ` is natural in `X`. A natural transformation

`Hom_B(t,-) → Ext²_B(s,-)`

is determined by its value on `1_t`; naturality says exactly that its value on
`f:t→X` is the pushout `f_*ξ`. Exactness then identifies the quotient of the
two Ext¹ functors with the stated kernel.

## Identification with the relation functional

Choose a quiver presentation `B=kQ/Ī` compatible with Claim 4. Let

`R=Ī/(Q⁺Ī+ĪQ⁺)`

be its minimal-relation space. The endpoint component belonging to paths from
the vertex of `s` to the vertex of `t` has the standard duality

`D R_{s,t} ≅ Ext²_B(s,t)`.

The socle extension `A` is obtained by choosing a nonzero functional
`λ:R_{s,t}→k` and replacing `Ī` by the kernel of its pullback. Thus a minimal
relation `r` becomes in `A`

`r=λ(r)ω`.

### Proposition 40

Under `D R_{s,t}≅Ext²_B(s,t)`, the transgression class `ξ` of Proposition 39
is the class corresponding to `λ`.

**Status:** `proved/agent`.

### Proof

The degree-two term in a minimal projective resolution of `s` has one
projective generator for each basis element of `R_{s,t}`. Applying
`Hom_B(-,t)` identifies a degree-two cocycle with a functional on those
minimal-relation generators; all differentials vanish after passage to the
simple endpoint module because the resolution is minimal.

The change-of-rings transgression measures the failure of this `B`-resolution
to lift through `A`. On the generator belonging to a relation `r`, that
failure is its residual value in the kernel ideal `S`: by the presentation of
Claim 4 it is exactly `λ(r)ω`. After identifying `S⊗_A s` with `t`, the
resulting degree-two cocycle is therefore the functional `r↦λ(r)`. This is
the asserted class.

## Unified kernel functor

For a nonzero class `ξ∈Ext²_B(s,t)`, define

`K_ξ(X)=ker(Hom_B(t,X) → Ext²_B(s,X), f↦f_*ξ)`.

Claims 38–40 give:

### Corollary 41

If the socle extension `A_ξ` determined by `ξ` is representation-finite, then
`K_ξ` is a finitely spaced module. After quotienting its annihilator, every
nonzero value has dimension at most three and it admits a rank-two
multiplicative action basis.

**Status:** `proved/agent`, with the audited literature input Claim 33.

This is the exact meeting point of the two current architectures. The
relation-functional orbit theorem can be restated as follows:

> Classify the nonzero classes `ξ∈Ext²_B(s,t)` for which the socle extension is
> representation-finite, using the finite-spacing structure of `K_ξ`; prove
> that presentation changes reduce them to the ordinary normed orbit, except
> for the isolated characteristic-two loop-square fold.

The statement is not yet proved. Unlike a mere equivalent reformulation, the
kernel formula adds leverage: the difficult relation space is now observed by
a faithful action functor whose local values have a proven three-layer bound.

## Canonical implications

- The Ext-space and minimal-relation approaches should no longer be developed
  independently. Their common local object is `K_ξ`.
- A finite symbolic or certified computation may work with the rank-at-most-
  three values of `K_ξ`, while `ξ` keeps the global relation-functional
  meaning needed for normed presentations.
- The next proof step is to determine how a prime/double action basis of
  `K_ξ` constrains the support of the Ext² class `ξ` under endpoint and
  presentation changes.
