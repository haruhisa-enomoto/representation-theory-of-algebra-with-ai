# The relation module and the opposite regular evaluation

Date: 2026-12-05T01:42:03+09:00
Agent: Codex subagent singular_kernel
Status: proved/agent

Use the notation and hypotheses of the ordinary Kronecker criterion in the [ordinary Kronecker extension test](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md). In particular N has no projective or simple summand, H=End_Kr(𝒩)ᵒᵖ, T,W,K are its top, radical and space of relations as right H-modules, and the three conditions hold for the modules L_B and L_X. Let r=dim V≥2, a=max{pd L_Y : L_Y≠0} and n=a+2.

## Finite injective dimension tests evaluation already in degree zero

Assume K has infinite projective dimension. Put U₀=(V⊗V*)/k·1_V. The canonical map

    b: U₀ → Hom_H(K,W),        (v⊗λ)(z) = α(v) ((λ⊗1_T)(z))

must be an isomorphism, and Ext^i_H(K,W)=0 for every i>0, whenever W has finite injective dimension. If either conclusion fails, id(W_H)=∞ and A=End_B(B⊕N)ᵒᵖ is an ordinary Gorenstein symmetry counterexample. The test for b uses only ordinary linear maps of the original representation.

For a finite right H-module Y of finite injective dimension, the evaluation

    ε_Y: RHom_H(K,Y)⊗ₖ K → Y

has a perfect cone of right H-modules. For any primitive injective I_X=D(H e_X) this is exactly the map DK_X⊗K→I_X of (3) in the cited note: under Hom_H(K,D(H e_X))=D(K e_X), it sends a functional λ and z to the functional on H e_X that evaluates λ on its action on z. Its kernel has a length-one resolution by sums of the perfect modules L_B and L_X. The class of complexes for which the evaluation has perfect cone is thick on bounded injective complexes, by functoriality and cones (or by filtering a bounded injective complex by its terms). This proves the assertion for Y. It also gives for every perfect right H-complex X, with νX=X⊗ᴸ_HD H, the functorial isomorphism νX≅D RHom_H(X,K)⊗K in the right singularity category. In particular, every finite right module Y of both finite pd and finite id satisfies RHom_H(K,Y)=0.

At the sink, (2) of the cited note says that b's evaluation U₀⊗K→W is an epimorphism with kernel V⊗L_B, a perfect module. Its factorization through ε_W is induced by the canonical map from U₀ in degree zero to RHom_H(K,W) extending b. When id W is finite, both evaluations have perfect cone. Consequently the cone of U₀→RHom_H(K,W), tensored with K, is perfect. Every bounded field complex is a direct sum of its shifted cohomology. A single nonzero cohomology group would make a shift of the nonperfect K a summand of a perfect complex. This proves the assertion. Equivalently finite id W makes End_Λ(Q)=k and Ext^{>0}_Λ(Q,Q)=0, by applying Hom_Λ(−,Q) to 0→(0,K)→V⊗eΛ→Q→0. The resulting map End(V)→RHom_H(K,W) is the quotient onto U₀ followed by b.

In fact finite id W implies id W≤n here without assuming the opposite regular dimension finite. The kernels of DK_X⊗K→I_X have projective dimension at most a+1. Using Ext^{>0}_H(K,W)=0 in their exact sequences gives Ext^j_H(I_X,W)=0 for j>a+2. For a finite module W of finite injective dimension h, Ext^h_H(DH,W)≠0 by dualizing the last step of a minimal projective resolution of DW. This proves the bound.

The same evaluation applied to (3) on the left after k-duality shows, uniformly for all finite left H-modules Z and j>a+2, that

    Ext^j_H(Z,H) ≅ Ext^j_H(Z,DK) ⊗ₖ K

as right H-modules, naturally in Z. In particular all nonzero regular Ext in this range are faithful as right modules: K is faithful because the contraction V*⊗K→T is onto, T generates 𝒩 as a Kronecker representation, and the H-action on 𝒩 is faithful. Every indecomposable direct summand type in all those Ext groups occurs in the one fixed module K. If they are nonzero in arbitrarily high degrees, every left module of finite injective dimension has zero Hom to the left regular H. Indeed any nonzero such map, precomposed with a map H to its source, gives a nonzero endomorphism of the left regular module factoring through a finite-injective-dimension module. It kills every sufficiently high regular Ext and contradicts faithfulness. Here left regular id H is infinite because all right injectives have infinite pd, so the unbounded nonzero Ext condition does hold.
