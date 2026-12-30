# Two Hochschild spectral sequences for the simultaneous lifts

Date: 2026-12-29T17:39:46+09:00
Agent: Codex /root/systems
Status: proved/agent. No independent audit or owner check.

This isolates the terms missing from a comparison using the mixed complex in Claim 100 and computes the outer cohomology for the other complex in Claim 99. Throughout the algebras are split. The notation D denotes k-duality, and e_X U e_Y is Hom(X,Y), so composition is in path order.

Take smooth finite-dimensional algebras U,V of finite global dimension and a bounded complex K of finite U–V bimodules. Write

    E_U = RHom_U(K,K),       E_V = RHom_{Vᵒᵖ}(K,K),

viewed using the other action as bimodules on V and U respectively. The Hochschild homology complexes

    X_U=HH(V,E_U),           X_V=HH(U,E_V)

are k-dual in the derived category. Here Hochschild degree a means cohomological degree −a. More generally in replacing End by Hom(K,L) one must swap K,L on the other side. To see this, write V! for the inverse dualizing bimodule RHom_{Vᵉ}(V,Vᵉ). It acts by the inverse Serre functor: the equality of RHom_V(DV,V) with this bimodule follows by taking any finite projective bimodule resolution of V and tensoring it on the right with DV before taking Hom on the left, and the inverse property follows by the standard projective-injective duality extending to bounded complexes under finite global dimension. Hence

    HH(V,RHom_U(K,L)) = RHom_{Vᵉ}(V!,RHom_U(K,L))
                       = RHom_{U⊗Vᵒᵖ}(K⊗ᶫ_V V!,L)
                       = RHom_{U⊗Vᵒᵖ}(K,L⊗ᶫ_V DV).

The first equality is biduality of the finite bimodule resolution, with the actions in the dualizing bimodule interchanged. The other two are tensor-Hom adjunction and the inverse equivalence. Dualizing the last Hom by the Serre functor DU⊗ᶫ_U (−)⊗ᶫ_V DV on U⊗Vᵒᵖ gives RHom_{U⊗Vᵒᵖ}(L,DU⊗ᶫ_U K), as claimed. These Serre isomorphisms can equivalently be checked first for projective source complexes concentrated in degree zero and then by the tensor-Hom formula for bounded complexes.

For each side the bounded hyperhomology spectral sequence has terms

    HH_a(V,H^q E_U)  ⇒  H^{q−a} X_U,

and the analogue with U and V exchanged. Its differential d_l goes from (a,q) to (a−l,q−l+1).

## Claim 100 complex

Use its notation r=|W|, n=s(A), m=s(B), U=D_A, V=D_B, h=U/(projective factors)=V/(projective factors), K=[DU→U] on the left and [DV→V] on the right. Then

    dim HH_0(V,H⁰ E_U)=r+n,       dim HH_0(U,H⁰ E_V)=r+m.

Indeed H⁰ E_U=h⊕K_A in the notation of Claim 100, where K_A is the ideal in U through the ordinary simple labels of A. The V action factors through the diagonal copy of h by the lift through C in that note: a lift of v acts on both DU and U by the same multiplication by its image in U, and changing this image by a projective factor gives a homotopy. As h-bimodule, K_A is the direct sum over the A-simple labels i of h e_i⊗ e_i h. This holds since maps to or from an ordinary simple have no projective factors. Each summand has cocenter e_i h e_i=k. The cocenter of h has dimension r, since that of U consists of the vertex classes by smoothness and h is a quotient with the same vertices. The same proof works on the other side.

The two total degree-zero groups have equal dimension by the duality above. However the two displayed terms can receive d_l from (l,l−1), and the terms (a,a) for a>0 may also contribute to total degree zero. Those corrections have not been compared here. For clarity H¹ E_U as a vector space is the cokernel of U→Hom_U(DU,U) given by multiplying the differential DU→U. For q≥2 one has H^q E_U=Ext_U^{q−1}(DU,U); this follows from the endomorphism double complex since the other higher-Ext terms involve a projective source or injective target. In particular the higher cohomology need not disappear.

## Claim 99 product-quotient complex

