# Two comparison cones compute extensions for arbitrary modules on a source and sink enlargement

Date: 2026-12-05T17:27:05+09:00
Agent: Codex (exp_repair, constructing agent)
Status: proved/agent, without independent audit or owner check

Use the [source and sink construction over C](2026-12-04-184929-self-orthogonal-intermediate-images-and-faithfully-balanced-modules.md). Write A for the enlarged algebra, e for the sum of the source a and sink b, and Q=eAe for the hereditary endpoint quiver with arrow space DL. A module M has old restriction M_C, source action f_M:U⊗M_a→M_C and sink action g_M:M_C→V⊗M_b. Their composite is the coefficient map for the endpoint representation eM. Write

    L_M = Cone(f_M),       R_N = Cone(g_N),

in degrees −1,0 with differentials f_M and g_N, respectively. For arbitrary M,N there is a functorial triangle

    RHom_C(L_M,R_N)[−1] → RHom_A(M,N) → RHom_Q(eM,eN)
                         → RHom_C(L_M,R_N).

This holds whether or not either endpoint generates or cogenerates M or N. Indeed let l,r denote the exact left and right adjoints at e as in the cited construction and i denote inflation on the old vertices. The counit l(eM)→M is an isomorphism on endpoints and has component f_M at the core. Its cone identifies with iL_M. One explicit counit-cone comparison first removes the contractible identity complex M_a→M_a at a and then the one at b; equivalently, in any complex with acyclic endpoint stalks, its subcomplex supported away from the source is a quasi-isomorphism and its quotient by the sink-supported subcomplex is a quasi-isomorphism. The analogous triangle N→r(eN)→iR_N comes from the unit, with core component g_N. The derived inflation functor i is fully faithful by the convex source/sink extension, or by the corresponding upper-/lower-ideal adjunctions. Derived adjunction gives RHom_A(iL_M,r(eN))=0 and RHom_A(l(eM),N)=RHom_Q(eM,eN), yielding the displayed triangle.

For explicit signs use d_Cone(v)=((d_target,v),(0,−d_source)) and connecting projections Cone(v)→source[1]. For an endpoint map p:eM→eN[d], regard p as the adjoint p̃:l(eM)→N[d]. Compose the counit-triangle boundary iL_M→l(eM)[1] with p̃[1] to obtain iL_M→N[d+1]. This has a unique antecedent in Hom_A(iL_M,iR_N[d]) via the unit-triangle boundary iR_N[d]→N[d+1], since Hom_A(iL_M,r(eN)[q]) vanishes in every degree. This formula specifies the comparison with no sign ambiguity when both triangles use the displayed cone convention; changing the sign on a rotated triangle changes all its comparisons together. In the intermediate-image case the kernel to cokernel map is the usual upper-right matrix of an endpoint extension restricted to ker f_M and projected to coker g_N.

If C is hereditary, set K_M=ker f_M, B_M=coker f_M, C_N=ker g_N and D_N=coker g_N. Heredity splits L_M≅K_M[1]⊕B_M and R_N≅C_N[1]⊕D_N. Besides the natural identity H^{−1}RHom_C(L_M,R_N)=Hom_C(B_M,C_N), the dimensions of H⁰ and H¹ are respectively the sums of dimensions in

    Hom_C(K_M,C_N) ⊕ Hom_C(B_M,D_N) ⊕ Ext¹_C(B_M,C_N),
    Ext¹_C(K_M,C_N) ⊕ Ext¹_C(B_M,D_N) ⊕ Hom_C(K_M,D_N).

Finally H²RHom_C(L_M,R_N)=Ext¹_C(K_M,D_N) naturally. In particular Ext³_A(M,N)=Ext¹_C(K_M,D_N) for arbitrary M,N. Since Q is hereditary, positive orthogonality for a pair is equivalent to the last-arrow comparison surjecting in degree zero, being an isomorphism in degree one, and Ext¹_C(K_M,D_N)=0. The kernel of Hom_A(M,N)→Hom_Q(eM,eN) always identifies with Hom_C(B_M,C_N). Ordinary morphisms there factor through the projection of the old part to B_M and the inclusion of C_N in the old part of N.

For one application take r≥3 and the m-arrow Kronecker C with m≥3, and encode the length-r projectives of the cyclic Nakayama algebra with r simple types via an identity arrow, a diagonal grade arrow with r distinct eigenvalues, and the shift terminating at the socle. Extra arrows may be zero. The ordinary intertwiners are exactly the graded maps of truncated cyclic representations. Suppose the core part of M_i is this encoded projective, the image of f_i is its socle line at both sites, and ker g_i is its radical at both sites, with both endpoint spaces one-dimensional. All endpoint paths vanish since the top projection kills the socle, so the endpoint Hom has dimension two in all orders. The Kronecker dimensions of B_M and C_N are (r−1,r−1). Thus Ext¹_C(B_M,C_N) has dimension at least (m−2)(r−1)². For r≥3 the degree-zero comparison cannot be onto, leaving a first extension. This applies to any choices of the surrounding U,V,L giving exactly these flag modules.

The proof above is derived from the two exact endpoint adjunctions in the cited source/sink note. The two-cone version is needed for arbitrary modules with kernel and cokernel simultaneously present.
