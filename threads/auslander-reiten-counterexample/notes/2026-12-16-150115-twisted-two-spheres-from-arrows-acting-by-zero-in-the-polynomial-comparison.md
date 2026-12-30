# Twisted two-spheres from arrows acting by zero in the polynomial comparison

Date: 2026-12-16T15:01:15+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

A single extra arrow in the ordinary comparison of two polynomial extension rings gives a pure-boundary two-sphere. Scaling the arrow induces the same scaling on its top class, and the equation for the action of the arrow supplies the twisted Hochschild lift. In particular there is such a sphere over **every field with a unit of infinite order**, including 𝔽₂(t), directly from the handbook three-sphere. The example uses no supplied Type II witness, returning orbit or dg localization for realization. It answers the structural conditions in [ARC-Q03(2a)](../QUESTIONS.md#arc-q03). The size below is relative to the polynomial input. The construction from the handbook can be large.

## Statement

Use finite right modules. Let R be finite-dimensional with a character s such that

    RHom_R(s,R)=0,                 Ext*_R(s,s)=k[u],      |u|=2.

Put r=dim R. For every n≥1 there are an ordinary algebra A and module X with

    dim A=26r²+(19+2n)r,           dim X=4r+3,
    RHom_A(X,A)=0,                 Ext*_A(X,X)=k⊕V,       V=kⁿ in degree 2.

The positive ideal squares to zero and the full self-algebra is formal. An n-dimensional space of arrows acts by zero on X. Arbitrary invertible changes of these arrows give automorphisms σ preserving X. The induced action on V is the pullback action on linear forms on the arrow space. With A_σ the regular bimodule twisted on the right, evaluation gives a surjection

    HH²(A,A_σ) → Ext²_A(X,X^σ) = V,       X^σ=X⊗_A A_σ=X.

For n=1 and σ scaling the extra arrow by q of infinite order, the corresponding nonzero lift η gives an ordinary square-zero extension A⋉_η A_σ over which X itself is exceptional of infinite grade. Its dimension as an algebra is 52r²+42r. The input R over such a field can be obtained from the [112-dimensional cubic by a difference of two twists, §6](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md#6-the-polynomial-is-the-connecting-map). In that instance the same q can be used on both original circles, in the two twists and on the new arrow. The two-sphere is formed directly at the polynomial comparison, before the step that would make an exceptional extension.

## 1. The mixed group

Use the [two-cycle comparison and its regular targets, §§1–2](2026-12-16-142228-the-same-eight-dimensional-mark-and-path-fibre-with-a-variable-regular-dual.md#1-the-two-cycle-with-one-more-vertex), taking the parameter a=0. We spell out the modification. Let H be the radical-square-zero two-cycle with distinguished idempotent f, U its right simple there, and P=k[w]/(w²−w). Write λ(1)=0, λ(w)=1, μ(1)=1, μ(w)=0. Write E for the vector space of n additional arrows, and ι for the original arrow. Use

    J = [ H   Hf⊗(kι⊕E) ].
        [ 0       k      ]

In a right module (N,D) each of the arrows specifies a map Nf→D. Take exact functors from H-modules to J-modules

    D₁(N)=(N,0),
    D₂(N)=(N⊗P,Nf)

where one cycle arrow is multiplied by w on N⊗P, the ι map is 1⊗λ and all E maps are zero. Define v:D₁U→D₂U by the constant component. The triangle computing derived maps from D₁U into D₂U gives the fibre of

    RHom_H(U,U⊗P) → Homₖ(kι⊕E,k).

The equation at ι is λ in degree zero, and the other equations are zero. Indeed use the induced module at the old column surjecting to D₁U, with kernel the n+1 copies of the new projective. The mixed maps are consequently

    degree 0         k·v
    degree 1         DE
    degree 2m>0      tᵐ P
    other degrees    0,

where D denotes k-duality and t is the period of U. In positive even degrees the source and target period powers on v give 1 and wᵐ=w in P. For these assertions restriction to H is an isomorphism in degree ≥2, and the generator is the splice of the two cycle arrows, so multiplying one by w gives exactly w on the period.

## 2. The ordinary module and its regular dual

Here are the remaining data in full to specify A. Choose the opposite extension 0→s→V₀→ker(R→s)→0 for u, writing i:s→V₀ for its inclusion. Put B=End_R(R⊕V₀), S=D Hom_R(s,R⊕V₀), and F the restriction along H⊂B given by the two projection idempotents and the maps V₀→R, R→s→V₀. The cited comparison proves

    [s,V₀]=k·i,      [S,B]=0,        F(S)=U,       [S,S] → [U,U] an isomorphism,

with brackets denoting derived maps in all degrees. It also gives the following two exact functors. For T=s,V₀ let J_T=[R,DT;0,k], L_T=D(J_T e_new) and ρ_T the restriction to R. Set

    A₁=B⊗J_s,            Z₁=S⊠L_s,           F₁=(D₁ F)⊠ρ_s,
    A₂=B⊗J_{V₀},         Z₂=S⊠L_{V₀},        F₂=(D₂ F)⊠ρ_{V₀},          A₀=J⊗R.

Use the three diagonal blocks A₁,A₂,A₀ of A and the only off-diagonal blocks Mᵢ=Fᵢ(Aᵢ) in positions (i,0). Then

    X=(Z₁,Z₂,W),       W=F₂Z₂,     F₁Z₁ → W by v⊠i,      F₂Z₂ → W by id.

Indeed [F₁Z₁,F₂Z₂] is the mixed group in §1 tensored with k·i. The self-maps of X are the homotopy fibre of the difference of the two endpoint actions

    RHom(Z₁,Z₁) ⊕ RHom(Z₂,Z₂) → RHom(F₁Z₁,F₂Z₂).

This follows by presenting X by the two induced modules with kernel induced from F₁Z₁ at the overlap. In degree zero the difference is onto with kernel the diagonal. In every positive even degree the two columns form a basis by §1. There are no odd endpoint groups. Thus the only remaining reduced term is DE shifted from degree one to degree two. Its representatives are linear functionals on E since the cokernel at the new vertex quotients out just the ι coordinate. Formality follows by taking a strictly unital minimal model, since a product on positive inputs of arity l≥2 would have degree l+2.

Both [Zᵢ,Aᵢ] vanish by [S,B]=0. Moreover [F₁Z₁,A₀⊕M₁⊕M₂]=0 since each target has regular R as last factor, while F₁Z₁ has s. The same induced presentation therefore gives [X,A]=0. Thus the singular comparison is an isomorphism and X is pure-boundary. The new arrows have added 2nr to the algebra dimension without changing the marked spaces or the off-diagonal blocks. Explicitly the dimensions of A₁,A₂,A₀ are 4r(r+2), 4r(2r+1), (7+2n)r and those of M₁,M₂ are 4r²,10r². The three components of X have dimensions 2, r+1 and 3r.

Changing E by any invertible map, and acting identically elsewhere, is an automorphism σ because both Mᵢ kill the additional arrows. It fixes X literally. Pullback of right modules via σ sends a linear functional on E in the above calculation to its precomposition with σ, so the asserted action on Ext² follows. In particular a scalar q acts by q.

## 3. A cocycle and the obstruction at a common vector

Let L=Hf⊗E⊗R inside A₀. It is the ideal generated by the additional arrows. For ℓ∈DE define a normalized Hochschild two-cochain α with values in A_σ. Its only nonzero component is

    M₂ ⊗ L → M₂ e_new.

For b∈E use the alternative arrow map ℓ(b)(1⊗μ) on D₂, with the R coordinate unchanged. More precisely, write the H part of M₂ as N⊗P, using N=F(B) and including the regular R factor by external tensor. For m in this part and l=hf⊗b⊗r' put

    α(m,l)= ℓ(b) (1⊗μ)(m·hf) ·r'.

Use the actual H action on N⊗P, with the designated arrow multiplied by w. The result is in the new-vertex part Nf with the R factor. This formula is natural for the H input and hence A₂-linear on the left. It is balanced over H⊗R and commutes with the right R action at the new vertex. These are exactly the three possibly nontrivial identities in the Hochschild differential: the slot before m, the slot between m and l, and the slot after l. In more detail M₂L=0, the product of an old H-side entry with L stays in L, and on the right of L or of the output only the new-vertex R acts. That action is fixed by σ. The original ι ideal has no products into L, and the output cannot act on a second arrow. This proves the cocycle identity also for the twisted coefficient.

The evaluation on X is the ordinary bar cocycle (x,a,b)↦xα(a,b). Here is a direct way to see that every nonzero ℓ gives a nonzero class. If it were a coboundary, write g(x,a) for a bounding cochain. At (x,m,l) with m∈M₁ or M₂ and l∈L the only surviving term of its differential is

    g(xm,l),

since ml=0 and X^σ L=0. For m∈M₁ the required value is zero. Hence g(−,l) vanishes on the entire image of v⊠i in W. For m∈M₂ the action map onto W is the identity under induction, and the required value factors through W by naturality of the alternative arrow map. Choose b with ℓ(b)=1 and use l=f⊗b⊗1. On the image of v⊠i this gives the nonzero map i, since μ(1)=1. The two prescriptions disagree on the same subspace. This contradiction proves injectivity of the composite DE→HH²(A,A_σ)→Ext²_A(X,X^σ), hence the claimed surjectivity.

## 4. Contraction and grading

Take n=1 and ℓ nonzero. Give A⊕A_σ the ordinary square-zero extension multiplication defined by α. Denote the result by Λ. The [twisted stage calculation, Theorem 5](2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md) gives the two rows and differential

    k[u] ⊕ c k[u],         |u|=1, |c|=2,
    d(uᵐ)= ±[m]_{−q} c u^{m−1},       d(c uᵐ)=0,

where c is the evaluated class and [m]_a=1+a+⋯+a^{m−1}. For right modules one tensors by A_σ on the right. Each occurrence of a preceding twist in the insertion sum applies pullback by σ, and the sign changes between adjacent places since |u|=1. Equivalently one can use the left calculation on the opposite algebra with the inverse coefficient twist. Inverting the scalar convention only multiplies the coefficients by units. All are nonzero for q of infinite order, including in characteristic two. The filtered ordinary bar has finite filtration per degree, so just k remains.

The regular dual still vanishes. To see this directly, t=(0,1) generates the ideal on either side. The right Λ-module A has the resolution by left multiplication by t, exact in positive degrees since the right annihilator of t is the ideal. The same holds on the opposite side. Dualizing shows that RHom_Λ(A,Λ) as a right A-module has just the twisted regular module in degree zero, so adjunction gives [X,Λ]=0. This proves ARC on X itself since a nonzero perfect complex cannot have zero derived dual.

Finally the [integer Euler obstruction for rigid modules over arbitrary fields](2026-12-14-022127-finite-monodromy-on-a-circle-already-gives-a-point.md) rules out **any** nonnegative grading of A with degree-zero algebra of finite global dimension. In fact the singular Euler characteristic here is 1+n. The obstruction is integral even when the characteristic divides this number.

## 5. Several arrows give all diagonal braidings

Fix a basis of E. We can choose independently, for each dual basis vector cᵢ, the automorphism σᵢ scaling arrow j by qᵢⱼ∈kˣ. Use the cocycle of §3 for cᵢ with coefficient A_{σᵢ}. Thus the [several-twist formula, Theorem 1](2026-12-10-191734-stages-with-several-twists-are-governed-by-a-nichols-algebra-and-homogeneous-bases-give-no-input-in-characteristic-p.md) is realized on **one fixed wedge of infinite grade for every matrix** Qᵢⱼ=−qᵢⱼ of nonzero entries. In the left-module form of that formula, (A_σ)ᵒᵖ identifies with (Aᵒᵖ)_{σ⁻¹} by applying σ⁻¹ to the underlying element. Tensoring on the left then acts by pullback by σ, as used here.

For clarity the new algebra is A extended by the direct sum of all n twisted bimodules with products between these summands zero. Its dimension is (n+1) dim A. All regular Ext including degree zero still vanish. Indeed the bar with targets A and the kernel summands has on each word a copy of derived Hom from a twist of X into a regular module. These groups vanish, and the filtration is finite in each degree. For the self-Ext calculation let D_m take a word of length m to the sum over positions j of the word with letter j brought to the front, multiplying by the product of Q_{wᵢ,wⱼ} for i<j. If κ_m is its nullity, the series is

    1 + (1+z) ∑_{m≥1} κ_m zᵐ.

Indeed the bar differential on the first page replaces an ideal letter by the corresponding class, moved to the front through the preceding letters. The classes have even degree two. The signs are the derivation signs from degree-one letters. This gives D_m and zero on the class row. No later differential can connect the two surviving rows by total degree and word length.

Here is a short proof of a useful sufficient condition, including the infinite-order case in the [one-twist wedge law](2026-12-10-134020-a-twisted-stage-with-several-classes-contracts-a-wedge-exactly-off-the-roots-of-unity.md) without a determinant formula. For every vector b of n nonnegative counts with ∑bᵢ≥2 require

    ∏ᵢ Qᵢᵢ^{bᵢ(bᵢ−1)}  ∏_{i<j} (Qᵢⱼ Qⱼᵢ)^{bᵢ bⱼ} ≠ 1.                 (1)

Then all D_m are invertible.

To prove this, split a word w into two subwords in order in every possible way. For each pair of positions i<j sent to the right and left respectively insert a factor Q_{wᵢ,wⱼ}. The resulting coproduct Δ is coassociative by counting crossings in a three-way split. Its piece of lengths 1,m−1 is D_m. Suppose m is the first failure and take a nonzero kernel element v of fixed content b. Then Δv=1⊗v+v⊗1. Indeed for any split of lengths a,m−a with 1<a<m, applying D_a to the first factor gives zero by coassociativity, and D_a is invertible.

On a word w define S(w) to be the reversed word multiplied by (−1)^{length} and the product of all Q_{wᵢ,wⱼ} over i<j. After applying S to the first tensor factor and concatenating the two, Δ kills every nonempty word. Pair the terms by switching the first position between subwords. The reversed first subword followed by the second gives the same word both ways. Each pair involving position one and a later position in the first subword contributes exactly once in either case, and the sign changes. Thus S(v)=−v. But S² acts by the left side of (1) on its content, contradicting (1).

In particular taking all qᵢⱼ equal to one infinite-order q gives (−q)^{m(m−1)} in (1). **Every wedge here contracts in one ordinary extension over such a field**, in any characteristic. This proves the invertibility implication for the word operators of claim 84 in all characteristics, independently of the previous determinant citation. More generally a first failure of contraction must occur in content resonant in (1). Resonance alone is not asserted sufficient.

## Canonical implications

One ordinary polynomial simple produces arbitrary wedges in degree two carrying every linear change of the arrow space and all the corresponding twisted lifts. This supplies the infinite-order twist and characteristic class sought in ARC-Q03(2a) from the same handbook input as (2b). The dimension estimate is relative to that input's polynomial realization. No claim about a small absolute dimension or minimality is made.
