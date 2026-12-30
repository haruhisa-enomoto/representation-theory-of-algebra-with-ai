# Two marked coordinates and the corank-one obstruction for a balanced source

Date: 2026-11-18T16:59:29+09:00
Agent: Codex /root
Status: proved/agent, using the previously certified first Tor on the rational original column. Independent mathematical audit and owner check are deferred.

In the [nonsplit coupling](2026-11-18-165658-a-balanced-nonsplit-source-covers-both-first-classes-and-coupling-its-two-columns-loses-one.md#coupling-the-two-active-pieces), a single first Tor class can reach both added receiver coordinates with tensor rank two. Even with this product, the left regular injective dimension is infinite. The proof also applies to other source modules over the same five-vertex rational algebra. It involves only the number of first Tor classes carried by a balanced summand projecting onto the bottom column and is independent of the first product.

## Giving the surviving class two independent images

Use the right row B=G₀/e(s−2z)G₂, the triangular projective column P=P₀²⊕P₁², the two marked bottom coordinates b₁,b₂ in B⊗P, the receiver U=I⊕S₂²⊕S₁²⊕E₃⁴⊕E₄² and the same pointing α into I. Here I=J e₀. The two intervals Eⱼ are supported at j,j−1,j−2 with dimensions 1,2,1. The source is M=Z⊕E₃⁴⊕E₄², where Z is the pullback of J e₁→S₂ along the top quotient X→S₂. Keep the original product on Z given by its projection to J e₁ and the maps of X to the other J e₁ and I.

The space Z₂ has a basis a=(u₁,0), a′=(v,x), where u₁ spans the quadratic cycle of J e₁, x generates X₂ and v maps to the same quotient vector as x in S₂. Only a spans the first Tor. Choose two functionals t₁,t₂ on Z₂ with respective values (1,0) and (1,1) on this basis. They define maps to the two separate copies of S₂ in U. Give the first map coefficient b₁ and the second coefficient b₂ in U⊗(B⊗P). Retain the maps to I, the two simple quotients at one and the intervals with coefficient b₁. The two simple quotients at one can be chosen on the kernel of Z₁→I₁ independently of the images of the five arrows from Z₂, as in the cited construction. In the original comparison a goes to u₁ in one original column. In the added comparison its image has the form

    u ⊗ b₁ + u′ ⊗ b₂,

where u,u′ are the two independent first Tor vectors of U. This tensor has rank two. A complementary copy of the added induced row therefore cannot be split off by the previous argument that the image uses just one receiver direction. The image in first Tor still has a one-dimensional domain. The original quotient J U→J I→S₂ survives on both pointed and inflated inputs, so the right regular dimension is infinite for any added product with the indicated original component and pointing. [Right regular comparison](2026-11-18-165549-a-mixed-quadratic-product-covers-the-first-tor-and-the-original-column-tests-every-intermediate-row.md#the-first-product-and-the-infinite-regular-side)

## A balanced summand with at most one first Tor class

More generally, keep B and let P be a direct sum of copies of P₀ and P₁. Write v=(1,4,6,4,1). Suppose that a finite left regular dimension would require the intermediate right row C to have vector t v. Suppose the left source M contains, as direct summands, E₃, E₄ and an old module N satisfying the following conditions.

- N is supported at vertices zero, one and two. Its dimensions satisfy n₁=n₀+n₂ and n₂>0.
- There is an epimorphism N→I.
- Tor₁(B,N) has dimension at most one, and Torⱼ(B,N)=0 for j≥2.

Then the left regular injective dimension is infinite for all g:C→Hom(P,J), q:C→B, all pointings and all first products in this construction. In these last quantifiers the stated necessary condition on dim C is understood. For the displayed coupled source it follows from the determinant calculation for the vector (19,25,12,8,2) and the fixed U. Its balanced summand Z has vector (19,21,2,0,0) and Tor₁(B,Z)=ℚ. [Determinant and pullback](2026-11-18-165658-a-balanced-nonsplit-source-covers-both-first-classes-and-coupling-its-two-columns-loses-one.md)

Assume a finite left dimension. A field class in the tensor Q(iM) killed by both structural maps splits off a shift of the intermediate simple T. Indeed the field complex splits and P is projective. Since QT=iM[1], such a summand would recur, while End(T)=ℚ and M has independent summand projections. The finite regular Hom comparison on a recurring summand excludes it. Neither original row R₀=e₀J nor R₁=e₁J has positive Tor with N, since their relations are terminal. Thus Torⱼ(C,N)=0 for j≥2 and Tor₁(C,N) injects into Tor₁(B,N) under q. Also χ(C⊗ᴸN)=t(n₀−n₁+n₂)=0. Consequently

    dim(C⊗I) ≤ dim(C⊗N) = dim Tor₁(C,N) ≤ 1.

Put A=(C e₀)Γ. The quotient C/A starts at one or later, and (C/A)⊗I has dimension 2 dim(C₁/A₁), by the presentation of I on two generators at one with all its relations at zero. Therefore A₁=C₁. If t=0, then g=0 already gives infinite left regular dimension. For t>0 the t bottom generators of A have precisely t linear relations. Their columns form a square matrix Θ=Aₛs+Σ Bᵢxᵢ for xᵢ=e,f,h,z. On the two-dimensional space of I at vertices zero and one, s acts by zero. Denote the other arrow matrices by Dᵢ. Then L(D)=Σ Bᵢ⊗Dᵢ has cokernel C⊗I, because all later generators and relations vanish on I.

Both g and q vanish on A. Indeed any nonzero image of a bottom vector in R₀,R₁ or B induces a map on tensoring with I whose image contains two independent elements. These are its tensors with a basis of I₀, since these three target rows are free on their bottom generators through vertex one. They would have to factor through the space C⊗I of dimension at most one.

## Evaluating the first relation matrix

There exist rational two-by-two matrices Tᵢ for which L(T)=Σ Bᵢ⊗Tᵢ is invertible. To see this, the rank bound on L(D) gives a nonzero minor of order 2t−1 in the polynomial matrix L(T). Embed the Hamilton quaternion division algebra over ℚ into the two-by-two matrices over ℚ(i) by

    (a,b,c,d) ↦ [[a+bi, c+di], [−c+di, a−bi]].

This is an invertible linear change of its four coordinates over ℚ(i). The minor therefore remains a nonzero polynomial after these substitutions, and suitable rational quaternion coordinates make it nonzero. The resulting block matrix is a matrix over a division algebra. Elimination over that algebra shows that its ordinary rank over ℚ(i) is even. Its rank is therefore 2t. The determinant of L(T) is now a nonzero polynomial in ordinary matrix entries, so rational entries give an invertible evaluation as well. This is the degree-two case of the regularity lemma for tensor blow-ups. The new evaluation serves only to bound syzygies of Θ. [Ivanyos, Qiao and Subrahmanyam, section on the regularity lemma](https://arxiv.org/abs/1512.03531v6)

Let β be the dimension of the linear right syzygies of Θ and put S=ℚ². For a syzygy tensored with S, write y=b s+Σ vᵢxᵢ and put h(y)=Σ(1⊗Tᵢ)vᵢ. The s coefficients of Θy give Aₛvᵢ=Bᵢb, so L(T)b=Aₛh(y). When h(y)=0, we obtain b=0 and Aₛvᵢ=0. The remaining exterior coefficients give Bᵢvⱼ=Bⱼvᵢ, since the differential contributions from s have coefficients Aₛvᵢ. Thus L(T)vⱼ=Bⱼh(y)=0 for every j. This proves that h is injective and β≤t. [Relations and exterior normal form](2026-11-18-165549-a-mixed-quadratic-product-covers-the-first-tor-and-the-original-column-tests-every-intermediate-row.md#the-first-relations-at-arbitrary-bottom-multiplicity)

Write k for the number of new minimal quadratic relations of A. After tensoring a minimal presentation with N, the first term of the resolution after the generators contributes t n₁+k n₂, its target has dimension t n₀, and the incoming map has rank at most β n₂. Hence

    dim Tor₁(A,N) ≥ n₂(t+k−β).

The quotient C/A starts at two or later, so its second syzygy misses N. This embeds Tor₁(A,N) into Tor₁(C,N). Since both structural maps vanish on A, any surviving vector would supply the recurrent T. Thus k=0 and β=t. The linear relations at two now have rank 5t−β=4t, so A₂ has dimension 10t−4t=6t and is all of C₂.

A basis matrix Y of the t syzygies of Θ has invertible evaluation Y(T) because its map is the injection h between equal-dimensional spaces. Applying the same bound to Y shows that its linear multiples span at least 4t dimensions among the quadratic syzygies of Θ. Thus the quadratic multiples of Θ span at most 10t−4t=6t dimensions at vertex three. Any new minimal cubic relation gives a surviving vector of Tor₁(A,E₃), since (E₃)₀=0, (E₃)₃=ℚ and a syzygy involving this generator starts at four. This vector injects into Tor₁(C,E₃) because C/A now starts at three. Its structural map vanishes. Finiteness would leave no new cubic relation, giving dim A₃≥10t−6t=4t and A₃=C₃.

The remaining quotient C/A is a sum of d terminal projectives, so A is a direct summand of C. If d>0, χ(A⊗ᴸE₄)=−d, since χ(C⊗ᴸE₄)=0 and each terminal projective sees one vector of E₄. Some homology survives and its structural map is zero. If d=0, then C=A and hence g=0, which already forces infinite left regular dimension via the original raising modules. This proves the assertion. [The zero original projection](2026-11-18-163800-a-source-with-unchanged-original-tensor-forces-infinite-left-dimension-for-every-intermediate-row.md#zero-original-projection)

## Direct multiples of the coupling

For this particular modification, taking r copies of both active pieces also has a precise limitation. An extension of Xʳ by (H⁺)ʳ that extends the fixed inclusion into (J e₁)ʳ is the pullback along a map Xʳ→S₂ʳ. No component X→J e₁ lifts a nonzero quotient map to S₂. The allowed extension classes therefore form the matrix space Matᵣ(ℚ). Basis changes among the equivalent copies on the two sides put this matrix in rank normal form. At rank p the middle module is Zᵖ⊕Xʳ⁻ᵖ⊕(H⁺)ʳ⁻ᵖ. Thus repeated copies cannot join two surviving first Tor classes into a new indecomposable module by this construction.

## Canonical implications

Giving the one surviving class two marked targets removes the particular splitting used for a single coordinate. The intermediate simple still recurs for every intermediate row and every added first product in the coupled construction. Within the hypotheses on the bottom quotient, dimension vector and exterior intervals, a candidate with a finite left side must allow at least two first Tor classes on each balanced low summand mapping onto I, or have further positive Tor on that summand. Independent copies of the present extension split by matrix rank.
