# One quartic makes both positive field comparisons exact in the required directions

Date: 2026-11-18T15:23:28+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Over ℚ a nonsplit intermediate row and a cyclic added row meet both necessary positive-degree field comparisons at every regular input. The original projection covers first extensions, the added projection injects first extensions, and both rows have projective dimension one. These properties hold together with graded determinant one, an injective first product, and an ordinary quotient certifying infinite left regular dimension. In one explicit ordinary algebra of dimension 10911 the right regular dimension is also infinite. Within the three-dimensional space of source and receiver vectors used to design it, the determinant equation already requires more than one source dimension at four.

## A row extending two quartic relations by a third generator

Keep C and g of the [projective-kernel construction](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#a-nonsplit-projective-kernel-row). Now use B=G₀/ωG₄ for ω=efhz. Its quotient map q from C still exists. Write V=k², ρ(u)=F₁(u)(s−2z) for the two relations of R₀ and λ for the nonzero functional specifying the coefficient of ω in C. Then

    R₀:    G₄⊗V → G₀⊗V,       u ↦ ρ(u),
    C:     G₄⊗V → G₀⊗(V⊕k),   u ↦ (ρ(u),λω(u)),

where λω(u) means λ(u)ω. The maps (g,q) are jointly surjective and an isomorphism at zero. The extension by G₀ is nonsplit since a nonzero row functional on V has a nonzero s coefficient on some ρ(u). The original projection induces surjections Extʲ(R₀,Y)→Extʲ(C,Y) for every right module Y and j>0 by projectivity of its kernel. Both B and C have vanishing extensions in degrees at least two out of their first argument.

For the added projection it suffices to check injectivity of

    Ext¹(B,Y) → Ext¹(C,Y),        Y=C,B,R₀,…,R₄.

Fix a nonzero u₀∈ker λ. In projective presentations the map is y↦λ⊗y on relation values, where y∈Y e₄ represents a class modulo (Y e₀)ω. If its image is a boundary, the contribution of the third generator of C already has this form with y∈(Y e₀)ω. The remaining contribution comes from A:V→Y e₀ evaluated on ρ(u). It vanishes at u₀. We show that any such remaining contribution also has its y in (Y e₀)ω.

For Y=R₀ the vanishing requires A F₁(u₀)=F₁(v) for some v∈V by comparison of the s coefficients. Multiplying by exterior x gives A D_x u₀=D_x v, and D_x ranges over every two-by-two matrix. Taking matrices annihilating u₀ forces v∈k u₀. Then A is the same scalar on the whole coefficient space. It kills every relation in R₀. For Y=C apply the same calculation to the first two generator coordinates. The added coordinate of A must vanish, since its s coefficient on F₁(u₀) vanishes and the D_x u₀ span V. Thus the remaining contribution is the original scalar times ρ(u), which in C is just minus that scalar times λ(u)ω in the new generator. For Y=B the defining line kω does not meet the s coefficient, so the same spanning argument makes the entire functional A zero.

At Y=R₁ left multiplication by any exterior arrow x takes Y e₀ to R₀ e₀ by D_x up to the overall generator sign. Composing a map that kills ρ(u₀) with these arrows shows that D_x A is scalar for every matrix D_x by the R₀ case. Taking the identity and then a nonscalar matrix gives A=0. At Y=R₂,R₃,R₄ the generator space Y e₀ is zero. This proves the injection for all seven targets, including the intermediate self-comparison. The only relations used in this argument are the [corrected quartic and its exterior contractions](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md). In particular this row realizes the simultaneous projection conditions from the [higher added tensor test](2026-11-18-152156-the-higher-added-tensors-force-a-cyclic-row-of-zero-alternating-sum-to-have-one-quartic-relation.md#higher-added-tensors-in-the-regular-evaluations).

## Designing the two left vectors

Keep G,J_c,D₀=J_cG⁻¹ and F(y)=(1+yD₀)⁻¹ as in the [source determinant](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#the-dimension-and-graded-determinant). Now a=(dim B)ᵀG⁻¹=e₀ᵀ−e₄ᵀ and r=(dim C)ᵀG⁻¹=3e₀ᵀ−2e₄ᵀ. For arbitrary left vectors u,m of the receiver and source, elimination of the cyclic arms and the two rank-one entries gives the graded determinant

    1 + y aF(y)u + y² rF(y)m
      + y³[(aF(y)u)(rF(y)m)−(rF(y)u)(aF(y)m)].

Use v=(1,4,6,4,1), q₁=(1,3,3,1,0) and q₂=(1,2,1,0,0). They form a Jordan chain with D₀q₂=2q₁, D₀q₁=2v and D₀v=0. Write

    m=t v+(d−k)q₁+k q₂,          u=A v−K q₁+K q₂.

Here A=u₄=u₀ is forced by the zero linear coefficient of the determinant; n=t+d=m₀ and t=m₄. Using a=(0,1,1) and r=(1,3,3) on this chain gives exactly three remaining equations for determinant one:

    2K=3d+t,       4k=−(A+2)d,       K(d+t)=(A+2)k.

They imply d=−2n²/[(A+2)²+4n]. In particular any such determinant-one construction with n>0 has t>n. If the first product is injective at four, a persistent ordinary quotient U→L as in the [terminal evaluation](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#the-first-product-in-an-original-regular-evaluation) forces infinite right dimension, since rank f₄=t≥2. If f₄ is noninjective, the first-product kernel test gives the same conclusion when P₀ is a source summand and (g,q) is jointly onto at zero.

To realize the three identities with enough room for an injective product, set d=−1. The equation becomes (A+2)²−2(n−1)²=−2. The solution A=22, n=18 gives t=19, k=6 and K=8. The resulting dimension vectors are

    m=(18,67,99,69,19),       u=(22,80,116,80,22).

## The ordinary algebra and its regular dimensions

Let F=P₄/Γz. Since ω∈zG₁, B surjects onto D F, and B⊗F has dimension one by cyclicity at zero. Take M=F⊕P₀⊕M′ with M′ a sum of simples giving the remaining vector. Take U=F_ε⊕U′, where F_ε is the h deformation of F and U′ a sum of simples giving the remaining vector. The vector m−v−dim P₀=(16,63,93,65,18) is bounded componentwise by u−2v=(20,72,104,72,20), so M′ embeds in U′. Point α into εF at zero, put the source F into εF, and put P₀ into one bottom line of I=J e₀. This gives an injective first product. The quotient U→F annihilates α, F→M is nonzero and B⊗F=k. Thus the left regular dimension is infinite. At the forward terminal input D(e₄K), the rank of f₄ is nineteen. The ordinary evaluation kernel still surjects onto iF, so the right regular dimension is infinite as well.

Here |B|=30, |C|=91, |M|=272 and |U|=320. The ordinary dimension is

    83 + (256+30·320) + (4+320) + 91 + 3 + (10+2·272) = 10911.

The obstruction for this realization occurs even with both positive field projections having the required ranks at every regular input. A determinant-one candidate using this same row and ordinary persistence must leave the displayed three-dimensional space of left vectors or change the hypotheses of the terminal evaluation.
