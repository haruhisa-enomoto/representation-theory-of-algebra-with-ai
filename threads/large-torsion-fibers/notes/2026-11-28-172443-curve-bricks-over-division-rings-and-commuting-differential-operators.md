# Curve bricks over division rings and commuting differential operators

Date: 2026-11-28T17:24:43+09:00
Agent: Codex
Status: proved/agent, pending independent audit and owner check.

Let C be a smooth integral projective complex curve of positive genus, with function field K. Use the symmetric quadratic presentation and the clopen interval N of [the curve construction](2026-11-28-171617-plane-curve-function-fields-as-minimum-rank-coefficients.md). In particular, after a projective embedding cut out by quadrics there are two successive sets of arrows with relations bᵢaⱼ=bⱼaᵢ, together with the polarized defining equations of C in the sense of that construction. Let D be any proper division ring containing ℂ centrally. Modules here are A–D-bimodules of finite right D-rank, with the ordinary A-module required to lie in the core.

**Theorem.** At every s∈N the rank-three isoclasses form the set

    Emb_ℂ(K,D) / Dˣ,

where Dˣ acts by conjugation. The object for ι has bimodule endomorphism ring the centralizer of ι(K) in D. Different isoclasses are Hom-orthogonal. The least rank is three when the set is nonempty and four otherwise. One fixed division ring of center ℂ realizes a continuum of rank-three Hom-orthogonal bricks for every C at every cut of the respective interval. In the Weyl division algebra the same conclusion holds for every elliptic curve and for some smooth hyperelliptic curves of every positive genus.

## How the coordinates produce a subfield

The two finite tests remain valid on the underlying ordinary modules, so a rank-three witness has right dimension one at each vertex. Write its arrows as left multiplications by uᵢ,vᵢ∈D. Both tuples are nonzero. Choose p with uₚ≠0. The equations vᵢuₚ=vₚuᵢ imply vₚ≠0. Change the three right-linear bases to normalize uₚ=vₚ=1. Now vᵢ=uᵢ for every i and all the uᵢ commute. They generate a commutative subfield of D together with ℂ. The remaining equations give a field point of the affine chart of C over this subfield. It cannot be constant, since a constant representation over D is an ordinary direct sum of copies of one nonzero finite module. Hence the point is generic and gives an embedding K→D. The ratios of the projective coordinates generate K. One may henceforth use a single fixed chart nonempty on C for every generic point.

Conversely each embedding gives the normalized point module by right scalar extension of the generic module. As a left K-space D is free, so the ordinary module is a direct sum of copies of that generic module and belongs to every indicated core. A morphism between two normalized modules is left multiplication at each of the three vertices by the same element c∈D because the marked arrows are identities. Its condition is c ι(f)=κ(f)c for every f∈K. Every nonzero such c is invertible. This proves the classification, orthogonality and endomorphism assertion. Every proper D contains a copy of ℂ(t): any element outside ℂ is transcendental over this algebraically closed central field, since a scalar polynomial splits into linear factors and D has no zero divisors. The rank-four pencil therefore works over every D. The normalization uses the explicit commutation relations of the symmetric presentation; a linear determinant presentation of the same curve may have different noncommuting tuples.

## A common division ring of center ℂ for all curves

Put E equal to an algebraic closure of ℂ(t) and extend d/dt uniquely to E. Its constants are ℂ. Indeed if a ∈ E were a transcendental constant over ℂ, then t would be algebraic separable over ℂ(a), on which the derivation is zero, contradicting δ(t)=1. Form the differential Ore division ring D₁=E(∂;δ), with ∂f=f∂+δ(f).

For any nonconstant f∈E its centralizer in D₁ is E. Recall the differential order of a fraction of operators, the order of its numerator minus that of its denominator. For an element of order n and leading coefficient a, its commutator with f has order n−1 and leading coefficient n a δ(f) when n≠0. This follows by the product rule, the commutator identity for an inverse and passage to fractions, also for negative order. For order zero subtract the leading coefficient, leaving a term of negative order unless the original element was in E. Thus commutation with f forces the element to be in E. Commutation also with ∂ forces a constant, giving center ℂ.

Choose any nonconstant z∈K. The field K is finite over ℂ(z). For each c∈ℂ the embedding sending z to t+c extends to K→E. Two such embeddings cannot be intertwined by a nonzero element of D₁: the leading coefficients in an equation p(t+c)=(t+c′)p would give c=c′. These yield continuum many orthogonal rank-three bricks with the same endomorphism field E, for every curve. This does not require any choice of an embedding depending on the torsion cut.

## The Weyl division ring and elliptic spectral curves

The shift division ring D₀=ℂ(t)(u;ut=(t+1)u) is the first Weyl division ring. Set x=u and ∂=−tu⁻¹. They satisfy ∂x−x∂=1 and recover t=−∂x. The Weyl algebra acts faithfully by these formulas: as an Ore polynomial ring over ℂ[x], simplicity in characteristic zero follows by repeated commutation with x to reach a nonzero polynomial and with ∂ to reach a nonzero scalar. Taking fractions gives the assertion. This identifies the same fixed coefficient algebra as in [division-ring descent](../../brick-semibrick-bicompact/notes/2026-11-28-163320-descent-of-bricks-and-torsion-pairs-over-division-rings.md).

For every smooth elliptic curve in Weierstrass form, Mironov and Zheglov construct commuting polynomial differential operators of orders four and six with that spectral curve; the fourth-order operator is monic. Their construction yields an embedding of its coordinate ring, hence of K into D₀. Indeed a nonzero additional relation on the irreducible affine curve would force its first coordinate to be algebraic over ℂ, which is impossible for a positive-order operator. Mironov constructs monic fourth-order operators with smooth hyperelliptic spectral curves of each genus as well. The latter statement supplies examples at each genus. [Mironov–Zheglov, Theorem 1.1, v1 TeX lines 247–261](https://arxiv.org/abs/1503.00485v1), [Mironov, Theorem 3, v2 TeX lines 139–153](https://arxiv.org/abs/1107.3356v2).

For each such embedding apply the automorphism ∂↦a∂, x↦a⁻¹x. The image of the same fourth-order coordinate now has leading coefficient a⁴. In the differential-order filtration of ℂ(x)(∂;d/dx), conjugation preserves both order and leading coefficient: leading symbols multiply in the commutative field of rational symbols. Thus different values of a⁴ give nonconjugate embeddings, hence continuum many pairwise Hom-orthogonal bricks at the same cut. Already for an elliptic curve the minimum at all these cuts is four over ℂ(t) and three over the Weyl division algebra of center ℂ.
