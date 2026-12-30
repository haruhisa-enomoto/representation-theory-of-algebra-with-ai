# A single added row lifts every missing positive class and a quartic receiver passes the graded test

Date: 2026-11-18T16:14:14+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

On the proper original projection with simple quotient one can lift the entire kernel of every positive original field comparison for every old input. A dimension-3400 rational ordinary realization has graded determinant one, a receiver of projective dimension one with zero derived tensor by the added coefficient, and a nonzero original first product. Its remaining obstruction is the first Tor of the receiver at Lie weight one. That Tor cannot be covered by any first product with one-dimensional source bottom on this receiver.

## A row constructed from the quotient square

Use the [proper original projection](2026-11-18-161205-a-proper-image-removes-the-cyclic-point-returns-and-a-rank-two-relation-eliminates-the-higher-source-syzygies.md) C₁=ker(R₀→S₀ʳ), given by a nonzero bottom functional ℓ. Here Sᵢʳ and Sᵢ denote right and left simples. Let Z be any cyclic one-generator quotient of G₀ whose relations are terminal and include the projections under ℓ of the two quartic relations of R₀. There is a commutative diagram of exact sequences

    C₁ → R₀ → S₀ʳ
     ↓    ↓      ║
    E  → Z  → S₀ʳ

with E=rad Z. The middle map acts by ℓ at zero. Write q_E:C₁→E for the induced map. For every ordinary left input X and every j≥1, the two maps from Torⱼ(C₁,X) to Torⱼ(R₀,X) and Torⱼ(E,X) are jointly injective. The original kernel is the connecting image of Torⱼ₊₁(S₀ʳ,X). Its image under q_E is the other connecting map on the same group, which is injective since pd Z≤1. Projective extra summands on C have no positive Tor. Adding the same right summand to C and B with identity as added projection preserves joint injectivity. The construction works independently of the pointing and first product.

