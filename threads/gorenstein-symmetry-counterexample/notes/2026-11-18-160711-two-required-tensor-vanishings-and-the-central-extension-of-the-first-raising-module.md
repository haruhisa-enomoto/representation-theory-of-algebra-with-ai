# Two required tensor vanishings and the central extension of the first raising module

Date: 2026-11-18T16:07:11+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Consider the ordinary algebra built from the five-vertex pair Γ,J over a characteristic-zero field, with triangular column P₀=Γe₀. Write I=Je₀, Rᵢ=eᵢJ, and D for vector-space duality. The enlarged old ideal is J⊕U⊗ₖB with B e₀=k. The intermediate right row C acts by (g,α⊗q), with g:C→R₀, q:C→B and α:P₀→U. The first product has components (f_J,f_U):M→I⊕U. For the triangular base Λ let T be its left simple at the intermediate vertex, iU the old inflation, and Vα=(U,k,α) the pointed module. Write Q=K⊗^L_Λ− and Q′=−⊗^L_ΛK for the signed tensor of the first product. All tensors with Γ and Λ below are derived.

If q≠0, Extʲ(B,B)≠0 for some j≥2, and U=N(W) for any nonzero finite-dimensional representation W of sl₂⊕kt, the ordinary right regular injective dimension is infinite. This includes arbitrary original projections g and arbitrary Jordan blocks for the central element t. The first part of the argument gives two necessary vanishings for general receivers U with a higher self-extension.

## Transporting vanishing across the regular evaluation

