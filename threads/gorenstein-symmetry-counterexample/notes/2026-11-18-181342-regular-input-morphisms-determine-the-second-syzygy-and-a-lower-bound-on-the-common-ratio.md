# Regular input morphisms determine the second syzygy and bound the common ratio

Date: 2026-11-18T18:13:42+09:00
Agent: Codex /root
Status: proved/agent using the exact rational module dimensions in the preceding construction. Independent audit and owner check are deferred.

Let E=D T be the intermediate right projective simple, let Q′ be signed right tensor, and suppose (Q′)ⁿE≠0 for every n. Let W₁,W₂ be old regular input summands and j≥1 such that Extʲ(JP,W₁)=Extʲ(JP,W₂)=0. For a map h:W₁→W₂, finite left regular dimension requires

    rank Extʲ(M,h) = t · rank Extʲ(U,h),

where t is the common ratio of the positive extension dimensions when some receiver group is nonzero. If the map on the receiver is zero, the map on the source is zero. These assertions also apply to finite direct sums of the indicated input summands.

Indeed the degree-j field map Eˢ→(Ind B)ᵈ used in the [common ratio proof](2026-11-18-175712-proportional-extension-dimensions-on-regular-inputs-exclude-the-entire-cubic-source-vector.md#a-common-ratio-for-positive-extension-groups) is given by the first product f_U on the duals of Extʲ(M,W) and Extʲ(U,W), with its ordinary coefficients in B⊗P. This description is natural in W, independently of the splittings used to exhibit each block. The two blocks become isomorphisms after a common sufficiently large power of Q′ under finite left dimension. The horizontal maps induced by h between these isomorphisms are the dual scalar matrices of the two Ext maps, tensored respectively with (Q′)ⁿE and (Q′)ⁿInd B. On total homology their ranks are the products of the scalar ranks with the dimensions of those two objects. Commutativity makes the ranks equal. The ratio of these dimensions is t by the dimension calculation, since (Q′)ⁿE≠0.

## The transposed-column receiver

Take the rational coefficients and dimension vector of the [four-ratio construction](2026-11-18-181240-a-transposed-column-matches-four-regular-ratios-and-an-embedded-standard-column-forces-a-kernel.md). Thus U=F′⊕P₀²⊕W⊕X³, with W the transposed two-dimensional column shifted to vertices one and two, and m=(28,8576,6792,36,0). For every left-finite realization of these coefficients and m there would have to be an integer t≥1170 such that

    Ω²Γ M ≅ P₀⁵²ᵗ.

To see why the syzygy is supported at zero, first use vanishing of the receiver and original groups into P₀ and I in degrees at least three. Finiteness gives the same vanishing for M, by the survival of E and the signed field kernel. The exact sequence 0→P₀²→I→S₁²→0 also gives Ext³(M,S₁)=0. The third old projective term has generators only at zero or one by directedness, hence pd M≤2. Write i:P₀²→I for the bottom inclusion. Every second syzygy of U is supported at zero, by the two quadratic annihilators for F′ and the support of W,X. Thus Ext²(U,S₁)=0 and Ext²(U,i) is onto. The rank comparison makes Ext²(M,i) onto as well. The long exact sequence now gives Ext²(M,S₁)=0. Since m₄=0, the generators of Ω²M lie only at zero or one. This syzygy is projective and only P₀ can occur. Its multiplicity is dim Ext²(M,P₀)=52t.

Set eⱼ(Y)=dim Extʲ(M,Y). The pairs at P₀ and I give e₂(P₀)=52t, e₂(I)=67t. Their coprime coefficients make t an integer. Since W₀=0, one has Ext¹(JP,W)=0 and Ext²(U,W)=0. Hence e₁(W)=33t and e₂(W)=0. The old Euler vector (57768,−24844,6612,36,0) gives

    e₁(P₀)=52t−57768+e₀(P₀),
    e₁(I)=67t−65848+e₀(I),
    e₀(W)=33t−36464.

Every first extension of M into I must be reached by the product. All classes from JP and F′ come from first extensions into P₀² by applying i. For JP this uses its bottom projective relations. For F′ it follows from the minimal resolution, since I₂=I₄=0 and its two bottom relations account for all four first classes. P₀ and X have zero first group into I. The remaining summand W has three first extensions into I. Pullback along all maps M→W can contribute at most 3e₀(W). Consequently

    e₁(I) ≤ 2e₁(P₀)+3e₀(W),     159080+e₀(I)−2e₀(P₀) ≤ 136t.

The inclusion i is monic, so e₀(I)≥2e₀(P₀). Thus t≥19885/17, giving t≥1170. In particular at least 60840 copies of P₀ would be required in the second old syzygy. The four matched comparisons of the earlier source have t=1152, already too small even before its fifth group is evaluated. [Exact receiver groups](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

## Canonical implications

The ranks of maps between regular extension groups must scale by the same constant as their dimensions. For the transposed-column construction this restricts every possible source of the given vector, including nonsplit replacements, to a projective second syzygy at zero with the stated minimum multiplicity.
