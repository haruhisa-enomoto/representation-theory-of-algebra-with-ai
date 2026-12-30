# A new ideal row absorbs the self-extension and the nonsplit product returns at the next tensor

Date: 2026-11-18T13:38:05+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Use the eight-dimensional [quartic row B](2026-11-18-133307-the-quartic-row-covers-every-old-extension-and-the-matrix-derivation-forces-a-self-extension.md) over ℚ. A change of the old square-zero ideal supplies its missing self-extension while retaining unbounded finite projective dimensions. There are two ordinary triangular realizations of dimensions 613 and 743 in which all six preliminary regular comparisons are onto in every degree. In dimension 743 a nonsplit first product also interrupts the original right lowering sequence at its endpoint and gives an isomorphism after tensoring with B. A subsequent tensor returns a nonzero field component, and both ordinary regular injective dimensions are infinite.

## A point coefficient that dies after one further tensor

Write N(k,t) for the left module of exterior forms with s acting by d₀+t z∧−, and take L=N(k,1). By the [Lie tensor calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md), J⊗_Γ^L L=0. Also B⊗_Γ^L L=0. In the projective resolution of B, the tensor with N(k,t) is

    k → W ⊕ k³ → Λ²W.

The first map has value t z in W. The second takes v∈V to d₀v+t zv, kills z, and on the three remaining slots has the values zv+d₀v/2. The two maps from copies of V onto Λ²V⊕zV have scalar determinant 1−t/2 after identifying Λ²V by d₀. At t=1 the only kernel of the second map is the image of the first. At t=0 the homology has dimension one in degrees one and two and is zero in degree zero.

Set J′=J⊕(L⊗ₖ B), and A′=Γ⋉J′. Its dimension is 80+256+16·8=464. It kills L under derived tensor. For the old left lowering modules M_j, the only additional tensor word at depth a≥1 that can survive has L⊗B as its outermost factor and J in all other positions. At depth j+1 the usual J^j⊗M_j contains the killed endpoint M₀[j] and every summand is a shift of M₀. Thus the new term contains L[j+2]. All powers beyond j+1 vanish. At depth a its largest new shift is at most a−1+2, and the base projective dimension of L is four. The [ordinary square-zero dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md) therefore gives pd(_{A′} M_j)=2j+7. On the right write H_j=D L_j⁺ for the old lowering modules, with L_j⁺ of central character j+2. The distinct central characters give H_j⊗_Γ^L L=0. The old lowering tensors of H_j by J′ coincide with those by J, giving pd((H_j)_{A′})=2j+4.

## The new ordinary comparisons

Put P=Γe₂ and Λ=[[Γ,P],[0,k_p]], with intermediate left simple T. Choose any nonzero Γ-map α:P→L. In the [coupled construction](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) use J′ in the old block and h:B→e₂J′ given by b↦α(e₂)⊗b. This is a split monomorphism onto one of the six copies of B in e₂J′. Thus Extⁱ(e₂J′,N)→Extⁱ(B,N) is onto for every ordinary right target N and all i≥0, including N=B. This absorbs the earlier self-extension by changing the ideal that supplies the regular comparison. Let H be the resulting Λ-bimodule, with right-induced rows J′ and B and the left off-diagonal action α⊗id_B.

For a first product f:M′→J′P and the cyclic sources with arms iM′,T,k_g, write K=cone(iM′⊗D T→H). Here i is old left inflation. Put Q=K⊗_Λ^L− and Q′=−⊗_Λ^L K. The simple T is exceptional and H⊗_Λ^L T=0 because the right rows are induced. The [ordinary-to-dg reduction](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) therefore applies to the regular cones, including when f has a kernel.

The base Λ×k_g has dimension 98. The four entries of H have dimensions 384,80,8,1. The three new idempotents, socle arrows and paired arms add 6+2(dim M′+2). These data define connected ordinary algebras. Since B e₂ has dimension one, J′P=JP⊕L.

## The 613-dimensional realization

Take M′=L and f the inclusion onto its summand in J′P. Since H_j⊗L=0 for all j, their ordinary right inductions through Λ and the full degree-zero base have projective dimensions 4+2j over the final algebra. Indeed the two added columns give zero derived tensors with the old right induction, and the ideal acts there by J′. This is precisely the [induction argument](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md) with the verified lowering identities for J′.

The opposite side also has unbounded finite projective dimensions. Let E=(L,k,α) be the ordinary left Λ-module whose structural arrow is α. For every old Z,

    Q(iZ) = i(J⊗^L Z) ⊕ E⊗ₖ(B⊗^L Z).