Finiteness of the ordinary right regular dimension implies Qᵃ cone(K⊗^L D K→DΛ)=0 for some a by the [signed regular criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md#the-projected-old-evaluation). For every n≥a and all bounded finite right complexes W′,Y this gives

    RHom((Q′)ⁿW′,Y) ≅ RHom((Q′)ⁿ⁺¹W′,Q′Y).

Indeed tensor the regular evaluation on the left by Z=(Q′)ⁿW′ and dualize. The result identifies RHom(Z,Λ) with RHom(Q′Z,K). Tensor on the left by Y and use projective duality on Z and Q′Z, which are perfect since Λ has finite global dimension. The graded bimodule evaluation uses the usual tensor signs. This is the [regular Hom comparison](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md#the-regular-evaluation-map) applied to the bounded perfect coefficient K.

Consequently, if QⁿY₀=0 for a left complex Y₀ and n≥a, every direct summand E of Q′D Y₀ satisfies Qⁿ⁺¹D E=0. The left side of the comparison with Y=D Y₀ is dual to W′⊗Kⁿ⊗Y₀. On the right take W′=Λ and project onto E to get the asserted vanishing.

Suppose now Extʲ(B,B)≠0 for some j≥2 and Extˡ(U,U)≠0 for some l≥2. At a vertex d with U_d≠0 the old restriction of the forward regular input D(e_dK) contains D B. Its intermediate component is in homological degrees at most zero. In degree j select one copy of Torⱼ(B,D B)=D Extʲ(B,B). The signed arrow to U tensored with this space factors through the nonpositive input field. The original component of the structural arrow from the new field factors through Torⱼ(R₀,D B)=0 because pd R₀≤1. Thus the selected field map is α times the induced map on degree-j Tor from C to B. Over the field, separating its image and a complement splits off a shift of Vα or iU in the evaluated source. The projectivity of P₀ ensures that these degree-j structural maps are determined by homology at zero. The summand maps to zero in the ordinary target D(e_dΛ). This is the [higher added tensor splitting](2026-11-18-152156-the-higher-added-tensors-force-a-cyclic-row-of-zero-alternating-sum-to-have-one-quartic-relation.md#higher-added-tensors-in-the-regular-evaluations). Finite right dimension therefore implies eventual Q-vanishing of one of Y₀=iU,Vα.

Apply Q′ to D Y₀, an ordinary right module with old restriction D U. Write Ind B for right induction from Γ to Λ and rB for right inflation with zero field. The unsigned tensor is the induction of the cone of

    ((D U)⊗P₀)⊗ₖC → (D U⊗J) ⊕ (D U⊗U)⊗ₖB ⊕ (D Y₀)ₚ⊗ₖC.

The domain is ordinary. A nonzero degree-l space Torₗ(D U,U)=D Extˡ(U,U) in the middle term splits off with its coefficient Ind B. The signed arrow starts at (D U⊗M)⊗ₖD T. Its degree-l part in the original field factors through Torₗ(D U,I)=0 by pd I≤1. Its component in the selected added field is the linear map on Tor induced by f_U. The right module D T=eₚΛ is projective, so the arrow on each degree is determined by this field map. Splitting its image and complement over k gives a shift of Ind B or rB in Q′D Y₀. Here (Ind B)ₚ=B e₀=k, and quotienting by this field gives rB. The induction and signed splitting are the [positive-degree right tensor calculation](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md#one-tensor-step), with the separate coefficient B on the added term. The Hom comparison proves eventual Q-vanishing of some Z₀=D Ind B or D(rB). Both have old restriction D B. In particular, q≠0 makes the field of QZ₀ nonzero since H₀(C⊗D B)=D Hom(C,B).

## The last field and the first two weights

Write Lⱼ=N(Vⱼ,j+2) for the raising Lie modules and Hⱼ=D Lⱼ. They satisfy H₀J=0 and HⱼJ≅Hⱼ₋₁⊕Hⱼ₋₁[1] for j>0. There is a monomorphism κ:I→L₁. These statements and the structural tensor formula are in the [first raising module calculation](2026-11-18-155633-the-first-raising-module-detects-every-original-product-and-the-receiver-must-die-over-the-old-base.md).

For any left input that eventually vanishes, put X_d=(QᵈZ₀)_Γ, V_d=(QᵈZ₀)ₚ and write β_d:P₀⊗ₖV_d→X_d for its structural arrow. Let δ_d:V_d→B⊗X_d be induced by B⊗β_d, using B e₀=k. Suppose the last nonzero field V_b occurs at b≥1. For every d>b the next old component contains J⊗X_d as a summand. Since Hⱼ is an unshifted summand of Hⱼ₊ₜJᵗ for every t, all Hⱼ⊗X_d vanish for d>b.

Put A=H₀⊗M and P=H₀⊗U. At weight zero the old transition is

    H₀⊗X_{d+1} = cone(A⊗ₖV_d → P⊗ₖ(B⊗X_d)),

with arrow (H₀⊗f_U)⊗δ_d. If A≠0 the isomorphism at d=b forces both factors to be isomorphisms, as V_b≠0 and all spaces are complexes over a field. It follows at d=b−1 that H₀⊗X_b=P⊗ₖF with F=cone(δ_{b−1}). If A=0 the same formula holds with F=B⊗X_{b−1}. In both cases the homology image of H₀⊗β_b in H_*(P)⊗H_*(F) is contained in im H_*(H₀⊗α)⊗H_*(F). Indeed the original structural component factors through H₀J=0, while the added component factors through α and then through the inclusion of the unsigned target into the cone.

At weight one the original target of the last arrow is H₁J⊗X_b≅(H₀⊗X_b)⊕(H₀⊗X_b)[1]. Its projection factors through H₁J⊗β_b, since the first product takes values in Je₀. The entire last arrow is an isomorphism, so this projection must be onto on homology. Consequently if P=0 or H_*(H₀⊗α) fails to span H_*(P), then H₀⊗X_b=0. In the latter case a nonzero F would leave a proper image in the previous paragraph.

Under either condition on P, the last arrow at weight one now has just its added target. It equals

    (H₁⊗f_U)⊗δ_b : (H₁⊗M)⊗ₖV_b → (H₁⊗U)⊗ₖ(B⊗X_b).

When f_J≠0, κ f_J is nonzero, so H₁⊗M has nonzero ordinary homology. The isomorphism forces H₁⊗f_U to be an isomorphism. Dualizing in degree zero gives h:U→L₁ such that h f_U=κ f_J≠0. Moreover Tor_d(H₁,h)=0 for every d≥2. Composing with the isomorphism on H₁⊗f_U factors through H₁⊗I=(H₁J)e₀, supported in degrees zero and one. This necessary condition applies to arbitrary U with a higher self-extension under the stated condition on P.

## The central one-extension detects every Lie-module quotient onto the first weight

For U=N(W) with W≠0, the [degree-four projective dual of a Lie module](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md#a-dual-of-the-resolution-over-the-five-vertex-base) gives Ext⁴(U,U)=D End(U)≠0. The vector of U is (dim W)v where v=(1,4,6,4,1)ᵀ, and the Euler characteristic of H₀⊗U is zero. Indeed the right projective multiplicity row of H₀ is (1,−1,1,−1,1). Thus P either vanishes or has positive homology, whereas H₀⊗P₀=k is ordinary. The last-field condition applies to the Z₀ obtained above.

Suppose f_J≠0. The resulting h is a nonzero Lie map W→V₁, with t acting by three on the target. The projective duality for L₁ identifies Tor₃(H₁,h) with Ext¹(L₁,h). The latter is nonzero. By complete reducibility over the split sl₂ in characteristic zero, there is an sl₂-map a:V₁→W with ha a nonzero scalar on V₁. In the Chevalley–Eilenberg complex for Hom(V₁,W), set the one-cochain equal to a at t and to zero on sl₂. It is closed because a intertwines sl₂ and t is central. Composing with h yields the nonzero scalar ha at t, which cannot be the value of a coboundary since t acts by three on both copies of V₁. The [Lie cochain description of Ext](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md#two-actions-of-the-central-element) makes this a contradiction to Tor₃(H₁,h)=0. In particular replacing V₁ by V₁⊗k[ε]/(ε²) with t=3+ε does not remove the obstruction. For the quotient h to V₁ one can take M=h⁻¹(κI) inside U, with f_U its inclusion and f_J induced by h. The equality h f_U=κ f_J holds already on modules, and the degree-three test still fails.

Finally suppose f_J=0. The old transition always contains J⊗X_d as a summand, even with a nonzero field. Since the eventual vanishing of Y₀ starts with old restriction U, some JⁿU vanishes. The predecessor identities force Hⱼ⊗U=0 for all j. If all Hⱼ also kill M, their inductions give ordinary right modules of finite projective dimensions 4+2j for every j, by the [lowering resolution](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md#the-ordinary-right-projective-dimensions). The added ideal contributes zero along this sequence since Hⱼ⊗U=0. These unbounded dimensions contradict finite right regular dimension. If some Hⱼ detects M, the tested last arrow for Z₀ vanishes on both components, by f_J=0 and Hⱼ⊗U=0. Its cone contains (Hⱼ⊗M)⊗ₖV_b[1]≠0, contrary to Hⱼ⊗X_{b+1}=0. This completes the proof.

Every right exterior row B=G₀/xG₁ for a nonzero exterior x has Ext⁴(B,B)=k. The last differential of its right x-resolution is right multiplication B e₃→B e₄ by x. In normal form the pure exterior part vanishes modulo left multiples of x, and the only remaining product is a degree-four exterior form on the three-dimensional space of exterior letters modulo x, hence zero. The space B e₄ has dimension one. In particular the theorem covers the entire rank-one exterior quadric with every Lie receiver and nonzero q.

## Canonical implications

Higher self-extensions on both coefficients require two different left inputs to vanish under Q. Nonzero q supplies a positive-depth last field for the second input. A receiver outside the Lie class can pass the weight-one test only if the stated homology condition on its pointing fails, or a nonzero factorization U→L₁ has vanishing high Tor when f_J≠0.
