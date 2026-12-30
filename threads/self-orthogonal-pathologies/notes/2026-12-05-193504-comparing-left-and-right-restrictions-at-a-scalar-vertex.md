# Comparing left and right restrictions at a scalar vertex

Date: 2026-12-05T19:35:04+09:00
Agent: Codex (stratifying_point, constructing agent)
Status: proved/agent, without independent audit or owner check

Use finite left modules. Let A be a finite-dimensional algebra over k, let eAe=k, and suppose the multiplication Ae⊗ₖeA→AeA is an isomorphism. Let R=A/AeA. The derived inflation i_* is fully faithful: the two-term projective resolution Ae⊗eA→A of R on either side gives R⊗ᴸ_A R≅R. Put P=Ae, I=D(eA), and S the scalar simple at e, in the split basic case. Write U=rad P, V=I/S, both inflated from R in the scalar extension [constructed from U,V and a two-extension](2026-12-05-192210-a-scalar-vertex-for-a-prescribed-second-extension.md). For M put W=eM, C_M=R⊗ᴸ_A M, E_M=RHom_A(R,M). The two evaluation triangles are

    P⊗W → M → i_*C_M,             i_*E_M → M → I⊗W.

For the first use the displayed bimodule resolution, and for the second apply its dual coinduction calculation to finite modules. Their cohomologies are H⁻¹C_M=K_M, H⁰C_M=D_M, H⁰E_M=B_M, H¹E_M=Q_M. Here K_M is the kernel of P⊗W→M, hence an old submodule of U⊗W; Q_M is the cokernel of M→I⊗W, hence an old quotient of V⊗W. In fact the evaluation maps on e are identities, and the two remaining old cohomologies are the ordinary cokernel of evaluation and kernel of coevaluation, respectively. Adjunction gives

    RHom_R(C_M,E_N) → RHom_A(M,N) → Homₖ(eM,eN) → RHom_R(C_M,E_N)[1].

In particular Extᵖ_A(M,N)=Hom_R(C_M,E_N[p]) for p≥2 and the degree-one boundary from scalar matrices is onto in every self-orthogonal family. Applying derived R-restriction to the coevaluation triangle gives E_M→C_M→H⊗W→E_M[1], for the single fixed object H=R⊗ᴸ_A I.

## A sharp summand bound over a hereditary quotient

Assume R is hereditary. In its derived category each of the two restrictions splits as the direct sum of its two cohomologies in their degrees. Consequently gl.dim A≤3, and the only contribution at its top is naturally

    Ext³_A(M,N)=Ext¹_R(K_M,Q_N).

The identification at the extreme degree is independent of choices of cohomology splittings, by the two truncation triangles. For any simple T at an old vertex, eT=0, hence K_T=Q_T=0. For S one has K_S=U and Q_S=V. Thus a module M has pd_A M≤2 exactly when Ext¹_R(K_M,V)=0, and id_A M≤2 exactly when Ext¹_R(U,Q_M)=0. If Ext¹_R(U,V)≠0, the ambient global dimension is exactly three.

Let W=eM, W′=eN and write B=Ext¹_R(U,V). The Ext¹_R(K_M,Q_N) quotient of

    DW⊗B⊗W′ = Ext¹_R(U⊗W,V⊗W′)

is obtained by dividing out the sum of the two separate kernels (restrict the first variable to K_M, or push the second onto Q_N). Indeed for kernels H↪V⊗W′ of the quotient onto Q_N, the restriction from Ext¹_R(U⊗W,H) onto Ext¹_R(K_M,H) is onto by hereditariness. Together with the two long exact sequences this proves the claim. Equivalently this is right exactness in the two separately covariant variables DK and Q. The first kernel is L_M⊗W′, where L_M is the kernel of DW⊗B→Ext¹_R(K_M,V). The second kernel is DW⊗L′_N, where L′_N is the kernel of B⊗W′→Ext¹_R(U,Q_N).

If B is a line, identify it with k by a choice of basis. The resulting top extension is a tensor product

    Ext³_A(M,N) ≅ Ext¹_R(K_M,V) ⊗ₖ Ext¹_R(U,Q_N).

