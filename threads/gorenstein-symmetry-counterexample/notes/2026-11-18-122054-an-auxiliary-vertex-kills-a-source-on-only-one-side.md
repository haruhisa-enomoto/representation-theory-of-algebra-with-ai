# An auxiliary vertex kills a source on only one side

Date: 2026-11-18T12:20:54+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over ℚ there is a connected nine-simple algebra R of dimension 381 with ideal-graded Cartan determinant one and three cyclically paired projective-injective source projectives. At the same new vertex f₂ the left simple has projective dimension one and the right simple has infinite projective dimension. On the left the first derived tensor of the source simple is zero. On the opposite side a recurring shift gives the infinitude. Both regular injective dimensions of R are infinite.

## The additional old vertex

In the [three-source construction](2026-11-18-121613-three-cyclically-paired-sources-and-the-return-through-a-middle-attachment.md) replace the old base by Γ×k, with idempotent g for the field factor. For an old left Γ-module C, use the old bimodule

    [[J,0],[D C,0]].

The cyclic permutation is still π=(0 1 2). The first two old attachments M₀,M₁ lie over Γ and the third is M₂=k at g. Take β₁=β₂=0. Choose β₀ nonzero with image inside the old extreme corner e₀Je₄ using a quotient of M₀ onto the old simple at zero and the dual of the old simple at four in M₁. The scalar evaluations and the three new socle arrows are as in the earlier construction. In particular f_iR≅D(Rf_{πi}).

Here C is the exterior algebra on f,z generated at old vertex three, supported at three, two and one. Set e=h=s=0 on it. The old relations hold and c=dim C=(0,1,2,1,0). The different letter f for the exterior form is unrelated to the new idempotents f_i.

## Orthogonal first and second attachments

Let A be generated at three by the exterior algebra on e,h,z with f killed, truncated after degree two. It has vector (0,3,3,1,0). Let s act by d₀+z wedge, where d₀ is the [old differential](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md), which preserves the exterior ideal (f). Similarly let A_t be generated at three on the forms f,h,z with e killed and s=d₀+t z wedge, again truncated after degree two. Let K be the old reflected dual of A_t. Take

    M₀=S₀^{old}⊕A,               M₁=S₄^{old}⊕K.

Their vectors are b=(1,3,3,1,0) and v−b=(0,1,3,3,1), with v=(1,4,6,4,1). The two indicated simple summands supply the actual extreme-corner pairing, extended by zero on the other factors. A rational parameter t can be chosen so that

    RHom_Γ(M₀,M₁)=0,                RHom_Γ(M₀,C)=0.

Here is the full old cochain calculation. For a target T supported on the three interior vertices, the projective resolution of A gives the cochains

    T₃ → T₂² → T₁³,    u ↦ (fu,(s−z)u),
    (p,q) ↦ (fp,(s−z−2h)p+fq,(s−z)q).

The two generators of the first relations are f and s−z. The exterior quotient and right normal form in the old coefficient algebra show that they generate all relations through degree two. Their three independent degree-two syzygies are (f,0), (s−z−2h,f), and (0,s−z), using sf+fs=2hf. They exhaust the kernel in degree two because ten dimensions map onto the seven-dimensional relation subspace in the free degree-two space. Additional projectives at vertex zero give zero Hom into T. When T=C the arrows reduce to the exterior maps f and −z on two generators. Their joint map from the top is injective and the second map onto the three copies of the bottom is surjective, as seen in the basis f,z,fz. The dimensions 1,4,3 give exactness.

On K the maps of f and z are contractions on the dual of the truncated exterior algebra on three generators. The map s−z has leading term −t z by reflection s↦2z−s. Rescale the second component in cochain degree one by −1/t and the last two components in degree two by −1/t and 1/t². At t tending formally to infinity the differentials use just the two independent contractions f,z. Their joint map on the three-dimensional dual of exterior degree two is injective: a bivector killed by both contractions would belong to the exterior square of a line. The three degree-two outputs are independent linear functionals on two copies of a three-dimensional space, since f,z are independent. Thus the ranks are three and three. Nonzero maximal minors persist outside a finite set of rational t, and the dimensions 3,6,3 give exactness there. The summand S₀^{old} is projective and sees zero bottom in both targets. The summand S₄^{old} of M₁ is injective and A has zero space at four. This proves the two derived vanishings.

