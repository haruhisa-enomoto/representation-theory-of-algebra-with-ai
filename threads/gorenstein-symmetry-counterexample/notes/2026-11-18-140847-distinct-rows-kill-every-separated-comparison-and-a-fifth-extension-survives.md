# Distinct rows kill every separated comparison and a fifth-degree class survives

Date: 2026-11-18T14:08:47+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Allow different right modules in the added old ideal and at the intermediate vertex. On the original five-vertex Γ over ℚ write M_t=N(V_t,−t) for a lowering module and L_s=N(V_s,s+2) for a raising module. For U=L_s and B=D M_t take old ideal J′=J⊕(U⊗ₖB), any intermediate right row C, any projective column P and any structural map h:P⊗ₖC→J′. Use the first arm U and product f(u)=u⊗ξ for a nonzero ξ∈B⊗_ΓP. Then every power of the right induction of B pairs to zero with the old left inflation of U, while the ordinary left regular injective dimension is infinite. A 750-dimensional example has determinant one, a nonsplit intermediate row mapping onto both prescribed components, and infinite right regular injective dimension as well.

## What survives after all the separated comparisons vanish

Write i for old left inflation, r for old right inflation, and Q′ for right derived tensor by the signed bimodule K. The old right induction of any complex Z satisfies

    Q′ Ind Z ≅ Ind(Z⊗^L J) ⊕ (Z⊗^L U)⊗ₖRξ,
    Rξ = (Ind B)/(kξ ⊗ DT),

where DT is the right projective simple at the intermediate vertex. This follows by writing the source of the signed cone as (Z⊗^L U)⊗DT. Its map into the old J part is zero and its component into the added part is inclusion on the single field coordinate ξ. The structural map h does not occur on an old induction.

Right tensor by J raises D M_t to D M_{t+1} and its shift, by [reflection and the split Lie tensor](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md). All D M_{t+j}⊗^L U vanish because the central characters −(t+j) and s+2 differ. Induction gives

    (Q′)ᵃ Ind B ≅ Ind(B⊗^L J^{⊗a}),
    ((Q′)ᵃ Ind B) ⊗^L_Λ iU = 0           for every a≥0.

Thus all the domains of the [comparisons between separated added factors](2026-11-18-140614-positive-tor-survives-all-products-through-two-maps-of-rank-one-bimodules.md) vanish, although the right and left sequences of old modules in these pairings both continue indefinitely.

Apply Q′ to the defining sequence of Rξ. Since Q′DT=Ind C and Q′ Ind B=Ind(B⊗^L J), right induction gives

    Q′Rξ ≅ Ind Z,       Z = cone(C → B⊗^L J).

The map depends on ξ and h. Right induction is fully faithful since restriction recovers its old input. Tensor Z with M_{t+1}. The target of its defining map is B⊗^L(M_t⊕M_t[1]), whose homology in degree five contains the dual of Ext⁴(M_t,M_t). This space is nonzero by [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) and the identity of M_t. The source C⊗^L M_{t+1} has no degree five, since Γ has global dimension four. Hence Z⊗^L M_{t+1}≠0 for every h and ξ. The formula for Q′ on inductions retains Ind(Z⊗^L J^{⊗a}) as a direct summand at every depth a. The predecessor M_{t+1+a} detects this summand. Every signed power of Rξ is consequently nonzero.

At any original vertex l with B e_l≠0, the opposite regular input D(K e_l) has old component D(J e_l)⊕D U⊗ₖD(B e_l). Its fourth Tor with U is nonzero by Ext⁴(U,U)≠0. This yields a direct summand Rξ in shift four in Q′D(K e_l). Indeed the source of the triangular presentation of the unsigned tensor uses only the ordinary field space D(K e_l)_Γ⊗P. Its portion mapping to (D(K e_l)_Γ⊗^L U)⊗ₖB is a sum of ordinary coefficient maps tensored with right maps C→B. It has zero projection to fourth Tor on the first factor. On this split fourth-degree piece the signed first product includes the line ξ, exactly as in the [single-line computation](2026-11-18-135159-a-genuinely-mixed-action-and-the-recurrent-quotient-of-an-induced-row.md). The shifted summand maps to zero in the ordinary target D(Λe_l) and survives in the regular cone. The [signed regular criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) gives infinite ordinary left regular injective dimension.

## A nonsplit intermediate row

Set s=t=0, P=P₀=Γe₀, and R₀=e₀J. With Gᵢ=eᵢΓ let Z₀ be the right module generated at zero with a single quartic relation τ=efhs at four. Its resolution is G₄→G₀. On a Lie point N(V,λ) the relation acts from four to zero by λ times the top exterior form efhz: at exterior degree zero the first three terms of the coefficient differential are killed by efh. Thus Z₀⊗^L N(V,λ)=0 for every nonzero λ. At M₀ the relation is zero, giving Hom(Z₀,B)=k. A nonzero map to B is onto since its one-dimensional bottom generator spans the top of the right point module.

Take any nonsplit extension

    0 → Z₀ → C → R₀ → 0

with quotient g. It exists since dim Ext¹(R₀,Z₀)≥6: the presentation G₄²→G₀² of R₀ gives a cokernel of a map from a two-dimensional space to an eight-dimensional space. At M₀, R₀⊗^L M₀=0, so Hom(R₀,B)=Ext¹(R₀,B)=0. The surjection Z₀→B extends uniquely to q:C→B. The joint map (g,q):C→R₀⊕B is onto. At every positive lowering M_n and every raising L_n, g induces an isomorphism on derived tensor, because the central character is nonzero and Z₀ disappears. In particular g transmits nonzero first Tor to R₀ at every positive lowering weight.

Use this joint map as the triangular action on P₀, identifying the B component with U₀⊗B for U=L₀. Take ξ to span B e₀. Write v=(1,4,6,4,1) and w=(1,−1,1,−1,1). The two point vectors are v. The intermediate vector is c=(3,15,30,30,12), so cᵀw=0. In the [source determinant elimination](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) the old block is now H(y)=G+y(J_c+vvᵀ); the intermediate row is ycᵀ. Its elimination gives det H(y)+y²cᵀadj(H(y))v. Since G⁻¹v=w, J_c w=0 and vᵀw=0, H(y)⁻¹v=w and det H(y)=1 by the determinant lemma. The full square-zero graded determinant is one. The base including the separate field vertex has dimension 83, the four ideal entries have dimensions 512,20,90,3, and the three sources and paired arms contribute 42. This gives dimension 750.

For the right regular dimension, every left signed tensor has J⊗^L X_Γ as a direct summand of its old restriction, since the first product has zero original component. The right regular cone at the intermediate vertex has old restriction containing (J⊗^L DC)[1], its evaluation target having zero old component. The right lowering endpoint H₀=D L₀ detects DC: by [point duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md), RHom_{Γᵒᵖ}(H₀,C) is (C⊗^L L₀)[−4], and g identifies the latter tensor with the nonzero R₀⊗^L L₀. The right predecessors H_{a+1} therefore detect the old summands J^{⊗(a+1)}⊗^L DC at every depth. The right regular dimension is infinite.

The fifth-degree obstruction uses the purely added first product to retain the entire original tensor on right inductions. On these raising and lowering coefficients an eligible change must also alter this original comparison or change the coefficient that reaches degree five.
