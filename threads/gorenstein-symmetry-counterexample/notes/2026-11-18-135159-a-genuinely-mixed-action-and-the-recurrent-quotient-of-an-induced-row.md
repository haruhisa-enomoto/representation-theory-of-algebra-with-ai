# A genuinely mixed action and the recurrent quotient of an induced row

Date: 2026-11-18T13:51:59+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Over ℚ there is a connected 1439-dimensional ordinary algebra with determinant one whose triangular action maps onto an original row of J and cannot be made to land in the added summand by a bimodule map. It changes the original left modules of projective dimensions 4+2j to modules of infinite projective dimension for every j≥1. Both regular injective dimensions are infinite. The new obstruction on the left applies to arbitrary original components of the triangular action.

## A first product into one copy of the added coefficient

In the [three-source construction](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) let P be an old left projective and J′=J⊕(U⊗ₖC). Let the triangular action P⊗C→J′ be (g,α⊗id) for arbitrary g and α:P→U. Write T for the left simple at the triangular vertex p and Ind for right induction from Γ to Λ. Choose M′=U and f:U→J′P by u↦u⊗ξ with any nonzero ξ∈C⊗_ΓP. In Ind C, the right simple D T=eₚΛ embeds at the line kξ in its field component. Let Rξ be the ordinary quotient of Ind C by this copy of D T. Its old component is C and its structural map onto the field component (CP)/kξ is surjective.

For any ordinary right Λ-module Y and every j≥1, its signed tensor Q′Y contains

    Rξ[j]⊗ₖ Torⱼ^Γ(Y_Γ,U)

as a direct summand. To see this, use the triangular projective presentation to tensor Y with the ordinary ideal H. The result is the right induction of the cone of

    (Y_Γ⊗_ΓP)⊗ₖC → (Y_Γ⊗^L_ΓJ) ⊕ (Y_Γ⊗^L_ΓU)⊗ₖC ⊕ Yₚ⊗ₖC.

The components use g, α and the structural map of Y, up to sign. Since P is projective, Y_Γ⊗P is ordinary. Its map to Y_Γ⊗^L U is over the field and has zero projection to every positive Tor summand. After choosing a splitting of that field complex, the indicated positive-degree copies of Ind C therefore split off Y⊗^L_ΛH, independently of g. The passage from H to K takes the cone of (Y_Γ⊗^L U)⊗ₖD T→Y⊗^L H. The first product makes this map factor through the included (Y_Γ⊗^L U)⊗ₖInd C, by the line ξ on the second factor. With the same splitting in source and target, each positive-degree block is the inclusion D T→Ind C times the identity of its Tor space. Its cone is Rξ in that degree as claimed.

Consequently, if Torⱼ^Γ(C,U)≠0 for some j≥1, then Rξ recurs at a positive shift under Q′. If also Extⁱ_Γ(U,U)≠0 for some i≥1, the transposed auxiliary regular cone contains a shift of Rξ. Indeed that cone tests Q′(rD U)→D T[1], where r denotes old right inflation. Torᵢ(D U,U) is dual to Extⁱ(U,U). For i>1 a map from Rξ[i] to D T[1] vanishes by degree. For i=1 it vanishes because Hom_Λ(Rξ,D T)=0, by the surjective structural map of Rξ. The resulting recurrent summand forces infinite ordinary left regular injective dimension. This conclusion does not require g to factor through the added ideal.

## Coupling onto an original row

Use P=P₀, C=e₀J of vector (2,10,20,20,8), and U=L₀⁺=N(k,2). Take g:P₀⊗C→J to be ordinary multiplication, so the associated row map C→e₀J is the identity. Choose nonzero α:P₀→U and ξ∈C e₀. This action does not satisfy the [factorization condition](2026-11-18-135055-the-five-original-evaluations-force-a-triangular-action-that-couples-to-the-original-ideal.md). Indeed Hom_Γ(U,J eᵢ)=D Ext⁴_Γ(J eᵢ,U)=0 by point duality and the projective dimension bound one for every original column. Every Γ-bimodule map U⊗C→J vanishes, whereas g is nonzero.

All six preliminary comparisons split because projection back to e₀J retracts the triangular row map. For the graded determinant the left coefficient and first arm both have vector v=(1,4,6,4,1)ᵀ. The old A=J_cG⁻¹ kills v and (dim C)ᵀG⁻¹v=2−10+20−20+8=0, so the [rank-one formula](2026-11-18-135007-distinct-projective-columns-pass-the-graded-test-and-the-first-left-lowering-endpoint.md) gives determinant one. The base including the auxiliary field vertex has dimension 83, the triangular ideal entries have dimensions 1216,36,60,2, and the three sources and paired arms contribute 42. Their sum is 1439.

On the old left lowering family Mⱼ the signed tensor has old component J⊗^L Mⱼ ⊕ U⊗ₖ(C⊗^L Mⱼ). For j≥1 the second term is nonzero, since C⊗^L Mⱼ=e₀(J⊗^L Mⱼ) and Mⱼ₋₁ has a nonzero bottom space. On any input X, the old J⊗^L X_Γ summand survives in (QX)_Γ because f has zero component in JP. All later powers thus contain old powers of the raising module U, which never die. The internal ordinary tensor therefore gives infinite projective dimension on all the inflated Mⱼ with j≥1. At j=0 both J and C kill the input.

On the left, Tor₁(C,U) is the two-dimensional bottom space of L₁⁺ by the raising identity. Also Ext¹(U,U) contains its central-character extension. The criterion above applies, with dim Rξ=61. On the right the intermediate regular cone retains (J⊗^L D C)[1] in its old component, again because the first product has zero J component. This summand survives every further old J power. The old right lowering endpoint H₀=D L₀⁺ detects D C since RHom_{Γᵒᵖ}(H₀,C)≅(C⊗^L L₀⁺)[−4] is nonzero. Tensoring by Hₐ detects the same endpoint at depth a. Thus the right regular dimension is infinite as well.

## Canonical implications

An original triangular action that does not extend across U⊗C can coexist with a recurrent module on the opposite regular side. For the first product u↦u⊗ξ the recurrence is intrinsic to positive Tor between C and U and positive self-extension of U. Changing only the original action g cannot remove it.
