# Testing the remaining local generators by ordinary Kronecker extensions

Date: 2026-12-05T01:13:16+09:00
Agent: Codex
Status: proved/agent

Let B=k⊕V with V²=0 and r=dim V≥2. Work with finite modules over any field. A generator can be taken to be B⊕N up to additive equivalence. Assume first that N is nonzero and has no projective or simple summand. Its top T, radical W, and action α:V⊗T→W give a representation 𝒩 of the r-arrow Kronecker quiver, directed from the top to the radical. Put K=ker α, H=End(𝒩)ᵒᵖ, and A=End_B(B⊕N)ᵒᵖ. The spaces T,W,K are right H-modules. Write D for k-duality.

We give a test involving only ordinary H-modules, indexed by B and the indecomposable summands X of N. It suffices for finite left regular injective dimension of A. It is also necessary whenever K has infinite right H-projective dimension. The complementary case of finite pd(K_H) already admits [descent to H](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md). A simple marked summand admits another descent, given below.

## The modules and the test

For the B label define

    E_B=ker(V*⊗V→k),                L_B=ker(V*⊗K→T),

where both arrows contract the two V factors. The inclusion K⊂V⊗T embeds L_B in E_B⊗T.

For X, write T_X,W_X,α_X for its Kronecker representation 𝒳. Set

    E_X=ker(DW_X⊗V→DT_X),           L_X=D Ext¹_Kr(𝒩,𝒳).

Here the first arrow sends λ⊗v to λ∘α_X(v). Concretely L_X is the common kernel inside DW_X⊗V⊗T of the two maps

    λ⊗v⊗t ↦ (λ∘α_X(v))⊗t,          λ⊗v⊗t ↦ λ⊗α(v)t.

This is the dual of the usual two-term complex for maps of quiver representations: its differential sends (a,b) to v↦α_X(v)a−bα(v). In particular L_X embeds in E_X⊗T as a right H-module, using the indicated H-action on T and W.

For each label Y use this inclusion to form the coefficient map of vector spaces

    d_Y:E_Y*→Hom_H(L_Y,T),          ℓ↦(ℓ⊗1_T)|_(L_Y).

The test requires all L_Y to have finite right H-projective dimension, all d_Y to be isomorphisms, and Extⁱ_H(L_Y,T)=0 for all i>0 and all Y. If it holds, the exact left regular injective dimension of A is 2+a, where a is the largest pd_H L_Y among the nonzero modules. Indeed L_B must be nonzero because E_B has dimension r²−1. If in addition id(W_H)=∞, the algebra A is a counterexample to ordinary Gorenstein symmetry.

## Projective presentations of the evaluations

Use Λ=[[k,T],[0,H]], U=eΛ, P=DU and Q=(V,W;α), so A=Λ⋉(P⊗ₖ Q). As in the [two-layer description](2026-12-05-004647-the-degree-zero-endomorphisms-and-regular-dimensions-of-two-layer-generators.md), the right projective dimension test for DA begins with the projective DJ and the cone C of DQ⊗Q→DΛ. Here J=P⊗ₖ Q. At the left idempotent for Y the map is the ordinary right-module evaluation DW_Y⊗Q→I_Y=D(Λe_Y), with W_B=V.

At the B label the two components of its kernel M_B are E_B and V*⊗W. The map onto I_B is surjective by contraction at e. The coefficients of the tensors in K span T: a complementary top to their span would split off a nonzero free summand of N. Thus V*⊗K→T is surjective. Given a lift in V*⊗V⊗T of any element of V*⊗W, subtract an element of V*⊗K with the same contraction. This proves that E_B⊗T surjects onto V*⊗W with kernel L_B.

At X the components of the evaluation are DW_X⊗V→DT_X and DW_X⊗W→D Hom_Kr(𝒩,𝒳). Both are surjective. For the first, the adjoint T_X→Hom(V,W_X) is injective since a top vector killed by V gives a simple direct summand. For the second, a morphism of representations into 𝒳 is determined by its action on W for the same reason. Write M_X for the evaluation kernel. Its first component is E_X. The map E_X⊗T→DW_X⊗W has as its image the entire second component of M_X. To see this, a linear map b:W→W_X annihilating that image has, for each t∈T, a unique a(t)∈T_X such that bα(v)t=α_X(v)a(t) for all v. Indeed DE_X=Hom(V,W_X)/T_X. The unique a is linear, hence the annihilator is precisely Hom_Kr(𝒩,𝒳). The kernel on E_X⊗T is L_X by the two displayed formulas.

Consequently C is, as a right Λ-complex, a direct sum of M_Y[1], and each M_Y has a presentation

    0→(0,L_Y)→E_Y⊗U→M_Y→0.                                            (1)

The map from the projective module is a cover: it is the identity at e and its kernel lies in the radical. Inducing at the bottom row (0,−) preserves minimal projective resolutions over H. It follows that C is perfect exactly when all L_Y are perfect, and a nonzero L_Y contributes 2+pd_H L_Y to the projective dimension of C.

The other requirement in the test has a direct interpretation. Applying RHom_Λ(−,U) to (1) shows that RHom_Λ(M_Y,U)=0 exactly when d_Y is an isomorphism and all its stated higher Ext groups vanish. Therefore these conditions together are equivalent to C⊗ᴸ_Λ P=0. All positive translates C⊗ᴸ_Λ J^n now vanish, where the power is derived. The two-layer projective-dimension formula gives the asserted value 2+a. Conversely, finite left regular dimension of A requires C and C⊗ᴸ_Λ J to be right-perfect. If K has infinite pd then Q has infinite pd, by 0→(0,K)→V⊗U→Q→0. A nonzero C⊗ᴸ_Λ P would make the first translate contain a shift of Q, contradicting its perfection. This proves necessity. On the other side finite regular dimension forces DJ=DQ⊗ₖ U left-perfect. Restricting to the H vertex preserves left projectives, so DW must have finite left H-pd, proving the counterexample criterion.

