# An indecomposable two-class source and the number of first classes the original columns must miss

Date: 2026-11-18T17:02:21+09:00
Agent: Codex /root
Status: proved/agent using verified-computationally rational Hom, Ext and column products. Independent mathematical audit and owner check are deferred.

There is an indecomposable module of dimension 42 carrying both first Tor classes required by the original and added fields. It maps nonsplit onto I=J e₀. In the resulting 1728-dimensional algebra both first comparisons are isomorphisms. A different comparison at vertex one still makes both regular dimensions infinite. The same obstruction counts how many independent classes a candidate with a finite left side would have to reserve for the added product.

## Joining the columns at vertex one

Use B=G₀/ξG₂ with ξ=e(s−2z), P=P₀²⊕P₁² and the receiver U=I⊕S₂²⊕S₁²⊕E₃⁴⊕E₄² from the [mixed quadratic construction](2026-11-18-165549-a-mixed-quadratic-product-covers-the-first-tor-and-the-original-column-tests-every-intermediate-row.md). The submodules H⊂H⁺⊂J e₁ have vectors (7,8,1,0,0) and (10,12,1,0,0). They have the same top line at two spanned by u₁, whose images under the five arrows are independent.

Take N to be the kernel of the joint functional I⊕H⊕H⁺→S₁. In the bases of the rational certificate its three components are

    φ = (1,0),
    λ = (0,0,0,0,1,0,0,0),
    μ = (0,0,0,0,0,0,1,2,3,4,0,0).

Both λ and μ kill the images from vertex two. The projection N→I is onto since λ is nonzero. The composites of (λ,μ) with maps I→H⊕H⁺ span just the second coordinate functional on I₁, so φ cannot lift and the projection is nonsplit. Exact computation on the right dual of N gives its vector (19,21,2,0,0) and endomorphism dimension eight. In a basis of endomorphisms the three vertex traces are (0,0,0) on seven basis elements and (19,21,2) on the eighth. Every idempotent therefore has a rank vector proportional to (19,21,2). These entries have greatest common divisor one, so the rank vector of an idempotent is zero or the full vector. Thus N is indecomposable. The same trace argument works after field extension in characteristic zero since the endomorphism space is the kernel of linear equations over ℚ. [Exact rational source, endomorphism traces and column maps](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md)

