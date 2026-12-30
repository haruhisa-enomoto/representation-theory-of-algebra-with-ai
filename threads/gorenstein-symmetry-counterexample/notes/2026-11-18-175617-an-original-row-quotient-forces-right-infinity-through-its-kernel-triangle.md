# An original row quotient forces right infinity through its kernel triangle

Date: 2026-11-18T17:56:17+09:00
Agent: Codex /root
Status: proved/agent using verified-computationally rational module maps. Independent audit and owner check are deferred.

Use C=R₀ and B=A=R₀/K, with the right submodule K, the cubic submodule Z⊂J e₂ and Uₕ=F⊕P₀²⊕Xʰ from the [cubic construction](2026-11-18-175557-four-cubic-relations-and-a-quotient-with-unchanged-receiver-tensors.md). The omission of K from the added coefficient changes the determinant equations. For a particular integral solution the right regular dimension is infinite for every source module of the prescribed dimension vector and all first products. The mechanism uses the exact sequence of right rows. It requires no unpointed summand and imposes no requirement on the pointing α.

## The integral vector and its first product

Let m be the source dimension vector and put n=m₄ and v=(1,4,6,4,1). In physical vertex coordinates the nonzero coefficients of the nonconstant part of the graded determinant, divided respectively by −2, −4, −8 and 16, are

    4h−m₀+m₄+8,
    2h+m₀−m₃+3m₄−2,
    2h(m₀−m₄)+5m₀−4m₁+5m₂−2m₃−11m₄−4,
    2h(m₀−m₁+m₂−m₃+m₄)+5m₀−5m₁+9m₂−13m₃+13m₄.