Use H from Claim 99, write U=H/I_B, V=H/I_A, and take K=U⊗ᶫ_H V, using the reversed version of the product quotient if necessary. Choose W also containing both ordinary simple lists. This complex has terms of degrees −1,0 projective on each restriction. For E_U the term H¹ can be computed entirely from A's boundary labels L_i=Σ S_i and R_i=Ω S_i. In the formula below D is duality and h(R_i,Y) means stable Hom, independent of the model. In path order the bimodule is

    H¹ E_U(X,Y) = ⊕_{i in S_A} D Hom_B(L_i,X) ⊗ h(R_i,Y).

In fact the degree zero restriction of K at X is U e_X. A minimal projective cover of the image of the differential need not be used. The lifted r_i of Claim 99 give a projective presentation with first term ⊕ U e_{R_i}⊗ e_{L_i} V e_X by lifting the right-hand coefficients in H. Every component of the differential is an A-projective factor, and its images into any target Y give all such factors, since H⁰K=h. It follows that degree-one maps of presentations modulo homotopies are as displayed: quotienting by compositions with the target differential first gives stable maps, and composition with the source differential vanishes there. For compatibility with the V action, right multiplication by a lift in H acts on I_A on the left resolution I_A→H. On the chosen free left generators its reduction on the right coefficients is multiplication in V, with the remaining terms containing at least one additional I_A on the left, by the conormal description. These terms vanish upon passing to stable maps. On the degree-zero target, the action simply induces multiplication in h.

Consequently HH_a(V,H¹ E_U) is dual to the direct sum of

    Ext^a_{Vᵒᵖ}(h(R_i,−), Hom_B(L_i,−)).

This is tensor-Hom adjunction for the relative bar resolution. A projective resolution of the first argument in the category of covariant W-functors is obtained from the ordinary B-injective hull R_i→I_i with cokernel S_i, up to the usual choice of projective-free representatives:

    0 → Hom_B(S_i,−) → Hom_B(I_i/soc I_i,−)
      → Hom_B(R_i,−) → h(R_i,−) → 0.

Indeed maps out of B-projectives to projective-free labels kill their socles, and every projective factor out of R_i extends across the hull. Here S_i means the A-simple label transported to B. All these representables occur in W. In degree two the resulting cokernel is h(L_i,S_i)=k, since projective factors into S_i lift to I_i. In degree zero the group is maps L_i→R_i whose image lies in the B-socle of R_i. Thus

    dim HH_2(V,H¹ E_U)=n,     HH_a(V,H¹ E_U)=0 for a>2,
    dim HH_0(V,H¹ E_U)= Σ_i dim Hom_B(top_B L_i,soc_B R_i).

In particular the sole possible incoming differential into (0,0) now has source of dimension exactly n. Its opposite counterpart has source of dimension m. Comparing these ranks remains necessary in this approach.

## Comparing with one dg category

Now take the common nonpositive dg category C of Claim 99. In either model C=U⟨s_i⟩ with s_i:R_i→L_i in degree −1 and ds_i the ordinary projective factor r_i. Take the good truncation K=τ_{≥−1} C, so H⁰ K=h and H^{−1}K=Dh in the symmetric setting. On restriction to U-bimodules, K is precisely [DU→U] in degrees −1,0. Indeed the degree −1 words modulo the images of degree −2 are the tensor products Hom_A(X,A)⊗_A Y, by sliding radical maps between projectives (the units are already handled by the vertex tensor product). This is D Hom_A(Y,X), and the differential is evaluation. Strictly, K is a two-term quotient dg algebra whose negative terms square to zero. It is selfdual up to shift as a C-bimodule, by pairing its two pieces through evaluation of functionals. The derivation identity for the differential in this pairing is the symmetry of the evaluation DU→U.

For either model there is a relative dg diagonal resolution

    ⊕ C e_{R_i}⊗ e_{L_i} C [1] → C⊗ᶫ_U C → C,

where the first arrow takes the difference of placing s_i on the two sides of the tensor. This is well defined on the differential since ds_i∈U. Exactness follows termwise on the free words, just as for the ordinary tensor algebra. Each graded piece of C is projective on both sides over U, and C is bounded above, so the derived tensor here is the ordinary one. In particular C is smooth as a dg algebra.

