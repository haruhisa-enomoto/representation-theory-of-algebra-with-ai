# A source with unchanged original tensor forces infinite left dimension for every intermediate row

Date: 2026-11-18T16:38:00+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

On the rational five-vertex construction with projective column P₀ and B e₀=k suppose that

    f_J:M→I=Je₀ is onto,      J⊗f_J:J⊗M→J⊗I is an ordinary isomorphism,
    B⊗M=B⊗J=0 in ordinary degree,      dim End_Γ(M)>1.

Then every intermediate row C, original projection g:C→R₀, pointing, receiver and added first product give infinite ordinary left regular injective dimension. For the [1343-dimensional mixed-bottom construction](2026-11-18-163506-a-returning-module-on-three-vertices-and-the-second-field-for-mixed-bottom-relations.md) this closes both regular dimensions for *every* intermediate row, including those with no bottom component and no projective summands. The right dimension there follows separately from the receiver quotient onto I.

## The ordinary field in a signed orbit

As in the [third-step field argument](2026-11-18-163506-a-returning-module-on-three-vertices-and-the-second-field-for-mixed-bottom-relations.md#two-independent-returning-field-vectors), start at iM. Let xₐ,vₐ denote ordinary homology in the old and field components of Qᵃ(iM) and Wₐ the image of vₐ in (xₐ)₀. Right exactness and the stated hypotheses give, starting with W₀=0,

    xₐ₊₁=J⊗(xₐ/Wₐ),       vₐ₊₁=C⊗xₐ.

Indeed B kills M, and it kills all the subsequent old terms because it kills J in ordinary degree. The original product is onto I, so the image of the signed source in Jxₐ is exactly the image induced by the bottom submodule Wₐ. The structural map on the new ordinary field is g⊗xₐ into (Jxₐ)₀ followed by the quotient to (xₐ₊₁)₀.

Any nonzero kernel in vₐ→(xₐ)₀ splits off an unshifted T in Qᵃ(iM). Indeed the field splits over k and P₀ is projective. Since QT=iM[1], T occurs shifted in a positive power of itself. Finite left regular dimension would then identify End(T) with End(QT) by the regular Hom comparison on a recurring summand, but End(T)=k and End(QT)=End(M). It suffices to produce one such kernel.

The [bottom-vector argument](2026-11-18-163506-a-returning-module-on-three-vertices-and-the-second-field-for-mixed-bottom-relations.md#two-independent-returning-field-vectors) does this whenever g(C)₀≠0. If g is nonzero with zero bottom image, factor it through C′=C/(C e₀)Γ. Replacing C by C′ in the displayed ordinary recursions leaves every old term and every Wₐ the same: C⊗xₐ surjects onto C′⊗xₐ for every a, and the added term is zero. A nonzero kernel for C′ thus gives one for C. We may assume the row has zero bottom and let r be its first nonzero vertex.

## A generator at vertex one

Identify x₁=JI through the hypothesized isomorphism. Its bottom is S⊗I₀ of dimension four, where S=k² is the original coefficient. Also dim JI=(4,8,4,0,0). If r=1 then v₁=C⊗M surjects onto C⊗I=C₁⊗S. Under the identification of x₁, its structural map factors through this surjection. A failure of injectivity already gives T. Hence it suffices to consider the case that the map from C₁⊗S into S⊗S is injective. In particular dim C₁≤2.

If dim C₁=2 its image W₁ is the whole bottom and (x₂)₀=0. Yet v₂=C⊗JI is nonzero. The inclusion of the bottom of I induces I⊗ₖI₀→JI, an isomorphism on the bottom, since the original terminal relations see no terminal space in I. Applying g at one to this submodule gives W₁⊗I₀ inside R₀⊗JI. Hence the second field has a kernel.

For dim C₁=1 let c generate that space, with image γ=(γ₁,γ₂) in the two free copies of the original space E₁ of degree-one words. Suppose these two words are independent. Then c has no linear right annihilator. In fact for every nonzero y∈E₁ the left annihilator of y inside E₁ has dimension at most one. Filter by the count of s letters: in the associated graded exterior algebra on five letters the kernel of degree-one wedge with the leading letter of y is one-dimensional. The same upper bound holds in the filtered algebra. Since R₀ is free below degree four, γ₁y=γ₂y=0 would contradict independence. Through vertex two the right cyclic module on c is therefore free. Any extra generators at two have images complementary to its five arrow images. The tensor C⊗JI contains a vector space copy of (JI)₁ of dimension eight, since JI has zero spaces above two and only this two-vertex restriction of C enters. The bottom of x₂ has dimension four, equal to 2(dim(JI)₀−dim W₁) because JI/W₁ is supported through two. The second structural map cannot inject.

If γ₁,γ₂ are dependent, write γ=t⊗a with nonzero t∈S and a∈E₁. Injectivity on C₁⊗S forces the action of a on I to be invertible. Thus W₁=t⊗S. The image of C⊗JI in R₀⊗JI contains W₁⊗I₀, by the same inclusion I⊗I₀→JI. Passage to (x₂)₀ kills S⊗W₁. These spaces intersect in t⊗t⊗S, which gives a kernel at the second field. This exhausts the rows starting at one, with arbitrary additional higher generators and relations.

## Generators further up the quiver

For r≥2, C⊗I=0. If C⊗M≠0 its map to (JM)₀ is zero by J⊗f_J, giving T at once. Otherwise the first ordinary field is zero. Before the next field the old tensors are JᵃI=Jᵃ⁺¹P₀, starting at a=1. Up to JʳP₀ these tensors are ordinary in the derived category, since at each preceding step the original rows have their relations only at four and the input is supported below four. The top of JʳP₀ is at r with space S^{⊗r}, and its bottom is another copy of S^{⊗r}. The first nonzero field in this part of the orbit is

    v_r=C⊗JʳP₀=C_r⊗ₖS^{⊗r}.

For a nonzero c∈C_r, its structural map on the corresponding top tensors is given by evaluating the two degree-r words representing g(c) in R₀. For r=4 the representatives are taken modulo the two original terminal relations; any pair of lifts suffices.

We give the required evaluation on SymʳS⊂S^{⊗r}. In the [right-projective presentation of J](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md#bimodule-and-tor-e5e13-pages-68) write w for a generator raising the vertex by one and b for a generator preserving it. Thus the top of JʳP₀ consists of r successive w's. For an exterior letter x the crossing rule sends xw to −wx+bDₓ, and xb to bx with the unchanged exterior action on the remaining factors. Multiplying r pure exterior letters takes the top to the bottom by the alternating sum over assignments of their D matrices to the r different slots. One sees the sign by moving a letter past each still unconverted w. Terms with an exterior letter reaching the original P₀ without converting a slot vanish. Permuting the slots at the output therefore gives the sign of the permutation on a symmetric input. The image lies in ΛʳS.

An old word with final s kills the same symmetric inputs. Indeed crossing s past a w gives the term −ws and terms −w(C_x) x, with no b term since D_s=0. Each of these latter terms converts a later w to b by the exterior rule, summing the two-slot operator Σ_x C_x⊗D_x. The signs count the intervening w's and are independent of x. The s which reaches the original P₀ acts by zero. With the stated two-by-two matrices one has Σ_x C_x⊗D_x=2(1−τ), where τ exchanges the two slots. Every such summand kills SymʳS. All degree-r words have normal form a pure exterior term plus a term ending in s.

For r≥3 the exterior output is zero on SymʳS since dim S=2. For r=2 each of the two word components takes Sym²S into Λ²S, so their joint image on this three-dimensional input has dimension at most two. In every case a nonzero field vector maps to zero. This gives T for all rows whose first vertex is at least two.

## Zero original projection

When g=0, Q(iX) contains i(J⊗^L X) as a direct summand for every old X. The input has zero field, and its output structural map has zero original component. In particular, with the raising modules L_n=N(V_n,n+2), the original tensor consists of L_{n+1} and L_{n+1}[1] as direct summands. The [raising calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md#two-actions-of-the-central-element) gives both homology modules. The connecting class lies in Ext²(L_{n+1},L_{n+1})=0: the Lie cohomology in degree two reduces to degrees one and two for sl₂ with finite coefficients, both zero by the Whitehead lemmas. Thus arbitrarily high powers of iL₀ contain iL_n at the corresponding depth. If the left regular dimension were finite, naturality of the Hom comparison at that depth would identify End(iL_n)=k with End(Q(iL_n)), which has at least two independent summand projections. This excludes finite left dimension for g=0 independently of the conditions on B, M and U.

## The balanced nonsplit source

In the mixed-bottom construction the kernel of M→I is filtered by L=N(k,0) and its two deleted modules Pℓ. The ordinary tensor with J kills L and each of its quotients, so J⊗M→J⊗I is an isomorphism. The two other ordinary vanishings were established for the mixed bottom row. Also M has nonscalar endomorphisms: each embedded Pℓ has a three-dimensional space at one and zero bottom, hence a simple submodule S₁ there. Composing M→I with a nonzero top quotient I→S₁ and then this embedding gives a nonzero endomorphism with square zero. The theorem applies with every C,g,q. The receiver still surjects onto I and the same B has Ext²(B,B)≠0, so the independent interval test gives infinite right dimension for every row as well.

## Canonical implications

Changing the intermediate row alone cannot yield a counterexample on this balanced source. The proof uses the ordinary map J⊗M→J⊗I, so a nonzero kernel that already survives one ordinary original tensor changes this obstruction. The symmetric tensors at the first occupied vertex give the explicit test for such changes.
