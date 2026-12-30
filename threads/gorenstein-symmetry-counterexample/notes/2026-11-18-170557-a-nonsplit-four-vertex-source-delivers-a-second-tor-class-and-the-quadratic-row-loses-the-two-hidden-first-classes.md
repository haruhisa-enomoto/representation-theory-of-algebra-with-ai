# A nonsplit four-vertex source delivers a second Tor class and the quadratic row loses the two hidden first classes

Date: 2026-11-18T17:05:57+09:00
Agent: Codex /root
Status: proved/agent using the verified-computationally rational pullback rank and quadratic products. Independent mathematical audit and owner check are deferred.

A four-vertex extension gives a different way to separate the two fields in the first product. Two first Tor classes go to the original columns. Two further first classes and one second class go only to the added field. A 2032-dimensional rational realization receives every one of them, has graded determinant one and infinite right regular injective dimension. Its left regular injective dimension is also infinite. In this construction the obstruction is a required map of rank two out of a quadratic generator. That map has rank zero.

## Transporting a nonsplit extension to the source

Keep B=G₀/ξG₂, ξ=e(s−2z), P=P₀²⊕P₁² and the [indecomposable low module N→I](2026-11-18-170221-an-indecomposable-two-class-source-and-the-number-of-first-classes-the-original-columns-must-miss.md#joining-the-columns-at-vertex-one). Here I=J e₀. Put L equal to the exterior algebra on h,z,s, with generator at three and the three exterior products in successively lower vertices. Let e and f act by zero. The differential terms in the old relations then vanish, so this is an old module of vector (1,3,3,1,0).

For K₀=ker(N→I), exact computation gives Hom(I,L)=Hom(N,L)=Hom(K₀,L)=0. The first extensions from I and N to L have dimensions two and seventeen. Consequently any nonzero extension 0→L→I′→I→0 pulls back to a nonsplit extension 0→L→Y→N→0. Its map Y→I′ restricts to the identity of L. The low module N has therefore been coupled to a source in degree three. [Rational Hom and Ext calculation](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md)

Take M=Y⊕E₃⁴⊕E₄² and U=I′⊕S₂²⊕S₁²⊕E₃⁴⊕E₄². Define the original product through Y→N→I⊕(J e₁)², and send the intervals to zero there. The added product uses Y→I′, the original simple quotients of N and the identity on the intervals in one marked coefficient. It is onto in that coefficient, and the joint product is injective because the original component embeds N and the added component embeds L. Mark the two P₀ summands by lifts in I′₀ of a basis of I₀ and give the P₁ summands zero pointing.

On an input supported through three the positive part of the right resolution of B gives the complex with terms at zero, two, and two copies at three. Its differentials are ξ and (e,s−2z). On L the first map is zero and the second has rank one. Thus the dimensions of Torⱼ(B,L) in degrees zero, one, two are 1,2,1. The connecting map Tor₁(B,N)→B⊗L of the pullback vanishes by naturality since Tor₁(B,I)=0. There is no higher Tor on N. In the sequence for B⊗ᴸY the two first classes of L therefore inject, and the new second class is exactly the second class of L. The map Y→I′ identifies the classes from L, whereas the two S₂ quotients identify the two first classes from N. This gives the following comparison.

| Degree | Source dimension | Rank in J P | Rank in the marked copy of U |
| --- | ---: | ---: | ---: |
| First Tor | 4 | 2 | 4 |
| Second Tor | 1 | 0 | 1 |

There is no Tor in larger degrees. The added product is an isomorphism in both positive degrees. The quotient U→I retains the original return through J I→S₂ on both the pointed and inflated inputs. The old component of the signed image from P₁ is zero by the pointing, and the P₀ part is supported below two. The interval detector and Ext³(B,B)≠0 give infinite right regular dimension. [Right regular comparison](2026-11-18-165549-a-mixed-quadratic-product-covers-the-first-tor-and-the-original-column-tests-every-intermediate-row.md#the-first-product-and-the-infinite-regular-side)

## The determinant still forces a balanced intermediate row

The vectors are m=(20,28,15,9,2) and u=(3,11,15,9,2). Write v=(1+x)⁴ and l=(1+x)³ in polynomial coordinates on the five vertices. Then u=2v+l, while m(−1)=0 and m′(−1)=17. Put r=cᵀG⁻¹ for c=dim C, D=J_cG⁻¹ and F_y=(1+yD)⁻¹. Multiplication by D is multiplication by 2(1+x) modulo (1+x)⁵, and bᵀG⁻¹ is evaluation plus differentiation at −1. In the usual graded determinant, the added term on F_y u is zero and the one on F_y m is 17. Hence

    p(y)=1+y² r F_y m−17y³ r F_y u,       F_y u=2v+l−2yv.

The coefficients at degrees four and five are even. A finite regular side requires a unit leading coefficient, so both vanish. Degree five first gives rv=0 because D³m=136v. Degree four gives rl=0 because D²m=68l modulo the span of v. The remaining coefficient at degree three is now even as well and gives rDm=0. Thus r annihilates Dm,D²m,D³m and is a combination of evaluation and differentiation at −1. The determinant becomes 1+17d y² for the integral derivative coefficient d=c₁−4c₀. Finiteness forces d=0, so c=t(1,4,6,4,1). All those vectors give determinant one. At t=1 the dimension is 1728+8(24+12+2)=2032. [Previous determinant and dimension convention](2026-11-18-165658-a-balanced-nonsplit-source-covers-both-first-classes-and-coupling-its-two-columns-loses-one.md#the-left-regular-condition-on-the-enlarged-summand)

## The required quadratic map

Assume a finite left side. The recurrence QT=iM[1] again forbids any field class of Q(iM) with zero structural image. The original rows have only terminal relations, so they have no positive Tor on Y, which stops at vertex three. Thus the map q:C→B injects Torⱼ(C,Y) into Torⱼ(B,Y) for j≥1. Since Y has vector (20,24,5,1,0), the Euler pairing with c=t(1,4,6,4,1) is zero. Consequently dim(C⊗Y)≤4.

The structural maps g and q kill the submodule A generated at zero. A nonzero original bottom image would give at least twenty independent ordinary tensors from the free original generators. A nonzero added image would surject onto B and then onto B⊗N of dimension nineteen. Also A₁=C₁ since the right simple at one has ordinary tensor dimension eleven with N and Y surjects onto N. Thus q(C) starts at two or later. Put K=q(C).

Its second syzygy starts at four or later, so Tor₂(K,Y)=0. Also Tor₁(K,N)=0. The structural injection and naturality for Y→N imply Tor₂(C,Y)=0 and place Tor₁(C,Y) inside the two first classes of L in Tor₁(B,Y). Now dim(C⊗Y)=dim Tor₁(C,Y)≤2.

If K₂=0, its first syzygy already misses Y. This gives C⊗Y=Tor₁(C,Y)=0. No generator of C is possible at one, two or three. The ordinary tensors of the corresponding right simples with Y have dimension at least eleven, exactly two, and exactly one, respectively. At two the three images from Y₃=L₃ span L₂ and the quotient is N₂. The quotient C/A is therefore terminal projective and splits. Any nonzero terminal quotient makes χ(A⊗ᴸE₄) negative, since χ(C⊗ᴸE₄)=0. Its surviving homology has zero structural map because g and q kill A. With zero quotient g=0 gives the original raising recurrence. Both alternatives exclude this case. [Original raising recurrence](2026-11-18-163800-a-source-with-unchanged-original-tensor-forces-infinite-left-dimension-for-every-intermediate-row.md#zero-original-projection)

If K₂≠0, its dimension is exactly one. Every generator there is the image of a new generator of C at two, and each such generator gives two ordinary dimensions after projecting C onto its top and tensoring with Y. Thus dim(C⊗Y)=dim Tor₁(C,Y)=2. Write w for the nonzero quadratic generating K₂, lifted to the old word algebra. The part of a minimal presentation of K which can contribute to first Tor with Y consists of the right linear relations on w at vertex three. Generators of K at vertex three are independent of the products from two and have their first relations only at four. A cycle in Tor₁(K,Y) is therefore a linear letter annihilating w modulo ξ and killing Y₃. The only letters killing Y₃=L₃ are e and f. A two-dimensional image requires both we and wf to belong to ξΓ₁.

For every quadratic satisfying these two equations, write we=ξp and wf=ξp′. The two images in Tor₁(B,Y) are the actions of p,p′ on L₃ modulo (s−2z)L₃. They are independent of the choices of lifts because the right linear annihilator of ξ is spanned by e and s−2z. Exact rational multiplication gives zero for both images. In detail, the space of eligible w before dividing by ξ has dimension three. On its basis the maps obtained by solving for p and p′ and projecting their coefficients

    (aₑ,a_f,a_h,a_z,aₛ) ↦ (a_h,a_z+2aₛ)

both vanish. This projection is the action on L₃ modulo the incoming boundary. [Quadratic words, basis of the three-dimensional solution space and check](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md)

The map through K cannot have the required rank two. This proves infinite left regular dimension for every intermediate row, every choice of g,q and every first product with these fixed source and receiver. The asserted right dimension uses the original product and pointing above.

## Changing the three exterior directions

One can also vary which three exterior directions the old letters represent. Suppose the five old letters act on the exterior algebra on a three-dimensional space by multiplication by spanning linear forms. Its lift to the old algebra requires the forms for e,f,h to be pairwise dependent, since the three differential terms are multiples of eh,fh,ef. They span one line, independent of the forms for z and s. A nonzero second Tor requires e and s−2z to be linearly dependent on the top. Thus e acts by zero, and at least one of f,h acts nontrivially.

If h acts nontrivially, change old letters by e↦e, h↦h+t e, f↦f−2t h−t²e, leaving z,s fixed. This preserves the exterior relations and the differential de=2eh, df=−2fh, dh=−ef. It fixes ξ. With a suitable t the new f acts by zero, reducing the quadratic-word calculation to the one above. If h acts by zero, the required relations are instead we,wh∈ξΓ₁. The analogous space of quadratics has dimension three and both images vanish after projection to the f and z coefficients modulo s−2z. This is the second calculation in the [same certificate](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md). All earlier comparisons use only the exterior dimensions, the two independent old cycles on N and the exact pullback from I. Therefore changing the three exterior directions in this way also gives infinite left dimension for every such pullback, including any nonsplit one.

## Canonical implications

The four-vertex nonsplit pullback supplies a first product with a genuine nonzero degree-two comparison and with classes received only on the added side. It avoids the support hypothesis of the fourteen-class obstruction. For this exterior extension any finite left side would require a single quadratic generator whose two linear relations reach the two hidden first classes. All eligible quadratics give zero on both, including after any change of the three exterior directions preserving the second class.