For instance take Z=G₀ divided by the two projected quartic relations. These relations are independent. Their cubic s coefficients are ℓF(u), whose wedge with x is −ωℓDₓu for ω=efhz. The matrices Dₓ span End(k²), so the coefficient can vanish only for u=0. This uses the [explicit original row relations](2026-11-18-155943-proper-images-from-the-original-rows-and-the-fifth-opposite-tensor-of-the-terminal-row.md#intermediate-modules-generated-at-zero). Thus dim E=(0,5,10,10,3). Put C=C₁⊕G₄, B=S₀ʳ⊕E⊕G₄ and let q send C₁ by q_E and G₄ by the identity. Take F=N(k,0), W′=F/P₀, U=P₀⊕W′ pointed into P₀ and M=A₀⊕V²⊕P₀² from the [rank-two source calculation](2026-11-18-161205-a-proper-image-removes-the-cyclic-point-returns-and-a-rank-two-relation-eliminates-the-higher-source-syzygies.md#a-rank-two-matrix-of-relations). The joint projection now lifts the ten missing classes of that calculation. The added and intermediate rows have zero alternating sum and the receiver and source have vectors v and 2v respectively, where v=(1,4,6,4,1)ᵀ. The determinant is one.

On this first choice of receiver, G₄⊗W′≠0 and the inflated summand iW′ of either pointed or unpointed input survives. Indeed Q(iW′) contains iW′⊗ₖ(B⊗^L W′) as a direct summand because the receiver pointing lands in P₀. The higher self-extension Ext⁴(S₀ʳ,G₄) of B forces one of these inputs to vanish for finite right dimension. One also sees the failure at weight one. The right Lie test H₁=D L₁ has total homology dimension four on U, since it kills F and gives k² on P₀. On A₀ its Euler characteristic is eight by the resolution P₀¹⁰→P₃²→P₄². Thus H₁⊗M cannot map isomorphically onto H₁⊗U. The opposite recurrence and its old entry through a killed A₀ summand apply as in the rank-two example when the product is zero on A₀ and nonzero on an original bottom line. The ordinary dimension is 83+(256+16·30)+(4+16)+60+1+(10+2·32)=974.

## Making the added row annihilate the entire receiver

Now use Z=G₀/(G₀e₄), so E has vector (0,5,10,10,0). Set B₀=G₀/(z−h)G₁ and L=(S₂ʳ)⁶⊕(S₃ʳ)⁶. Use

    C = C₁ ⊕ G₄ ⊕ L,
    B = B₀ ⊕ E ⊕ L ⊕ (S₁ʳ)¹¹ ⊕ (S₂ʳ)²⁰ ⊕ (S₃ʳ)⁴.

Use the original inclusion on C₁ and zero elsewhere for g. Use q_E on C₁, the identity on L and the terminal inclusion G₄→B₀ for q. The diagram proves joint injectivity on every positive Tor against every old input, including both the old regular targets and the source. The original image is proper with simple quotient as before.

Let τ=efh(s−3z) and U=P₄/τP₀, pointed by the class of ω in U₀. Both B e₀ and B e₄ are one-dimensional. On B₀ the pure quartic term of τ vanishes and the complementary cubic efh before s survives, so B⊗^L U=0. The two-term presentation also gives pd U=1. In particular every ordinary quotient of U is invisible to ordinary tensor by B. On the other hand C⊗^L U has at least eight dimensions in ordinary degree since dim C e₀=1 and dim C e₄=9.

The row vectors are b=(1,20,42,24,1)ᵀ and c=(1,10,26,26,9)ᵀ, both with zero alternating sum. Set u=dim U=(4,10,10,5,1)ᵀ and m=l v−4u for an integer l giving nonnegative coordinates. These multiplicities were chosen to cancel the graded determinant coefficients. Specifically put a=bᵀG⁻¹, r=cᵀG⁻¹, D₀=J_cG⁻¹ and F_y=(1+yD₀)⁻¹ for the original Cartan and ideal matrices. For j=0,1,2,3 the columns G⁻¹D₀ʲu are respectively

    (−1,0,0,0,1),    (6,−2,0,0,2),    (−12,8,−4,0,4),    (8,−8,8,−8,8),

and D₀⁴u=0. Hence aF_yu=32y−16y²=4y rF_yu, while aF_ym=−4aF_yu and rF_ym=−4rF_yu by the two alternating sums. The [graded determinant formula](2026-11-18-160807-a-pointed-receiver-dies-while-its-old-restriction-persists-and-the-reciprocal-kernels-disagree.md#the-obstruction-for-arbitrary-rows) now gives p(y)=1 for every such l.

## The surviving degree at the first Lie weight

Let Hⱼ=D N(Vⱼ,j+2) be the right lowering tests. Multiplication by τ from Hⱼ e₀ to Hⱼ e₄ is dual to its action from the top to the bottom of the left Lie module. Only the z component of the Chevalley–Eilenberg differential on a generator contributes after efh. Thus the map is multiplication by j−1 in the volume coordinates. It follows that H₀⊗^L U=0 and H₁⊗^L U has dimension two in each of degrees zero and one.

The added coefficient has Ext²(B,B)≠0. In fact the fifteen quadrics give dim Ext²(S₁ʳ,S₃ʳ)=15, and both simples occur in B. The [higher added tensor splitting](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation) therefore forces eventual Q-vanishing of iU or Vα under finite right dimension. This first vanishing uses only the self-extension of B. Either input has a nonzero field at its first step since C⊗^L U≠0. If f_J=0, every old transition retains its original J tensor as a direct summand, so eventual vanishing forces a derived J power to kill U. This is impossible since H₁⊗^L U≠0 and H₁ has unshifted predecessors of all lengths.

For f_J≠0 the [last-field comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#the-last-field-and-the-first-two-weights) applies directly to the eventual vanishing of this first input. Since H₀⊗U=0 and the last field is at positive depth, it requires the actual map H₁⊗f_U:H₁⊗^L M→H₁⊗^L U to be an isomorphism.

Every nonzero submodule of U meets U₀. To prove this first consider an element at one, represented in P₄ by a nonzero cubic γ+βs. If β≠0 the exterior products on its s coefficient span at least two dimensions since a nonzero two-form in four variables has wedge map of rank at least two. If β=0, a nonzero exterior multiple of γ and the product sγ are independent, by their s coefficients. Hence the five left products span at least two dimensions in the old bottom and cannot all lie in kτ. Every nonzero higher element of P₄ extends by left multiplication to a nonzero cubic. In normal form one can wedge the nonzero s coefficient, or the pure exterior coefficient when there is no s term, to the required degree. Quotienting by τ changes only the bottom. This proves the claim for every submodule of U.

Suppose dim M₀=1. A nonzero f_J has image a bottom line in I since any nonzero image at one generates all of the two-dimensional original bottom. The bottom epimorphism splits, so M=P₀⊕M′ with M′₀=0. Every map M′→U is zero by the preceding paragraph. Thus f_U factors through P₀ and is zero on first Tor with H₁. It cannot cover the two-dimensional first Tor of U. Finite right regular dimension is therefore impossible for every module and product with this bottom dimension, even though both positive field projections taken together are injective at every input.

At l=17 the vector is m=(1,28,62,48,13)ᵀ. For an explicit ordinary realization use the semisimple source of this vector and map its P₀ summand nontrivially to I and to the pointing of U. The other simple summands have zero product. In particular C⊗^L S₄≠0 from the degree-three extension into G₄ established for C₁. The killed S₄ summand therefore makes (Q′)²D T contain a shifted D T. At the bottom old input D I⊗^L S₄≠0 since χ(S₄,I)=70 by the inverse Cartan matrix. The killed summand maps trivially to the ordinary regular target after its positive shift, giving the opposite recurrence. The block dimensions are 83+(256+30·88)+(4+30)+72+1+(10+2·152)=3400, with both regular dimensions infinite.

## Larger source bottoms and the ordinary factorization

In fact finite right dimension requires f_J to be onto I at every source size on these rows. Write κ:I→L₁ for the [first raising embedding](2026-11-18-155633-the-first-raising-module-detects-every-original-product-and-the-receiver-must-die-over-the-old-base.md#an-embedding-into-the-first-raising-module). The last-field comparison supplies a nonzero h:U→L₁ with h f_U=κ f_J. Consider the central self-extension of L₁ obtained by acting by 3+ε on V₁⊗k[ε]/(ε²). Its pullback by every nonzero h is nonzero. Indeed h takes the generator at four to some v₁≠0 and any lift of that vector is sent by τ to εωv₁, contrary to the defining relation of U. Since H₁⊗f_U must be an isomorphism, pullback by f_U is an isomorphism on Ext¹ into L₁. Thus the same central class pulls back nontrivially by κ f_J.

On every proper submodule I′ of I the restriction κ|I′ lifts across the central deformation. This is immediate if I′ is supported at zero. Otherwise I′₀=k² and I′₁ is a single line. In the notation E₁₂,E₂₁,H for the standard sl₂ matrices, the undeformed embedding uses A=E₁₂−E₂₁ at zero. Lift to A+εB there and define the map at one by its wedges as in the embedding. The remaining s condition on I′₁ is

    (2E₁₂ B E₁₂+2E₂₁ B E₂₁+H B H+3B)|I′₁ = −A|I′₁.

The matrix on the left ranges over all symmetric two-by-two matrices. Its diagonal is four times the diagonal of B and its off-diagonal is twice the sum of the two off-diagonal entries of B. Evaluation of symmetric matrices on a fixed nonzero vector is onto k². Thus the lift exists on the line, as claimed. The nonzero central pullback forces im f_J=I.

There is an explicit larger source realizing the module factorization onto I. Choose the highest-weight basis vector v₁ in V₁, let h take the generator of U to v₁, and put N=h⁻¹(κI)⊂U. At one the image of h consists of all cubics on the v₁ coordinate and all cubics divisible by f on the second coordinate. It contains κ(I₁), since the second coordinate of its wedge with f is the row (0,1)A D_f=0. At zero the image of h is all of L₁₀. Thus N→I is onto, and its inclusion into U realizes h f_U=κ f_J.

This source still misses the homological isomorphism. In exterior normal form the kernel N₀ of h is generated at two by r=f(s−h_ext−3z), where h_ext denotes the exterior letter h. Indeed (γ+βs)v₁ has first component γ+β(h_ext+3z) and second component βf. In U the terminal relation removes e h_ext r, which agrees with τ up to sign. One has f r=0 and s r=(3h_ext+3z)r by the exterior differential. In the complex for H₁⊗N₀ the two independent vectors e r and h_ext r at one, each with two coefficient directions, are cycles. All e,f,h_ext products on them vanish, and the 3z term cancels in the differential s minus the transposed weight-one coefficients. The incoming term from vertex two has dimension two. Hence dim Tor₁(H₁,N₀)≥2.

The sequence N₀→N→I injects this Tor₁ into Tor₁(H₁,N) because Tor₂(H₁,I)=0. If H₁⊗N→H₁⊗U were an isomorphism, the nonzero central pullback just proved would also force a nonzero map Tor₁(H₁,N)→Tor₁(H₁,I). This leaves at least three dimensions in Tor₁(H₁,N), whereas Tor₁(H₁,U) has dimension two. The pullback onto the full original column therefore fails for a different reason from the one-dimensional source.

## Canonical implications

The added radical of a terminal quotient universally lifts the positive kernel on the proper original row. A determinant-one realization can simultaneously make the added coefficient kill its receiver in all degrees. For the displayed quartic receiver, finite right dimension requires the first product to cover I and induce an isomorphism at Lie weight one. The ordinary pullback onto I introduces an excess first Tor class.
