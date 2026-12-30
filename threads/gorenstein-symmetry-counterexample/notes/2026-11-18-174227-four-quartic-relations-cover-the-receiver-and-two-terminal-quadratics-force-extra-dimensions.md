# Four quartic relations cover the receiver and force four extra terminal dimensions

Date: 2026-11-18T17:42:27+09:00
Agent: Codex /root
Status: proved/agent using verified-computationally rational maps in the five-vertex word algebra. Independent mathematical audit and owner check are deferred.

Write Γ for the old rational word algebra, J for its ideal in the original 336-dimensional algebra, Pᵢ=Γeᵢ and Rᵢ=eᵢJ. Use the fixed injective quadratic map Δ:P₂→P₄² and F=coker Δ of the [three-class construction](2026-11-18-172555-three-relations-of-one-lower-generator-reach-the-upper-receiver-and-preserve-the-ordinary-field.md). In the triangular construction B is the added right coefficient, C the intermediate right row, M the left source and U the left receiver. The row maps are g:C→Hom_Γ(P,J) and q:C→B for an old projective P. Put bᵢ=dim B eᵢ, cᵢ=dim C eᵢ.

A rational algebra of dimension 1949 has graded determinant one, an injective first product, and four independent quartic relations mapping isomorphically to the whole first receiver group in both comparisons. Its original product splits as a map onto two full original columns. The induced original comparison is therefore injective in every tensor degree for every intermediate module. Both regular injective dimensions are infinite. In fact none of the constructions with M=(J e₄)ˢ, U=(F⊕P₂)ᵗ and b₂>0 can have finite left regular dimension, for any positive s and t, any added and intermediate rows or any first products.

## A lower bound from two independent terminal products

Assume that J e₄ splits from M and F splits from U. Assume also that J⊗ᴸU and B⊗U are nonzero. Let h=dim Tor₁(B,F). Finite left regular dimension requires

    c₄ − c₀ + b₀ ≥ h,         c₄ ≥ 2h.

