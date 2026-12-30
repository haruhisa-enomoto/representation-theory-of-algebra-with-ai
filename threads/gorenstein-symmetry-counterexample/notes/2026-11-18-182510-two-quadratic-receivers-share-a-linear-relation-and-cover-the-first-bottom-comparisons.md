# Two quadratic receivers share a linear relation and cover the first bottom comparisons

Date: 2026-11-18T18:25:10+09:00
Agent: Codex /root
Status: proved/agent using exact rational module and projective maps. Independent audit and owner check are deferred.

Use the five-vertex Γ, original ideal J, projectives Pᵢ=Γeᵢ, rows C=R₀ and B=R₀/K′ and cubic submodule Z⊂J e₂ of the [reversed-quadratic construction](2026-11-18-181930-reversing-a-quadratic-relation-realizes-all-second-regular-extensions-by-one-map.md). Write I=J e₀. The old left module V is obtained by moving the two nonzero vertex spaces and five arrow maps of I from zero and one to one and two. In particular s acts by zero on V. Its four K′ directions are invertible, its endomorphisms are scalars, and its first extensions into I and V have dimensions five and thirteen.

## A common source for two upper receivers

For λ=0,3 put aλ=h+λz. In the ordered basis ef,eh,ez,es,fh,fz,fs,hz,hs,zs take Δλ:P₂→P₄² with target rows

    (0,3, 3λ, 0,−3, λ,−2,−3,−3,−3λ),
    (0,0,−6λ,−3, 2,4λ,−1, 3, 0,  0).

