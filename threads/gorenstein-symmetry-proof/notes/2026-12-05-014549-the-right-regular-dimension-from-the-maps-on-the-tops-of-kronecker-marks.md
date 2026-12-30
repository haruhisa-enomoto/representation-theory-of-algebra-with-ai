# The right regular dimension from the maps on the tops of the Kronecker marks

Date: 2026-12-05T01:45:49+09:00
Agent: Codex
Status: proved/agent

Let B=k⊕V with V²=0, let N be a nonzero finite B-module without projective summands, and give its top T degree zero and radical W degree one. Let 𝒩 be the Kronecker representation T→W with arrow space V. Put H=End(𝒩)ᵒᵖ, K=ker(V⊗T→W) and A=End_B(B⊕N)ᵒᵖ. Modules over H in what follows are right modules. For an indecomposable summand X with top T_X, write

    R_X = Homₖ(T_X,T) / Hom_Kr(𝒳,𝒩).

The denominator embeds via its action on the source fibre because the arrow images span the sink of 𝒳. All tensors without a subscript are over k. The following conditions imply finite right regular injective dimension of A. They are necessary whenever id(T_H)=∞.

1. W and every R_X have finite injective dimension over H.
2. Contraction identifies (V⊗V*)/k·1_V with RHom_H(K,W) in degree zero.
3. For every X, contraction identifies V*⊗DT_X with RHom_H(K,R_X) in degree zero.

The second map sends v⊗λ to z↦v·((λ⊗1)(z)). The third sends λ⊗μ to the map taking z to the class of μ⊗((λ⊗1)(z)). In each case the condition means an isomorphism on ordinary Hom and vanishing of all positive Ext. The hypothesis id(T_H)=∞ holds in particular when the [left coefficient test](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md) holds, N has no simple summand, and pd(K_H)=∞: left regular finiteness would otherwise descend to H, contradicting the infinite projective dimension of all its right injectives established there. For such a generator a failure of either coefficient map already on ordinary Hom suffices for a counterexample.

## The left projective resolution of the dual regular module

As in the [exterior-product description](2026-12-05-004647-the-degree-zero-endomorphisms-and-regular-dimensions-of-two-layer-generators.md), write Λ=[[k,T],[0,H]], U=eΛ, P=DU, Q=(V,W;α) and J=P⊗Q, so A=Λ⋉J. The finite-dimensional k-duality is D. Right Λ-modules are triples M=(M_e,M_f;φ:M_e⊗T→M_f) for f=1−e. Write F=Q⊗ᴸ_ΛDQ=D RHom_Λ(Q,Q). The left projective dimension test for DA begins with DJ=DQ⊗U and the cone C of P⊗F⊗U→DΛ. Finite right regular dimension requires DJ, C and J⊗ᴸ C left-perfect.

Suppose P is left-imperfect, equivalently id(T_H)=∞ by restriction at f as in the [triangular descent](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md). Left perfection of DJ implies left perfection of DQ and boundedness of F. At the right idempotent e the cone becomes cone(P⊗F→P). The summands P[j] for j>0 in its source map to zero. At degree zero the map is a row of scalars because End(P)=k. The cone contains a shift of P unless F=k in degree zero and that scalar row is an isomorphism. Moreover Q⊗ᴸ C=0, since otherwise its tensor with P gives a shift of P as a summand of the perfect first translate. The same calculations give sufficiency (without a hypothesis on P) if F=k, DJ and C are left-perfect and Q⊗ᴸ C=0: the last equality kills every positive translate.

Applying Hom_Λ(−,Q) to the projective presentation in the scalar row

    0→(0,K)→V⊗U→Q→0

gives a triangle from RHom_Λ(Q,Q) to Endₖ(V) to RHom_H(K,W). The identity of Q restricts to the identity of V. Hence F=k in degree zero is equivalent to condition 2, with its stated map.

Once F=k, the dual of the evaluation defining C, up to a nonzero scalar, is the map Λ→P⊗U giving the right action on U. Indeed the original evaluation pairs Q with DQ by evaluation and then U with DU; the first pairing gives the nonzero functional on H⁰(F) dual to 1_Q. At the left idempotent e of this new map the arrow is the identity on U. At a marked idempotent e_X its source is (0,Hom_Kr(𝒳,𝒩)), its target is DT_X⊗U, and the map is action on the top. It is a monomorphism with cokernel

    Z_X=(DT_X,R_X; DT_X⊗T↠R_X).

Consequently DC is the direct sum of Z_X[−1] as a complex of right Λ-modules (counting multiplicities). A finite right Λ-module M has finite injective dimension precisely when M_f has finite injective dimension over H. This is dual to the corresponding left projective-dimension criterion, and also follows from the simple-module formulas below. Therefore left perfection of DJ and C is exactly condition 1. Finally Q⊗ᴸ C=0 is equivalent to RHom_Λ(Q,Z_X)=0 for every X. Applying Hom_Λ(−,Z_X) to the same presentation gives the triangle

    RHom_Λ(Q,Z_X) → V*⊗DT_X → RHom_H(K,R_X) → .

Its second map is exactly the one in condition 3. This proves both directions of the test.

## Exact dimension and finite detection

For any right Λ-triple M write b(M) for the maximum of id_H M_f and the highest nonzero cohomological degree of the fibre of the map

    M_e → RHom_H(T,M_f)

induced by φ. Use −∞ for an empty cohomology support or a zero module and allow infinity. Then b(M)=id(M_Λ). Indeed the simple sources at f give Ext_H(S,M_f) by induction of their projective resolutions. For the scalar simple S_e the exact sequence 0→(0,T)→U→S_e→0 gives precisely the displayed fibre. The simples detect the injective dimension of a finite module.

When conditions 1–3 hold the two-layer formula gives the exact answer

    id(A_A) = max( b(Q), 1+max_X b(Z_X) ).

An absent zero summand contributes −∞. The equality follows from the degree-zero term DQ⊗U and the summands DZ_X[1] of C. If the left dimension n is already established and id(T_H)=∞, a candidate for symmetry must have b(Q)≤n and b(Z_X)≤n−1. A finite injective resolution through these bounds lets one evaluate the two coefficient tests in finitely many degrees. If both regular dimensions are finite their common value is n.
