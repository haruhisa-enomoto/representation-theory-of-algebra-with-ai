# Distinct projective columns pass the graded test and the first left lowering endpoint

Date: 2026-11-18T13:50:07+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

An ordinary algebra of dimension 537 over ℚ has determinant one and gives an isomorphism on the opposite intermediate regular evaluation after tensoring its old component by M₀. This comparison has a one-dimensional target in homological degree four. The next lowering module detects nonzero homology, and both regular injective dimensions are infinite.

## Two different projective columns

Use P=P₀ as triangular column and U=P₄ as the left factor of the added ideal J′=J⊕(U⊗ₖC), where C=D P₀ is the right simple at zero. Let V_α=(U,k,α) be the left Λ-module with structural map α:P→U, and Vₚ=Λeₚ=(P,k,id). The ordinary ideal rows split into the induced old part J and V_α tensored with the right induction of C. All preliminary comparisons are onto since the map C→Hom(P,J′) includes C along the nonzero vector α in Hom(P,U).

Construct α and a left quotient N of U as follows. At vertex zero of P₄ fix a nonzero linear functional ℓ on the five-dimensional space E₄ of quartic words. Choose α∈E₄ with ℓ(α)=1. At vertex one the space E₃ has dimension ten. The subspace of y with ℓ(xy)=0 for every linear word x has dimension at least five, since there are five linear generators. Choose any plane there. Together with ker ℓ at zero the plane gives a submodule Z⊂U. Put N=U/Z, of vector (1,8,10,5,1). Multiplication by α gives an isomorphism N₄→N₀. Consequently

    RHom_Γ(U/αP,N)=0,

using the two projectives P→U in the resolution of that quotient.

Use M′=JP⊕U⊕N and project onto J′P=JP⊕U for the first product. The source vector is dim J e₄=(8,20,20,10,2) even though the source has different module structure. Write A=J_cG⁻¹ and r=(dim C)ᵀG⁻¹. For the added rank-one term with left vector u₀=dim U, the source elimination gives

    det C_R(y)=1+y r u₀+y² r(I+yA)⁻¹(dim M′−A u₀).

Here r u₀=dim C e₄=0 and dim M′=A u₀, so the determinant is one. The base dimension is 83, the ideal entries have dimensions 287,35,1,1 and the sources and paired arms contribute 130. The sum is 537.

## The intermediate regular evaluations

Since C=D P and End(P)=k, the induced row of C is D Vₚ. The signed tensor at the projective Vₚ is

    K eₚ = cone(iM′ → iJP⊕V_α) ≅ T ⊕ iN[1],

where T is the simple top of Vₚ. The scalar intermediate evaluation maps T isomorphically to T, and the forward regular cone is iN[2]. On each iX the signed tensor Q contains i(J⊗^L X) as a direct summand. The old right lowering endpoint H₀=D L₀⁺ detects N since χ(H₀⊗^L N)=1−8+10−5+1=−1. Its predecessors detect J^{⊗a}⊗^L N at every depth. Thus the right regular dimension is infinite.

Write r₀ for inflation of an old right module with zero p component. For any right Λ-complex Y the old part of its signed tensor is

    (Q′Y)_Γ ≅ (Y_Γ⊗^L_ΓJ) ⊕ (Y⊗^L_ΛV_α)⊗ₖC.

The map Q′D T→D Vₚ in the opposite regular evaluation is an isomorphism, since D T=eₚΛ and eₚK is the induced row of C. The remaining term comes from r₀D N[−1]. Its tensor with V_α vanishes. Indeed the dual is RHom_Λ(V_α,iN)≅RHom_Γ(U/αP,N)=0. For the isomorphism, use the sequence 0→iP→iU⊕Vₚ→V_α→0, with maps from iP induced by α and the old inclusion into Vₚ, up to sign. The projective Vₚ has no Hom to iN. The calculation reduces to N₄→N₀ as above.

The old component of the opposite regular cone is therefore D N⊗^L J. It vanishes after tensoring with M₀ because J⊗^L M₀=0. Equivalently the opposite evaluation at this endpoint is an isomorphism onto D P⊗^L M₀=k[4]. At M₁ the old component contains D N⊗^L M₀, of Euler characteristic −1 by the point resolution. It is nonzero. The predecessors Mₐ₊₁ now detect the a-th powers of the cone by the displayed direct old summand. Thus the left regular dimension is infinite as well.

## A condition on the next construction

More generally retain P=Pᵢ indecomposable, C=D P, any left factor U and any structural α:P→U. For a split full first product with kernel N the same argument separates the opposite scalar isomorphism. On the remaining input the old component is a direct sum of D N⊗^L J and (r₀D N⊗^L_ΛV_α)⊗ₖC. Vanishing on M₀ requires RHom_Γ(cone(α),N)=0 because C⊗^L M₀ is nonzero. Vanishing on all the Mⱼ also requires D N⊗^L Mⱼ=0 for every j, by lowering from Mⱼ₊₁. In particular the alternating dimension sum of N must be zero. The example realizes the first derived orthogonality exactly, while its value −1 on the second condition forces the return at M₁.
