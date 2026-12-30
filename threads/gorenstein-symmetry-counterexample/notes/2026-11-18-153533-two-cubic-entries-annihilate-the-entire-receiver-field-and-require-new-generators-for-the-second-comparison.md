# Two cubic entries annihilate the entire receiver field and require new generators for the second comparison

Date: 2026-11-18T15:35:33+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Allow the extra generator at one to enter both terminal relations in the [cubic intermediate row](2026-11-18-153354-an-invertible-cubic-clears-the-first-field-kernel-and-the-second-comparison-forces-the-intermediate-simple.md). Over ℚ(t) two independent cubic entries give B⊗^L U=C⊗^L U=0 on a nonzero pointed receiver, while the graded Cartan determinant is one in the dimension-1567 ordinary realization below. Thus its first signed tensor is exactly i(J⊗^L U). Its second tensor still contains at least twenty intermediate simples in degree one, and both regular dimensions are infinite.

For any pair of cubic entries of this form over ℚ, a finite right side with persistent intermediate simple and one-dimensional receiver bottom requires at least three additional generators at one in the dual receiver. The lower bound is five if the bottom-generated submodule has a quartic relation. These conclusions hold as well after extension of scalars to ℚ(t).

## Removing the entire first field complex

Let ω=efhz, τ=efhs, ŝ=s−2z, B=G₀/zG₁ and Y=G₀/τG₄. The right z complex of Y is exact, since τ spans the cokernel at four in the z complex of G₀. Thus B⊗^L D Y=0. Use the [invertible cubic](2026-11-18-153354-an-invertible-cubic-clears-the-first-field-kernel-and-the-second-comparison-forces-the-intermediate-simple.md#a-cubic-that-pairs-all-degree-one-words) η=−efz−efh+(ef+hz)s, with sη=τ. Put θ=ehz. The presentation of C in G₀⊗k²⊕G₀⊕G₁ is

    u₀ ↦ (ρ(u₀),0,η),           u₁ ↦ (ρ(u₁),ω,tθ),

where ρ(u)=F₁(u)ŝ are the original two relations and k=ℚ(t). As before its kernel over R₀ is projective G₀⊕G₁. The map q to B uses the new bottom generator.

To compute RHom(C,Y), its sole differential sends (A,y₀,y₁)∈V*⊕Y e₀⊕Y e₁ to

    (Aρ(u₀)+y₁η, Aρ(u₁)+y₀ω+t y₁θ) ∈ (Y e₄)².

Both spaces have dimension eight. At t=0 the kernel is one-dimensional, spanned by y₁=s with the other entries zero. In fact Y e₁→Y e₄ by η is onto with kernel ks. The second coordinate at t=0 has rank three: besides the volume, the two coefficients of Aρ(u₁) span the cubic s directions complementary to e and h modulo τ and the volume. This follows from F₁(u₁)x=−ωD_xu₁, since D_eu₁ and D_hu₁ are independent and D_fu₁=0. Thus ehz s represents the one-dimensional cokernel. The coefficient of t takes the kernel generator to sθ=−ehz s in that cokernel. In bases adapted to the kernel and image the determinant has nonzero linear coefficient. It is therefore invertible over ℚ(t), and over ℚ for all but finitely many rational parameters. Hence Hom(C,Y)=Ext¹(C,Y)=0, proving C⊗^L D Y=0.

Take U=(D Y)² and M=I⊕S₁⁶⊕S₂¹²⊕S₃⁸⊕S₄⁷ with I=Je₀. Point α into one bottom line of U. Send I to the original column identically and into one D Y component by a nonzero map; such a map exists since Y⊗I=I₀ via its quartic presentation. Kill the simple summands. The vectors are u=(2,10,20,20,8) and m=(2,8,12,8,7). In the [graded determinant formula](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#the-dimension-and-graded-determinant), wᵀm=5, wᵀu=0, D₀m=−5u and rm=0 with r=3e₀ᵀ+e₁ᵀ−2e₄ᵀ. The determinant is one. The ordinary algebra has dimension

    83+(256+16·60)+(4+60)+117+3+(10+2·37)=1567.

The entire intermediate field and added old term vanish in Q(iU). At the second tensor the kernel bound below gives at least ten simple fields per copy of D Y. The fourth self-extension of B forces these summands into the forward regular resolution once T persists. Here B⊗M=0 and Tor₂(B,M)=k¹². Thus Q(iM) contains iU[2]¹² and QT=iM[1]; Q⁴T contains a shift of T. The opposite auxiliary evaluation on T has source (D M⊗^L M)[1] and target k[1], with dim End(M)>1. Both regular dimensions are therefore infinite by the [two evaluations](2026-11-18-153354-an-invertible-cubic-clears-the-first-field-kernel-and-the-second-comparison-forces-the-intermediate-simple.md#the-second-comparison).

## The two possibilities for a bottom-generated submodule

Now allow arbitrary cubics η,θ in the G₁ entry of the two columns, with the G₀ entries 0 and ω. Suppose iU is eventually killed and T persists. Finite right regular dimension in this row always implies eventual death of iU by Ext⁴(B,B)≠0. The pointed receiver V_α is then persistent by its triangle with iU and T. As in the [first comparison](2026-11-18-153354-an-invertible-cubic-clears-the-first-field-kernel-and-the-second-comparison-forces-the-intermediate-simple.md#all-receivers-with-a-cubic-in-one-relation), any ordinary kernel of g on U would give a summand T or V_α in Q(iU). Hence the connecting map

    Hom(G₀⊕G₁,D U) → Ext¹(R₀,D U)

must be injective. For every right submodule H⊂D U the corresponding map into Ext¹(R₀,H) must also be injective, by naturality and the injection on its Hom source.

Choose a single nonzero bottom generator and write H for its cyclic submodule. The G₀ entry forces its volume ω to survive. Its exterior words on e,f,h,z in each degree are independent, by multiplying any relation by complementary exterior forms. Write h_j=dim H e_j. If h₁=4 there is a relation s+l on the generator with l exterior. Moving s to the left in every word shows the whole cyclic module is spanned by exterior words, so h₄=1. The first comparison would inject a space of dimension five into Ext¹(R₀,H) of dimension at most two. Thus h₁=5. Now the first comparison needs at least six dimensions in Ext¹(R₀,H). For h₄≤2 the two terminal relations cannot supply them. If h₄=3, the formula dim Ext¹(R₀,H)=2h₄−2+dim Hom(R₀,H) forces dim Hom(R₀,H)=2. Every functional on the two original generators would then annihilate both quartic relations in H. Their four scalar contractions span a four-dimensional subspace of E₄: the exterior cubic contractions span Λ³W since x↦D_x identifies W with the full matrix algebra, and right multiplication by ŝ is injective on Λ³W. But the quartic relation space of H would have dimension only two.

Therefore h₄ is four or five. With five the cyclic module is G₀, since every earlier nonzero relation extends nontrivially to four by the top word pairing. With four there is a single quartic relation ξ, which is independent of ω. There can be no cubic relation: it has nonzero s coefficient γ∈Λ²W by faithfulness on pure exterior words, and its four right exterior products have s coefficients spanning γW of dimension at least two. A quadratic relation with nonzero s coefficient has an exterior product with nonzero cubic s coefficient, which is already excluded. Thus H is G₀ or G₀/ξG₄ with nonzero volume in the quotient.

## Terminal maps to any such quartic quotient

For H=G₀/ξG₄ with ω still nonzero one has Hom(R₄,H)=0. Write ξ=pω+νŝ with ν∈Λ³W nonzero. Under a map from R₄ the vectors w(u) at three have values a(u)+γ(u)ŝ with a(u) exterior cubic and γ(u) exterior quadratic. The relation w(u)ŝ=0 implies a=0 if p≠0, and a(u)=λ(u)ν if p=0. The images of b(u) are fixed by w(u)z=b(u). The s coefficient of the exterior arrow equations gives

    γ(u)x−γ(D_xu)z ∈ kν                    for every exterior x.

If νz=0, reduction modulo z makes γ(u) divisible by z. The products of its remaining linear coefficient with the three-dimensional space modulo z must span at most the one line of ν. A nonzero coefficient would have exterior products of rank two, so γ=0.

If νz≠0, choose its supporting three-plane P, complementary to kz, with Λ³P=kν. Write γ(u)=A(u)+b(u)z with A(u)∈Λ²P and b(u)∈P. For x∈P the z coefficient gives A(D_xu)=−b(u)x. If some b(u)≠0 then the image of A is precisely the two-plane b(u)P in Λ²P. That two-plane determines the line of b(u), so b has rank one and A is injective on its two-dimensional domain. For a nonzero u in ker b this would force D_xu=0 for every x∈P. The matrices annihilating u have dimension two, while P has dimension three. If b=0 then the ranges of the D_x for x∈P span k², so A=0. Thus γ vanishes in this case too.

Only p=0 can leave a(u)=λ(u)ν. If νz=0, some exterior x has νx≠0 and the exterior equation is λ(u)νx=0 because the volume survives, forcing λ=0. If νz≠0, use x∈P to get λ(D_xu)νz=0 and again λ=0. This proves the asserted vanishing. Hom(R₄,G₀)=0 was established by the [original terminal calculation](2026-11-18-153354-an-invertible-cubic-clears-the-first-field-kernel-and-the-second-comparison-forces-the-intermediate-simple.md#the-second-comparison).

## Additional generators needed at one

The second comparison on a right module Y′ is the [natural map](2026-11-18-153354-an-invertible-cubic-clears-the-first-field-kernel-and-the-second-comparison-forces-the-intermediate-simple.md#two-cubic-entries-and-a-cyclic-submodule-of-the-dual-receiver) from Ext¹(R₀,Y′)⊕Ext¹(R₁,Y′) into a quotient of Ext¹(R₄,Y′)². Its kernel dual supplies field simples in Q²(iD Y′), since B⊗^L J=0. On G₀ the dimension deficit is at least six. On H=G₀/ξG₄ as above the two source dimensions are at least six and twenty-eight, while dim Ext¹(R₄,H)=10·4−2(10+4)=12 by the terminal Hom calculation. Thus the kernel has dimension at least ten for any cubic pair. In particular this proves the claimed second return for the explicit receiver.

Suppose (D U)e₀ is one-dimensional and V′=D U/H. The map on Ext¹(R₀,−) from H to D U is injective, as V′ has zero bottom. The loss on Ext¹(R₁,−) has dimension at most dim Hom(R₁,V′)≤2 dim V′e₁. Naturality sends surviving kernel vectors into the kernel for D U. If that latter kernel vanished, the added space V′e₁ would therefore have dimension at least three for H=G₀ and at least five for H=G₀/ξG₄. These are genuine extra generators at one since H already contains the entire bottom and its arrow images.