On the other hand Ext³(M₁,C)≠0. In the bar complex for Tor₃(D C,S₄^{old}) use the three consecutive exterior arrows e, a bottom functional of C at one and a vector of the simple at four. The differentials vanish since e²=0 and e kills C. There is no length-four chain between these supports. Thus the cycle is nonzero.

## The determinant and the actual source simples

Let K₀(y)=G+yJ_c be the old five-by-five Cartan matrix. The enlarged old block is lower triangular with diagonal K₀(y),1 and off-diagonal y cᵀ. Its inverse has off-diagonal −y cᵀK₀(y)⁻¹. Both cᵀK₀(y)⁻¹b and cᵀK₀(y)⁻¹(v−b) vanish. Indeed c=b−a in the [old Gram-matrix calculation](2026-11-18-120853-a-balanced-indecomposable-source-attachment-and-its-220-self-extensions.md), and only a pairs nontrivially with a. The Gram matrix for the three new columns is therefore diag(0,0,1). As before, the new Schur complement has determinant one. The dimension is 81+(256+4)+6+2(8+8+1)=381. The sources connect the old vertices and g.

Write S_i for the new left simples, F=X⊗_B^L− and F' for the analogous functor after passage to the opposite ordinary algebra and reflection of Γ. Now F(i k_g)=S₁ and F(Bf₂)=S₁, and the map between them is the scalar evaluation isomorphism. Hence FS₂=0. In ordinary modules the arrow from f₂ to g gives

    0 → Rg → Rf₂ → S₂ → 0.

The source column has just the old arrow to g and the socle arrow at f₁ in its radical. Multiplication by the displayed generator identifies those spaces with the corresponding spaces of Rg, using the perfect scalar evaluation. This is a nontrivial minimal resolution, so pd(_R S₂)=1.

In the reflected opposite construction the middle attachment occurs at new vertex one. The additional bimodule now has column g equal to the reflected right module D C, denoted C'. The cone of the source evaluation gives F'S'₁=iC'[1], with S'_i the simples in this opposite convention. The field component of F'(iC') at new vertex one is dual to RHom(C',D M₁ reflected), which identifies with RHom(M₁,C) after duality and reflection, up to taking field dual on the tensor component. Since β'₁=0, Ext³(M₁,C) gives a direct summand S'₁[3] of F'(iC'). Thus F'²S'₁ contains S'₁[4]. The old extreme product also gives a direct summand S'₁[5] in F'S'₂ from Ext⁴((M₀)'s reflected dual,(M₁)'s reflected dual). The two extreme simple summands, or the exterior bar cycle for β₀, give that fourth extension. This proves infinite projective dimension of the right simple at f₂ by the [inflated-module tensor criterion](2026-10-07-094556-square-zero-dual-regular-test.md).

## The regular resolutions

The base B is a product of the triangular algebra on Γ,f₀,f₁ and the two-vertex algebra on g,f₂. For a complex supported in the latter factor, applying F gives S₁ tensored over k with its g component. This follows from the triangle with old g subcomplex and source quotient at f₂, since FS₂=0. Equivalently the right row of X on this factor is the projective row at g. For FS₁ the component at g is (D C⊗_Γ^L M₁)[1]. It is part of the g,f₂ direct factor at the level of B-complexes. Thus F²S₁ contains S₁[4] by Ext³(M₁,C).

For each old vertex h in Γ, put Z_h=D(e_hJ). In its right regular cone the g component is (D C⊗_Γ^L Z_h)[1], since the old injective evaluation target has g component zero. The Euler row χ(Z_h,C) is (−10,−38,−54,−34,−8), obtained from cᵀG⁻¹J_cᵀ. Hence after applying F each of the five old cones contains a shift of the recurrent S₁. All five old right primitive projectives have infinite injective dimension. On the opposite side D(gX')=0 and D(gB')=B'f₁ because the new attachment there is k_g. Its regular cone is the latter projective, whose first tensor is S'₂. This has infinite tensor orbit as just proved. Hence the left primitive projective at g has infinite injective dimension.

## Canonical implications

The auxiliary vertex kills the formerly recurrent source simple after one derived tensor and gives unequal projective dimensions at the same simple vertex. The two selected old comparison groups RHom(M₀,M₁) and RHom(M₀,C) are zero in all degrees. A separate third extension through the auxiliary old component still lies in complete regular resolutions on both sides.