The two original top vectors survive independently in Tor₁(B,N). The map η:N→(J e₁)² sends them to u₁ in the respective columns. The map into the two S₂ summands of U also receives both. At vertex one, eleven independent generators of N are available, and its epimorphism onto I uses two. Choose two further independent maps to the S₁ terms of U. With the identity on E₃⁴⊕E₄² this defines an onto added projection and a jointly injective first product on M=N⊕E₃⁴⊕E₄², since N already embeds in I⊕(J e₁)². Both first Tor maps are isomorphisms and there is no higher Tor on these three terms. The vector of M is (19,25,12,8,2). The previous determinant calculation applies to every intermediate row and the realization with vector (1,4,6,4,1) has dimension 1728. The usual pointing is zero on P₁², so the quotient J U→J I→S₂ again yields infinite right regular dimension. [Determinant](2026-11-18-165658-a-balanced-nonsplit-source-covers-both-first-classes-and-coupling-its-two-columns-loses-one.md#the-left-regular-condition-on-the-enlarged-summand) [Right regular comparison](2026-11-18-165549-a-mixed-quadratic-product-covers-the-first-tor-and-the-original-column-tests-every-intermediate-row.md#the-first-product-and-the-infinite-regular-side)

## What a nonzero map at vertex one costs

Keep B and let P be any sum of P₀ and P₁. Assume a finite left regular dimension would require dim C=t(1,4,6,4,1). Suppose the source has E₃, E₄ and an ordinary N as direct summands, where N is supported at zero, one and two, n₁=n₀+n₂, and there is an epimorphism π:N→I. Put r=dim Tor₁(B,N). Suppose there is a map η:N→(J e₁)ᵐ inducing rank ρ>0 on this first Tor. The map η need not be a component of the chosen first product.

If r<6ρ, a finite left regular dimension requires a nonzero q(C₁) in B₁. Moreover, writing A=(C e₀)Γ and a=dim(C₁/A₁), it requires

    a ≥ 1,          r ≥ 3ρ+2a.

Since 6ρ≥3ρ+2 for ρ≥1, the necessary bound r≥3ρ+2 holds without the hypothesis r<6ρ. In the displayed construction r=ρ=2. Even four complementary source classes, two going to the original field and two going only to the added field, fall below the necessary bound of eight.

To prove the restriction, suppose the left dimension finite. The recurrence QT=iM[1] again forbids a field class of Q(iM) with zero structural image, since End(T)=ℚ and M has several independent summand projections. The only positive Tor which the original and added rows can receive from N is Tor₁(B,N). The original rows have terminal relations, and the resolution of B has no further generator below three. Consequently Tor₁(C,N) maps injectively there under q and Torⱼ(C,N)=0 for j≥2. The balanced Euler pairing gives

    dim(C⊗N) = dim Tor₁(C,N) ≤ r.

Choose cycles y₁,…,yρ∈N₂ with η(yⱼ)=u₁⊗wⱼ for independent wⱼ∈ℚᵐ. There are no incoming boundaries in vertex two. The degree-two words on u₁ span a seven-dimensional space in (J e₁)₀. The space ξ(J e₁)₂ has dimension one. Thus the image of B⊗N→B⊗(J e₁)ᵐ has dimension at least 6ρ, as seen already on the degree-two words applied to the yⱼ. In particular B⊗N is too large for q to be nonzero at zero, since any such map onto the cyclic B would induce an epimorphism on ordinary tensor. The original projection g also vanishes at zero. A nonzero bottom vector in R₀ or R₁ gives at least n₀ independent ordinary tensors with N, since their first relations are terminal. Here n₀≥7ρ+2, as the words on the yⱼ are killed by π while I₀ has dimension two. In particular g and q vanish on A.

There is now a sharper upper bound. The two top vectors of J e₁ generate ten dimensions at one and all ten dimensions at zero. Adjoining the two missing generators at one gives the minimal cover P₂²⊕P₁²→J e₁, an isomorphism at vertices one and two. Its kernel is P₀²⁰. Since q(C) is zero at vertex zero, Tor₁(q(C),J e₁)=0 by this resolution. Naturality with respect to η shows that Tor₁(C,N) maps into the kernel of Tor₁(B,η). Consequently dim(C⊗N)≤r−ρ. [Ranks of the products on the two column generators](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md)

If q(C₁)≠0, take c∈C₁ mapping to the nonzero linear form ℓ in B₁. Write V₁ for the space spanned in (J e₁)₁ by the five first images of u₁. The map

    Γ₁ → Hom(V₁,(J e₁)₀/ξ(J e₁)₂),        ℓ ↦ (v ↦ ℓv)

has rank five, and every nonzero ℓ acts there with rank at least two. Here Γ₁ denotes the space of the five linear letters between the indicated consecutive vertices. In the nine-by-five multiplication matrix of a general linear combination of the five letters, the two-by-two minors span all fifteen quadratics on the five coefficients. Vanishing of all minors would make the squares of all five coefficients zero. The letter e itself acts with rank two. [Exact rank and quadratic minor calculation](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md)

Choose first arrow combinations p₁,p₂ for which ℓ p₁u₁ and ℓ p₂u₁ are independent modulo ξ(J e₁)₂. Then the 2ρ tensors c⊗pᵢyⱼ are independent in C⊗N. Their images under q⊗η are the independent vectors [ℓ pᵢu₁]⊗wⱼ in B⊗(J e₁)ᵐ. All lie in the kernel of C⊗N→C⊗I because I₂=0. Also (C/A)⊗I has dimension 2a, since C/A is zero at vertex zero and I has two generators at one with relations at zero. Right exactness now gives dim(C⊗N)≥2ρ+2a, and a≥1 since q kills A. Comparing with the upper bound r−ρ gives the assertion.

It remains to rule out q(C₁)=0. The image of q would start at vertex two or later, so its first syzygy would start at three or later. Hence the map Tor₁(C,N)→Tor₁(B,N) would factor through zero. The injectivity and Euler identity above would give C⊗N=0 and therefore C⊗I=0. Thus A₁=C₁ and the square matrix of bottom linear relations has invertible two-by-two evaluation on I. The [bottom syzygy argument](2026-11-18-165929-two-marked-coordinates-and-the-corank-one-obstruction-for-a-balanced-source.md#evaluating-the-first-relation-matrix) now applies directly. In detail, if β is its linear syzygy dimension and k is the number of new minimal quadratic relations, β≤t and Tor₁(A,N) has dimension at least n₂(t+k−β). It embeds into the zero Tor₁(C,N), so β=t, k=0 and A₂=C₂. A new minimal cubic relation would return T on E₃, hence A₃=C₃. A nonzero terminal quotient of C by A returns T on E₄. With zero quotient g=0 gives the original infinite raising sequence. The case t=0 also has g=0. This proves the restriction.

## Canonical implications

One can join two active first classes inside an indecomposable low component while preserving the two actual isomorphisms and the nonsplit quotient onto I. With this receiver, both regular dimensions still diverge for every intermediate row. The vertex-one obstruction also applies to sources with arbitrarily many additional top directions. In this balanced architecture, if the original columns detect two independent first classes, a finite left side requires at least eight source classes. At least six must lie in the kernel of the original first comparison.
