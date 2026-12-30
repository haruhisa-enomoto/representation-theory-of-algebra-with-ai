# Arbitrarily many regular summands with right dimensions three and eight and infinite left dimension

Date: 2026-11-18T12:25:39+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

For every r≥1 there is a connected algebra R_r over ℚ of dimension 336+61r with 5+5r primitive vertices. At r of them the right primitive projective has injective dimension three, and at another r it has injective dimension eight. The left primitive projectives at all 2r vertices have infinite injective dimension. Three further primitives per block are projective-injective on both sides. Exactly the five original right primitive projectives have infinite injective dimension, for every r.

## Two old field vertices per block

Use the [five-vertex core](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Write L=N(k,0) for its lowering endpoint of dimension 16. It has pd_Γ L=4, J⊗_Γ^L L=0 and Ext⁴_Γ(L,L)=k. Its reflected dual L⁺=N(k,2) satisfies J^n⊗_Γ^L L⁺≠0 for all n by the [raising calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) and [Lie projective duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md).

For each t from one to r add two old field vertices h_t,g_t as direct factors of Γ. Besides J, the old ideal has a copy of L in corner (Γ,h_t) and a copy of k in (g_t,h_t). All other added corners vanish. For each t introduce a [triple of cyclically paired sources](2026-11-18-121613-three-cyclically-paired-sources-and-the-return-through-a-middle-attachment.md) with attachments L, k_{h_t}, k_{g_t} in positions zero, one, two. The permutation is the product of the disjoint three-cycles. The first reverse product L⊗D k_{h_t}→L is the identity and the other two are zero. Take the usual triangular base B, square-zero ideal X and ordinary R_r=B⋉X. The scalar evaluations give f_{it}R_r≅D(R_r f_{i+1,t}) with i taken modulo three.

Each block adds two old and three new idempotents, seventeen dimensions to the old ideal, thirty-six attachment dimensions and three new socle arrows. The dimension follows. The blocks connect to Γ through L. The ideal-graded Cartan determinant is (1+y²)^r. In the old graded block the extra columns at h_t have components yv in Γ and y at g_t, where v=(1,4,6,4,1). Since vᵀ(G+yJ_c)⁻¹v=0, distinct triples have zero cross entries in the Schur complement. In each triple the column Gram matrix has rows (0,0,0), (0,1,0), (0,−y,1). Thus the determinant of its new three-by-three factor is 1+y².

## Exact right dimensions

Suppress t in the notation where a single triple is used. Write S_i for its new left source simples, iY for an inflated old input and F=X⊗_B^L−. One has

    F(i k_g)=S₁,       F(i k_h)=Bf₀⊕i k_g,       FS₂=0.

The middle identity uses the first reverse product to identify the whole old L component and upper f₀ component with Bf₀. In the source-one triangle the map to Xf₁=S₀ restricts to the projection Bf₀→S₀ and is zero on i k_g. Consequently FS₁ contains i k_g[1] and F²S₁ contains S₁[1].

For a right projective eR put C_e=cone(F D(eX)→D(eB)). The [Minamoto–Yamaura projective dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md) gives its injective dimension as the maximum of pd_B D(eX) and pd_B(F^a C_e)+a over the nonzero terms a≥0, disregarding zero complexes.

For g, the input is i k_h and the target Bf₂. The map from F(i k_h) identifies i k_g with the old submodule of Bf₂ and kills Bf₀, which belongs to another base factor. Thus

    C_g=Bf₀[1]⊕S₂,         F C_g=S₂[1],          F² C_g=0.

The simple S₂ has base projective dimension one because its old kernel is k_g. The input i k_h is base-projective. The maximum in the formula is three.

At h the old ideal row is zero and the old injective target is Bf₁, so C_h=Bf₁ and F C_h=S₀. The latter has base projective dimension five from the old resolution of L. The old component of FS₀ is zero because J⊗^L L=0. In F(iL) the only field terms are at the new vertices f_{2t'} and each is D L⊗_Γ^L L. The own term maps by scalar evaluation to S₂ and the remaining terms map to zero. Hence FS₀ is a sum of shifts of the simples S_{2t'}, with largest shift five because Ext⁴(L,L)=k and the evaluation target is in degree zero. All these simples have base pd one and are killed by F. The contributions at a=0,1,2 to the dimension formula have maximum eight, attained at a=2.

For each original vertex a, the input D(e_aX) contains i k_{h_t} tensored with D L_a for every t. Its tensor contains i k_{g_t} with that multiplicity as a direct summand. The evaluation target has zero component in the entire g_t,f_{2t} base factor. The regular cone therefore contains i k_{g_t}[1], since all five vertex spaces of L are nonzero. Its next tensor contains the recurrent S_{1t}. This proves all five original right infinities.

## Left infinities at the same vertices

In the reflected opposite description the three inputs are k_h,k_g,L⁺, and the cycle is reversed. The old Γ ideal is still J. For an old Γ input iY its opposite tensor F'(iY) contains i(J⊗^L Y) as a direct summand. Indeed only the new zero-vertices over h_t have nonzero field components arising from Y, and these belong to separate base factors from Γ and the new two-vertices over it. The latter vertices have no upper component on Y. Iteration retains i(J^n⊗^L Y).

The opposite regular cone at g is B'f₁, whose first tensor is S'₂. In F'S'₂ the term i(J⊗^L L⁺)[1] splits because the source evaluation target S'₀ is in the h base factor. Thus every subsequent power has a nonzero old Γ term. At h the opposite input contains iL⁺ from the transposed old (Γ,h) coefficient, and its evaluation target B'f₀ lies in the h factor. Again the Γ summand i(J⊗^L L⁺)[1] survives in its cone. These two right infinities for the opposite algebra give the claimed left dimensions.

Removing all five original vertices gives a direct product of r five-vertex corners with both regular injective dimensions equal to three. The ordinary corner has the same description with the old Γ terms deleted and the zero-position attachment zero. In the forward calculation S₀ becomes Bf₀ and FS₀=S₂, whose next tensor vanishes. The g calculation is unchanged and the h maximum is now three. In the opposite description S'₂ becomes projective with first tensor S'₀ and F'S'₀=0. Its g cone gives dimension three, and the h cone is S'₀⊕S'₂[1] with first tensor S'₀[1] and second tensor zero. All three source projectives remain injective.

## Canonical implications

A connected ordinary algebra can have arbitrarily many vertices with genuinely finite right and infinite left primitive injective dimensions, with exactly five infinite right primitives throughout. Increasing r reproduces the same five right obstructions. Deleting the five together removes the raising modules responsible for the opposite infinities and gives self-injective dimension three on both sides.