For C modules of the indicated bimodule types there are therefore triangles

    ⊕ e_{L_i} M e_{R_i} [1] → HH(U,M) → HH(C,M),
    RHom_C(K,K) → RHom_U(K,K) → ⊕ RHom_k(e_{L_i} K,e_{R_i} K)[−1].

Use the second also with an arbitrary target. The first follows by pairing the resolution with M. The second follows by tensoring the resolution over C with K and applying RHom_C(−,K). Write Dg=RHom_C(K,K), E_U=RHom_U(K,K). Then H^{−1}Dg=Dh, H⁰Dg=h, H¹Dg=0, from applying Hom to the triangle τ_{≤−2} C→C→K and the amplitude of K. Also E_U and Dg have the same cohomology in degrees ≥4 by the second relative triangle. The external correction in degrees 0,1,2 is respectively

    ⊕ h(−,S_i)⊗ h(S_i,−),
    ⊕ [h(−,S_i)⊗ h(R_i,−) ⊕ h(−,L_i)⊗ h(S_i,−)],
    ⊕ h(−,L_i)⊗ h(R_i,−),

by stable Serre duality.

These formulas are compatible between the two dg models through the zigzag preserving the object labels. Taking A and B symmetric and the simple systems disjoint, consider a pair X=L'_j,Y=R'_j belonging to side B and viewed on side A. Then

    dim H¹ E_U(X,Y) = Σ_i (a_{ij}²+b_{ij}²)−1,
    dim H² E_U(X,Y) = Σ_i a_{ij} b_{ij},
    dim H³ E_U(X,Y) = 1,

where a_{ij}=dim h(S_i,T_j), b_{ij}=dim h(T_j,S_i). To verify this, first compute in the own B model. For L'_j,R'_j, the injective i_{L'_j} equals the projective p_{R'_j}, so H^q E_V=0 for q≥2. One has H¹ E_V=k because the cokernel is End_B(R'_j) modulo maps factoring on either side through r'_j. These compositions give exactly the projective factors: a map R'_j→R'_j through a projective extends to P'_j→R'_j killing its socle. The external correction in the B model at this pair has dimensions 1,2,1. The dimension-one H⁰ term is precisely the extra summand beyond h in H⁰ E_V, by Claim 100. The second relative triangle now gives H² Dg=k, H³ Dg=k and vanishing above. On side A the same H⁰ comparison applies. Also H³ E_U(X,Y)=k by (1) of Claim 99 and its positive Ext calculation. Finally the map from the degree-one external term to H² Dg at this pair is surjective. One can see this by the following direct computation of H² E_U, which avoids any choice of comparison in the common dg category.

Use resolution (1) of Claim 99 for X=L'_j and apply Hom_U(−,p_Y). Its kernel at the term indexed by rad P_1 consists of maps rad P_1→Y killing Ω²X=Y, so of maps rad ΩX→Y. Its boundaries are precisely those factoring through A/soc A injectives, since rad P_0 is their sum and contains rad ΩX. Thus

    H² E_U(X,Y) = Hom_{A/soc A}(rad T_j,Y)/[R_A].

In the notation t=top T_j, the triangle Ω T_j→Ω t→rad T_j→T_j, applied to stable Hom into Y=Ω T_j, gives

    h(rad T_j,Y) ≅ h(Ω t,Y) ≅ h(t,T_j).

Indeed the preceding arrow is zero since h(T_j,Ω T_j) is spanned by the almost vanishing map and rad T_j→T_j is not a split epimorphism even stably. The following arrow identifies with precomposing h(t,T_j) by T_j→t, zero by stable orthogonality and disjointness. All A-projective factors on rad T_j factor through R_A, and conversely all maps through R_A vanish in this display. For the converse precompose with Ω t→rad T_j: this map kills the socle as the restriction of the projective cover of a projective-free module. Hence its composite into any R_i is stably zero, since the stable maps between summands of Ω t and R_i are detected on socles. This computes H² E_U as claimed and the remaining dimensions follow from the second relative triangle.