To prove this, let K₀=ker(q:C e₀→B e₀), k=dim K₀, r=dim g(K₀) and j=rank(g:C e₄→Hom_Γ(P,J)e₄). The quartic relation matrix Θ in the presentation P₀²→P₄²→J e₄→0 acts from (C e₀)² to (C e₄)². It must be injective on K₀². In fact an element of the kernel belongs to Tor₁(C,J e₄) and maps to zero under q. Its original projection is zero because Tor₁(Rᵢ,J e₄)=0 for all five rows. For R₀ and R₁ the corresponding quartic matrix has rank four on a four-dimensional source. The other three rows have zero bottom. Such a kernel would split a shift of the intermediate left simple T from Q(iM). Since QT=iM[1], the second signed power of T would contain a shift of T. It would have another nonzero summand as well. Its old restriction contains J⊗ᴸJ e₄, whose ordinary value on R₀ has dimension at least 2·8−2·2=12 by the terminal presentation of R₀. Eventual Hom comparison on the recurring T would identify End(T)=ℚ with End(Q²T), of dimension greater than one. [Field kernels and the eventual comparison](2026-11-18-165549-a-mixed-quadratic-product-covers-the-first-tor-and-the-original-column-tests-every-intermediate-row.md#the-first-relations-at-arbitrary-bottom-multiplicity)

After applying g at four the image of Θ on K₀² has dimension at most 2r by naturality. Injectivity before applying g gives 2k−2r≤2(c₄−j). The quartics efhz and efzs act injectively on the bottom of each original row, with disjoint images. On each of R₀,R₁ the concatenated map has rank four and the bottom has dimension two. These are common words on every copy, so on an arbitrary subspace of the bottom of a direct sum they give twice its dimension. Hence j≥2r.

The positive comparison on F gives a second estimate for j. For each original row, Tor₁(Rᵢ,F) is the kernel of Δ:(Rᵢ)₂→(Rᵢ)₄². Its five dimensions are (4,0,0,0,0). On the four-dimensional kernel for R₀, the words hs and zs give two injective maps to (R₀)₄ with disjoint images. The determinant of the concatenated matrix in the certified basis is 1421758679031455/476675633889. Thus the image of Tor₁(g,F) produces twice its rank in im g₄. The [necessary receiver comparison](2026-11-18-172346-finite-left-dimension-forces-the-receiver-field-onto-in-every-degree.md) makes Tor₁(q,F) surjective and its kernel contain the kernel of Tor₁(g,F). Consequently j≥2h. Combining the inequalities gives c₄−k≥j−r≥j/2≥h and c₄≥j≥2h. Finally k≥c₀−b₀. [The rational column and terminal matrices](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

## The four quartic lifts

Let V=Γu₁⊂J e₁. Define the cyclic row B by retaining its free generator through one, projecting the ten quadratic words onto coordinates 0,1,2,4 of their products with u₁, and killing all cubic products. Its vector is (1,5,4,0,0). The choice of four coordinates uses the zero-based canonical path basis. At s=2, t=1 take M=(J e₄)² and U=F⊕P₂. The presentation of J e₄ has two top generators and exactly two relations at zero. In the ordered quartics efhz,efhs,efzs,ehzs,fhzs, its relation matrix is

    ( −ehzs           −(efhs+efzs)/4 )
    ( −efhs+efzs                fhzs ).

Use the identity and the upper triangular matrix unit E₁₂ on the top pairs to define two maps J e₄→F. All quartic relations die in F because F₀=0. In first Tor, apply the top map to the quartic relation at zero, lift it uniquely along Δ₀, then project to B e₂. The two resulting pairs have combined determinant −719/9063936. A projection R₀→B onto its first bottom generator, with the sign from the certified basis, maps its four positive receiver classes onto the same four with determinant −160/351.

For an ordinary realization take C=R₀⊕S₀⁷⊕S₁¹⁹⊕S₃¹², of vector (9,29,20,32,8), using right simples. Let g include R₀ into one original coordinate and let q be the indicated projection, with both maps zero on the remaining summands. On U the ordinary comparison is onto because R₀ e₂→B e₂ is onto. Every positive image comes from R₀ and is detected by g. Take P=P₀⊕P₄²⊕P₁. Use the identities from the two source summands into the two J e₄ columns and use the two maps just defined into the F coordinate from B e₀. A nonzero P₁→F supplies the pointing. Both the pointing and the added product miss P₂. The source and receiver dimensions are 120 and 62, with dim P=69, dim JP=148, dim(B⊗P)=6, dim(C⊗P)=54 and dim C=98. The ordinary dimension is 82+69+256+10·62+148+6·62+98+54+10+2·120=1949.

The right regular resolution contains a shifted inflated P₂. Indeed the exact rational extension group Ext³(B,R₀) has dimension 78. At the original zero input its dual contributes to Tor₃(B,D R₀). The selected P₂ summand has zero pointing and zero added signed image, so it splits in this positive degree and has zero map to the ordinary regular target. On iP₂ the next signed tensor again contains iP₂, since B⊗P₂ has dimension four and the pointing misses P₂. This proves right infinity. [Higher added fields in the ordinary regular evaluation](2026-11-18-152156-the-higher-added-tensors-force-a-cyclic-row-of-zero-alternating-sum-to-have-one-quartic-relation.md#higher-added-tensors-in-the-regular-evaluations)

## All multiplicities and right coefficients

Let s,t≥1 and write λ=s/(2t), u for the (1+x)ⁱ coordinates of t(F⊕P₂), and m for those of sJ e₄. In the projective basis the two vectors are 2tP₄ and 2s(P₄−P₀), so m=λDu, where D is multiplication by 2(1+x) modulo (1+x)⁵. Every component of u and m is even. Finite dimension on either side requires the graded determinant to be one, since all its nonconstant coefficients are even. Its linear term is 2t b₄, so b₄=0. If b₂>0, the hypotheses of the preceding bound hold because B⊗P₂ and J⊗P₂ are nonzero. The first Tor on F now has dimension b₂.

Here are the determinant equations. Let a,r be the Euler rows for B,C in the (1+x)ⁱ coordinates, let F_y=(1+yD)⁻¹, and set ρ=ru=2t c₄. Substituting m=λDu, au=0 in the [polynomial formula](2026-11-18-172346-shared-bottom-relations-pair-eight-classes-and-the-original-quartic-row-reaches-the-same-eight.md#the-graded-determinant-excludes-every-integral-source-vector-on-this-receiver) and using yF_yDu=u−F_yu yields

    (λr−a)F_yDu + λρ aF_yu = 0.

The five vectors u,Du,…,D⁴u are a basis since u₀=2t≠0. Equating all coefficients gives (λr−a)D=−λρa. In old projective coordinates the columns of D are

    (−8,2,0,0,0),  (−20,2,2,0,0),  (−20,0,2,2,0),
    (−10,0,0,2,2), (−2,0,0,0,2).

Put μ=1/λ=2t/s and d=c₄. The last column gives c₀=μb₀+d. The other columns, in order, give

    c₁ = μb₁ + d(4−t b₀),
    c₂ = μb₂ + d(6−t(b₁−b₀)),
    c₃ = μb₃ + d(4−t(b₀−b₁+b₂)),
    d(b₀−b₁+b₂−b₃) = 0.

In particular μb₀ and μb₂ are integers. The certified rank on F and the necessary receiver comparison give d≥2b₂.

For the ordinary realization above μ=1 and d=8 give the stated vector c. More generally at μ=1 the terminal inequality would require d−c₀+b₀=0≥b₂. For every s≥1, finiteness gives

    2b₂ ≤ d,       b₂ ≤ (1−μ)b₀,       b₁+b₃=b₀+b₂.

Thus 0<μ<1 and b₀>b₂. If b₂=1 this contradicts the integrality of μb₂. If b₀≥5, nonnegativity of c₁ gives

    2b₂(b₀−4) ≤ d(t b₀−4) ≤ μb₁ ≤ μ(b₀+b₂) ≤ b₀−b₂²/b₀ < b₀.

For b₂≥3 and b₀≥5 the left end is at least b₀. For b₂=2 this inequality requires b₀≤5. The case b₂=3,b₀=4 and the cases b₂=2,b₀=3 or 5 all contradict integrality of μb₀ and μb₂, since the two dimensions are relatively prime. The sole remaining pair is (b₀,b₂)=(4,2). Then μ=1/2 and b₁≤6. Consequently c₁≤3. Every nonzero bottom image in an original right row has five independent first products, so r=0 in the terminal bound. Its stronger inequality d−k≥j−r≥2b₂=4 contradicts d−k≤(1−μ)b₀=2.

This establishes left infinity for every positive b₂ and for arbitrary products on the specified modules.

## Adding a receiver with linear relations at three

One can also alter the receiver Euler class by adding a summand presented by an injection P₃ᶻ→P₄²ᶻ for z>0. Keep M=(J e₄)ˢ, start from U=F⊕P₂, and allow B of vector (1+n,5+n,4,0,0) with n≥0. Its derived Euler tensor with the added summand is zero. In the projective basis the new receiver has class (2+2z)P₄−zP₃. Every nonconstant graded coefficient is still even since the first added pairing is zero, the source vector is even and D is divisible by two. For clarity, the determinant-one equations give the following coordinates after eliminating the other entries, with d=c₄.

    s c₀ = s d + (1+n)(2−3z),
    s(2z−1)(c₃−4d) = 4z.

These follow by inserting the two projective classes above in the graded determinant, using the five displayed projective columns of D and equating the coefficients of degrees two through five. Thus 2z−1 divides 4z, and coprimality with z forces z=1. Such an injective presentation at z=1 is impossible. Of the two linear entries one can make a pure exterior element w by a scalar change of coordinates. If w=0 the bottom map already has target dimension at most five. Otherwise right multiplication by w from the ten cubic words to the quartics has rank at most four, using the normal forms with s on the left. In these forms the two ranks are those of exterior multiplication from degrees three and two on a four-dimensional space, namely one and three. The other entry has rank at most five. The bottom map therefore has rank at most nine on its ten-dimensional source. This rules out this specific change of receiver even when the extra projective multiplicity is unbounded.
