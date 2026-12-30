# Quotients of the receiver force the ordinary comparison through the first lowering point

Date: 2026-11-18T14:59:07+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

On the rational nonsplit-row construction, suppose the product source M contains P₀ and E=N(W)/P₀D as direct summands for a nonzero D⊂W. Allow every added left receiver U, pointing α, and product f:M→Je₀⊕U. For either regular injective dimension to be finite every map U→D R₀ must take values in the fixed submodule M₁⊂D R₀. Here R₀=e₀J and M₁=N(Sym¹(k²),−1). In particular a quotient of U onto any M_j for j≥2 or onto any L_j for j≥0 forces both dimensions infinite. These quotient tests apply in addition to the [tests on embedded points](2026-11-18-145109-embedded-lowering-and-raising-points-return-through-every-receiving-module.md).

## The ordinary bottom comparison

Write B=D M₀. The bottom generator gives a surjection of right modules

    γ : R₀=G₀⊗ΓJ → B⊗ΓJ = D M₁.

The last identification is the ordinary part of the [reflected raising formula](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). Thus γ⊗ΓU is injective exactly when every morphism U→D R₀ takes values in the image of Dγ. The dual tensor-Hom adjunction here is ordinary, so a proper image or kernel in positive homological degree is immaterial to this equivalence.

Put X=Q V_α, whose field Xₚ is C⊗^L U. If w∈ker(γ⊗U) is nonzero, use the joint row surjection (g,q):C→R₀⊕B to choose a degree-zero field class v mapping to (w,0). Before the signed old quotient of X its structural image lies in J⊗^L U and has zero added component. The map obtained from this field direction by applying B⊗^L− is zero. Indeed its old map has source P₀ in degree zero. Applied to its generator in B⊗P₀=k it has degree-zero homology value (γ⊗U)(w)=0 by the bottom inclusion. Over the field this is the entire morphism, including after passing to the signed quotient.

In QX the signed arrow on E⊗kv now vanishes. The original component of f kills E by generation at four, and its added component uses the zero map just computed. The field of QX maps through the target of the arrow, so iE[1] splits. There are at least dim ker(γ⊗U) independent such copies. The quartic on E has nonzero kernel by the bottom deletion, so Q(iE) gives T[1] or V_α[1] by the [partial point calculation](2026-11-18-144839-a-partial-bottom-quotient-forces-a-nonsplit-lie-coefficient.md). The forward vertex-four regular cone reaches both returns through QT=iM[1] and the summand iP₀. The opposite auxiliary cone detects T by End(M) when T recurs. If V_α recurs through X and iE, test on X. Its target Xₚ[1] has degrees at most two. Its source contains (D M⊗^L E)[1] with nonzero degree five, since

    Ext⁴(E,P₀) = Ext⁴(N(W),P₀) = D Hom(P₀,N(W)) ≠ 0.

The first equality uses the deleted projective submodule, and the second uses point duality. As P₀ is a summand of M, this proves infinite left dimension in the remaining case.

## Passage to quotient modules

The condition on maps to D R₀ descends to every quotient Z of U. Indeed such a map on Z can be precomposed with the quotient, without changing its image. If Hom(Z,M₁)=0 and R₀⊗Z≠0, this gives at least dim(R₀⊗Z) independent failures on U. For a higher lowering point M_j the dimension is j, and for a raising point L_j it is j+2. Their maps to M₁ vanish by the different central characters. The surjection U→Z can occur through any number of nonsplit layers.

The argument uses only the joint surjection from the intermediate row onto R₀⊕B for the ordinary comparison. Its conclusion on both regular dimensions uses the stated recurrence and forward regular entry on the nonsplit-row construction.
