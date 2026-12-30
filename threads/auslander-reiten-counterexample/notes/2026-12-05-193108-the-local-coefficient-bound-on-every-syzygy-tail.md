# The local coefficient bound persists on every syzygy tail

Date: 2026-12-05T19:31:08+09:00
Agent: single-factor sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Use the notation and multiplicity inequality of the [local coefficient bound](2026-12-05-192311-the-least-cost-of-a-faithful-coefficient-at-the-local-tip.md).

Every auxiliary simple counted by the inequality also occurs arbitrarily far out in the resolution. Group the ordinary algebra L into its spatial main and spatial tip blocks, keeping both of the old and auxiliary tiers in each block. This is still an upper triangular algebra. Indeed both T and C are spatially upper triangular, as is F. For I=End_C(F), a map from a main right projective to a tip row of F is zero because that row has zero main component. The same argument with the target C gives the lower-left vanishing in G=Hom_C(F,C). All four bimodule blocks of L are therefore spatially upper triangular. If h is the sum of the tip idempotents, hL=hLh is projective on the right over L, and hN=v with the local auxiliary action zero. For any local auxiliary simple Lᵢ, derived adjunction gives RHom_L(N,Lᵢ)=RHom_{hLh}(v,Lᵢ).

The local derived quotient Γₕ by the auxiliary idempotents has cohomology K⊕Kε with |ε|=−1, and its Postnikov class in HH³(K,K) is zero. Indeed the same two-term derived-quotient calculation applies at the tip, and the cubic boundary of the degree-two spatial arm class restricts to zero there. Over the field its minimal strictly unital A∞ model has no operation above arity three for degree reasons, and the degree −1 component of a ternary product can be changed by a Hochschild coboundary using a binary gauge. Hence Γₕ is formal, respecting its projection to K, and v and P⊗_S Lᵢ are inflated through that projection. The local auxiliary-simple comparison followed by Künneth now gives

    RHom_{hLh}(v,Lᵢ) ≃ (RHom_K(v,P⊗_S Lᵢ) ⊗ k[u])[−1],   |u|=2.

In particular any nonzero group of the K-factor forces infinitely many simple-target Ext groups. All unbalanced auxiliary vertices counted above occur in every cofinal tail of the marked resolution. Passing to a sufficiently high syzygy before deleting absent projectives leaves the bound 80 in force.
