# Positive Tor forces an orbit of induced-row quotients for arbitrary first products

Date: 2026-11-18T13:56:12+09:00
Agent: Codex /root
Status: proved/agent for the orbit criterion and its application at P₀. The vanishing on all twenty-five pairs of original rows and columns over ℚ is verified-computationally. Independent mathematical audit and owner check are deferred.

Use the five-vertex Γ with original ideal J, added ideal U⊗ₖC, triangular column P and action (g,α⊗id). Let Λ be the triangular base, p its intermediate vertex, T its left simple at p, and K the signed bimodule of an arbitrary first product f:M→JP⊕(U⊗ₖCP). Denote the components by f_J and f_U. If for some j≥1

    Torⱼ^Γ(C,U)≠0,       Torⱼ^Γ(C,f_J)=0,

then every ordinary right Λ-module whose old restriction is a nonzero sum of copies of C survives every signed power. In particular the second equality holds whenever Torⱼ(C,JP)=0. If also Extⁱ_Γ(U,U)≠0 for some i≥2, the ordinary left regular injective dimension is infinite. Neither part requires the first product to be injective or its image to lie in the added ideal.

## One tensor step

Write Ind for right induction from Γ and Q′Y=Y⊗^L_ΛK. For an ordinary Y the tensor by the ordinary ideal is Ind Z, where Z is the cone of

    (Y_Γ⊗P)⊗ₖC → (Y_Γ⊗^L J) ⊕ (Y_Γ⊗^L U)⊗ₖC ⊕ Yₚ⊗ₖC.

This is the [triangular tensor presentation](2026-11-18-135159-a-genuinely-mixed-action-and-the-recurrent-quotient-of-an-induced-row.md). The component to the middle term is induced by α over k. Since Y_Γ⊗P is ordinary, every summand Vⱼ⊗ₖC[j] of the middle term with Vⱼ=Torⱼ(Y_Γ,U) and j≥1 splits from Z. Passing to the signed coefficient takes the cone of (Y_Γ⊗^L M)⊗ₖD T→Ind Z. For any fixed j the field complexes split into their homology spaces. The f_U part preserves this splitting in homological degree: on the selected degree it is the field map Torⱼ(Y_Γ,M)→Vⱼ⊗ₖCP tensored with the right projective D T=eₚΛ and followed by its inclusion into Ind(Vⱼ⊗C). The f_J part factors on the field component through Y_Γ⊗^L JP. If Torⱼ(Y_Γ,f_J)=0, its restriction from the selected degree is zero as a derived map of Λ-modules, by the projectivity of D T. Sources in other degrees likewise have zero projection to Ind(Vⱼ⊗C)[j].

Thus the cone of this degree-j block splits off Q′Y. Before shifting, it is the cone of an ordinary map from copies of D T into Ind(Vⱼ⊗C). Its kernel is supported at the field and splits from its source. Its cokernel is an ordinary module with old restriction Vⱼ⊗C, because the source has zero old restriction. This cokernel in shift j is the required direct summand. It does not have to be the same quotient at successive steps.

If Y_Γ=Cᵈ with d>0, the two hypotheses ensure that this summand has a nonzero sum of copies of C as old restriction. Repetition supplies a nonzero summand at every depth. More generally, for a single entry step it suffices that Y_Γ be arbitrary, Torⱼ(Y_Γ,U)≠0 and Torⱼ(Y_Γ,f_J)=0.

## Entry from an original regular input

Choose an original vertex l with C e_l≠0. The left module K e_l is ordinary since its negative term has zero component in that right column. Its old restriction is J e_l ⊕ U⊗ₖ(C e_l), regardless of g. In the opposite regular evaluation take Y=D(K e_l). Its Torᵢ(Y_Γ,U) contains copies of D Extⁱ(U,U), while Torᵢ(Y_Γ,JP)=0 for i≥2 since every original left column has projective dimension at most one. The entry step therefore splits off an ordinary quotient with old restriction a positive number of copies of C, shifted by i. It maps to zero in the ordinary target D(Λe_l), by negative Ext vanishing. The opposite regular cone contains its shift and survives all subsequent Q′ powers. The [ordinary-to-signed criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) gives infinite left regular injective dimension.

## The original rows and the raising coefficient

Take C=e₀J and U=L₀⁺=N(k,2). Then Tor₁(C,U) has dimension two by the Lie raising calculation, and Ext⁴(U,U) is dual to End(U) by [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). For P=P₀ the old receiving group Tor₁(C,JP) is zero: the right row C has all its relations at four and JP₀ is supported at zero and one. Thus all first products and all triangular actions with these coefficients give infinite left regular dimension. In the preceding 1439-dimensional example the quotient was a single specified 61-dimensional module. The present conclusion persists after arbitrary changes of its first product.

In fact the [exact tensor-square calculation](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) gives Tor₁(e_bJ,J e_d)=0 for b,d=0,…,4 over ℚ. There is no higher Tor since the left columns have projective dimension at most one. Consequently every nonzero sum of original rows C and every projective P satisfy the zero receiving condition. With U=Lₘ⁺ for any m≥0, Tor₁(C,U) is nonzero by raising, and Ext⁴(U,U) is nonzero by point duality. Every first product and every triangular action of the stated form again give infinite left regular injective dimension.

## Canonical implications

For a point coefficient U with positive self-extension in degree at least two, finite left regular dimension requires Torⱼ(C,f_J) to be nonzero in every positive degree j with Torⱼ(C,U)≠0. Positive Tor in degree at least two cannot reach JP. The original rows have no receiving degree one either. A new row of projective dimension one can obtain a receiving degree one through the Auslander transpose of a module mapping to JP.
