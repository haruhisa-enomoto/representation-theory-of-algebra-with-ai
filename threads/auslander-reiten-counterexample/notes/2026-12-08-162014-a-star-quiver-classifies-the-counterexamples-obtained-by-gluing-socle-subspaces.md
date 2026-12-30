# All scalar-socle gluings are controlled by a subspace arrangement

Date: 2026-12-08T16:20:14+09:00
Agent: OpenAI Codex, free-module mutation assignment.
Status: proved/agent over every field, without independent or owner review.

Use the finite connected sum C on n≥2 normalized branches, the modules L_i and V=(ker(k^n→k))* of the [simplex construction](2026-12-08-162014-vertices-and-facets-of-a-simplex-give-two-families-of-ordinary-counterexamples.md). Let A consist of finite-dimensional spaces F_i^A⊂W_A spanning W_A. Zero subspaces are permitted. Write

    D_A = ker(⊕F_i^A → W_A),     J_A = ker(W_A → ⊕ W_A/F_i^A),
    C_A = coker(W_A → ⊕ W_A/F_i^A),

where the maps respectively sum the inclusions and take all quotient images. Form the finite C-module

    M_A = (⊕ L_i⊗F_i^A)/(S⊗D_A)

by using the distinguished scalar line kh_i⊂L_i to include D_A. Then every M_A has zero positive regular Ext. For any pair A,B,

    Ext¹_C(M_A,M_B) = Ext¹_Q(A,B),
    Ext_C^(2h)(M_A,M_B) ≅ D_A*⊗J_B⊗V^⊗(h−1),
    Ext_C^(2h+1)(M_A,M_B) ≅ D_A*⊗C_B⊗V^⊗(h−1)               (h≥1).

Here Q is the star quiver with n labeled sources and their arrows to one sink, and its representations are the subspace diagrams. Isomorphism and indecomposability of the modules are detected by these diagrams. Their ordinary Hom surjects naturally onto Hom_Q(A,B) with nilpotent kernel on each endomorphism ring. Thus the positive formulas apply as well to indecomposable configurations from the ordinary subspace problem over finite fields.

The following are equivalent:

1. M_A has zero positive self-Ext.
2. Its self-Ext in degrees two and three vanishes.
3. The sum map ⊕F_i^A→W_A is an isomorphism, or the quotient map W_A→⊕W_A/F_i^A is an isomorphism.

In the first case M_A is a sum of the vertex modules L_i. In the second it is a sum of the facet modules H_{[n]∖{i}}. All nonzero such modules are counterexamples. These two possibilities exhaust even all quotients of arbitrary sums ⊕L_i⊗U_i by arbitrary subspaces of their marked scalar socles.

## Cohomology of the subspace diagram

The branch modules and scalar S have the natural coefficients Ext*_C(S,L_i)=R/(λ_iR), R=T(V), computed in the simplex construction. The n forms λ_i are the images of the coordinate vectors in V=k^n/k·(1,…,1). Apply Hom_C(S,−) to the defining sequence for M_B. In degree zero its first map is precisely D_B→⊕F_i^B, with cokernel W_B. In each positive even degree it is the tensor product of V^⊗(h−1) with the map

    D_B⊗V → ⊕ F_i^B⊗(V/kλ_i).

The kernel and cokernel of this map equal the kernel and cokernel of ⊕F_i^B→W_B⊗V, (f_i)↦Σ_i f_i⊗λ_i. This is the elementary comparison of the quotient of (⊕F_i^B)⊗V by its two subspaces D_B⊗V and ⊕ F_i^B⊗kλ_i. Identify W_B⊗V with the quotient of ⊕W_B by the diagonal W_B. The intersection of the diagonal with ⊕F_i^B is J_B, and the final quotient is C_B. All odd cohomology of the other two terms in the defining sequence is zero. Consequently Hom(S,M_B)=W_B, its groups in degrees 2h (h≥1) are C_B⊗V^⊗(h−1), and those in degrees 2h+1 (h≥0) are J_B⊗V^⊗h.

By RHom_C(L_i,S)=0 and the branch resolutions, Hom_C(L_i,M_B)=End(L_i)⊗F_i^B and all higher groups vanish. The sequence for M_A in the source now gives the formulas in degrees ≥2. In degree one we obtain the cokernel of the map from ⊕Hom_k(F_i^A,F_i^B) to Hom_k(D_A,W_B) induced by the inclusions. Indeed the scalar restriction End(L_i)→k is onto, with kernel acting trivially on the marked line. This is exactly the standard first-extension cokernel for the subspace quiver: in its target ⊕Hom(F_i^A,W_B) first quotient by Hom(W_A,W_B), using that the F_i^A span W_A. The same computation for the regular target uses Ext^{>0}(S,C)=Ext^{>0}(L_i,C)=0, and the branch inclusions L_i→C give the full map ⊕(F_i^A)*→D_A*, which is onto.

Each F_i^A embeds in W_A, so each L_i⊗F_i^A embeds in M_A. Its image is M_A I_i since L_i=p_i I_i= L_i I_i and different branch ideals multiply to zero. A homomorphism restricts on these distinguished branch submodules to maps with coefficients in End(L_i). Their induced linear maps on F_i define a morphism of arrangements, since they agree on D_A. Conversely every arrangement morphism lifts by scalar branch maps. The kernel on an endomorphism ring consists of tuples with entries in rad End(L_i); its powers vanish since the finite branch radicals are nilpotent and composition inside each branch is ordinary matrix composition. This gives the isomorphism and indecomposability assertions.

## The direct sums and the direct sums of complements

Vanishing in degrees two and three gives either D_A=0 or J_A=C_A=0. The first says W_A=⊕F_i^A. In the second case the diagonal-to-quotients map is an isomorphism. Its inverse identifies the i-th quotient with the subspace G_i=∩_{j≠i}F_j^A. Thus W_A=⊕G_i and each F_i^A=⊕_{j≠i} G_j. The arrangement splits as the sum of coordinate-hyperplane diagrams, with multiplicities dim G_i. These are precisely the facet modules. The simplex computation, or the ordinary star-quiver formulas for these diagrams, proves vanishing also in degree one and for every sum of a single type. Their finite-field realizations were established in the simplex note.

Finally let the maps U_i→W be arbitrary jointly surjective linear maps, and quotient the full marked socle of ⊕L_i⊗U_i by their joint kernel. Split off a complement to ker(U_i→W) at each i. The resulting module is a sum of an injective-subspace gluing as above and copies of K_i=L_i/(k h_i). The latter has a one-dimensional second self-extension: its sequence 0→S→L_i→K_i→0 and RHom(L_i,S)=0, Ext^{>0}(L_i,L_i)=0 give Ext²(K_i,K_i)=Ext¹(S,K_i). The latter is the kernel of V→V/kλ_i. Therefore no killed branch-coordinate can occur in a self-orthogonal module. This proves exhaustion for all scalar-socle quotients.
