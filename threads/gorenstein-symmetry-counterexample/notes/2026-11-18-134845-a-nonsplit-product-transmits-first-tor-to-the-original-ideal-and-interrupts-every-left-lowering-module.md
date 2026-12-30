# A nonsplit product transmits first Tor to the original ideal and interrupts every left lowering module

Date: 2026-11-18T13:48:45+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Work over ℚ with the five-vertex base Γ and its original bimodule J. Write Pᵢ=Γeᵢ and let P=P₄. There is a connected ordinary algebra of dimension 879 whose nonsplit first product induces an isomorphism onto a four-dimensional first Tor group in the original column JP. Its graded determinant is one. All six preliminary regular comparisons split, and every member of the original left family of projective dimensions 4+2j has infinite projective dimension after inflation. Both regular injective dimensions are nevertheless infinite.

## The projective column and its right coefficient

Take the [quartic row generated at vertex one](2026-11-18-133307-the-quartic-row-covers-every-old-extension-and-the-matrix-derivation-forces-a-self-extension.md), of vector (0,1,4,3,0), and twist its action by s↦s−2z. Call the resulting right module C. This substitution preserves the word relations. Write D₁=C⊗^L_ΓJ. Each left column of J has projective kernel supported at zero, where C vanishes. Hence D₁ is ordinary. The alternating projective multiplicities of C are (0,1,−1,−2,10), giving dim D₁=(2,10,14,6,0) by multiplication with the old row matrix. Both C and D₁ vanish at four. The [terminal column presentation](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) is

    0 → P₀² → P₄² → JP → 0.

It gives C⊗^L_ΓJP=0 and D₁⊗^L_ΓJP≅k⁴[1]. Thus the four dimensions in first Tor come from the two defining relations of the original column. They remain available even though the ordinary tensor with that column vanishes.

Write Mⱼ=N(Vⱼ,−j) and Lⱼ⁺=N(Vⱼ,j+2) for the [lowering and raising Lie modules](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md), where Vⱼ has highest weight j. We need C⊗^L L₁⁺=C⊗^L L₂⁺=0 and C⊗^L M₀≠0. These are three tensors of the same [linear point resolution](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). For the twist s↦s+λz and central character t, its nonzero terms are Vⱼ, W⊗Vⱼ and Λ²V⊗Vⱼ in homological degrees three, two and one, with W=span(e,f,h,z) and V=span(e,f,h). The first map has z coefficient (λ−t)I. To test surjectivity of the second, restrict to V⊗Vⱼ and identify Λ²V with V by d₀. The resulting matrix is

    (1+(λ−t)/2)I − Xⱼ,      Xⱼ = Σₓ Kₓ⊗ρⱼ(xᵛ),      Kₓ(v)=d₀⁻¹(vx),

where x runs through e,f,h. Indeed v s=d₀v before twisting, v z=d₀v/2, and right multiplication by x is the exterior product. For a direct matrix verification use d₀⁻¹(ef)=−h, d₀⁻¹(eh)=e/2 and d₀⁻¹(fh)=−f/2. On the basis wᵣ, r=0,…,j, use Ewᵣ=r(j−r+1)wᵣ₋₁, Fwᵣ=wᵣ₊₁, Hwᵣ=(j−2r)wᵣ, omitting out-of-range terms. These matrices give

    (X₁−I)(X₁+I/2)=0,       (X₂−2I)(X₂−I)(X₂+I)=0.

At λ=−2 and t=j+2 the scalar in the restricted second map is −3/2 for j=1 and −2 for j=2. Both maps are therefore onto, and the first maps are injective. The dimensions of the three terms are in ratio 1:4:3, proving exactness. At j=t=0 the first map has value −2z and the second is zero. Thus C⊗^L M₀ has three dimensions in each of degrees one and two. Since J⊗^L L₁⁺ has homology L₂⁺ in degrees zero and one, its truncation triangle also gives D₁⊗^L L₁⁺=0.

## The nonsplit first product

Let J′=J⊕(P⊗ₖC). Use the triangular base Λ with column P and intermediate vertex p. Write T for the left simple at p and Vₚ=Λeₚ=(P,k,id) for its projective cover. Use the identity on P⊗C as left triangular action from the intermediate row C. The old and intermediate rows are right inductions, as in the [ordinary cyclic-source construction](2026-11-18-133805-a-new-ideal-row-absorbs-the-self-extension-and-the-nonsplit-product-returns-at-the-next-tensor.md). On ordinary right Γ-modules the action includes C as a direct summand of Hom(P,J′), so every preliminary regular Hom and Ext comparison is split onto. Since CP=C e₄=0, the full first-product target J′P is exactly JP. Also C⊗^L J′=D₁ since C⊗P=0.

