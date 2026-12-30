# Canceling the five old evaluations and varying the entire attachment

Date: 2026-11-18T12:27:49+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

The five field summands that keep the original right primitives infinite in the [connected block construction](2026-11-18-122539-arbitrarily-many-regular-summands-with-right-dimensions-three-and-eight-and-infinite-left-dimension.md) can all be canceled in their actual evaluations. In the resulting 445-dimensional algebra, a different summand returns one tensor later at each of the five vertices. More generally, varying the entire third attachment on the enlarged base still gives two infinite regular dimensions.

## The projective attachment

Work over ℚ with the old five-vertex algebra Γ, its bimodule J and the lowering endpoint L of the linked construction. Adjoin a field vertex g with degree-zero arrows from g to Γ of coefficient L. The resulting old base is Λ₀=[[Γ,L],[0,k]]. Write P=Λ₀g for the projective with components (L,k) and identity structural map. Add one more field h as a direct factor, putting Λ=Λ₀×k. Inflate J from Γ on both sides. The old square-zero bimodule is

    H = J ⊕ (P⊗D k_h).

Use the [cyclic three-source construction](2026-11-18-121613-three-cyclically-paired-sources-and-the-return-through-a-middle-attachment.md) with M₀=iL, M₁=k_h and M₂=P, where i denotes extension by zero. The product β₀ is the inclusion of L into the h-column P. All other products vanish. Denote the full triangular base by B, its ideal by X, the new simples by S₀,S₁,S₂ and the tensor X⊗_B^L− by F. The base has finite global dimension by the projective resolutions for triangular one-point extensions. The ordinary algebra B⋉X is connected. Relative to the 397-dimensional single block, the old base has sixteen additional dimensions and the two appearances of M₂ each gain sixteen, giving dimension 445. The source projectives retain the cyclic injective partners.

For every old Γ complex Y one has

    F(iY) = i(J⊗_Γ^L Y) ⊕ (S₁⊕S₂)⊗ₖ(D L⊗_Γ^L Y).

Indeed Γ-projectives inflated into B are projective. Both field rows restrict to D L, and their left structural products are zero. One also has F(iP)=S₁ and FS₂=0, since tensoring the old inclusion iP→Bf₂ gives scalar evaluation on a one-dimensional space. Write Y_h=F(i k_h). Its old component is P, its f₀ component is k, and its sole structural map is L↪P. The map Y_h→S₀ in the source-one triangle is projection. Its kernel is iP. Hence FS₁=iP[1] and F²S₁=S₁[1].

## The five canceled evaluations

Fix an original vertex a. Put Z_a=D(e_aJ), I_a=D(e_aΓ), and let L_a=e_aL. The old input D(e_aX) is iZ_a⊕i k_h⊗D L_a. One has RHom_Γ(Z_a,L)=0. Indeed RHom_Γ(L,Z_a)=D(e_aJ⊗_Γ^L L)=0, and the [projective dual of L](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) gives four-degree Serre duality for L. Thus its tensor is i(J⊗^L Z_a)⊕Y_h⊗D L_a.

In the evaluation to D(e_aB), the g component identifies D L_a with the dual of the space of base arrows from g to a. This follows by multiplying those arrows with the generator of the h-column P. At f₀ the evaluation identifies D L_a with itself by the inclusion β₀. Both field components in the cone are therefore acyclic. Its old Γ subcomplex is

    T_a = cone((J⊗_Γ^L Z_a) ⊕ (L⊗ₖD L_a) → I_a).

The maps are the old evaluation and the action on L, respectively. The remaining f₂ target is D L_a. Removing the Γ subcomplex leaves a complex with only f₂ cohomology, in degree zero: both the g and f₀ comparisons are isomorphisms and the other vertices vanish. Hence the regular cone C_a sits in a triangle from iT_a with quotient S₂⊗D L_a. Since FS₂=0, one has FC_a≅F(iT_a).

For v=dim L=(1,4,6,4,1)ᵀ, w=(1,−1,1,−1,1)ᵀ, and the [old Cartan matrices](2026-11-18-120724-an-indecomposable-attachment-with-nonsplit-action-and-a-projective-free-quotient.md), one has vᵀG⁻¹=wᵀ, Gw=v, J_cG⁻¹=2A and wᵀA=0. The Euler characteristic of RHom_Γ(T_a,L) is thus

    wᵀ(Gᵀe_a − 2A dim Z_a − v·dim L_a) = v_a.

It is nonzero at all five vertices. Thus FC_a contains a shift of S₁, whose second tensor contains its own shift. This proves all five right infinities after the simultaneous cancellation.

