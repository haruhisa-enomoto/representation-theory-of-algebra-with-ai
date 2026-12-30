# Stopping defect iteration by exchanging injectives and projectives

Date: 2026-12-29T14:00:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a short proof of stabilization in the [iteration
lemma](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md).
The stopping bound holds even without functorial finiteness.
Only the assertion that each step preserves functorial finiteness
needs the original assumption.

Use a finite deflation-closed T with hull B in the Hom-finite
idempotent-complete extriangulated setting of that lemma, and
write n=|ind T|. In the finite contravariant modules A=mod T let
V be the defects of deflations in T. The right exact functor

    F(M)(t)=D Hom(M,𝔼_B(−,t)|T)

takes a defect to the dual defect at the opposite end. Write
L=V∩ker F and W=V∩L^⊥. Use the [two parts of a defect](2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md#1-separating-the-parts)
and the [exact inverse](2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md#1-the-wide-subcategory)

    Ψ : S₁={M | M(inj B)=0}  ≃  W,        ΨF M=M/t_L M for M∈V.

Here t_L is the torsion radical and W is wide in A. Starting
with S₀=A, form the Serre subcategories

    Sⱼ₊₁ = {N∈S₁ | ΨN∈Sⱼ}.

They descend by exactness and stabilize at some d≤n by the number
of simples. On S=S_d we have Ψ:S≃W∩S. **This image is all of S.**

Indeed for X∈S₁ and Y∈A,

    D Ext¹_A(ΨX,Y) ≅ Ext¹_A(Y,X).                                  (1)

For convenience take a conflation a→b→c in T presenting the
covariant defect DX. With Pₜ=T(−,t) and Iₜ=D T(t,−), we have

    Pₐ → P_b → P_c → ΨX → 0,           0 → X → Iₐ → I_b → I_c.

Thus the two first extensions in (1) are computed by the middle
cohomology of Y(c)→Y(b)→Y(a) and its dual. See [the partial
Serre formula](2026-12-29-130512-a-partial-serre-functor-and-a-graph-on-the-finite-input.md#1-the-two-sides-of-the-same-resolution).

First extensions between objects of S agree with those in A
since S is Serre. Hence **Ψ takes injectives of S to projectives
of S**. This finite module category has equally many indecomposable
injectives and projectives, and Ψ is fully faithful. So W∩S
contains all projectives. Closure under cokernels now gives all
of S, proving the assertion.

In particular S⊆V and F acts on S as an autoequivalence. Moreover
F(V∩Sⱼ)⊆Sⱼ₊₁ by the quotient formula for ΨF. Thus after d
successful tests the next object belongs to S, so every
subsequent test succeeds. It can reach zero later only if it is
already zero. For R(X)=V∩F⁻¹(X), this gives

    Rᵈ(A)=Rᵈ⁺¹(A),             Rᵈ(0)=Rᵈ⁺¹(0).

The argument is internal to A. It uses no heart or recursion
through different extriangulated structures. When V is functorially
finite, [§1 of the iteration lemma](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md#1-a-quotient-on-modules)
proves preservation of functorial finiteness along both chains.
See [the universal property and the choices of maps](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md)
for the significance of S.