Choose a nonsplit sequence 0→L₁⁺→M′→JP→0 and let f be the surjection. Such sequences exist. The dual of Ext¹_Γ(JP,L₁⁺) is Tor₁^Γ(D L₁⁺,JP). The [right lowering identity](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md) gives D L₁⁺⊗^L J≅D L₀⁺⊕D L₀⁺[1]. At vertex four the last module has dimension one, so the extension space is one-dimensional. Tensoring f by C yields an isomorphism between zero complexes. Tensoring it by D₁ yields an isomorphism onto k⁴[1], by the two kernel vanishings above. The multiplication therefore carries all four degree-one classes into the original J.

For the graded determinant let G be the old Cartan matrix, A=J_cG⁻¹ the old tensor matrix, p₀=dim P, u=dim M′, c=dim C, r=cᵀG⁻¹ and v=(1,4,6,4,1)ᵀ. The old Cartan block is G+yJ_c+y p₀cᵀ. The [source elimination](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) and the rank-one determinant formula give

    det C_R(y) = 1 + y cᵀG⁻¹p₀ + y² r(I+yA)⁻¹(u−A p₀).

Here det(G+yJ_c)=1. The first pairing is dim CP=0. The difference u−Ap₀ is 2v, and Av=0=rv, proving determinant one. The base Λ×k_g has dimension 113. The four ideal entries have dimensions 504,60,8,0. The three cyclic sources, socle arrows and paired arms contribute 6+2(92+2)=194. Their sum is 879.

## Projective dimensions and the regular cones

Write i for old left inflation. For the signed tensor Q of the construction one has

    Q(iX) ≅ i(J⊗^L X) ⊕ Vₚ⊗ₖ(C⊗^L X),       Q(Vₚ) ≅ i L₁⁺[1].

The first formula uses the direct bimodule splitting of the ordinary rows into the induced J component and Vₚ tensored with the induced C row. For the second, tensor the first product with the projective Vₚ and use CP=0. The left lowering identities give i M₀ as a summand at depth j from i Mⱼ. The next step reaches shifts of Vₚ since C⊗M₀≠0. After that the raising module L₁⁺ supplies nonzero J powers of every order. Thus the signed powers on each iMⱼ are nonzero indefinitely. The [internal source triangle](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) recovers these signed powers from the successive ordinary tensors after restriction to the internal vertices. Consequently the ordinary powers also persist and the inflated Mⱼ have infinite projective dimension.

In fact, for the displayed projective action both regular dimensions are infinite for every first product if C is nonzero and CP=0. For the right side, D(eₚK)=i D C because the p row is the right induction of C. The intermediate regular evaluation is

    i(J⊗^L D C) ⊕ Vₚ⊗ₖ(C⊗^L D C) → T.

Its first summand maps to zero. On the second it is Vₚ→T times scalar evaluation. Evaluation is onto in degree zero, being dual to the nonzero identity of C. Splitting off this scalar over the field leaves iP[1], the cone of Vₚ→T, as a direct summand of the regular cone. Every Q power retains the old summand i(J^{⊗a}⊗P)[1]. It is nonzero, as D Lₐ⁺⊗J^{⊗a} contains D L₀⁺ and (D L₀⁺)e₄≠0.

For the left side write Q′Y=Y⊗^L_ΛK. The old restriction of Q′Y is (Y_Γ⊗^L_ΓJ)⊕(Yₚ⊗ₖ C), since the negative part of K has no old right component. Also K eₚ=i cone(f) when CP=0. Tensor the old restriction of the opposite intermediate regular evaluation

    Q′ D(K eₚ) → D Vₚ

by M₀. Its source vanishes by J⊗^L M₀=0, and its target is D P⊗^L M₀≠0. Indeed its field dual is RHom_Γ(M₀,P)≅(D M₀⊗_ΓP)[−4] by [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). If Y denotes this opposite regular cone, then (Q′ᵃY)_Γ contains Y_Γ⊗J^{⊗a}. Tensoring by Mₐ detects Y_Γ⊗M₀ at every depth. This proves infinite left regular injective dimension as well.

## Canonical implications

The nonsplit product passes two successive comparisons, with the second carrying nonzero homology of positive degree into the original ideal. It destroys the full original left family of unbounded finite projective dimensions. The two surviving intermediate regular cones arise from the projective column itself.
