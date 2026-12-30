# A projective cover cancels the degree-zero raising term and preserves every reflected infinity

Date: 2026-11-18T12:41:41+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

In the exceptional-middle construction the projective cover of the raising module can cancel its degree-zero contribution at the intermediate vertex p. For every m≥1 this gives a connected ten-vertex algebra over ℚ of dimension 608+49m in which all reflected old lowering modules have infinite pd, while their left counterparts have pd 6+2j. The auxiliary right primitive has id five and its left counterpart has infinite id. The six original and intermediate right primitives remain infinite by a positive-degree evaluation at p.

## Use the whole projective cover

Use C=L_m⁺, H_j=D L_j⁺ and Γ,J as in the [exceptional-middle construction](2026-11-18-124025-an-exceptional-middle-over-a-triangular-base-changes-every-reflected-lowering-module.md). Put P=Γe₄ and Λ=[[Γ,P],[0,k_p]], with simple T at p. Let H be the ordinary Λ-bimodule with left off-diagonal action zero and right rows induced from Γ. More explicitly its Γ row and p row are J⊗_Γ e_ΓΛ and D C⊗_Γ e_ΓΛ. Thus the (Γ,p) and (p,p) entries are M=J e₄ and D C⊗_Γ P respectively, and the right multiplication by the base arrows is the ordinary induction map. No left off-diagonal products are needed. Let 0→C→M'→M→0 be any Γ-module extension. Over the old base Λ×k_g use the three cyclic sources with attachments iM',T,k_g and first product projecting onto the (Γ,p) corner M⊂H. Here i denotes left Γ inflation. The other products vanish.

The pure first Tor identity follows directly. The old simple T has projective resolution iP→Λp→T. Its induced H comparison is an isomorphism on both rows, so H⊗_Λ^L T=0. After taking the quotient of H by M⊗D T, the tensor with T is iM[1]. Since T is exceptional, the auxiliary comparison has cone zero. Write K for the two-term cone of the first product. The [dg descent](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) thus compares the individual old regular cones directly with those of Λ⋉K.

Both sides of J have projective dimension at most one by its [presentation and reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md). Since H_m⊗^L J consists of H_{m−1} in shifts zero and one and e₄ has dimension m there, Hom_Γ(M,C) and Ext¹_Γ(M,C) both have dimension m. Nonsplit first arms occur. The old Γ-projective P has dimension 31, M has dimension 60 and C has dimension 16(m+1). The old base including g has dimension 113, H has dimension 316+17(m+1), and the three source idempotents, socle arrows and paired arms add 130+32(m+1). The dimension follows.

Put c=(m+1)v, where v=(1,4,6,4,1)ᵀ, and let p₄=G e₄ be the vector of P. Removing the separated g corner and the cyclic source block by the [graded Schur calculation](2026-11-18-123437-the-graded-cartan-obstruction-for-every-nonsplit-first-arm-over-the-pure-tor-input.md) leaves the determinant

    det [[G+yJ_c,p₄−y c],[y cᵀ,1+y(m+1)]]=1.

Indeed cᵀ(G+yJ_c)⁻¹p₄=m+1 and cᵀ(G+yJ_c)⁻¹c=0.

## Left finite modules and right infinite modules

On a left Γ input iZ the signed tensor with K has components i(J⊗^L Z) and T⊗(D C⊗^L Z), as a direct sum. It sends T to iM'[1]. In fact the entire tensor image splits between Γ and p, since the left base arrows act by zero on H and on the first term of K. Its p component on any left complex with Γ component Z is D C⊗_Γ^L Z because the p row is induced on the right.

