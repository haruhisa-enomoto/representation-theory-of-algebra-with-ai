# An exceptional middle over a triangular base changes every reflected lowering module

Date: 2026-11-18T12:40:25+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

For each m≥1 a connected ten-vertex algebra over ℚ of dimension 422+48m has an exceptional middle attachment, a nonsplit first arm with 2m extension parameters, and graded Cartan determinant one. The auxiliary primitive has right injective dimension six and infinite left injective dimension. All left lowering modules retain pd 4+2j and the reflected right modules of indices j≥m−1 have infinite pd. At m=1 this changes the entire reflected family. The six old right regular primitives are nevertheless infinite.

## The exceptional simple and the two old coefficients

Use the characteristic-zero [five-vertex Γ, J and the two weight sequences](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md). Put C=L_m⁺=N(V_m,m+2), and write H_j=D L_j⁺ for the right lowering modules. Take W with one-dimensional spaces at vertices one and zero, z the identity, s=(m+1)z, and the other three arrows zero. Define

    Λ=[[Γ,W],[0,k_p]],                 J₀=[[J,0],[D C,0]].

The extra degree-zero arrows act by zero on either side of this ideal. For the left simple T at p one has the resolution beginning iW→Λp→T, where i denotes old Γ inflation. It is exceptional, and D T=e_pΛ is a projective right Λ-module. Also pd_Λ T=2 since W has old pd one. The [two-row Lie cochain complex](2026-11-18-123716-a-determinant-one-nonsplit-kernel-with-right-dimension-eleven-and-infinite-left-dimension.md) on W is exact at C, so D C⊗^L W=0 by four-degree duality. As J₀ e_p=0, one gets

    J₀⊗_Λ^L T=iM[1],                    M=J⊗_Γ W,     dim M=(2,4,2,0,0).

Choose 0→iM⊗D T→H→J₀→0 adjoint to this isomorphism. Then H⊗^L T=0. Take any first-arm extension 0→C→M'→M→0 over Γ, and use the old base Λ×k_g with the three attachments iM', T, k_g. The product projects through iM and includes it in H. Let K be its two-term cone on Λ and write Q=K⊗_Λ^L−. The [dg auxiliary module](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) is automatically perfect on the left since T is exceptional and H⊗^L T=0.

The complex H_m⊗_Γ^L J consists of H_{m−1} in shifts zero and one. Tensoring H_{m−1} with W gives dimension m in each of degrees zero and minus one, since the scalar on W is m+1, the central scalar of L_{m−1}⁺. Hence dim Hom_Γ(M,C)=m and dim Ext¹_Γ(M,C)=2m. The extensions can be genuinely nonsplit. Counting the old base, old ideal, source idempotents, three socle arrows and both arms gives 84+(264+16(m+1))+6+2(10+16(m+1))=422+48m. All ten vertices are connected.

Put c=(m+1)(1,4,6,4,1)ᵀ and w₀=(1,1,0,0,0)ᵀ. The [graded Schur complement for a single triple](2026-11-18-123437-the-graded-cartan-obstruction-for-every-nonsplit-first-arm-over-the-pure-tor-input.md) is the determinant of the old matrix with the product kernel subtracted. Here it reduces to

    det [[G+yJ_c, w₀−y c],[y cᵀ,1]] = 1.

Indeed cᵀ(G+yJ_c)⁻¹ is (m+1)(1,−1,1,−1,1), which annihilates w₀ and c.

## Signed tensors over the triangular base

For an inflated left Γ-complex iZ one has

    Q(iZ)=i(J⊗_Γ^L Z) ⊕ T⊗(D C⊗_Γ^L Z),                 QT=iM'[1].