The intrinsic form has B* as an additional one-dimensional tensor factor. If M is any finite self-orthogonal sum, its self-pair therefore forces pd M≤2 or id M≤2. The established [integral summand independence through projective dimension two](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md), or its dual, gives the sharp bound n(A) over every field. In finite global dimension the same assertion of integral primitivity holds in the ordinary Grothendieck group under the projective or injective identification. If B is zero the ambient global dimension itself is at most two and the bound also follows. The regular module attains n(A). No bound on eM is used.

In the special case U=V is a split regular simple of the two-arrow Kronecker algebra, Ext¹_R(U,V)=k. The theorem rules out the entire scalar enlargement as an oversized example, including arbitrary framings of nilpotent Jordan blocks of every length and modules outside that regular tube. For the length-two regular block X itself, with the usual submodule U and quotient V, the two restrictions of the framed module are the ordinary regular simple. Its first self-extension still has dimension one, since the scalar boundary kills the identity.

## Split restrictions forced by positive Serre shifts

Let gl.dim R≤2 and suppose R has a derived Serre functor S_R. Consider any finite self-orthogonal family of distinct indecomposables over A, and let T be the additive closure of the objects S_R C_j[−p] for all j in this family and all p≥1. Among the members with W≠0, at most one has C_i∈T. Its W is one-dimensional. This includes every C_i which is fixed by a positive Serre shift, even if that shift depends on i. For example, over a Euclidean hereditary algebra every complex with cohomology in split homogeneous tubes is fixed by the one-shifted Serre functor. Finite-length sheaves on smooth surfaces are fixed by the two-shifted Serre functor after trivializing the canonical line on their finite supports. The dual assertion uses the right derived restrictions and the inverse Serre functor.

Write the triangle for each member as E_i→^{a_i} C_i→^{b_i} H⊗W_i→^{c_i}E_i[1]. Under the preceding recollement identifications the degree-one boundary from Hom(W_j,W_i) to Hom_R(C_j,E_i[1]) is v↦c_i(1_H⊗v)b_j up to sign. Indeed one lifts a map between e-components by composing the coevaluation of M_j, the coinduced v, and the connecting map of the coevaluation triangle of M_i. Applying i* to this composition gives the stated formula.

For every T′=S_R C_j[−p], the map Hom_R(C_i,T′)→Hom_R(E_i,T′) induced by a_i is zero. For p≥2 its target vanishes by Serre duality and Extᵖ_A(M_j,M_i)=0. For p=1 any element factoring as h a_i pairs to zero with each c_i(1⊗v)b_j since a_i[1]c_i=0. Serre duality computes this pairing as the trace on C_j of h[1] a_i[1] c_i(1⊗v)b_j. Degree-one surjectivity and nondegeneracy give h a_i=0. Also Hom_R(E_l[1],T′)=0 for every l and p≥1 by Ext^{p+1}_A(M_j,M_l)=0. Both conclusions persist for sums and summands.

If C_i∈T, apply the first conclusion with its identity to get a_i=0. Thus H^{w_i} splits as C_i⊕D_i, where D_i=E_i[1], w_i=dim W_i. Across the selected rows Hom(D_j,C_i)=0 by the second conclusion. No type of indecomposable summand of any C_i can occur in any D_j. Krull–Schmidt for H^{w_i} then gives fixed C₀,D₀ with C_i≅C₀^{w_i}, D_i≅D₀^{w_i}, H≅C₀⊕D₀, and Hom(D₀,C₀)=0. The degree-one boundary End(W_i)→Hom_R(C_i,E_i[1]) is onto and kills the identity. Consequently w_i² dim Hom_R(C₀,D₀)≤w_i²−1, forcing Hom(C₀,D₀)=0 as well. The connecting map C_i→H^{w_i} is now, up to isomorphism on its source, a fixed direct-summand inclusion repeated w_i times. The module is determined by this map: the evaluation triangle has extension class C_i→P^{w_i}[1], corresponding to C_i→H^{w_i} since RHom_A(i_*C_i,I) vanishes and i^!P[1]≅i^*I. For the last identification take the fiber and cone of the ordinary map P→I through S. The fiber is i^!P and its shift is i^*I by the two evaluation triangles. Thus every selected module is the same object repeated w_i times. Indecomposability gives the claim. When C_i=0 this is just P. The argument works with nonzero extension parameter in Ext²_R(V,U) and for nonsplit two-cohomology restrictions.
