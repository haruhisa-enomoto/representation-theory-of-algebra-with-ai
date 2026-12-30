# Split lifts of a passing marked comparison and the two old columns of the polynomial fork

Date: 2026-12-08T15:42:30+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent; no independent or owner check.

Let E be a finite-dimensional symmetric algebra with a fixed symmetrizing form, and let E→Z be a quotient with stratifying kernel. Let τ:DZ→Z be the composite DZ→DE≅E→Z. For a homomorphism f:A→Z write K_A=cone(f) and M_A=cone(DK_A→DZ→Z→K_A), where the middle arrow is τ. This is the comparison complex for the pullback E×_Z A. Write N=cone(τ) and L_A=cone(A→Z→N). The resulting triangle is DA→M_A→L_A→DA[1]. See [the pullback comparison](2026-12-08-121738-the-trace-map-and-regular-duals-in-a-pullback-from-a-symmetric-algebra.md).

Fix R→Z and a split square-zero extension U=R⋉I with U→Z through the projection to R. Let H be a left Z-module, with the induced R- and U-actions. Suppose RHom_R(H,M_R)=0.

If RHom_U(H,M_U)=0, necessarily RHom_R(H,I)=0. Inflate an R-extension of H by I along U→R and push out by I→U. Restriction along R↪U and projection U→I retrieve the original class, while the composite I→U→Z kills it. The comparison is injective in every degree, including degree zero. The same argument uses shifts for complexes.

There is a second necessary condition, even without a projective-dimension assumption on H. Put V=I⊗ᴸ_R H, regarded as an inflated U-complex. Then RHom_R(V,I)=0. Indeed, the natural restriction and projection RHom_U(H,L_U)→RHom_R(H,L_R) is an isomorphism since both sides identify with DH[1] via the comparison triangles and restriction of coinduction induces the identity. On R-restriction L_U=L_R⊕I[1]. The preceding paragraph shows that the projection is already an isomorphism on RHom_R(H,−). Apply RHom_U(−,L_U) to the natural triangle V→U⊗ᴸ_RH→H→V[1]: the restriction map on the two latter terms is an isomorphism by induction–restriction adjunction, hence RHom_U(V,L_U)=0. Inflation and the inclusion I[1]→L_U induce a retract injection of RHom_R(V,I[1]) into this complex, since the inclusion splits after restricting to R.

If H is R-perfect, V belongs to thick_R(I). In that category RHom_R(V,I)=0 forces V=0. The same conclusion holds without perfectness when I is a finite direct sum of bimodules B⊗ₖDT: each summand of V is a tensor product of B with a complex of vector spaces and splits into shifts of B, each a direct summand of I as a left module up to multiplicity.

Thus for either of these hypotheses, passing after lifting is equivalent to the two equations

    RHom_R(H,I)=0,             I⊗ᴸ_RH=0.

For sufficiency the second equation identifies U⊗ᴸ_RH with H. Over R the comparison splits as M_R⊕I[1]⊕DI, and RHom_R(H,DI)=D(I⊗ᴸ_RH). In particular an initially perfect H remains perfect over U, with D RHom_U(H,U) the inflated D RHom_R(H,R). The proof gives an obstruction to returning the regular dual of a fixed nonsplit mark by a split thickening.

## Restriction in an upper triangular enlargement of the polynomial fork

Let U=[Z,B;0,D] where Z is the original scalar centralizer with old primitive p and omitted v, and let W give a one-mark action with h_i=dim e_iH. Write T for the common noninherited column of cone τ. Each cone(Ue_i→T^{h_i}) must have finite left injective dimension if the right comparison is perfect. Restriction to Z takes every U-injective to a Z-injective or zero, and Ue_i restricts exactly to Ze_i at every old vertex i. In the quotient Dᵇ(Z)/Kᵇ(inj Z), this forces Ze_i≅(T|_Z)^{h_i} at all old i. In the original polynomial fork h_p,h_v>0, while Zp is injective and Zv has infinite injective dimension. Thus every upper triangular enlargement with those old projective restrictions fails right perfection, independently of B,D. This argument applies even after adding copies of Zv to the gluing bimodule.
