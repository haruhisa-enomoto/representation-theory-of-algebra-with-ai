# Transferring both regular dimensions by adding the simple module

Date: 2026-12-05T01:21:35+09:00
Agent: Codex
Status: proved/agent

Let H be any nonzero finite-dimensional algebra over a field k and fix r≥3. Set B=k⊕V with dim V=r and V²=0, and let S be its simple module. There is a finite B-module N with an invertible action top N→rad N such that the two regular injective dimensions of End_B(B⊕N)ᵒᵖ are infinite, whereas for A=End_B(B⊕S⊕N)ᵒᵖ each regular dimension is

    1+max(2,n),

where n is the corresponding regular injective dimension of H, including infinity. In particular, Gorenstein symmetry over any chosen field is equivalent to its restriction to the generators B⊕S⊕N of this form over the single four-dimensional algebra with r=3. The same construction makes H a homological quotient of A and preserves finiteness of each little finitistic dimension.

## The two fixed projectives of the Kronecker quiver

Write d=dimₖH. Take E=H^m on the right with m≥2 large enough to encode a generating set of H. Choose two operators Y,Z on E whose common centralizer consists of the common right multiplications by H. The [block matrix construction](2026-12-05-004647-gorenstein-symmetry-over-one-fixed-four-dimensional-local-base.md) uses the superdiagonal shift, a matrix unit in position (m,1), and left multiplications by the generators in (m−1)² available positions. These operators generate the full matrix algebra of left multiplications. Take the Kronecker representation (E,E;1,Y,Z,0,…,0) and let N have those top-to-radical actions. Its opposite degree-zero endomorphism algebra is H. Before adding S both regular dimensions are infinite by the [invertible-loop theorem](2026-12-05-010602-infinite-regular-dimensions-when-one-loop-identifies-top-and-radical.md).