The first identity follows because D T⊗iZ=0 and the extra left product in J₀ vanishes. The second follows from H⊗^L T=0 and exceptional T. More generally the p component of Q applied to any Λ-complex with Γ component Z is T⊗(D C⊗^L Z) and splits off. Present a left input with components Z,V by the triangle from iW⊗V to iZ⊕Λp⊗V. The p output from iW is zero by D C⊗^L W=0, and the p output from Λp is zero since K e_p=iC[1]. No map from the iM part of Q(iW) to a shift of T occurs, because old Γ-projectives remain projective and have zero Hom into T. This proves the splitting in the triangle. Also Q²T contains T[1] since Hom(M',C) contains Hom(M,C)≠0. Thus T has an infinite forward signed orbit.

On the right write rZ for inflation from Γ, and Ind Z=Z⊗_Γ^L e_ΓΛ. There is a triangle D T⊗(Z⊗^L W)→Ind Z→rZ. The right tensor of D T with K is exactly rH_m. The Γ and p components of (Ind Z)⊗^L K are Z⊗^L J and (Z⊗^L C)[1] respectively. Its right structural map goes from the first component tensored with W to the second. These statements follow by selecting the Γ,Γ and Γ,p blocks of the two-term complex. In particular the Γ,p block is the cone of M'→M.

For Z=H_m one has Z⊗^L W=0, so induction equals inflation. The right p component of (rH_m)⊗^L K contains D T at shift five by Ext⁴(C,C)=k. This term splits: the structural domain is (H_{m−1}⊕H_{m−1}[1])⊗^L W and has shifts at most two. In the derived category of the field the projection to shift five is zero on this map. The corresponding field summand thus splits in the derived category of right Λ-modules, by the triangular presentation (equivalently use projective models and split the nullhomotopic field component). Tensoring it again gives rH_m[5], proving recurrence.

For j>m, H_j⊗^L W and H_j⊗^L C both vanish, so the right signed tensor on rH_j is the original lowering step. At j=m−1 the induction triangle after tensoring has first term a nonempty sum of shifts of rH_m. Its middle term is rH_{m−2}⊕rH_{m−2}[1] if m≥2 and zero otherwise. The first map is zero by distinct central characters. Here derived Hom between right Γ inflations is the old derived Hom: the induction triangle and projectivity of D T give this identification since an old inflation has zero p component. Thus rH_{m−1} also has infinite signed orbit. These infinite lifetimes imply infinite right projective dimension of the corresponding ordinary R-modules, by the internal projection calculation.

On left M_j=N(V_j,−j), the C comparison always vanishes by the distinct central characters. The middle T row sees zero on Γ, and RHom(M_j,M') vanishes because RHom(M_j,C)=0 and D M_j⊗^L J raises to shifts of D M_{j+1}. Their tensor on W is zero since m+1 differs from −(j+1). The restriction of H to the old Γ columns agrees with J₀. Thus the full left tensors on iM_j are the old lowering tensors. Old Γ-projectives inflate to projectives on this side, giving pd_R iM_j=4+2j.

## The auxiliary regular comparisons

On the intended right side the auxiliary regular cone is Bf₂ with first tensor S₁. The internal tensor G S₁=0, since H⊗^L T=0 and the field trace D T⊗^L T→k is an isomorphism. Thus FS₁=S₂⊗(D M'⊗_Λ^L T)[1] and F²S₁=0. Here RHom_Λ(T,iM')=RHom_Γ(W,M')[−1], and this last old Hom complex equals RHom(W,M) by RHom(W,C)=0. The Euler characteristic χ(W,M)=−4 ensures Ext¹(W,M)≠0. Since pd_Γ W=1, the highest shift in FS₁ is three. The base dimensions of S₁ and S₂ are three and one, so pd_R S₁=5 and id(gR)=6.

For the left g primitive the transposed comparison is the cone of (rD M')⊗^L K→D T[1]. Its source has p component (D M'⊗_Γ^L C)[1], by the right induction triangle since D T⊗K has zero p component. Its shift five is nonzero by Ext⁴(C,M')=D Hom(M',C)≠0. The Γ component of its source lies in degrees zero through minus two: its induction middle term is D M'⊗^L J, which has no Tor above one by the reflected projective presentation of J, and the correction in the induction triangle is H_m⊗ₖ(D M'⊗^L W), also with shifts at most one. Tensoring the Γ component with W thus has shifts at most three. The shift-five p term splits by the same field argument as above, and its map to D T[1] is zero in negative degree. Its shift survives in the transposed cone and eventually gives the recurrent rH_m. This proves infinite left injective dimension at g.

## The six remaining right primitives

The [dg comparison](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) tests each old vertex directly on its Λ⋉K regular cone, since the auxiliary comparison V is zero. At p, its old input D(e_pK)=iC, target D(e_pΛ)=T and evaluation source i(J⊗^L C)⊕T⊗(D C⊗^L C). The old Γ term maps to zero and splits. It contains the ordinary raising orbit at every depth by the left tensor formula, hence the right p primitive has infinite id.

At an original vertex a the Γ component of D(e_aK) is Z_a=D(e_aJ). Its tensor contains the split p term T⊗(D C⊗^L Z_a). This field complex is nonzero, because four-degree Lie duality identifies it with D(e_aJ⊗^L C)[4], and the ordinary raising module has nonzero a component. No shift of T maps into the old injective D(e_aΛ), by injectivity and e_aT=0. Thus a shift of T splits from the right regular cone and recurs. All five original right primitives have infinite id. The remaining three source projectives are injective on both sides.

## Canonical implications

An exceptional old middle and a genuine nonsplit product kernel can together preserve all original left finite dimensions and make all reflected dimensions infinite. The intended right auxiliary comparison terminates once, with exact dimension six. The obstruction now includes the old p comparison against the raising module C and all five nonzero old components of that same module.
