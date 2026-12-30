# The two three-layer endpoint types

Date: 2026-08-25T11:17:30+09:00
Agent: codex

## Purpose

Claim 25 leaves dimension three as the only unresolved local depth. Before
classifying cross-morphism spaces, this note determines the possible local
endomorphism actions. There are exactly two: independent adjacent shifts, or
one length-three nilpotent chain whose square is the bottom jump.

## Proposition 27

Let `M` be a faithful finitely spaced module over an aggregate `𝒞`, let `s`
be indecomposable, and suppose `dim M(s)=3`. Choose a chain basis
`(m₁,m₂,m₃)` for the uniserial module `M(s)`. Then the image of
`𝒞(s,s)` in `End_k(M(s))` is exactly one of

`kI ⊕ kE₂₁ ⊕ kE₃₂ ⊕ kE₃₁`,

or

`kI ⊕ k(E₂₁+λE₃₂) ⊕ kE₃₁`, with `λ∈k×`.

In the second case, after changing the chain basis one may take `λ=1`; if
`x=E₂₁+E₃₂`, then `x²=E₃₁` and `x³=0`.

**Status:** `proved/agent`.

### Proof

Every local endomorphism induces the same residue scalar on the three simple
factors. Consequently the radical image `J` lies in

`kE₂₁⊕kE₃₂⊕kE₃₁`.

Uniseriality says both adjacent layer maps occur: the projection of `J` to
`kE₂₁⊕kE₃₂` meets both coordinate directions nontrivially.

If that projection is two-dimensional, choose lifts of `E₂₁` and `E₃₂`.
Their product is `E₃₂E₂₁=E₃₁`, so `E₃₁∈J`; subtracting its multiples from
the lifts gives all three matrix units. This is the first case.

If the projection is one-dimensional, its generator has the form

`E₂₁+λE₃₂`, with `λ≠0`.

Its square is `λE₃₁`, so closure under composition supplies `E₃₁`, and no
other radical direction can occur. This is the second case. Rescaling one
of the chain vectors normalizes `λ` to one. Faithfulness identifies the
matrix image with the local endomorphism algebra itself.

## Interpretation and limitation

The first endpoint has two independently adjustable adjacent transports. The
second has a single tied generator `x`; its square is forced to be the
length-two jump. This is the smallest local algebraic model in which a
loop-square fold can occur.

There is no characteristic dependence yet: the coefficient `λ` normalizes
over every field. Characteristic two enters only when a structural relation
compares this square with an additional higher correction and changes of the
loop generator act by square units, as in Claim 13.

The remaining finite local problem is now explicit: classify subspaces of
matrices of sizes at most `3×3` stable under the two endpoint types above,
and identify which bad scalar-monomial patterns carry an affine-Dynkin or
band witness. Global composition and overlap are separate tasks.