At g the evaluation Y_h→D(e_gB) has kernel Bf₀ and cokernel S₂. The map is the identity on the g vertex and zero elsewhere. Consequently C_g is in a triangle from Bf₀[1] with quotient S₂. Its first tensor is S₂[1] and its second is zero. Both the base dimension of S₂ and the projective dimension of Bf₀[1] are one, while D(e_gX)=i k_h is projective. The [regular dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md) gives id(gR)=3.

## Every replacement at g and Γ

Allow M₂ to be any Λ₀-module E=(W,V,u), inflated past h, with u:L⊗ₖV→W an arbitrary old Γ map. The first product and H stay fixed. The product β₁ is necessarily zero since the h row of H vanishes. The product β₂ is also necessarily zero. On the right its second arm D L has Γ support and Hom_{Γᵒᵖ}(D L,e_aJ)=Hom_Γ(Z_a,L)=0 at every a. The other summand of H has only an h column.

For every such E, C_h=Bf₁ and FC_h=S₀. The source triangle for S₀ puts a shift of S₂ in FS₀ by Ext⁴_Γ(L,L)=k, because the scalar evaluation has degree zero. Every nonzero cohomology group of RHom_Γ(L,W) also gives a separate shift of S₁ in FS₀. The structural products of both field rows vanish. Maps between different new source simples vanish in every derived degree, by resolving the first simple past its source projective with old projectives.

Suppose V≠0. Just as above, FS₁=iP[1] and F²S₁=S₁⊗D V[1]. Hence RHom_Γ(L,W)≠0 already makes the right h primitive infinite. If that complex vanishes, so does RHom_Γ(W,L) by the four-degree duality of L. The map P⊗V→E given by u and the identity at g has cone supported on Γ, identified with i cone(L⊗V→W). Also RHom_Λ(P,L)=0 since L has zero g component. Therefore

    RHom_Λ(E,iL) ≅ RHom_Γ(L⊗V,L)[−1] ≠ 0.

This gives a shift of S₂ in FS₂. In this case the S₂ summand in FS₀ makes the same h primitive infinite. In particular h, formerly of right dimension eight, has infinite right dimension for the projective attachment above and indeed for every V≠0.

If V=0, then F²S₁=0. An infinite orbit at S₂ still makes h infinite. Suppose instead that S₂ has finite tensor orbit. For every a, restriction of C_a to Γ gives exactly T_a again. The g and f₀ evaluations remain isomorphisms. The extra source contribution from F(iZ_a) is supported at f₁ and the new f₂ target is D W_a. The quotient of the cone by its Γ subcomplex is built from shifts of S₁ and S₂: filter by the old subcomplex and then by the new field vertices, omitting the acyclic components. Its F powers eventually vanish. For large n, Fⁿ C_a≅Fⁿ iT_a, which contains i(Jⁿ⊗_Γ^L T_a) as a direct summand. The triangle adding L⊗D L_a to the original regular evaluation shows that for every n≥1 this old tensor equals that of the original cone cone(J⊗^L Z_a→I_a), since J⊗^L L=0. At least one such original cone persists, by the [unbounded reflected finite dimensions](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) and the regular dimension formula. This proves right regular infinity also when V=0.

## Opposite infinity

Use the reflected opposite triangular presentation with old base Λᵒᵖ, reverse cycle and the three attachments k_h, the reflected dual of E, and L⁺, the reflected dual of L. Denote its tensor by F'. For any old input Y the component i_Γ(J⊗_Γ^L e_ΓY) splits from F'(iY). Indeed the opposite old g row is zero, while the only nonzero new structural product has image in the h row. Thus the Γ component splits termwise on an old projective model. Its tensor formula follows because the Γ row of the opposite base has zero g column, so e_ΓΛᵒᵖ is just Γ as a left Γ-module and is projective as a right Λᵒᵖ-module.

In the opposite regular cone at h, the input is the reflected dual of P, with Γ component L⁺. The evaluation target is B'f₀ in the h factor. The old direct summand i_Γ(J⊗^L L⁺)[1] consequently survives in the cone and so do all its successive old tensors by the [raising calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md). Thus the left primitive at h has infinite dimension for every E. For E=P the opposite regular cone at g is B'f₁. Indeed the old injective at g is the reflected dual of P, and the one-dimensional f₁ evaluation gives exactly that projective. Its first tensor is S'₂ and its second contains the same old raising summand, since the source-two evaluation targets S'₀ in the h factor. The left g primitive is therefore infinite as well.

## Canonical implications

With the projective attachment the first auxiliary comparison is an isomorphism at every original vertex, yet all five right primitives remain infinite and h becomes infinite on the right. Varying the complete third attachment over g and Γ gives two infinite regular sides throughout. The obstruction for a nonzero g component is detected at h before any use of the five individual regular evaluations.
