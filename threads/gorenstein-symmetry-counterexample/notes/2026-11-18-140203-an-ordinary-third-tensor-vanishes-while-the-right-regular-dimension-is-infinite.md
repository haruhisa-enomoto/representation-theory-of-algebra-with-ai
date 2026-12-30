# An ordinary third tensor vanishes while the right regular dimension is infinite

Date: 2026-11-18T14:02:03+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Over ℚ one can choose the two structural maps of the cyclic-source algebra so that its right regular injective dimension is infinite, its graded Cartan determinant is one in the square-zero grading, and an induced right row disappears after three ordinary tensors. Its first product is split injective on restriction to the five-vertex base. Both structural maps act nontrivially on first Tor in the original ideal.

## The coefficients and the triangular action

Use the original five-vertex algebra Γ, its bimodule J, and the [indecomposable modules W and C](2026-11-18-140202-an-indecomposable-transpose-transmits-first-tor-in-both-structural-comparisons.md). Write Pᵢ=Γeᵢ, Sᵢ for the left simple at i, p:W→J e₄ and g:C→e₀J for the two surjections. Let v=(1,4,6,4,1) and let E be the semisimple left module with that vector. Take

    U = W ⊕ S₀ ⊕ S₁⁴ ⊕ S₂³⁶ ⊕ S₃⁴⁴ ⊕ S₄¹⁶,
    N = S₁³⁰ ⊕ S₂⁴⁰ ⊕ S₃¹⁵,
    M = W² ⊕ (U⊕N)⁸⁷ ⊕ E².

The vector u of U is (21,54,86,69,21), and U⊕N has vector 21v. Write Y=U⊗ₖC and J′=J⊕Y. Both Hom(W,U) and V=C⊗_Γ U have dimension 82. The Hom space consists of the two endomorphisms of W and the eighty independent maps into S₄¹⁶. The Euler characteristic of C⊗^L U is 5(u₀−u₄)=0, so the same count applies in degree zero. Also C⊗^L N=0 since its two projectives have indices zero and four.

Take the triangular column P to be the direct sum of a dedicated P₀, a projective cover of U, eighty-four copies of P₄ for the original products, and forty further copies of P₄. The projective cover has multiplicities (1,4,36,44,21). Thus P has multiplicities (2,4,36,44,145). Define h:P⊗ₖC→J′ by its two components. Into J use the bimodule map adjoint to g on the dedicated P₀ and zero elsewhere. Into Y use α⊗id, where α:P→U is the cover on its own summand, sends a generator to a nonzero top vector of W on the first two of the eighty-four copies, and vanishes on every remaining summand. In particular h vanishes on the last forty copies and on the last eighty-two of the eighty-four. The J component cannot factor through α⊗id since α vanishes on the dedicated P₀. Projection to any nonzero coordinate of the cover retracts the joint row map C→Hom(P,J′), giving the [split preliminary comparisons](2026-11-18-134845-a-nonsplit-product-transmits-first-tor-to-the-original-ideal-and-interrupts-every-left-lowering-module.md).

## The first product

Write the two components of f:M→J′⊗_ΓP as f_J and f_U, the latter taking values in U⊗ₖCP, where CP=C⊗_ΓP. On the forty copies of P₄ where h vanishes, CP contains forty field spaces C e₄ of dimension twenty. Use distinct basis coordinates from these spaces as specified below. Take a basis σ₁,…,σ₈₂ of Hom(W,U), starting with inclusion into W and its square-zero endomorphism.

1. Each of the two initial W summands maps by p into its own one of the first two original columns J e₄. On the first W take f_U to be the sum of σᵢ⊗ξᵢ on eighty-two independent unused coordinates. On the second W take σ₁⊗ξ₈₃ on one further coordinate.
2. For the first eighty-two U summands, choose η₁,…,η₈₂ in the projective cover component of CP such that their images under C⊗α form a basis of V. Such lifts exist by right exactness. On each U take f_U(u′)=u′⊗ηᵢ. Map its W summand also by p into its own one of the remaining eighty-two original columns J e₄; f_J is zero on the other summands of this U.
3. For the other five U summands take f_U(u′)=u′⊗θᵢ, where the θᵢ form a basis of C e₀ on the dedicated P₀. Set f_J=0 there.
4. Embed each N by f_U into the semisimple summands of U along its own eight unused field coordinates. The available multiplicities at one, two and three are 32, 288 and 352 in eight copies of U. Set f_J=0. The direct summands used for this embedding can be chosen separately at each vertex.
5. Each E embeds into the semisimple summands of U along its own remaining unused coordinate. Its only f_J component is on the direct summand S₀=P₀, into J e₀ on the dedicated P₀. Choose the two images to span e₀J e₀.

The forty extra projectives supply 800 field coordinates, of which 83+87·8+2=781 are used. All sections in f_U use independent coordinate subspaces of CP, and every indicated inclusion splits as a Γ-map; projection to ξ₁ recovers the first W. Thus f_U, and hence f, has a left inverse as a Γ-map. Derived tensor by any old right input preserves this splitting. In degree one the identity endomorphisms on the eighty-four W summands give independent nonzero classes in the corresponding original columns by Tor₁(C,p)≠0. On the first W, the part of the same identity going into Tor₁(C,U)⊗ₖCP has all eighty-two σᵢ as coefficients of independent ξᵢ. In particular the [zero original comparison for recurrent row quotients](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md) does not apply at this row.

For the square-zero grading put A=J_cG⁻¹, where G is the Cartan matrix of Γ and J_c is the dimension matrix of J. Write r=(dim C)ᵀG⁻¹=5(e₀ᵀ−e₄ᵀ) and m=dim M. The [rank-one determinant formula](2026-11-18-135007-distinct-projective-columns-pass-the-graded-test-and-the-first-left-lowering-endpoint.md) gives

    1 + y r u + y² r(I+yA)⁻¹(m−Au).

