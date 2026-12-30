# The five original evaluations force a triangular action that couples to the original ideal

Date: 2026-11-18T13:50:55+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Let Γ,J be the five-vertex pair over ℚ. Add U⊗ₖC to J, where U is any left Γ-module and C any right Γ-module. Use any old projective P as triangular column and any Γ-map α:P→U. Suppose the triangular action P⊗ₖC→J⊕(U⊗ₖC) is (0,α⊗id). Then every first product gives infinite ordinary left regular injective dimension. The same holds if its original component factors through α⊗id by a Γ-bimodule map U⊗C→J, since subtracting that map in the direct-sum coordinates identifies the two actions and changes only the choice of first product.

## Detecting an original regular cone

Let Λ be the triangular base and V=(U,k,α) the left Λ-module supplied by the row. Use i for old left inflation and K for the signed bimodule determined by the first product. For every right Λ-complex Y the old restriction of Q′Y=Y⊗^L_ΛK is

    (Q′Y)_Γ ≅ (Y_Γ⊗^L_ΓJ) ⊕ (Y⊗^L_ΛV)⊗ₖC.

The ordinary ideal splits into the induced old J and V tensored with the induced C row, and the negative part of K has zero old right component. Consequently if Y_Γ⊗^L M₀≠0, every power of Q′ survives: its old restriction contains Y_Γ⊗^L J^{⊗a} and the [predecessor Mₐ](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md) detects M₀. It suffices to exhibit such a signed opposite regular cone by the [ordinary-to-signed criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md).

At any original vertex i, the negative term also vanishes on the right column, giving

    K eᵢ = i(J eᵢ) ⊕ V⊗ₖ(C eᵢ).

Test the old restriction of the opposite evaluation Q′D(K eᵢ)→D(Λeᵢ) on M₀. Since J⊗^L M₀=0, its source is the tensor over k of F=C⊗^L_ΓM₀ with the field dual of

    Eᵢ = RHom_Λ(V,i(J eᵢ)) ⊕ RHom_Λ(V,V)⊗ₖ(C eᵢ).

Its target is D Pᵢ⊗^L_ΓM₀=k^{vᵢ}[4], where Pᵢ=Γeᵢ and v=(1,4,6,4,1)ᵀ, by [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). If all five tests were isomorphisms, C would be nonzero. Choose i with C eᵢ≠0. Since End_Λ(V) contains its identity, the field homology of F would have to be nonzero and concentrated in degree four. The same tensor decomposition would force RHom_Λ(V,V) to be concentrated in degree zero. In particular t=χ RHom_Λ(V,V)=dim End_Λ(V)>0.

Let w=(1,−1,1,−1,1)ᵀ and c=dim C. The linear resolution of M₀ gives χ(F)=wᵀc>0. Put B=cone(P→U). The usual triangular presentation iP→iU⊕Λeₚ→V gives RHom_Λ(V,iZ)=RHom_Γ(B,Z) for every old Z. Taking Euler characteristics of the five supposed isomorphisms now gives

    (wᵀc) (χ RHom_Γ(B,J eᵢ)+t cᵢ) = vᵢ,       i=0,…,4.

Sum with the signs wᵢ. The old column matrix satisfies J_c w=0, so the first five Euler terms have alternating sum zero. On the other side wᵀv=0. This gives t(wᵀc)²=0, contradicting the two strict positivities. At least one original regular cone therefore meets M₀ and survives every signed power. The argument is independent of the projective dimensions of U and C and the kernel or image of the first product.

For instance, in the [537-dimensional construction](2026-11-18-135007-distinct-projective-columns-pass-the-graded-test-and-the-first-left-lowering-endpoint.md) the intermediate test on M₀ is an isomorphism. At original vertex one the field source of this same test is k¹⁰[5] and its target k⁴[4]. Indeed C e₁=0 and RHom_Γ(P₄/αP₀,J e₁) is computed by 0→k¹⁰ in cohomological degrees zero and one. These terms cannot cancel.

## Canonical implications

Changing U, C, P, α or the first product inside this factorized action cannot give a finite left regular side. In a mixed action (g,α⊗id), finite left dimension requires that g:P⊗C→J cannot be obtained by restricting a bimodule map U⊗C→J. The left side for such actions is open in general.
