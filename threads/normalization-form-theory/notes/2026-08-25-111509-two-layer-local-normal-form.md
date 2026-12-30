# The complete two-layer local normal form

Date: 2026-08-25T11:15:09+09:00
Agent: codex

## Purpose

Proposition 25 bounds finitely spaced module values by three. This note
classifies, without cases beyond a two-by-two calculation, every morphism
space between values of dimensions at most two. The result identifies the
only local coupling: a rank-two map tying the two radical layers together.

## Setup

Let `M` be a faithful finitely spaced module over an aggregate `𝒞`. For an
indecomposable object `s` with `dim M(s)=2`, Proposition 25 makes `M(s)`
uniserial. In a chain basis `(m_s,n_s)`, the image of the local algebra is

`M(𝒞(s,s))=kI+kN`, where `N=E₂₁`.

Indeed, every local endomorphism has the same scalar on the two simple
factors, so its matrix lies in `kI+kN`; uniseriality supplies a nonzero
radical action, and faithfulness identifies that action with `kN`.

For two indecomposables `s,t`, faithfulness identifies `𝒞(s,t)` with a
subspace

`L(s,t)⊆Hom_k(M(s),M(t))`

stable under the local algebra at `t` on the left and at `s` on the right.

## Proposition 26

Suppose `dim M(s),dim M(t)≤2`. There are chain bases in which `L(s,t)` has a
basis of partial matrix units, with exactly one possible exception. The
exception requires both dimensions to be two and has the form

`L(s,t)=k(E₁₁+λE₂₂)⊕kE₂₁`, with `λ∈k×`.

This exceptional space still has a scalarly multiplicative basis: the first
map carries both chain vectors to scalar multiples of the corresponding
chain vectors, while `E₂₁` carries only the top vector to the lower vector.

**Status:** `proved/agent`.

### Proof in the two-by-two case

Put `N=E₂₁`. Let `L⊆Mat₂(k)` be stable under left and right multiplication
by `N`.

If some element of `L` has a nonzero `E₁₂` coefficient, then applying `N`
on the left, on the right, and on both sides successively produces
`E₂₂`, `E₁₁`, and `E₂₁`. Subtraction then produces `E₁₂`, so
`L=Mat₂(k)`.

Otherwise

`L⊆W=kE₁₁⊕kE₂₂⊕kE₂₁`.

Project `W` onto its diagonal plane. If the projected dimension is zero,
then `L` is zero or `kE₂₁`. If it is two, stability supplies `E₂₁` and
`L=W`. If it is one, write its generator as

`xE₁₁+yE₂₂`.

Left and right multiplication by `N` again supply `E₂₁`. When `xy=0`, the
result has a matrix-unit basis. When `xy≠0`, divide by `x` and obtain exactly

`k(E₁₁+λE₂₂)⊕kE₂₁`, where `λ=y/x`.

These exhaust the stable subspaces.

### The remaining dimensions

If both values have dimension one, the assertion is immediate. If only the
target has dimension two, `L` is an `N`-stable subspace of a two-dimensional
column space, hence is `0`, the lower coordinate line, or the whole column
space. If only the source has dimension two, the dual row calculation gives
the same list. Every case has a matrix-unit basis.

## Interpretation

Call the exceptional rank-two generator a **tie** between the two layer
arrows

`s₁→t₁` and `s₂→t₂`.

All local two-layer data therefore consist of ordinary matrix-unit transport
and ties. Rescaling the four endpoint layer vectors changes the tie parameter
by a monomial. On a tree of ties the parameters normalize recursively; a
closed balanced tie system is the first possible scalar obstruction.

The proposition is local. It does not yet prove that independently chosen
local bases are closed under composition. Products of ties can force other
ties, split into matrix units, or enter a three-layer value. Controlling those
interactions—and proving that a balanced closed tie system produces a band—is
the global finite-spacing problem.