For the full ordinary tensor F and a left lowering input iM_j the extra p comparison vanishes by distinct central characters, and the T row is zero on Γ. The last-source term is S₂⊗(D M'⊗^L M_j). The latter field complex has dimension j+2 in each of shifts three and four: RHom(M_j,C)=0 and RHom(M_j,M)=D M_j[−4]⊗^L J e₄, using the [raising of this right dual](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md). Hence the old part of every tensor is the usual lowering sequence and every added last-source part dies at its next step. The (j+1)st tensor has largest shift j+4 at S₂, of base pd one. All earlier tensors at depth a≤j have base pd at most a+4 from their old and field shifts. The dimension formula gives pd_R iM_j=6+2j.

For a right Γ input write r for inflation and Ind Z=Z⊗_Γ e_ΓΛ. The triangle D T⊗(Z⊗P)→Ind Z→rZ has no higher Tor on P. The right signed tensor sends D T to Ind H_m, and sends Ind Z to a right complex with Γ component Z⊗^L J and p component (Z⊗^L C)[1]. For Z=H_m its p component has nonzero shift five by Ext⁴(C,C)=k. Its structural domain, the Γ component tensored with P, has shifts at most one. Hence D T[5] splits off by the [triangular field comparison](2026-11-18-124025-an-exceptional-middle-over-a-triangular-base-changes-every-reflected-lowering-module.md). The next tensor returns to Ind H_m[5].

Apply the right tensor to the induction triangle for H_j. It has first term (Ind H_m)^{j+1}. For j≠m the middle term is the old rH_{j−1} in shifts zero and one, or zero at j=0. By induction adjunction and distinct central characters, the map vanishes unless j=m+1. At j=m+1 each of the m+2 copies in the domain maps by just a scalar endomorphism and a scalar first self-extension into the two shifts of rH_m; the two groups are each one-dimensional by the Lie cochain calculation. At least one copy of Ind H_m is killed by both coordinates and splits off after shifting. At j=m the middle term contains D T[5], and the projection of the first map to it vanishes by induction adjunction since D T has zero Γ component. In every case rH_j has infinite signed orbit and thus infinite projective dimension over the ordinary algebra.

## Primitive dimensions and the failed cancellation

On the right the g regular cone is Bf₂ and its first tensor is S₁. The next is S₂⊗(D M'⊗_Λ^L T)[1]. The field complex has only shift one before this additional shift, because Hom_Λ(Λp,iM')=0 and Hom_Γ(P,M')=e₄M'≠0. The next tensor vanishes. The base pd of S₁ is two and that of S₂ is one, giving pd_R S₁=4 and id(gR)=5.

In the transpose auxiliary comparison the source is (rD M')⊗_Λ^L K and the target is D T[1]. By the right induction triangle the p component has a nonzero term at shift five from Ext⁴(C,M')=D Hom(M',C), since the latter Hom contains Hom(M,C) of dimension m. The contribution from Ind H_m tensored with D M'⊗P lies in degree zero at p and cannot affect that shift. The Γ component of the source has shifts at most one, by the one-sided dimension of J and projectivity of P. Consequently D T[5] splits off from the source and maps to zero in the target. Its shift in the cone recurs through Ind H_m. This proves infinite left id at g.

At p the old input D(e_pK) has Γ component C, p component V=Hom_Γ(P,C), and structural map P⊗V→C equal to the projective cover. The actual signed tensor of this input has zero degree-zero cohomology on Γ. Indeed in the triangular resolution of the input the relevant Γ comparison is

    M⊗V → (J⊗_Γ^L C) ⊕ (C⊗V)[1].

On degree zero the map is J tensored with the projective cover, which is surjective. On p the full tensor is D C⊗_Γ^L C, and its ordinary evaluation onto the p component of the regular target is the one-dimensional scalar isomorphism. Thus neither degree-zero component gives a residual kernel on Γ from the old raising quotient nor a residual scalar at p. In positive Tor degree the p evaluation retains the nonzero first self-extension, yielding T[2] in the regular cone. This is a direct summand since the tensor source splits between Γ and p and its target is T. The signed orbit of T is infinite: its first tensor is iM'[1] and its second contains T tensored with D C⊗^L M'[1], which is nonzero by Hom(M',C)≠0. This proves infinite right id at p.

At each of the original five vertices a the p component of the tensor of D(e_aK) is D C⊗^L D(e_aJ)=D(e_aJ⊗^L C)[4] by Lie duality. It is nonzero since the raising module is sincere. No shift of T maps to D(e_aΛ) since it is injective and e_aT=0. The cone retains the recurrent T, so all five original right primitives are infinite as well. The three cyclic source projectives remain injective on both sides.

## Canonical implications

Using the whole old projective cover removes the ordinary raising term in the intermediate evaluation and interrupts every reflected finite resolution, independently of the index used to define the coefficient. The first self-extension of that same coefficient is visible at the intermediate primitive, and each of the five original regular cones also contains the recurrent simple there.
