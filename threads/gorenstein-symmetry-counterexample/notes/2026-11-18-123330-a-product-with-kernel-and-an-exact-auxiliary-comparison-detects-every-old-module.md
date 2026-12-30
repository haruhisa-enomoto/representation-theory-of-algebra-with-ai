# A product with kernel and an exact auxiliary comparison detects every old module

Date: 2026-11-18T12:33:30+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

A noninjective reverse product can make the auxiliary comparison an isomorphism even when its derived cokernel has homology in two degrees. In a 559-dimensional example over ℚ the right auxiliary primitive has injective dimension eight and the corresponding left primitive has infinite dimension. The product kernel makes every nonzero old Γ-module inflated on the left have infinite projective dimension. All five original right primitive projectives are infinite.

## A pure first Tor group

Use the original five-vertex Γ and bimodule J, and take T=S₄, the old simple injective. The [right-projective presentation of J](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) gives

    J⊗_Γ^L T=M[1],                       dim M=(2,10,20,20,8)ᵀ.

Indeed the relation domain at row i after tensoring is E_{5−i}⊗k², while the codomain vanishes except for k² at row four. At four the z relation maps onto k² by the identity D_z. There is no higher Tor. Here E_d denotes the degree-d coefficient space in the old presentation, of dimension binom(5,d). In particular M has dimension 60.

One also has id_Γ M≤1. The codomain just described is S₄². The relation domain as a left Γ-module is I₀², where I₀=D(e₀Γ). Its left actions multiply the E_{5−i} coefficient on the left, up to signs removable by rescaling adjacent vertex spaces. Multiplication into the top E₅ pairs E_i with E_{5−i} perfectly and gives the required dual identification. For nondegeneracy write an element as α+βs in the exterior normal form. If β≠0 choose a complementary pure exterior element to pair β into the top exterior coefficient of s. If β=0 choose a complementary form times s to pair α. The same argument applies with the factors reversed. Thus the kernel M has the stated injective copresentation.

Choose an ordinary extension 0→M⊗D T→H→J→0 adjoint to the isomorphism J⊗^L T→M[1], by the [nonsplit extension construction](2026-11-18-123243-a-nonsplit-product-cancels-the-source-cone-and-descends-through-its-ordinary-cokernel.md). Use old base Γ×k_g, old ideal H supported on Γ, and cyclically paired sources with first arm M⊕U, middle arm T and last arm k_g. Here U is any nonzero finite Γ-module. The first product projects onto M⊗D T and includes it in H. The other two products vanish. Write R for the resulting ordinary algebra. Its derived bimodule cone is

    K=J ⊕ (U⊗D T)[1].

The connecting map K⊗^L T→(M⊕U)[1] is an isomorphism. Its two blocks are the chosen isomorphism on M and the scalar evaluation on U: RHom_Γ(T,T)=k in degree zero since T is simple injective. Thus the complex V in the [auxiliary tensor test](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) is zero. The kernel of the product is U⊗D T, a nonzero ordinary bimodule.

## Detection on every old input

Let Q=K⊗_Γ^L− and let iZ denote inflation from Γ. For a nonzero old module Z with highest supported vertex p, the Euler characteristic at vertex four of J^{4−p}⊗_Γ^L Z equals 2^{4−p} dim e_pZ. Indeed the Euler action is 2A in the [old matrix calculation](2026-11-18-115859-a-346-dimensional-source-projective-with-prescribed-regular-dual.md). On a vector supported through row j<4 it is supported through row j+1 and its new last entry is twice the previous last entry. There is no cancellation at that coordinate.

Because T is the old simple injective at four, D T⊗_Γ^L Z identifies with e₄Z for every complex Z. The indicated J word followed by one (U⊗D T)[1] therefore gives a nonzero direct sum of shifts of U in Q^{5−p}Z. Taking Z=U gives a positive-length word returning to some shift of U. Repetition proves that QⁿZ survives at arbitrarily large depths for every nonzero old module Z. The internal tensor G on the two sources over Γ satisfies Q₀Gⁿ(iZ)=QⁿZ for n≥1, using the projection Q₀ and the identities Q₀P=Q and G(B_*f₀)=0 from the auxiliary test. These internal powers are summands of the full powers. Hence every nonzero inflated left Γ-module has infinite R-projective dimension.

For an original primitive a with e_aU≠0, the projected right regular cone contains

    M⊗ₖD(e_a U)[1]

as a direct summand. Indeed its target after Q₀ is the cone of the action map (M⊕U)⊗D(e_a(M⊕U))→D(e_aΓ). This map is zero on the displayed cross term before shifting, since the old module acts block diagonally. The evaluation from the projected input Q D(e_aH) has zero composite with this shifted summand. The f₀ evaluation factors through D(e_a M), as the product kills U⊗D T, and the old Γ component of the evaluation has no projection to the shifted term. This is also obtained directly by projecting the chain-level cone of the two components. Since V=0, Q₀G of any B_* input equals Q on its Q₀ projection: the discarded f₁ quotient has Q₀G S₁=0. Thus the nonterminating Q orbit of M proves infinite right injective dimension at a.

## The 559-dimensional algebra

Take U=L=N(k,0), which has nonzero space at every old vertex. The ordinary dimension is 81+(256+60)+6+2(76+1+1)=559. The nine-vertex algebra is connected and the three paired projectives are injective on both sides.

For the right g primitive its regular cone is Bf₂ and its first tensor is S₁. The internal part G S₁ vanishes: Q₀ G S₁=V=0 and its f₀ component is the cone of the isomorphism D T⊗^L T→k. Thus FS₁ is just S₂⊗(D(M⊕L)⊗^L T)[1] and F²S₁=0. The highest field shift is five, since Ext⁴_Γ(T,L)=D Hom_Γ(L,T)=k by [four-degree Lie duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). The base dimensions of S₁ and S₂ are five and one. Indeed T has base pd four by the nonzero fourth extension just computed. The dimension formula gives left pd seven for S₁ and right injective dimension eight for g.

In the reflected opposite presentation the middle attachment is the reflected dual of M⊕L. The ordinary J summand of the opposite connecting map is zero on the reflected dual of L, namely L⁺=N(k,2). This follows by transposing its two blocks: the J part goes into M alone in the forward comparison. The opposite cone therefore contains (J⊗_Γ^L L⁺)[1] as a direct summand. Every further old tensor retains a summand with nonzero degree-zero raising tensor on L⁺. This makes the opposite g regular cone infinite. On the original right, all five primitive infinities follow from the cross terms just proved.

Replacing the split first arm by an extension 0→U→M'→M→0 cannot change this calculation when U is any old finite Lie input N(W). The [Lie projective duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) gives Ext¹_Γ(M,U)=D Ext³_Γ(U,M), which is zero by id_Γ M≤1. Every such first-arm extension splits. The detection statement above holds for every split nonzero kernel U, including modules outside the Lie construction.

## Canonical implications

The forward auxiliary comparison can be exact with a genuine product kernel. In this family the additional shifted coefficient evaluates at old vertex four and hence reaches every nonzero old module, in at most five steps. It kills the finite-projective-dimension property of the entire old lowering sequence. A nonsplit first arm over this M would require a kernel outside the finite Lie inputs.