These are the coefficients of degrees two through five in the [graded formula](2026-11-18-172346-shared-bottom-relations-pair-eight-classes-and-the-original-quartic-row-reaches-the-same-eight.md#the-graded-determinant-excludes-every-integral-source-vector-on-this-receiver), with b=(2,6,4,0,0) and c=(2,10,20,20,8). Every coefficient is even, so a finite regular side requires all four to vanish. The determinant before dividing, in the four unknowns m₀ through m₃, is −1024(2h−11). For integral h the unique solution with last coordinate n is m=nv+d, where

    d₀=4(h+2),                          d₃=6(h+1),      d₄=0,
    d₁=−2(8h³+70h²+267h+203)/(2h−11),
    d₂=−8(2h³+13h²+48h+34)/(2h−11).

The difference d₁−d₂ is −18h−174−2048/(2h−11). The odd denominator must divide 2048, so h=5 or 6. Both give integral vectors, nonnegative after a sufficiently large multiple of v. At h=5 and n=0 take

    dim M = (28,8576,6792,36,0),
    M = Z ⊕ P₀¹² ⊕ T₃³⁴ ⊕ X⁶⁶¹² ⊕ S₁¹⁶⁰⁴.

Here Tᵢ=Pᵢ/(Pᵢ)₀ and S₁=T₁ is the left simple at one. For i=1,3 take all maps Tᵢ→F that send a top generator to one normal word from i to four in one of the two projectives above F. They factor since F₀=0. On modules the joint evaluation on T₁ has rank one. On T₃ it has ranks 10,5,1 at vertices one, two and three. On Tor₁(A,Tᵢ) the joint maps have ranks four and twenty on sources of those same dimensions. For this last calculation, Tor₁(A,Tᵢ) identifies with Kᵢ in the coordinates of the free right module G₀². The map G₀²→R₀ is an isomorphism through three. Multiply by the top word, lift through Δ₀ and project to A₂. Stacking the ten maps for T₃ gives a 40-by-20 matrix, and stacking the twenty maps for S₁ gives an 80-by-4 matrix. [Module and tensor evaluations over ℚ](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

Take P=P₀¹⁹⁵²³⊕P₂. Include C in one original P₀ coordinate by g and take q:R₀→A to be the quotient. Use the cubic lift on Z and the inclusion Z→J e₂ in the original product. On each T₃ and S₁ use its joint evaluation into distinct added F coordinates. On each P₀ use a marked identity into the first P₀ of U₅ and on each X use a marked identity into the first X. There are 39045 marks, and the P₀ columns supply 39046 independent coordinates of A⊗P. A nonzero α into the first bottom summand is one choice. The joint first product is injective as a module map.

On the intermediate row R₀ the opposite signed source has ordinary dimension 56 and zero positive tensor. Its 32 ordinary dimensions from Z inject by the original map. The other 24 from P₀¹² inject by the marked identities. On the added row A the ordinary source has dimension 24 from the twelve P₀ summands. The positive source in degree one consists of eight dimensions from Z, 680 from the T₃ summands and 6416 from the S₁ summands. All 7104 inject in the comparison with JP and the added copies of U₅. For Z this uses the original inclusion and provides four independent images in the receiver. Higher groups vanish. In the forward tensor the original structural component on C⊗ᴸM is injective by the copy of C in g. The induced map of C→B on U₅ is an isomorphism in every degree. The ordinary realization has dimension 2433629. Indeed |M|=15432, |U₅|=58, |A|=12, |C|=60. For N=19523 one has |P|=N+16, |JP|=4N+64, |A⊗P|=2N+4 and |C⊗P|=2N+20. Substitution in the ordinary dimension formula gives 82+|P|+256+12·58+|JP|+58|A⊗P|+60+|C⊗P|+10+2|M|.

## Right infinity for all sources of this vector

Let Q′ be signed right tensor on the triangular base, E=D T the right projective simple at the intermediate vertex, and Ind right induction from Γ. Write thick for closure under shifts, triangles, finite direct sums and summands. Allow every choice of M with the displayed five dimensions, every projective column P, all triangular actions of the stated form and every first product.

One has Q′E=Ind R₀. Because M₄=0, Tor₁(R₀,M)=0. On Ind R₀ the unsigned positive added term in degree one is (Ind A)⁴[1], from Tor₁(R₀,U₅). This splits in the signed tensor too. The signed field source is ordinary and E is projective. In particular Ind A belongs to thick((Q′)²E). Right induction is exact since P is old projective. Inducing the sequence 0→K→R₀→A→0 therefore gives

    Ind K ∈ thick(Q′E,(Q′)²E).

The Euler characteristic of K⊗ᴸM is 4m₁−4m₂+8m₄=7136. If any positive tensor is present it maps to zero in both receiving fields, by K⊗ᴸU₅=0 and Torⱼ(K,JP)=0 for j≥1. Otherwise the ordinary tensor has dimension 7136. Let L be the image of f_J in JP. The bottom of JP is essential, so the five arrows L₁→L₀ have jointly zero kernel. Thus dim L₁≤5 dim L₀≤5m₀=140. Since K is generated by four elements at one, the image of K⊗M→K⊗JP has dimension at most 4 dim L₁≤560. Again there is a nonzero kernel on both receiving fields. In either case a shift of E splits from Q′Ind K. The projectivity of E identifies a map from a degree-j source with its field homology map, so these kernel classes split in the signed cone. [Essential original bottom](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md#fourth-extensions-at-the-endpoint) · [Triangular tensor calculation](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md#one-tensor-step)

Applying Q′ to the preceding thick inclusion gives E∈thick((Q′)²E,(Q′)³E). Iterating gives E∈thick((Q′)ʲE: j≥a) for every a, and no power kills E. Finite right regular dimension would make the natural map RHom(Y,E)→RHom(Q′Y,Q′E) an isomorphism for Y in all sufficiently high power images. For this fixed second argument the isomorphism condition is thick in Y. It therefore holds at E. This would identify the zero group Ext¹Λ(E,E) with Ext¹Λ(Ind R₀,Ind R₀), of dimension thirteen. The latter equals Ext¹Γ(R₀,R₀) by induction and restriction. Thus the right regular dimension is infinite throughout this whole family. [Eventual right-module Hom comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation)

## Entry on the other regular side

For the particular M in the construction, all products and pointings also give infinite left dimension. At original vertex zero the dual of the signed right column is ordinary and contains D P₀ on its old restriction because A₀≠0 and P₀ splits from U₅. The presentation P₀¹⁰→P₃→T₃ gives dim Ext¹(T₃,P₀)=10. Every map T₃→JP is zero since T₃ has zero bottom and the bottom of JP is essential. Every map T₃→U₅ has image in F, because T₃ is generated at three. But Ext¹(F,P₀)=0 by its quadratic presentation. Thus the ten positive classes for each copy of T₃ are killed in both signed fields. A shift of E splits from the regular cone and survives every power. This proves left infinity for this source even if the pointing uses both bottom summands. For arbitrary modules of the five prescribed dimensions the right-side argument is independent of this last entry.

## Canonical implications

The quotient row supplies a prescribed-vector family with unconditional right infinity while allowing all source and action maps to change. Its first monomorphic product passes the signed comparisons on both right rows in every tensor degree. Finite left regular dimension would require the regular cone to avoid the intermediate simple, whose right powers survive by a triangle even when the kernel K never appears as an added coefficient.