Kill the whole remaining bottom after imposing Δλ and call the resulting left module Fλ. Its vector is (0,15,19,10,2). Both resolutions have the form P₀→P₂⊕P₀→P₄² and second differential (s aλ,0). Indeed Δλ has ranks 9,5,1 at zero through two and s aλ spans its bottom kernel. In the original row R₀ one has (s aλ)R₂=sR₁ at all five vertices for both λ. The restrictions of Δ₀,Δ₃ to K′₂→(K′₄)² have determinants 2063408256 and −13974557125248. The word s aλ takes B₀ injectively into B₂. The cubic map from Z to each Fλ has four-column minor −2/1089 or 567/242. [Exact matrices and products](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

Take two generators at vertex two and impose the three linear relations (s,0),(0,s),(h,h+3z) and the whole bottom. Write T for the result, of vector (0,7,2,0,0). Its linear differential has rank thirteen at zero. The two independent relations s² on the first two columns span its kernel there. Adding seven bottom relations gives a minimal resolution

    P₀² → P₁³ ⊕ P₀⁷ → P₂² → T.

The pair Lλ=aλ(−2f,−3e−f) consists of quadratics in the two upper projectives. It satisfies sLλ=aλΔλ and aλLλ=0. Send the first top generator to L₀ in F₀ and the second to L₃ in F₃, each with zero component in the other receiver. The third linear relation is killed because aλLλ=0. The resulting map θ:T→F₀⊕F₃ is the identity between the two projective second syzygies in the displayed bases. Pullback on Ext² to an old target W takes the two quotients W₀/(s aλ)W₂ to W₀/sW₁ in their respective coordinates. Thus it is an isomorphism on all J eᵢ, on P₀ and on every target with zero bottom. At V it is also an isomorphism on Ext¹. The first two linear relations supply V₁² and the third contributes no cokernel since hV₂=V₁. The map on these two coordinates is given by h and h+3z from V₂ to V₁, with determinants −1/4 and 2.

The seven-dimensional first group Ext¹(T,P₀) is spanned by pullbacks from F₀ and F₃. On the seven bottom relations each receiver supplies a subspace of rank four and together their rank is seven. For I the seven bottom relations supply fourteen dimensions and the three linear relations supply six. The second differential induces zero on I since sI₁=0, and I₂=0. Pullbacks of the free bottom classes from F₀,F₃ reach all fourteen bottom dimensions. The five classes in Ext¹(V,I) pulled back along all maps T→V span the remaining six coordinates modulo the bottom ones. In the computation every map T→V is given on its two generators by a vector in the kernel of (h,h+3z):V₂²→V₁. Lift the three linear relations into the eight linear relations of V and apply the five cocycles there. Their joint rank is six. This gives all twenty first classes into I.

For each i=1,2,3 the maps from Tᵢ=Pᵢ/(Pᵢ)₀ to the two Fλ jointly span Ext¹(Tᵢ,P₀). The respective ranks are five, ten and ten. Indeed all top words in both target projectives can be used and the sole free bottom relation of each Fλ reads their products modulo the image of (Δλ)₀. The same maps span Ext¹(Tᵢ,I), since the two bottom values in I₀ can be chosen independently before taking the quotient by Hom(Pᵢ,I).

## An upper receiver with relations at three

Take a linear injection P₃²→P₄⁵ and add its five complementary bottom relations. The resulting module H has vector (0,30,40,23,5) and resolution

    0 → P₃² ⊕ P₀⁵ → P₄⁵ → H → 0.

The five coefficient matrices are given in the certificate. The ranks at zero through three are 20,20,10,2. The map on (K′₃)²→(K′₄)⁵ has determinant −12793423218241540383945/32. Thus K′⊗ᴸH=0, and Tor₁(B,H)=B₀⁵ has dimension ten. These classes can all be lifted from copies of Z. Send each top generator to a linear word in one of the five upper projectives. Modulo the image of the bottom differential the combined images of the four cubic relations span the five-dimensional complement. Choosing the five pivot columns and using the two generators of B₀ gives the ten classes. The original inclusion Z→J e₂ is injective on first Tor by its projective-dimension-one quotient. [Rational linear injection and cubic pivots](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

Set U=F₀⊕F₃⊕H⊕P₀⁹⊕V⁴⁴. With source dimensions (a,b,c,d,0), the four nonconstant graded determinant coefficients are

    2a−756,                       −4a+4d−672,
    −1560a+112b−120c+16d+112,     3120a−3120b+3344c−3568d.

All vanish at m=(378,15894956,14830452,546,0). These follow from the [graded determinant formula](2026-11-18-172346-shared-bottom-relations-pair-eight-classes-and-the-original-quartic-row-reaches-the-same-eight.md#the-graded-determinant-excludes-every-integral-source-vector-on-this-receiver). For every source of this vector and every product the intermediate right simple survives and the right regular injective dimension is infinite. The kernel K′ kills U in every degree and the first tensor of R₀ on U has dimension eighteen. The original tensor of M has zero positive homology because m₄=0. Finally χ(K′⊗ᴸM)=4258016>7560=20m₀, which gives the required field kernel even if K′⊗ᴸM is ordinary. These are all the inputs to the [kernel-triangle proof of right infinity](2026-11-18-175617-an-original-row-quotient-forces-right-infinity-through-its-kernel-triangle.md#right-infinity-for-all-sources-of-this-vector).

Choose t=164400. The following source has vector m.

    M = (T ⊕ V⁴⁴)ᵗ ⊕ Z⁷ ⊕ P₀²⁶⁶ ⊕ T₃⁵³² ⊕ T₂³¹⁷²² ⊕ S₁¹¹²⁸⁸⁶.

Use θ and the identities on V to map M→Uᵗ. For every W in add(J⊕U) the degree-two pullback is an isomorphism, and the degree-one pullback is an isomorphism at V. The remaining source summands have projective dimension at most one and zero first group into V. In particular dim Ext¹(M,V)=94694400=t·576. Choose separate added coordinates for the maps supplying the first groups into P₀,I on all T and Tᵢ summands, and use the identities on the V summands. Use seven original inclusions of Z and the preceding cubic maps to cover all eighteen first receiver classes. The inclusions give the required first groups from Z into P₀,I because their quotients have projective dimension one. Enough old P₂ columns and P₀ columns supply all these independent original and added coordinates. Thus the first positive field comparisons on P₀,I are injective, in addition to the normalized functor isomorphisms at every second regular input and at the first input V.

## The upper first group excludes every projective-dimension-one quotient in this construction

For the receiver and vector m above, suppose an arbitrary source M has a submodule (T⊕V⁴⁴)ᵠ with quotient L of old projective dimension at most one. Then every choice of products gives infinite left regular injective dimension, for every multiplicity q.

The quotient condition identifies Ext²(M,P₀) with Ext²((T⊕V⁴⁴)ᵠ,P₀). The ratio forced by finite left dimension would therefore be q. Since F₀ has zero bottom, Ext¹(JP,F₀)=0. The [same regular ratio](2026-11-18-175712-proportional-extension-dimensions-on-regular-inputs-exclude-the-entire-cubic-source-vector.md#a-common-ratio-for-positive-extension-groups) must apply to Ext¹(M,F₀).

One has dim Ext¹(T,F₀)=11. The minimal resolution gives 3·15−2·19+dim Hom(T,F₀), and the last dimension is four. To compute it, lift each of the two generators of T to a pair of quadratics above F₀. The three linear relations must land in the image of (Δ₀)₁. The resulting kernel has dimension six, of which two are changes of lifts by the quadratic relation. By contrast the Euler form gives dim Ext¹(F₀,F₀)≥16, dim Ext¹(F₃,F₀)≥15 and dim Ext¹(H,F₀)≥10. The first includes the identity endomorphism. All second groups into F₀ in these formulas vanish. The V contributions to the regular ratio cancel. The exact sequence for the submodule then requires

    dim Ext¹(L,F₀) ≥ 30q.

Write gᵢ and ℓᵢ for the multiplicities of Pᵢ in the minimal cover and the first projective term of L. There is no fourth vertex. The resolution is injective on its first projective term. By minimality, the bottom vector spaces of P₁^(ℓ₁) and P₂^(ℓ₂) land in the bottom of P₂^(g₂)⊕P₃^(g₃). Hence 5ℓ₁+10ℓ₂≤10g₂+10g₃. Since F₀ has zero bottom and the first projective term has no generators above two,

    dim Ext¹(L,F₀) ≤ 15ℓ₁+19ℓ₂ ≤ 30(dim L₂+dim L₃).

The lower bound now gives 91q≤m₂+m₃ and hence q≤162978. On the other hand the old projective Euler coefficient at zero is 142963268 for m and 875 for T⊕V⁴⁴. For L this coefficient is g₀−ℓ₀≤dim L₀=378, so q≥4084654/25>163386. This contradiction covers every extension with the stated submodule and quotient, including arbitrary changes to their gluing and all products. It leaves open sources whose second syzygy is realized by a different filtration.

## Nonsplit bottom extensions of the quadratic pair

Redistribute any of the nine bottom simples of U into an extension

    0 → P₀ᵏ → N → F₀⊕F₃ → 0.

Use N and the remaining bottom simples in place of F₀⊕F₃⊕P₀⁹, keeping H and V⁴⁴. Every such change still gives both regular dimensions infinite for every M in the preceding submodule-and-quotient family.

For the right side K′ kills the extension as well as its terms and the unaltered H still gives ten positive classes on R₀. The determinant and the Euler rank bound for the right simple use the unchanged vectors. A copy of P₀ also remains a regular input, since the pair of extension coordinates spans at most a two-dimensional subspace of the nine bottom copies.

For the left side it suffices to treat a nonsplit extension. Each Ext¹(Fλ,P₀) has dimension one, so the extension is specified by two vectors u₀,u₃ in the bottom coefficient space. The first pullback tables identify Hom(T,Fλ) with four-dimensional subspaces Sλ of Ext¹(T,P₀), with dim(S₀+S₃)=7. A pair of maps from T lifts to N precisely when its pullbacks satisfy x₀⊗u₀+x₃⊗u₃=0. If the vectors are independent, there is no nonzero lift. If precisely one is nonzero, no map to its corresponding Fλ lifts with a nonzero projection there. If they are nonzero and proportional, rescale one coordinate. Then S₀∩S₃ is a line and there is exactly one map up to scalar that lifts. Its induced map from the two second syzygies of T to those of F₀⊕F₃ is zero. To verify this last assertion, express each of the two linear s relations of T in the P₂ relation of Fλ, multiply its lift by s at the bottom and read the coefficient of s aλ. On the kernel of the joint first bottom table all four coefficients vanish. Also Hom(V,Fλ)=0 for both λ, by imposing the eight linear relations of V on the two top lifts. [The coupled comparison matrices](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

Under any of the nonsplit possibilities a nonzero direction of Ext²(N,P₀) has zero pullback along every map from T⊕V⁴⁴ to N. Indeed Ext²(F₀⊕F₃,P₀)→Ext²(N,P₀) is an isomorphism since the inserted bottom is projective. Restriction from M to the repeated submodule is also an isomorphism in degree two by the projective-dimension-one quotient. Thus the nonzero direction is killed by pullback along every component of the product into N. Its dual gives a direct target summand Ind B missed by the degree-two regular field at P₀. Finite left dimension would kill this summand after a power of Q′. The eventual field isomorphism at P₀ would then kill the source as well. This is impossible because the intermediate simple survives and Ext²(M,P₀) is nonzero; the Euler lower bound above already forces q>0. The obstruction here concerns extensions of the two quadratic receivers by bottom projectives with H unchanged.

## Canonical implications

An actual source now realizes every second regular comparison, realizes the first comparison on the interior shifted column, and supplies the full first comparisons on both the bottom simple and original bottom column. A first extension into the quadratic receiver forces more classes than any complement of projective dimension one can supply at the determinant-one vector. Every nonsplit bottom extension of the quadratic pair loses a required second direction for the same source family.
