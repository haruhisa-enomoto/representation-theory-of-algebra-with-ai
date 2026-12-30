# Double derivations at an elementary step

Date: 2026-12-20T07:26:24+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses the elementary step 2026-12-12-215101, the extension of
double derivations 2026-12-12-222204 and the connections of
2026-12-16-175641. No independent audit.

Take a minimum-model elementary step S ↪ W ↠ S′ in F with
supplier labels T positive and U negative, over algebraically
closed k. Put Q=S′/S, and write

    α:T⊗D U → Q,             I=ker α.

This is the induced quotient of W/S. The slice maps

    i_t:D U→Q,    λ↦α(t⊗λ),
    j_λ:T→Q,      t↦α(t⊗λ)

are injective whenever the displayed subscript is nonzero.
Use tensor products over k and write π:S′→Q for projection.

## The coefficient matrix

Let d:F→F⊗F be a double derivation, with outer actions and
d(S)⊂S⊗S. Then d(S′)⊂S′⊗S′ by stage preservation. Set

    Δ(πx)=(π⊗π)d(x).

There is a unique matrix M∈D U⊗T=Homₖ(U,T) such that

    Δ α(t⊗λ) = (i_t⊗j_λ) M.

If M≠0 then α is an isomorphism, equivalently W=S′.
In particular every step with nonzero radical kernel has
Δ=0 for all such derivations. No vanishing of d is asserted.

In Hochschild cohomology the two evaluations

    U → HH¹(S,U⊗S),         u ↦ [s↦Σ s′u⊗s″],
    D T → HH¹(S,S⊗D T),     ν ↦ [s↦Σ s′⊗νs″]

using d(s)=Σ s′⊗s″ have kernels ker M and ker D M, respectively.
Each is implemented in the indicated tensor product enlarged
from S to S′ in its regular factor. Thus at every step with
W≠S′ both evaluations are already inner at S.

## Connections

Write ∇(πx)=(π⊗1)d(x). This is left S-linear, with

    ∇(z s) = ∇(z) s + Σ z s′⊗s″.

Modulo i_t(D U) on the first factor its restriction along i_t
is right S-linear. It vanishes there because every right S-map
D U→S′ is zero, by the opposite signs. Thus ∇ maps that slice
to i_t(D U)⊗S′. Transporting back gives a map

    L:D U→D U⊗S′.

This is independent of the nonzero t, since the difference
of any two choices is right S-linear by the same formula.
Likewise (1⊗π)d induces a single right-connection counterpart
R:T→S′⊗T via all j_λ. It follows that for every t,λ

    Δ α(t⊗λ)=(i_t⊗π)L(λ)=(π⊗j_λ)R(t).

For nonzero t,λ this belongs to i_t(D U)⊗j_λ(T). Transporting
back to D U⊗T gives a tensor independent of t by the first
expression and independent of λ by the second. This proves the
claimed formula and uniqueness.

For u∈U let w_u:D U→S′ evaluate the first factor of L at u.
The connection formula gives

    s w_u − w_u s = Σ s′u⊗s″,         π w_u(λ)=α(Mu⊗λ)

under Homₖ(D U,S′)=U⊗S′. The implementer is unique since
Hom_{Sᵒᵖ}(D U,S′)=0. It has coefficients in S precisely when
Mu=0 by the slice test. This proves the first kernel assertion.
The second follows in the opposite category, with the sign of
the implementer reversed for the opposite convention.

## Transitivity

Identify Q* via α* with the subspace A=I^⊥⊂Homₖ(T,U) under trace
pairing. For each nonzero t one has A t=U and for each nonzero
λ∈D U one has λ A=D T, by the two slice injections. Dualizing
the formula for Δ gives

    A M A ⊆ A.

Indeed the multiplication of a,b∈A evaluated at t⊗λ has value
λ b M a t, with the indicated order. If M≠0, the subalgebra
of Endₖ(im M) consisting of the restrictions M a to im M for a∈A
acts transitively on nonzero vectors, in the sense that the images
of any one span im M. By the finite-dimensional density theorem
it is the full endomorphism algebra. For instance apply the usual
irreducibility theorem after adjoining the identity, then use
that the original algebra is a nonzero two-sided ideal there.
Consequently M A M contains a nonzero rank-one map u*⊗t.
By transitivity on both vectors and covectors the products
A (u*⊗t) A span all of Homₖ(T,U). These products lie in A by
two applications of the displayed closure. Hence I=0.
