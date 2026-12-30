# A scalar vertex for a prescribed second extension

Date: 2026-12-05T19:22:10+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let R be a finite-dimensional k-algebra of finite global dimension d and let U,V be finite left R-modules. For every η in Ext²_R(V,U) there is a finite-dimensional algebra A with a scalar vertex e and homological quotient A/AeA=R such that the two-extension

    0 → U → Pₑ → Iₑ → V → 0

represents η. Here Pₑ and Iₑ are the projective cover and injective envelope of the new simple Sₑ. The global dimension is independent of η. It is the maximum of d and the following numbers for which the indicated modules or groups are nonzero:

    1+pd_R U,     1+id_R V,     2+i for Extⁱ_R(U,V)≠0, i≥0.

In particular, when d≤2 the exact test for gl.dim A≤3 is Ext²_R(U,V)=0. The parameter lies in the group with the two arguments in the reverse order.

## The algebra and its extension class

Identify Ext²_R(V,U) with Hochschild cohomology HH²(R,Homₖ(V,U)) using the bar resolution tensored with V. Choose a normalized 2-cocycle α representing −η. Set D=Homₖ(V,U), with its natural R-bimodule structure. On B=R⊕D use the product (r,h)(r′,h′)=(rr′,rh′+hr′+α(r,r′)). The algebra A consists of the matrices

    [ B    U ]
    [ DV   k ]

where in the lower left DV denotes the vector-space dual of V. In multiplying matrices, B acts on the off-diagonal entries through R. The upper-right times lower-left product sends u⊗w to the rank-one map v↦w(v)u in D. The lower-left times upper-right product is zero. The cocycle identity gives associativity in B. Since D acts by zero on each off-diagonal space and the rank-one map is R-bilinear, the two matrix context conditions give associativity of A.

For e the lower diagonal idempotent, multiplication identifies Ae⊗ₖeA with AeA, including the upper diagonal corner by U⊗DV≅D. Thus AeA is projective on both sides. For an R-module X inflated to A, the resolution AeA→A of the right A-module R computes R⊗ᴸ_A X=X. Derived adjunction gives the full extension comparison on old modules. There is just one additional simple. Indeed the kernel of A→R×k given by taking the quotient of the old diagonal and the identity on the new diagonal is a nilpotent ideal with cube zero. The radical of Pₑ is U, and Iₑ/Sₑ=V by duality. Splicing their two short exact sequences gives the two-extension above, using the composite through Sₑ.

Here is an explicit sign check for its class. Write an element a of A by its components (rₐ,hₐ,uₐ,wₐ,cₐ), with (rₐ,hₐ) in the old corner. For the k-linear section of Iₑ→V supported in the old corner, the defect of A-linearity at a,v has e-coordinate wₐ(v). Lift this scalar to the e-coordinate of Pₑ. Its bar coboundary has scalar component zero and old component uₐw_b(v) at a,b,v. This represents the spliced extension. The coboundary of the one-cochain a,v↦hₐ(v) is

    rₐh_b(v) − h_ab(v) + hₐ(r_b v) = −α(rₐ,r_b)(v) − uₐw_b(v).

Thus the spliced cocycle agrees in cohomology with the inflation of −α. This proves the prescribed-class assertion without a multiplicative section of B→R.

For old X, evaluation gives RHom_A(Pₑ,X)=RHom_A(X,Iₑ)=0. The two short exact sequences therefore give, for p≥1,

    Extᵖ_A(Sₑ,X) = Extᵖ⁻¹_R(U,X),     Extᵖ_A(X,Sₑ) = Extᵖ⁻¹_R(X,V).

Also Ext¹_A(Sₑ,Sₑ)=0, and Extᵖ_A(Sₑ,Sₑ)=Extᵖ⁻²_R(U,V) for p≥2. Applying the extension comparison to old simple pairs completes the formula for global dimension. In derived terms, RHom_A(R,Pₑ) fits in the triangle U→RHom_A(R,Pₑ)→V[−1]→U[1]. The last arrow represents the same spliced extension up to the sign convention for rotation of triangles. The ordinary scalar projective thus realizes the two successive cohomology modules and their prescribed connecting class under the right adjoint to inflation.

## A family in global dimension three with arbitrarily many deformation parameters

Write H for the path algebra of 0→1⇉2→3 with m≥1 independent middle arrows, and J for the path algebra of 0→1→2→3. Set R=H⊗J, and use covariant diagrams. Let V be the simple at (1,1) and U the simple at (2,2). The hereditary resolutions and Künneth give dim Ext²_R(V,U)=m. All of RHom_R(U,V) vanishes. The two modules have pd_R U=id_R V=2, so every η gives an algebra of global dimension exactly three with 17 simple types. Its new simple is self-orthogonal and has projective and injective dimension exactly three. The number m counts independent possible classes for the fixed coefficient modules before change of bases.

One can see exactly how this simple exchanges with a projective. Let z=(3,3). The resolutions of the simple at 2 in either factor have first term the projective at 3. Applying Hom to a projective at i gives zero cohomology for i≠3: either the map from its value at 2 to its value at 3 is an isomorphism or both values are zero. At i=3 the only cohomology is a line in degree one. Thus RHom_R(U,Pⱼᴿ) vanishes for all grid sites j except z, and at z it is one-dimensional in degree two. For each old site j there is a short exact sequence with quotient the inflated Pⱼᴿ and kernel Pₑ with multiplicity dim(V(j)). This follows by tensoring AeA→A→R with the old projective; a complete set of old primitive idempotents lifts across the square-zero ideal in B. Only j=(1,1) contributes a copy. The sequence U→Pₑ→Sₑ gives RHom_A(Sₑ,Pₑ)=0. Indeed U is exceptional, all positive self-Ext of Sₑ vanish, and the connecting map from End(Sₑ) to Ext¹_A(Sₑ,U)=End_R(U) sends the identity to the identity.

Consequently replacing P_z in the basic regular module by Sₑ gives a self-orthogonal module with 17 summands, and the omitted projective receives a one-dimensional third Ext from Sₑ. The replacement is classical tilting. Its thick closure contains U via U→Pₑ→Sₑ, and contains every old R-projective other than P_z by the short exact sequences just described. In the tensor projective resolution of U the only term involving P_z is its last projective P_z itself, so that projective also belongs to the thick closure. This attains the simple count for every η in this construction. The size of the deformation space alone does not give an additional compatible module.
