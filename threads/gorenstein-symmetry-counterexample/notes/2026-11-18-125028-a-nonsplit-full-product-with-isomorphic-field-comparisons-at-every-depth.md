# A nonsplit full product with isomorphic field comparisons at every depth

Date: 2026-11-18T12:50:28+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

**Correction of November 18, 2026.** [The z-divisible boundary coefficient](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md).

There is a connected 444-dimensional algebra over ℚ with determinant one, a nonzero partial triangular action and a surjective nonsplit first product. For every j≥0 the full map B⊗_Γ^L J^{⊗j}⊗_Γ^L M'→B⊗_Γ^L J^{⊗j}⊗_Γ^L im f is an isomorphism. Thus the first-product kernels responsible for the [delayed returns](2026-11-18-124845-a-proper-triangular-action-delays-the-field-return-to-the-fifth-tensor.md) vanish at every depth. All six old right primitives still have infinite injective dimension, through a summand of the triangular row with zero structural action. The auxiliary right primitive has id five and its left counterpart has infinite id.

## A balanced row with a nonzero boundary action

Use Γ,J as before, P=Γe₀=S₀ and I=J e₀. Write L=N(k,0), the sixteen-dimensional old Lie module with trivial coefficient and central character zero. It has J⊗^L L=0, and RHom_Γ(L,Z) is the old cochain on the vertex spaces of Z with differential s. Its Serre duality reverses this cochain through degree four. In particular Ext¹_Γ(I,L)=D Ext³_Γ(L,I)=k², since I has two dimensions at one and zero and s=0 there. These identities follow from the [Lie resolution and duality](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) and the [lower brick presentation](2026-11-18-120724-an-indecomposable-attachment-with-nonsplit-action-and-a-projective-free-quotient.md). Take any nonzero class

    0 → L → M' → I → 0

and use its quotient as f. In particular dim M'=v+(2,2,0,0,0)ᵀ, where v=(1,4,6,4,1)ᵀ.

In the old right row e₀J use the three-by-three two-row submodule X on vertices three and four. With V=span(e,f,h) and one nonzero return coefficient, its components consist of s zV at three and zΛ²V s at four. In e₀Γ the [two-row calculation](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) proves closure under the arrows, z=0 and the invertibility of s between these spaces. Its multiplication into e₀J is injective: there are no relations at three, and at four the relations F(u)s have F(u)z=−ωu, so no nonzero relation belongs to the z-divisible s coefficients used by X.

Let A_i be the thin right module on i and i+1 with s an isomorphism and every exterior arrow zero. Set

    B = X ⊕ A₀³ ⊕ A₁⁹ ⊕ A₂⁹,       C=D B.

Then dim B=3v. The left triangular action P⊗ₖB→J is the inclusion on X and zero on the three other sets of summands. All four types have s invertible on their two spaces, so the Lie cochain gives B⊗^L L=0. Form H over Λ=[[Γ,P],[0,k_p]] from the right-induced rows J and B with this left action, and form the ordinary algebra with arms iM',T,k_g as in the [coupled construction](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md).

The product kernel comparison can now be evaluated at every depth. For j=0 its kernel complex is B⊗^L L=0. For j≥1 it is B⊗^L J^{⊗j}⊗^L L=0 since J already kills L. The triangle for the nonsplit extension proves the asserted isomorphisms. The signed tensor Q also kills iL in one step since both old row outputs vanish. The determinant formula gives one: cᵀG⁻¹=3wᵀ with w=(1,−1,1,−1,1)ᵀ, wᵀA=0 and wᵀdim M'=0. The old base including g has dimension 83, the entries of H have dimensions 256,4,48,3, and the cyclic sources with their arms and socle entries add 50. These give dimension 444.

## The remaining return on the right regular side

Write T for the intermediate left simple. The nine inactive A₁ copies give a direct summand T⊗ₖInd(A₁⁹) of the signed bimodule K itself. The first product has its image wholly in the Γ row. The left action on these copies vanishes, and their right action is the ordinary induced one.

Since QT=iM'[1] and Q(iL)=0, its next tensor is Q(iI)[1]. Tensoring the old resolution S₀⁸→(Γe₁)²→I with A₁ gives k² in degree zero because its vertex-zero space vanishes and its vertex-one space has dimension one. Thus Q²T contains T¹⁸[1], and all signed powers of T survive.

At each original d the regular tensor has the inactive summand T⊗ₖ(A₁⊗^L D(e_dJ)), since the original Γ component of D(e_dK) is D(e_dJ). Its Euler characteristics at d=0,…,4 are (−30,−108,−146,−88,−20), obtained from (e₁+e₂)ᵀG⁻¹J_cᵀ. Every shift of T maps to zero in D(e_dΛ). At p the original restriction of D(e_pK) is C. The inactive component thus contains T tensored with A₁⊗^L D A₁. The old thin module D A₁ on two adjacent vertices has scalar endomorphisms, self-Euler characteristic −3 and no extension above degree one into itself, as its support and the directed bar complex show. Hence it supplies a nonzero shift one of T, mapping to zero in the ordinary p target. All six old regular cones retain T. At g on the right the [source resolution](2026-11-18-124141-a-projective-cover-cancels-the-degree-zero-raising-term-and-preserves-every-reflected-infinity.md) gives id five, since Hom_Γ(P,M') has dimension three and the middle comparison is an isomorphism.

## The opposite auxiliary primitive

Set A=A₁ for this paragraph. The right signed tensor on Ind A is the cone of (A⊗M')⊗D T→Ind(A⊗J). By the depth-zero comparison on this individual summand, A⊗M'→A⊗J P is an isomorphism. The arrow in the cone therefore identifies its source with the entire p component of the induced module complex. Its cone is r(A⊗J), the right inflation with zero p component. On this inflated complex the inactive bimodule summand gives

    (r(A⊗J)⊗_Λ^L T)⊗ₖ Ind(A) = ((A⊗J P)[1])⊗ₖ Ind(A).

The equality uses the resolution iP→Λp→T. Now A⊗J P=A⊗I=k². Thus Ind(A) recurs in two right tensors.

The transposed auxiliary comparison is Q'(rD M')→D T[1]. Its source has a direct shifted Ind(A) summand from the inactive row, with multiplicity at least dim(D M'⊗P)=3. Its map to the target vanishes by induction adjunction since D T has zero Γ component. The projected auxiliary cone has infinite right orbit and the left g primitive has infinite id. This gives the claimed full left regular infinity independently of the old left primitives.

## Canonical implications

The first product can be nonsplit and surjective while all its iterated field comparisons are isomorphisms and its kernel dies under the signed tensor. The intermediate simple still recurs because the triangular row has an unused summand that sees the product image. In this example the right regular obstruction and the opposite auxiliary obstruction can both be followed using that single two-row summand.
