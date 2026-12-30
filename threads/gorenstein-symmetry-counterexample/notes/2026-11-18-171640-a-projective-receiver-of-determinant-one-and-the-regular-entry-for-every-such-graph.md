# A receiver of projective dimension one and the regular entry for every determinant-one graph

Date: 2026-11-18T17:16:40+09:00
Agent: Codex /root
Status: proved/agent using the verified-computationally rational projective presentation. Independent mathematical audit and owner check are deferred.

The [quadratic socle construction](2026-11-18-171640-a-quadratic-socle-repairs-both-tensor-degrees-and-a-line-forces-a-regular-return.md) now admits an algebra with determinant one and both source and receiver of projective dimension one. Their higher positive comparisons vanish and the entire intermediate field injects in each of the remaining degrees. The receiver has a first self-extension which enters the opposite regular resolution. Every nonzero graph M=U of projective dimension at most one and determinant one with these two right vectors has such an entry.

## An injective rectangular projective map

Use the same right coefficient B=B′⊕S₃³⊕S₄² and intermediate row C=S₂⊕S₃²⊕S₄. The inclusion q:C→B sends the S₂ to the quadratic socle and the remaining simples to independent simple summands. Consider the map P₃²→P₄⁴ whose entries are linear forms in e,f,h,z,s. For these five letters respectively its four-by-two coefficient matrices have rows

    e  (−3,−1) (1,−3)  (0,3)   (2,0)
    f  (0,2)   (0,2)   (−1,−1) (−3,0)
    h  (2,3)   (2,−3)  (−3,1)  (−3,2)
    z  (1,−2)  (−3,−3) (3,−2)  (1,−2)
    s  (0,−1)  (0,0)   (1,−2)  (2,−1).

At the four vertices of its source these matrices give ranks 20,20,10,2, so the map is injective. Its cokernel F has vector (0,20,30,18,4) and projective dimension one. Its endomorphisms are the pairs of changes on the four generators and two relations intertwining the five coefficient matrices. This space has dimension one. The Euler pairing gives dim Ext¹(F,F)=21. [Exact rational projective map](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

Set M=U=F⊕I⊕P₀⁴. Both have vector (6,22,30,18,4). The first product uses the identity into one added marked coordinate and sends I into the first J e₀ on the original side. Mark the two bottom coordinates of I and set the pointing on P₁² to zero. Use any nonzero terminal original map g on the S₄ of C. The tensor of q with M is injective on every homology group. On F the intermediate ordinary and first groups have dimensions four and four, and their maps are the split simple-coordinate inclusions at four and three. On I and P₀ the intermediate groups vanish. Neither source nor receiver has any second Tor, and neither has any self-extension of degree at least two. The graded determinant is one by the calculation below. With |M|=|U|=80 the ordinary algebra has dimension 422+36·80+2·80=3462. Its right dimension is infinite by the same original quotient and nonzero second self-extension of B′.

## What determinant one forces on the upper projectives

For the general statement allow arbitrary g,q and first products, and any intermediate module of vector (0,0,1,2,1). Keep B and P fixed and take a nonzero source and receiver M=U of old projective dimension at most one. Let uᵢ denote its coordinates in the basis (1+x)ⁱ, so they are integral and can be negative. The determinant for equal vectors reduces to 1+t aF_tu+t² rF_tu. Here a reads u₀+u₁ and r reads u₂. Its expansion is

    1+(u₀+u₁)t+(u₂−2u₀)t²−2u₁t³+4u₀t⁴.

Determinant one therefore says exactly u₀=u₁=u₂=0. The explicit receiver has vector 2(1+x)³+4(1+x)⁴.

Let pᵢ,hᵢ denote the multiplicities of Pᵢ in the minimal generators and relations of U. We have h₄=0. Writing γᵢ=pᵢ−hᵢ gives

    u₂=γ₂+2γ₃+γ₄.

Indeed the contributions of P₂,P₃,P₄ to this coordinate are 1,2,1. The P₂ and P₃ relations must embed in the P₃ and P₄ generators by minimality and the directed arrows. At the bottom the dimensions force 10(h₂+h₃)≤10p₃+5p₄. Hence u₂≥p₂+h₂. Its vanishing gives p₂=h₂=0. The P₃ relations themselves can meet only P₄, so 2h₃≤p₄. Combining with u₂=0 gives p₃=0 and p₄=2h₃.

Write l=h₃. The map P₃ˡ→P₄²ˡ has equal bottom dimensions and is injective. Its cokernel F′ has zero bottom, is generated at four and has vector (0,10l,15l,9l,2l). In the remaining quotient any P₁ relation could meet only F′ and could not inject because F′₀=0. There are thus no P₁ relations. All P₀ relations map into the generators at zero and one and have zero component in F′. It follows that U is the direct sum of F′ and a module supported at zero and one. If l=0 the two other determinant coordinates would force U=0. In particular l>0 and

    dim Ext¹(F′,F′)=dim End(F′)+5l²>0.

## Entry in the opposite regular resolution

At the original zero vertex the opposite regular input has D U in its old restriction because B₀ is one-dimensional. Select D F′ there. In the induced right tensor the added degree-one field contains D Ext¹(U,F′), in particular the dual of the displayed first self-extension. Its original receiving group is Tor₁(D F′,J P)=0. Indeed the minimal relations of J e₀ and J e₁ are at zero and F′₀=0. The selected positive group splits from the unsigned tensor because its incoming structural source is ordinary. In the signed cone only copies of the right projective intermediate simple can map into this group. Since the original component is zero there, an ordinary cokernel with old restriction a positive sum of copies of B splits in degree one. Its map to the ordinary regular target is zero. This is the positive regular entry applied on the D F′ summand. [Signed degree-one block and ordinary cokernel](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md#one-tensor-step)

Every ordinary input whose old restriction is a positive sum of B again has a nonzero added degree-one field. The maps from vertex three to four act by zero on B, so Tor₁(B,F′) has dimension 7l. Every original first product kills F′, since it is generated at four and J P stops at two. The low summand has no positive Tor with B, which is free on its bottom generator through one and has its other generators at three and four. Thus the original first-product map is zero on the whole first Tor. The same signed cokernel supplies another positive sum of B at every depth, for any added first product. The left regular injective dimension is infinite throughout the asserted graph family. In the explicit algebra the entry uses twenty-one first self-extensions even though both higher extension tests vanish.
