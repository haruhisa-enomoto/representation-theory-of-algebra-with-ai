# A full product whose source contains the original column has a third tensor return

Date: 2026-11-18T14:21:20+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Work over ℚ with the five-vertex algebra Γ and its bimodule J. Retain the projective P₀=Γe₀, the right point B=D M₀ and the nonsplit row C of the [distinct-row construction](2026-11-18-140847-distinct-rows-kill-every-separated-comparison-and-a-fifth-extension-survives.md). Thus C has resolution G₄³→G₀³, where Gᵢ=eᵢΓ, and (g,q):C→R₀⊕B is onto, with R₀=e₀J. Allow any finite left Γ-module U and any map α:P₀→U. The triangular action on J′=J⊕U⊗ₖB is the adjoint of g on the first summand and α⊗q on the second. Identify B e₀ with k. Let f:M→I⊕U=J′e₀ be any surjection, where I=J e₀. If M contains a direct summand isomorphic to I, both regular injective dimensions are infinite. The summand may have arbitrary image under f.

## The third left tensor

Let Λ be the intermediate upper triangular algebra with column P₀ and new vertex p. Write T for its left simple at p, i for old left inflation and S(Z) for the left module with old part Z, field Z₀=e₀Z, and structural map the bottom inclusion P₀⊗ₖZ₀→Z. Use Q=K⊗^L_Λ− and Q′=−⊗^L_Λ K for the [signed tensor functors](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md). For X with old restriction XΓ and field Xₚ, the field of QX is C⊗^L_Γ XΓ. Its old part is the cone of

    M⊗ₖXₚ → J′⊗^L_Γ XΓ.

The arrow uses f followed by the structural map of X. The field-to-old structural map of QX goes through the action of (g,q) on XΓ and the inclusion of the second term into this cone. In particular QT=iM[1].

Put Z=J⊗Γ I. This tensor is ordinary in the derived category by the [vanishing of the first Tor of the original ideal square](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) and pd Rᵢ≤1. It is supported at vertices zero through two, with dim Z₀=4 by the presentation G₄²→G₀² of R₀. The old component of Q(iI) is Z⊕U⊗ₖ(B⊗^L I). Its field C⊗I is ordinary since I₄=0. The map of this field onto Z₀⊕(B⊗I) is surjective by right exactness applied to (g,q). Choose a field section of the first factor with zero image in the second and take as complement the kernel of the first projection. The second component of the structural map on the section vanishes in the derived category, since its domain P₀ is projective and its degree-zero image is zero. The complementary field maps only to the added old component. It follows that S(Z) splits from Q(iI).

Next consider Q S(Z). Its field C⊗^L Z is ordinary of dimension 12 since Z₄=0. Surjectivity of f and ordinary right exactness identify the old degree-zero homology with J′⊗Γ(Z/P₀⊗ₖZ₀), using the bottom inclusion for the quotient. The bottom of this tensor is zero since R₀ and B are both generated at zero. A map from P₀ in degree zero into this old complex represents exactly its degree-zero bottom class. Hence the field-to-old map is zero in the derived category, and T¹² splits from Q S(Z). Whenever I is a direct summand of M, this gives T[1]¹² as a direct summand of Q³T.

## The two ordinary regular dimensions

Let W=ker f. The signed column K eₚ has degree-zero homology T³ and degree-one homology iW. Since pdΛ T=1, its connecting two-extension vanishes and K eₚ≅T³⊕iW[1]. Test the opposite p evaluation Q′D(K eₚ)→D(Λeₚ) by derived tensor with iI. Its source contains three copies of (Q iI)ₚ=C⊗I, of total dimension 18 in degree zero. Its target is the right induction of the old right simple at zero. This simple has zero ordinary tensor with I since I is generated at one. Thus the tested cone is nonzero. Every Q^{3a+1}T contains a shift of iI by the preceding recurrence. Associativity detects the opposite regular cone at arbitrarily large right tensor powers and proves infinite left regular dimension.

For the forward evaluation use the old vertex four. The old restriction of D(e₄K) contains D R₄, where R₄=e₄J. In the field component of QD(e₄K) examine the map on Tor₁(C,D R₄) induced by (g,q). Its domain has dimension six from the displayed resolution of C and (R₄)₀=0, dim (R₄)₄=2. Its R₀ target has dimension four. Its B target is zero, since Ext¹(B,R₄) identifies by reflection with Ext¹(L₀,I), which vanishes by [point duality and the original endpoint](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). Thus at least two field directions in degree one map to zero in the old part, even after imposing the signed first product. Projectivity of P₀ splits off their copies of T[1]. They have zero map to the ordinary regular evaluation target D(e₄Λ). Their further shifts recur under Q³, proving infinite right regular dimension.