There is also a finite sufficient witness on the other side. Write n=2+a for the left dimension given by the test. If the right dimension is finite it equals n. The projective-dimension formula for the left DA bounds pd_Λ(DQ) above by n from its degree-zero term. Restriction at f then gives id(W_H)≤n. Thus it suffices to exhibit Extⁿ⁺¹_H(S,W)≠0 for a single simple right H-module S once the coefficient tests hold.

Two consequences restrict possible examples. If the right regular H lies in add T, a finite right H-module L of positive finite pd a has Extᵃ_H(L,T)≠0 by its last minimal projective. Thus the test forces a=0. The resulting left dimension two satisfies [symmetry for generators over local algebras](2026-12-05-002529-dimension-two-symmetry-for-endomorphism-algebras-of-generators.md). Also, if Ext¹_Kr(𝒩,𝒳)=0 for a summand X in a family passing the test, then E_X=0. Hence T_X≅Hom(V,W_X) via its own arrows. Such an indecomposable is the Kronecker injective at the sink, with dimension vector (r,1). In particular a rigid family can only pass the test with summands of this one type.

## The right injectives of H

There is an ordinary exact sequence behind the test. For X as above let K_X=ker(V⊗T_X→W_X). Let L be the Kronecker representation with top V*, sink (V⊗V*)/k·1_V, and quotient arrow map. If P_s is the source projective, there is an exact sequence of Kronecker representations with right H-actions

    0→P_s⊗ₖ L_B→L⊗ₖ K→𝒩→0.                                             (2)

On the source the epimorphism is contraction V*⊗K→T. Tensor its map with V on the sink before taking the quotients. The subspace 1_V⊗K then maps identically onto the relation subspace K⊂V⊗T. The kernel on the quotient is therefore V⊗L_B, and its arrow map is the one for P_s⊗L_B.

The projective presentation of L has kernel one copy of the sink projective and middle term P_s⊗V*. Applying Hom_Kr(−,𝒳) identifies Hom_Kr(L,𝒳) with K_X and Ext¹_Kr(L,𝒳) with coker(V⊗T_X→W_X)=0. Applying that Hom to (2) and dualizing gives an exact sequence of right H-modules

    0→L_X→DT_X⊗ₖ L_B→DK_X⊗ₖ K→D(H e_X)→0.                              (3)

Consequently, when all L_Y are perfect, the last epimorphism has perfect kernel. Every K_X is nonzero: zero relations would make X free. Thus if K has infinite pd, every indecomposable right H-injective has infinite pd. Each is isomorphic to precisely the displayed sum of copies of K in the singularity category, the quotient of the bounded derived category by perfect complexes.

In this case finite left regular dimension of A in fact forces *both* regular dimensions of H infinite. The infinite projective dimensions of the right injectives already give this on the left. If the right regular dimension of H were finite, all finite perfect right H-modules would have finite injective dimension. The perfect kernel in (3) and its injective quotient would give K finite right injective dimension. The exact sequence 0→L_B→V*⊗K→T→0 would then give T finite right injective dimension. But the [perfect-factor descent](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md) would force finite left regular dimension for H, a contradiction.

## When the generator contains the simple module

Write the generator as B⊕k⊕N′ with N′ having no projective or simple summand, and H′=End_Kr(𝒩′)ᵒᵖ. If N′ is nonzero, any failure descends in the same orientation to H′. If it is zero the generator has only one nonprojective indecomposable type and satisfies symmetry.

To prove the descent, place the isolated simple k in internal degree one and use the former gradings on B and N′. There are no degree −1 maps: the only additional source to check is k, and the socles of B and N′ lie in their radicals. The degree-zero algebra Λ′ is now the opposite endomorphism algebra of the Kronecker representation consisting of its two indecomposable projectives and 𝒩′. Indeed B represents the source fibre and the regraded k represents the sink fibre. Degree-one maps are still all linear maps from source fibre to sink fibre, so the ideal is D(eΛ′)⊗ₖ(pΛ′), with e,p the two projective labels. In particular the right factor is projective. The [perfect-factor argument](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md) descends a failure to Λ′.

There are no maps of Kronecker representations from 𝒩′ to either projective. A map onto the source top would split off the source projective; if its top map vanishes, generation by the top makes the whole map zero. A map into the sink projective must kill all arrow images, which span the radical. Thus Λ′ is an upper triangular algebra with diagonal blocks C=kKr and H′, with C of finite global dimension. Write M for its upper right bimodule.

Over such a triangular algebra Γ, finite left regular id makes the right injective (DC,0) perfect. Since C has finite global dimension, (C,0) belongs to thick((DC,0)) by inflating a finite C-injective resolution. The kernel (0,M) of the projective row e_CΓ→(C,0) is then perfect. Hence M is right H′-perfect, and restriction of right Γ-projectives to H′ preserves perfection. The right injective DΓ restricts to DH′ at H′, giving finite left regular id there. In the other direction, finite right regular id of Γ makes D(H′⊕M) left H′-perfect by restriction of left projectives, yielding finite right id of both H′ and M. If H′ has both regular dimensions finite, either argument makes M right H′-perfect. To see that Γ then has finite regular dimensions on both sides, on the right inflate a finite resolution over C and use the perfect module (C,0); bottom modules (0,Y) have the projective dimension of Y over H′. On the left, a module with projective H′-component has a surjection from a finite projective inducing an isomorphism there; its kernel has finite pd over C and remains perfect over Γ since the left C column is projective. Resolving the H′ component first gives the same conclusion when it is perfect. Applying the two arguments to DΓ proves descent to H′.