Indeed D T⊗_Λ^L iZ=0 and the only left off-diagonal action lands in L⊗B. Here Q(iL)=0 and Q T=iL[1], so Q²E=0 by the sequence 0→iL→E→T→0. For each j the Q-powers of iM_j consequently terminate and have nonzero terms at least through depth j, by the direct old lowering summand. To pass to the full ordinary tensor, use the [internal source triangle](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md). Starting from an old Λ-module, each internal iterate is supported in the old and first-source positions. Taking the cone of its structural map gives the corresponding Q-power, and the next internal iterate is the old-to-first-source functor applied to that power. The external output is supported on the last source and is killed at the next step. Hence the full tensor terminates on each of these inputs, with nonzero depths unbounded in j. The ordinary square-zero dimension formula gives unbounded finite left projective dimensions.

## The 743-dimensional nonsplit realization

Put U=Γe₀ and choose any nonsplit 0→U→E₀→JP→0. There are twenty independent extension classes: the left presentation of JP has generators at two and three and kernel U²⁰ by reflection of R₂, and the cover has no map to U. Take M′=E₀⊕L and f the full projection to JP⊕L. Its dimension is 81. The old right lowering endpoint now has H₀⊗^L M′≅H₀⊗U≠0 because H₀J=H₀L=0. On the other hand B⊗^L U=B e₀=0, so the complete map B⊗^L M′→B⊗^L J′P is an isomorphism. Its value is ordinary of dimension ten, as the left cover of JP has two generators at each of two and three, and B e₂ and B e₃ have dimensions one and four.

For any left Λ-complex X, the p component of QX is B⊗X_Γ, and

    (QX)_Γ = cone(M′⊗ₖ X_p → J′⊗_Γ^L X_Γ).

The structural map on QX factors through L⊗ₖ(B⊗X_Γ), by the chosen h. Applying J′⊗− to that structural map gives zero since J′⊗L=0. In the displayed cone with input QX the arrow factors through that zero map. Hence for every X the p component of Q³X contains

    (B⊗^L M′) ⊗ₖ (QX)_p [1]

as a direct summand. Iteration preserves any nonzero p component reached after the first tensor.

Use the signed regular cone C_p=cone(K⊗^L D(e_p K)→D(e_pΛ)). The old component of D(e_pΛ) is zero, and the components of D(e_p K) are D B and the one-dimensional dual of B e₂. Consequently the Euler characteristic of (Q C_p)_p is

    χ(B⊗M′) − χ((B⊗J′)⊗D B) = 10−24 = −14.

For the second value the alternating projective multiplicities of B are (0,0,1,−1,−2). Since χ(B⊗L)=0, those for the right class of B⊗J′ are obtained from the vector dim R₂−dim R₃−2 dim R₄=(0,2,10,14,6), giving (0,2,0,−6,16). Evaluation on D B yields 24. Thus the intermediate right regular cone is recurrent even though the comparison after tensoring f by B is exact.

For the opposite auxiliary cone, use r for old right inflation. The right Γ component of Q′Y for any Y is the direct sum

    Y_Γ⊗^L J  ⊕  D_Y⊗ₖ B,       D_Y=cone(Y_Γ⊗P → (Y_Γ⊗^L L)⊕Y_p).

This is the triangular tensor formula with α and the structural arrow of Y as the two components of the map, up to cone sign. In passing from H to K one takes the cone of (Y_Γ⊗M′)⊗D T mapping into the right induction of this Γ component. Therefore the cone of the structural map on Q′Y is (Y_Γ⊗M′)[1]. Also (Q′Y)_Γ⊗L=0 because JL=BL=0. Applying the displayed formula a second time gives

    ((Q′)²Y)_Γ ≅ (Q′Y)_Γ⊗^L J ⊕ (Y_Γ⊗^L M′)⊗ₖ B [1].

Any Y with Y_Γ⊗M′≠0 is recurrent, since B⊗M′ has dimension ten. The opposite auxiliary comparison has cone V′=cone(Q′(rD M′)→D T[1]), as in the [transposed auxiliary evaluation](2026-11-18-124141-a-projective-cover-cancels-the-degree-zero-raising-term-and-preserves-every-reflected-infinity.md). Its Γ component contains D_{rD M′}⊗B[1]. This field complex D_{rD M′} is nonzero: D M′⊗L has positive Tor from Ext¹(L,L)≠0 since L is a summand of M′, whereas D M′⊗P is ordinary. Thus V′_Γ⊗M′≠0 and the opposite auxiliary regular injective dimension is infinite. The two sides are infinite for every nonzero extension class chosen above.

## Canonical implications

The new old ideal supplies the missing early first extension while preserving both lowering families in the 464-dimensional base algebra. In the 743-dimensional ordinary algebra the full first product interrupts the old right endpoint and is exact on B. Its subsequent recurrence uses the fact that h lands in a left module annihilated by J′. All six preliminary ordinary comparisons and the first tensor of the product therefore coexist with two infinite regular dimensions.
