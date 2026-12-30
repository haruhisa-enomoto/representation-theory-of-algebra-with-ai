# Finitely spaced modules have depth at most three

Date: 2026-08-25T11:05:08+09:00
Agent: codex

## Purpose

One-point and source-extension steps are controlled by a module `M` over an
additive category: its spaces are triples `(V,f,X)` with
`f:V→M(X)`. This note gives a short, classification-free proof of the basic
finite-spacing bound. It turns every local value of length four into the
four-subspace quiver and hence into a cross-ratio family.

The construction is classical in origin; compare Gabriel–Roiter,
*Representations of Finite-Dimensional Algebras*, §§4.7–4.8, especially
printed pp. 40–42 and Fig. 6. The proof below is complete and is not imported
from that source.

## Spaces on a module

Let `𝒞` be a Hom-finite Krull–Schmidt `k`-category whose indecomposable
endomorphism division algebras are `k`, and let `M:𝒞→mod k` be an additive
module. An `M`-space is a triple `(V,f,X)` with `V` a finite-dimensional
vector space, `X∈𝒞`, and `f:V→M(X)`. A morphism

`(V,f,X)→(V′,f′,X′)`

is a pair `(φ,a)` satisfying `f′φ=M(a)f`. The module is **finitely spaced**
when this category has only finitely many indecomposables up to isomorphism.

Fix an indecomposable `s`, put `R=𝒞(s,s)`, and regard `N=M(s)` as an
`R`-module.

## Finite spacing forces a chain

### Lemma 25(a)

If `M` is finitely spaced, then the `R`-submodules of `N` form a chain. In
particular, `N` is uniserial.

**Status:** `proved/agent`.

### Proof

For every nonzero `v∈N`, the space `(k,f_v,s)`, where `f_v(1)=v`, is
indecomposable: an idempotent endomorphism has idempotent components in `k`
and in the local ring `R`, hence is `0` or `1` on both components.

Two such spaces are isomorphic exactly when `Rv=Rw`. Indeed, an isomorphism
clearly preserves the cyclic submodule. Conversely, if `Rw=Rv` and
`w=rv`, then `r` cannot lie in `rad R`, since otherwise
`Rw⊆(rad R)Rv` would contradict Nakayama's lemma. Thus `r` is a unit and
gives the isomorphism.

Finite spacing therefore gives only finitely many cyclic submodules of `N`.
Every submodule is a finite sum of cyclic ones, so `N` has only finitely many
submodules altogether.

If two submodules `U,V` were incomparable, pass to
`(U+V)/(U∩V)`. The two nonzero disjoint images contain simple submodules;
because `R/rad R=k`, their sum is a copy of `k²` annihilated by `rad R`.
Its infinitely many lines lift to infinitely many submodules of `N`, a
contradiction. Hence the submodule lattice is a chain.

## Four layers produce `D̃₄`

### Lemma 25(b)

If `N=M(s)` is uniserial of composition length at least four, then the
category of `M`-spaces is representation-infinite. There is an explicit
one-parameter family of pairwise nonisomorphic indecomposables supported on
`s²`.

**Status:** `proved/agent`.

### Proof

Write the first five terms of the unique submodule chain as

`N=N₀⊋N₁⊋N₂⊋N₃⊋N₄`.

Every quotient `Nᵢ/Nᵢ₊₁` is the unique simple `R`-module `k`. On the full
subcategory of spaces `(V,f,sⁿ)`, define

`Vᵢ=f⁻¹(Nᵢⁿ)` for `i=1,2,3`.

Taking leading terms in the four layers gives a representation of the
four-subspace quiver, with central space `kⁿ` and four arrows

`V/V₁ → kⁿ`, `V₁/V₂ → kⁿ`, `V₂/V₃ → kⁿ`, `V₃ → kⁿ`.

This is functorial. A matrix over `R` preserves every `Nᵢⁿ` and acts on all
four simple quotients by its same residue matrix over `k`. The functor also
reflects zero objects: if its central space vanishes then `n=0`; in that case
`f=0` and its fourth source is all of `V`, so vanishing forces `V=0`.

Choose `zᵢ∈Nᵢ∖Nᵢ₊₁` for `0≤i≤3`. For
`λ∈k∖{0,1}`, put `X=s²`, take `V` with basis
`v₀,v₁,v₂,v₃`, and define

`f_λ(v₀)=(z₀,0)`,

`f_λ(v₁)=(0,z₁)`,

`f_λ(v₂)=(z₂,z₂)`,

`f_λ(v₃)=(z₃,λz₃)`.

Its four-subspace image consists of the four labeled lines

`k(1,0)`, `k(0,1)`, `k(1,1)`, `k(1,λ)`

in `k²`. This representation has only scalar endomorphisms: preserving the
first two lines makes an endomorphism diagonal, and preserving the third makes
it scalar. It is therefore indecomposable. Moreover, an isomorphism between
the families for `λ` and `μ` must preserve the first three labeled lines, so
its central map is scalar and the fourth line forces `λ=μ`.

Because the layer functor is additive and reflects zero objects, a
decomposition of `(V,f_λ,s²)` would induce a decomposition of its
indecomposable four-subspace image, with the remaining summand sent to zero.
That summand must itself be zero. Thus the original spaces are indecomposable
and pairwise nonisomorphic.

## Corollary and campaign role

### Proposition 25

If `M` is finitely spaced, then every local value `M(s)` is uniserial and has
composition length, equivalently `k`-dimension, at most three.

**Status:** `proved/agent`.

This is the human finite bound needed for any genuine one-point/source
extension reduction. It replaces unbounded local nilpotency by the three
possibilities `1,2,3`; the length-four alternative has the explicit `D̃₄`
cross-ratio certificate above. The unresolved local geometry is therefore
concentrated at length three, precisely where an order-two fold can first be
visible.

The proposition does not by itself show that every minimal contour rectangle
is a one-point extension problem, nor does it classify the interactions among
several length-two or length-three values. Those are the next gluing tasks.
