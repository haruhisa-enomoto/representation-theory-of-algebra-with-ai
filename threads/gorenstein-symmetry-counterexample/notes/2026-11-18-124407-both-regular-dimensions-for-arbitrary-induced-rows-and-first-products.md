# Both regular dimensions for arbitrary induced rows and first products

Date: 2026-11-18T12:44:07+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

In the [projective-cover construction](2026-11-18-124141-a-projective-cover-cancels-the-degree-zero-raising-term-and-preserves-every-reflected-infinity.md) allow any nonzero finite projective left Γ-module P, any finite left coefficient C and any finite left first arm M'. The product may now be given by any Γ-map f:M'→J⊗_Γ P. Both regular injective dimensions of the resulting ordinary algebra are infinite. The maps need not be surjections, and P need not generate C. The assertion uses the zero left off-diagonal action on the two induced rows.

## The tensors at the extra old vertex

Work in characteristic zero with the original five-vertex pair Γ,J and its [two sequences of lowering modules](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md). Use the triangular base Λ=[[Γ,P],[0,k_p]] and let T be its left simple at p. Write iZ for left inflation from Γ, rZ for right inflation and Ind Z=Z⊗_Γ e_ΓΛ for right induction. This induction is exact since its additional component is Z⊗_Γ P. Use the old Λ-bimodule H with Γ row Ind J and p row Ind D C, and with zero left off-diagonal action. The first of the three cyclic products over Λ×k_g is f in its (Γ,p) corner. All other products vanish and the old g row is zero. Set K=cone(iM'⊗ₖD T→H), Q=K⊗_Λ^L− and Q'=−⊗_Λ^L K. All subsequent tensors over the base algebras are derived.

The two rows of H are right induced, so HT=0. Also D T=pΛ, hence D T⊗T=k and QT=iM'[1]. The auxiliary comparison to iM'[1] is an isomorphism. By [descent through the first product](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md), finite regular dimension on either side implies eventual signed tensor death of the corresponding dg regular evaluation cones. On an inflated old module, finite signed tensor lifetime gives finite projective dimension over the full ordinary algebra, bounded below by the last nonvanishing connective tensor depth, as in the [old-input criterion](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md).

Because the left off-diagonal action on K is zero, one has

    Q(iZ) = i(J⊗Z) ⊕ T⊗ₖ(D C⊗Z).

A right Λ-complex X has Γ-component Z, p-component V and structural map Z⊗P→V. Put l(X)=cone(Z⊗P→V). Then X⊗_Λ T=l(X) by the resolution iP→Λp→T. The decomposition of K by its left rows as bimodule complexes gives

    Q'X = L_f(Z) ⊕ l(X)⊗ₖ Ind(D C),
    L_f(Z) = cone((Z⊗M')⊗ₖD T → Ind(Z⊗J)).

The first arrow uses f followed by the right action into the p-component of the induced row. In particular (L_f(Z))_Γ=Z⊗J and l(Ind Z)=0.

## The right regular dimension

First suppose Q^q T=0. Since QT=iM'[1] and every Q(iZ) contains i(J⊗Z), some J^n⊗M' vanishes. For each reflected lowering module H_j, the module H_j is an unshifted summand of H_{j+n}⊗J^n. Consequently H_j⊗M'=0 for every j. The formula for L_f gives Q'(Ind H_j)=Ind(H_j⊗J). Iteration agrees with the old lowering sequence, which survives to depth j and dies at j+1. The inflated right modules Ind H_j therefore have unbounded finite projective dimensions. Finite regular injective dimension would bound these dimensions, since the top Ext into the regular module is nonzero for every module of finite projective dimension. Thus the right regular dimension is infinite in this case.

Now suppose every Q^n T is nonzero. At an original vertex a the regular comparison is

    K⊗ D(e_aK) → D(e_aΛ).

The Γ restriction of D(e_aK) is D(e_aJ). The p row of the source therefore splits off as T⊗ₖ(D C⊗_Γ D(e_aJ)). Every shift of T maps to zero in the injective target because e_aT=0. Finiteness at all five original vertices forces D C⊗D(e_aJ)=0 for each a. Write c for the dimension vector of C, G for the Γ Cartan matrix and J_c for the matrix of J. Euler characteristics give J_c G⁻ᵀc=0. The [five-row calculation](2026-11-18-121613-three-cyclically-paired-sources-and-the-return-through-a-middle-attachment.md) has J_c=2AG, ker A=kv with v=(1,4,6,4,1)ᵀ, and G⁻¹v=G⁻ᵀv=(1,−1,1,−1,1)ᵀ. Hence c is a multiple of v and χ(C,C)=0. These matrix equations on dimensions are taken over the rationals.

At p, the restriction of D(e_pK) to Γ is C. The p component of its regular comparison is T tensored with the scalar evaluation D C⊗C→k. The entire tensor source splits over its left rows. The Γ summand maps to zero in the target D(e_pΛ)=T, because T is injective and the Γ summand has zero p component. Thus the cone at p contains T tensored with the cone of scalar evaluation. Finiteness at p would force scalar evaluation to be a quasi-isomorphism and χ(C,C)=1. This contradicts the condition from the five original vertices. The contradiction also covers C=0.

## The left regular dimension

Write B_C=Ind(D C), an ordinary right Λ-module. If (Q')^q B_C=0, then D C⊗J^q=0. In fact the Γ component of each successive right tensor contains the old Γ component tensored by J as a direct summand. On the left every lowering module M_j is an unshifted summand of J^q⊗M_{j+q}. It follows that D C⊗M_j=0 for every j. The displayed formula for Q(iZ) then preserves precisely the old lowering powers on iM_j. Their full ordinary projective dimensions are finite and unbounded on the left, so the left regular dimension is infinite.

It remains to consider the case where B_C survives every right tensor. Choose an original vertex a with Hom_Γ(P,J e_a)≠0. Such an a exists because P is a nonzero sum of old primitive projectives and every row of J is nonzero. Now K e_a=i(J e_a)⊕T⊗ₖ(D C e_a), since the first product is supported in the p column. The right regular input D(K e_a) therefore contains rD(J e_a). Its l-complex is (D(J e_a)⊗P)[1], a nonzero field space in shift one by projectivity of P. The formula for Q' exhibits B_C[1] as a direct summand of the source of the evaluation onto D(Λ e_a). Its map to that target is zero because both B_C and the target are ordinary modules. The cone has B_C[2] as a summand and its right powers never die. This forces infinite injective dimension for the left regular module.

## Canonical implications

Arbitrary changes to the two coefficients and to the first product cannot give an asymmetry while the induced rows have zero left off-diagonal action. On the right the five old evaluations and the intermediate scalar evaluation give incompatible Euler characteristics when T survives. On the left survival of the induced dual coefficient is detected by a shifted field contribution from the projective triangular arrow. If either respective input dies, the old lowering sequence on that side again supplies unbounded finite projective dimensions.