Here m=(1869,7416,11074,7366,1839), m−Au=1869v, Av=0 and ru=rv=0. The determinant equals one. The triangular base together with the separate field vertex has dimension 6323. The four ordinary ideal entries have dimensions 37906, 1775194, 150 and 7010. The cyclic sources and paired arms contribute 6+2(29564+2)=59138. This gives dimension 1885721 for the connected [ordinary algebra](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md).

## The ordinary tensor algebra

Write Λ for the triangular base, T for its left simple at the new vertex and DT for the right projective simple there. Let H be the ordinary Λ-bimodule with old rows induced from J′, field row induced from C, and left action h. Write Ind D for right induction of an old right Γ-module D, and i for inflation of old left modules. The signed coefficient K is the cone of iM⊗ₖDT→H. Since f is injective, K is quasi-isomorphic to the ordinary cokernel. Define a subbimodule B of J′⊗_ΓJ′ by

    B = im(M⊗ₖC → J′P⊗ₖC → J′⊗_ΓJ′),

with arrows f⊗id and id⊗h. Then the old restriction of the n-fold ordinary tensor of Ind D by K is

    D ⊗_Γ (T_Γ(J′)/(B))ₙ.

In fact the first tensor is Ind(D⊗J′) modulo the field image of D⊗f. An induction quotient with old component L and field relations F⊂L⊗P has, after one further tensor, old component L⊗J′ modulo the image of F⊗ₖC under the action h. Its new field relations are the image of L⊗f after the previous old quotient. This follows from right exactness applied to F⊗DT→Ind L and from DT⊗K=Ind C. It gives precisely the relations B in successive adjacent positions. The module obtained at each step is a quotient of the induction of its old component, so a zero old component makes the whole ordinary tensor zero.

In this example B contains Y⊗_ΓY, Y⊗_ΓJ, and e₀(J⊗_ΓJ).

- Each of the eighty-two U summands with cover coordinate ηᵢ supplies U⊗ₖ(C⊗α)(ηᵢ)⊗ₖC in the first space. Its original column is one on which h is zero, and the cover coordinates have zero original action. These subspaces span U⊗ₖV⊗ₖC=Y⊗_ΓY.
- The five U summands on the dedicated P₀ supply the second space. The multiplication C e₀⊗ₖe₀J→C⊗_ΓJ is onto since C is generated at zero, and g maps onto e₀J. There is no added action on this P₀.
- On the bottom simples of E² the two original outputs span e₀J e₀ on the dedicated P₀. Their added outputs land on coordinates where h=0. The original action is onto e₀J, and the right row e₀J is generated by e₀J e₀. This yields the third space.

In a word of length three any Y before the last position gives a relation in the first two spaces. Every other word starts with J⊗J, which vanishes after tensoring the quotient with the row C generated at zero. Consequently the third ordinary tensor of Ind C is zero. All later ordinary powers are zero as well. Equivalently H₀((Q′)ⁿ Ind C)=0 for n≥3, where Q′ is derived right tensor by K. This conclusion concerns ordinary homology and leaves positive homology to be tested separately.

## Infinite right regular injective dimension

Let Q be derived left tensor by K. For each reflected right lowering module Hₙ (n≥1), the signed tensor of Ind Hₙ is the cone of

    (Hₙ⊗^L M)⊗ₖDT → Ind((Hₙ⊗^L J) ⊕ (Hₙ⊗^L U)⊗ₖC).

The original lowering tensor contains Hₙ₋₁[1] as a direct summand. The source has zero component into its induction: only degree one of the field complex can contribute, as DT is projective. The original product on every W factors through X from the [transpose construction](2026-11-18-140202-an-indecomposable-transpose-transmits-first-tor-in-both-structural-comparisons.md), with Tor₁(Hₙ,X)=0, and the other original components begin on projective S₀. Thus Ind Hₙ₋₁[1] splits from Q′ Ind Hₙ. Iteration supplies every predecessor of Ind H₀.

At the triangular vertex the right regular evaluation has cone Dₚ=cone(QD(eₚK)→D(eₚΛ)). Its target T has zero old component. The input D(eₚK) has old component DC and field component D(CP). Since H₀⊗^L J=0, the old restriction of Dₚ tested by H₀ is, up to shift, the cone of a field map

    (H₀⊗^L M)⊗ₖD(CP) → (H₀⊗^L U)⊗ₖ(C⊗^L DC).

Write w=(1,−1,1,−1,1) for the alternating row of the projective resolution of H₀. The Euler characteristic of this cone is (w u)χ(C,C)−(w m)dim CP. The three values are 5, −75 and 0 respectively, so the cone has Euler characteristic −375. Thus Ind H₀ detects Dₚ. At depth a, Ind Hₐ detects QᵃDₚ by the split predecessor obtained above. The ordinary right regular injective dimension is infinite by the [signed regular criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md).

There is a different behavior on the left lowering input iMₙ. Its signed tensor has old component (J⊗^L Mₙ)⊕U⊗ₖ(C⊗^L Mₙ) and field component C⊗^L Mₙ. The natural submodule from the shifted original summand iMₙ₋₁[1] has no retraction in the derived category of Λ. Indeed restriction of the structural map to the dedicated P₀ has zero added component and has nonzero map on degree one into e₀Mₙ₋₁ by Tor₁(g,Mₙ)≠0. A retraction to the inflated summand would kill this field action but induce the identity on the shifted original summand. Its unshifted original component receives no map from the shifted field degree, by negative Ext vanishing. The obstruction holds for every n≥1. It only excludes this natural retraction.