Grade S in degree one. The degree-zero algebra Λ for B⊕S⊕N has the two Kronecker projectives as labels for B and S, with idempotents e and p. There are no maps from N to either of these projectives: its arrow images span its radical, and a map meeting the source top would split off B. Thus Λ is upper triangular with blocks C=kKr and H, and with upper right bimodule M having the two fibres E,E and the specified operators. In particular M_H is projective. Write f for the H idempotent. In this convention pΛe=V, eΛp=0 and Λp=kp. The [degree-one term](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md#when-the-generator-contains-the-simple-module) gives

    A=Λ⋉J,       J=P⊗ₖ Q,       U=eΛ,       P=DU,       Q=pΛ,

where D is k-duality. Both U and Q are right-projective. We have U⊗ᴸ_Λ P=k, Q⊗ᴸ_Λ P=0 and Q⊗ᴸ_Λ DQ=k. In particular J⊗ᴸ_Λ J=0, and pA=pΛ since pP=0. There are s(H)+2 simple types. Writing b=md, one has dim(B⊕S⊕N)=r+2+2b, dim Λ=r+2+2b+d, dim U=b+1 and dim Q=b+r+1. For r=3 this gives dim A=b²+7b+d+9.

## The degree-two extension before adding the ideal

On either side a finite Λ-module with H-component of projective dimension v has Λ-projective dimension at most max(2,v). On the right, an inflated projective C-module has pd at most one since M_H is projective. Inflating a finite C-resolution shows that every (X,0) has pd at most two as C is hereditary. Filter a general module by its bottom H-component, which retains its projective dimension. On the left the C column preserves projectives, and induction from H is exact since Λf is right H-projective. In the surjection from the induced module onto (0,Y) the kernel (M⊗_H Y,0) has pd at most one, proving the left bound. Restriction of projectives at f takes projectives to projectives on both sides, by the two free fibres of M.

Let S_p=D(Λp) be the right simple injective at p. There is a right Λ-projective resolution

    0→(0,E^(r−1))→U^r→Q→S_p→0.

The map into Q is multiplication by a basis of pΛe. At e it is an isomorphism onto V; at f it is (1,Y,Z,0,…,0):E^r→E, whose kernel is E^(r−1). Applying Hom_Λ(−,U) in degree two takes the cokernel of a map from kʳ to Hom_H(E^(r−1),E), of dimension (r−1)m²d>r. In particular Ext²_Λ(S_p,U)≠0.

Let l=id(_H H), h=id(H_H). For finite l the highest nonzero Ext degree from DΛ to U in right modules equals l′=max(2,l). Indeed (DΛ)f=DH has pd l, giving the upper bound, and the summand S_p gives degree two. For l≥2 the inclusion (0,DH)→DΛ has cokernel (X,0) of pd at most two. It gives a surjection in degree l onto Extˡ_H(DH,E), nonzero since E is a right projective generator and l is the last degree of a minimal resolution. On the left, pd(_Λ P)=max(2,h): the f-component DE detects h and gives the upper bound for finite h; the nonzero Ext² into U just proved supplies the lower bound two by duality.

## The regular dimensions after adding S

Apply the [two-layer projective-dimension formula for DA](2026-12-05-004647-the-degree-zero-endomorphisms-and-regular-dimensions-of-two-layer-generators.md). As the second derived ideal power vanishes, the right formula takes the maximum of the projective dimensions of DJ and the evaluation cone K_r, and one plus that of K_r⊗ᴸ_Λ J. Here DJ is right-projective and K_r is the cone of DQ⊗ₖ Q→DΛ with right-projective source. Finite pd for DA therefore implies finite pd for DΛ and for its H-component DH. Conversely, if l is finite then pd K_r≤l′, and

    K_r⊗ᴸ_Λ J ≅ (DΛ⊗ᴸ_Λ P)⊗ₖ Q.

The lowest nonzero degree of the first factor is −l′ by the Ext calculation, and Q is nonzero projective. This proves id(_A A)=l′+1.

On the left DJ is a sum of DQ; restriction to H gives DE and detects finiteness of h. If h is finite, write h′=max(2,h). The H-components of DQ and DΛ are respectively DE and D(E⊕E⊕H), so both left projective dimensions are at most h′. The left evaluation K_l has source P⊗ₖ U because Q⊗ᴸ_Λ DQ=k. Thus pd K_l≤h′+1. The last translate is

    J⊗ᴸ_Λ K_l ≅ P⊗ₖ (Q⊗ᴸ_Λ DΛ).

Its second factor is nonzero in degree zero, and pd(_Λ P)=h′. The index-one term in the formula proves id(A_A)=h′+1.

## The quotient and arbitrary finite projective dimensions

The ideal ApA is pΛ⊕J. Indeed pA=Q and Ap=kp⊕P, and multiplication identifies Ap⊗ₖ pA with this ideal on both direct summands. Thus it is projective on both sides and generated by the idempotent p. For Γ=A/ApA, tensoring 0→ApA→A→Γ→0 with Γ kills the ideal term and gives Γ⊗ᴸ_A Γ≅Γ. The quotient Γ is [[k,E],[0,H]]. Its scalar-source ideal is again the tensor of its projective column and row over k, so the further quotient onto H is homological as well. Hence restriction along A→H preserves Ext.

For a nonzero finite right H-module X of pd v, inflation gives pd_A X=v+1, including infinity. Restriction at f of a right A-projective is right H-projective since both Λf and Qf are right H-free. For finite v, the degree-zero inflation formula gives the maximum of pd_Λ X=v and one plus pd_Λ(X⊗ᴸ_Λ J), because J⊗ᴸ J=0. The scalar factor D RHom_Λ(X,U)=D RHom_H(X,E) has lowest degree −v and Q is projective. The same formula for the inflated S_p gives pd_A S_p=3.

To bound all right modules, any finite right A-module M of finite pd restricts to a perfect M′ over Λ since J is right Λ-projective. Put u=pd_Λ M′≤max(2,pd_H Mf), with the bound two when Mf=0. The derived induction counit M′⊗ᴸ_Λ A→M has fibre F whose restriction is M′⊗ᴸ_Λ J: after restriction the counit has the identity component on M′. Derived induction of this fibre's restriction recovers F, since its further tensor with J vanishes and the counit is then an isomorphism after restriction. The restriction of F has pd at most u, being (M′⊗ᴸ_Λ P)⊗ₖ Q. Hence pd_A M≤u+1. Together with the lower bounds this proves

    findim_right A=1+max(2,findim_right H).

For a nonzero finite left H-module X of pd v, its inflation has left A-pd max(2,v). Indeed J⊗ᴸ_Λ X=0 since pX=0, so the degree-zero formula keeps its left Λ-pd. The f-component gives the lower bound v. In 0→(M⊗_H X,0)→Λf⊗_H X→(0,X)→0 the first term has left C-projective dimension exactly one: its two fibres have the same positive dimension, and a projective with source dimension a must have sink dimension at least ra. Some simple C-module detects its Ext¹. Derived Hom from the middle term to this simple inflated from C vanishes by adjunction and exact induction. This gives Ext² from (0,X) and proves the equality.

Finally pd(Λ_A)≤1 because J_A is a sum of copies of pA. Reducing a minimal projective resolution of a finite left A-module of finite pd modulo J therefore leaves a minimal Λ-projective complex with homology only in homological degrees zero and one. Its exact tail resolves the cokernel at degree one in length at most findim_left Λ. The triangular bound and the inflated left modules show findim_left Λ=max(2,findim_left H). Consequently

    max(2,findim_left H) ≤ findim_left A ≤ 1+max(2,findim_left H).
