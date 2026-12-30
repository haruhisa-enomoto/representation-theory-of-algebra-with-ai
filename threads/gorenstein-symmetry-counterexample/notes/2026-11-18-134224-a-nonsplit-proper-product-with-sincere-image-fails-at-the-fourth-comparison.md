# A nonsplit proper product with sincere image fails at the fourth comparison

Date: 2026-11-18T13:42:24+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Use the enlarged ideal J′=J⊕(L⊗B) over ℚ, the eight-dimensional quartic row B and the central-character-one left point L. Set D₁=B⊗^L J′ and D₂=D₁⊗^L J′. Both are ordinary right modules with respective vectors (0,2,10,14,6) and (4,24,48,40,12), and each kills L by derived tensor. The [first two comparison tests](2026-11-18-133953-the-full-product-determinant-and-a-mixed-action-with-determinant-one.md) require the source of a finite-side first product to have vector b(1,4,6,4,1), to be killed by B and D₁, and to have image meeting vertex three or four. The following ordinary algebra of dimension 650 meets all three conditions and has a nonsplit proper product with image at all five old vertices.

## A nonsplit proper product with image reaching all five vertices

Choose P=Γe₀⊕Γe₂. The Γe₀ component of h has a nonzero map B→R₀, and the Γe₂ component includes B into the added L⊗B summand as before. Let L^{(2)} be the point module whose central action on k² is one Jordan block of size two with eigenvalue one and whose sl₂ action is trivial. It is the nonsplit extension of L by L: a section would split the central Jordan block on the vertex-four generators. Embed P₀=Γe₀ in the lower copy of L and write U=L/P₀, E=L^{(2)}/P₀. The sequence 0→U→E→L→0 is still nonsplit. Indeed Ext¹(L,P₀)=0 by [the projective dual of the point resolution](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md), so pushing out along L→U preserves the nonzero class. Put M′=P₀⊕E. Map P₀ to a line in the original socle of JP and map E onto the copy of L in J′P. This proper image has nonzero space at all five old vertices. The first-product kernel U is joined nonsplit to the active copy of L.

Here u=2v and B⊗M′=D₁⊗M′=0, since these modules kill both P₀ and L and consequently the central extension L^{(2)}. The lowering endpoint sees the P₀ summand. The old base including g has dimension 99, the triangular ideal dimensions are 384,84,8,1, and the three source pairs contribute 74, giving an ordinary algebra of dimension 650.

The fourth comparison has a nonzero kernel even without an unused direct summand of M′. The sequence P₀→L^{(2)}→E gives D₂⊗^L E≅k⁴[1], whereas D₂⊗L=0. Thus this entire degree-one space is killed by D₂⊗f. In fact every map E→JP is zero, since Hom(L,JP)=D Ext⁴(JP,L)=0 by the point duality and pd JP≤1, and the same Hom vanishing passes first to L^{(2)} and then to its quotient E. Every map E→J′P lands in copies of L. The fourth-field return forces infinite right regular dimension for any such action and product with this source. More generally this argument works with a module filtered by copies of L in place of L^{(2)} and with any nonzero bottom projective submodule removed: tensor with D₂ detects that submodule in degree one, while every map from the quotient into JP is zero.

For the displayed 650-dimensional algebra the opposite side is infinite too. On D T the first three right signed tensors are the inductions of B,D₁,D₂, since the first two old modules kill M′. The kernel just exhibited then splits off a shifted D T at step four. In the opposite auxiliary comparison the term (D M′⊗M′)⊗D T maps into a right induction through D M′⊗f. The dual fourth-extension comparison, projected to the P₀ summand of M′ as target, maps Ext⁴(J′P,P₀) into Ext⁴(M′,P₀). The source has dimension one: JP has projective dimension at most one and the added column has one copy of L. The target has dimension two, since Ext⁴(E,P₀)≅Ext⁴(L^{(2)},P₀)=D Hom(P₀,L^{(2)}). The kernel on dual fourth Tor therefore splits off a copy of D T[5]. Scalar evaluation to D T[1] kills this shift, which recurs in the auxiliary cone.

## The receiving first Tor groups

The first two necessary vanishings identify (Q³X)_p with D₂⊗X_Γ. Thus the next test requires injection on the homology of D₂⊗f. The old part of its target can have positive homology, unlike the targets at the preceding two steps. An [exact five-column calculation](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md) gives the following dimensions for j=0,…,4:

    D₂⊗_Γ J e_j              20   86   130   86   22
    Tor₁^Γ(D₂,J e_j)          4   22    34   22    6.

The left old columns have projective dimension at most one. The added L columns are killed by D₂. Thus every old column offers a degree-one receiving space, but any nonzero degree-one source must map there through the original part of f. This is the obstruction in the displayed 650-dimensional algebra: its nonsplit point quotient has no map to that original part.

## Canonical implications

Reaching all five vertices and coupling the product kernel by a nonsplit extension suffice for the first two field comparisons in the displayed algebra. The positive-degree tensor detected at the fourth step cannot map into the original J column for this point quotient, and the added L columns kill it. Both ordinary regular injective dimensions remain infinite.
