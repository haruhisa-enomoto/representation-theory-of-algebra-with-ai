# A complete intersection curve of bricks and its horizontal branches at two

Date: 2026-12-16T10:58:14+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Consider the [ordinary pinned algebra A of rank 315](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md) used in the integral ARC comparison. Let P be monic of degree n≥1 over 𝔽₂ with P(0)=1. Take its scalar brick of transfer P(u)/uⁿ with zero covector. We compute **all** its scalar formal deformations up to isomorphism, including lifts out of characteristic two. The ambient algebra is fixed. The input is one polynomial.

* In characteristic two the local scheme is always a **complete intersection curve**. Its tangent dimension is the number of distinct irreducible factors. This holds with arbitrary multiplicities. For a single irreducible factor there is a smooth disk although Ext² is one-dimensional.
* Suppose also P(1)=1. A lift over the integers of some finite extension of ℚ₂ exists **if and only if** the sum of the roots of P with multiplicity vanishes. In this case the full local ring is finite free over ℤ₂[[b]]/(2b). Its two pieces over 2=0 and b=0 have the same rank. The latter is finite flat over ℤ₂. We do not assume that its generic fibre is reduced.
* For P=u⁴+u+1 the horizontal branch is exactly the integers of ℚ₂(∛2). There is no lift to ℤ/8. A totally ramified cubic extension suffices for a lift all the way to characteristic zero. This is the same base **field** as the one obtained [from ramification of the loop at the simple pole](2026-12-16-094324-the-ramification-breaks-of-the-root-loop-and-a-cubic-local-field.md) by a different argument. No identification of the two deformation problems is asserted.
* There is a uniform global count. In characteristic two the polynomial equations before imposing invertibility form a finite flat cover of a line of degree binomial(2n,n). Half this degree remains generically on the locus giving bricks. Both counts include scheme multiplicity.

## 1. The two polynomials

Write p,h for **monic** polynomials of degree n with p reducing to P and h reducing to P. In this note h is a polynomial, not the transfer. The completed local ring at our brick is the one defined by

    p(u) h(u) = (1+u) p(u²) − u h(u²).                                  (1)

To see this, use the [invariant polynomial chart](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md#1-an-invariant-polynomial-chart) with h=p+N. Keep the signs before reduction. The alternating double has numerator p(u²)−uN(u²), the cascade p(u)(p(u)+N(u)), and both have denominator u^(2n). Their state frames are bases since they are so on the reduction. This gives (1). It gives actual bricks on every field where p(0)≠0 and (1) holds. Indeed the first numerator has nonzero constant, hence both doubles are minimal, and the root determines every map by cyclicity. The same reconstruction works over local rings with p(0) a unit. The state of the original system is the shift with a cyclic input. The equation for its covector is commutation with the shift, and the output row of the covector can be prescribed uniquely by observability.

Here is why no further deformation directions occur. Up to basis changes use the [free coordinates on the first double](2026-12-16-095939-every-scalar-divisor-gives-a-return-on-a-free-formal-algebra.md#1-a-free-chart-in-the-noncommuting-variables), equivalently its two scalar polynomials. Write Ψ for passage from the first double to the second. The locus of denominator u^(2n) and monic numerator is exactly the above polynomial chart near the point, by separating even and odd coefficients. It is invariant under Ψ also over ℤ₂. The derivative on the complementary quotient modulo two is nilpotent. In the [Cartier calculation](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#3-put-the-cotangent-directions-back) the denominator operator for q=uⁿ is nilpotent and the extra leading coefficient contributes zero on its diagonal. Thus some iterate of Ψ on transverse coordinates lies in their ideal times the maximal ideal. At a fixed point over any local Artin deformation ring this forces all transverse coordinates to vanish successively. Cyclic state frames remove all state changes, and root scalars act trivially. This proves the assertion on the completed local ring, including both kinds of lifts.

Write a=[u^(n−1)]p, b=[u^(n−1)]h, c=b−a. The two leading equations of (1) are the identity in degree 2n and

    2b=0                                                               (2)

in degree 2n−1. Let Xₙ be the auxiliary scheme over ℤ defined by just the 2n−1 coefficients in degrees 0,…,2n−2. In characteristic two it is the whole solution scheme. Integrally one must also impose (2). We retain points with p(0)=0 in Xₙ for the global count only.

## 2. A finite flat projection

The morphism c:Xₙ→𝔸¹_ℤ is finite flat of degree binomial(2n,n). In the product of two projective n-spaces over the c-line write L,R for the two polynomials, with top coefficients l,r. Homogenize the low equations using

    L R − (1+u)L(u²) r + u R(u²) l,

and add the equation

    R_{n−1} l − L_{n−1} r = c l r.                                       (3)

All 2n equations have bidegree (1,1). No geometric point is at infinity. If l=r=0 the product LR vanishes since its degree is ≤2n−2. If l=0 and r≠0, (3) gives deg L≤n−2. The low equation is then the entire equality LR=(1+u)L(u²)r. The degree on the left is strictly larger. If r=0 and l≠0 then deg R≤n−2 and LR=−uR(u²)l gives the same contradiction. Thus the morphism is projective and affine, hence finite.

For clarity we give the degree and flatness argument. On every geometric fibre there are 2n equations in the smooth 2n-dimensional product cutting a finite scheme. At its points they are a regular sequence by the parameter criterion in a regular local ring. The Koszul complex resolves its structure sheaf, also if the fibre were empty. Twist by (m,m) for m≥2n and take the alternating sum of dimensions of sections of the terms, which have no higher cohomology. The length is

    Σ_{j=0}^{2n} (−1)ʲ binomial(2n,j) binomial(m−j+n,n)²
      = (2n)! / (n!)².

The last equality is the top finite difference. This gives flatness too. Locally on the integral base a finite module of this constant fibre dimension is generated by that many elements by Nakayama, and there is no kernel from the corresponding free module since there is none generically. At a closed point of the characteristic-two fibre the 2n−1 low equations are consequently a regular sequence in the 2n variables. They define a one-dimensional complete intersection. The same argument applies to the completion. Its tangent dimension at P is the [Cartier count](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#5-derived-meaning-and-two-different-sorts-of-deformation).

In characteristic two the generic part giving actual bricks has length binomial(2n−1,n−1). Indeed the constant equation factors as p(0)(h(0)−1)=0. Replacing it by h(0)=1 replaces a (1,1) equation by a (0,1) equation. The projective scheme so obtained is still contained in the previous one. Its fibre length by the same finite difference is binomial(2n−1,n−1), using the difference in the second variable first.

The intersection with p(0)=0 on this last scheme is finite over the field. For n=1 this follows from the two constant values. For n≥2 the coefficient of u gives [u]p=1 there. Take its projective closure over the field, forgetting c and imposing the homogeneous form of this last condition also. Both leading coefficients cannot vanish. If l=0 normalize r=1. The full relation in characteristic two gives R=(1+u)L(u²)/L, so L(0)=0 forces R(0)=0, a contradiction. If r=0 normalize l=1. Then L=uR(u²)/R has order at least two at zero since R(0)=0, contradicting [u]L=1. Thus the closure is inside an affine and is finite. This proves the assertion about the generic length. In particular the global count does not give a constant number of distinct isomorphism classes at the special values of c.

## 3. The horizontal branch

We need a second projection. In characteristic two the fibre of b on h(1)≠0 is zero-dimensional. Suppose there were a nonconstant integral curve with b constant in it, over an algebraically closed field. Pass to the function field of the curve. At any place let the valuation of a polynomial be the minimum of the valuations of its coefficients. It is additive on products, by reduction of normalized polynomials. Both valuations of p,h are ≤0 by monicity. They cannot both be negative by (1). If h has a pole, normalize h at that place to a polynomial with nonzero reduction H. Then deg H≤n−2 because b is constant. The reduction of p is monic of degree n. Reducing the normalized (1) gives

    p̄ H = u H(u²),

impossible by degrees. Hence all coefficients of h are regular on the complete normalized curve and h is constant. A nonconstant p now gives a nonzero difference L of two solutions at this h, with Lh=(1+u)L(u²). At u=1 the two sides have orders s and 1+2s where s=ord₁ L, a contradiction. This proves the fibre claim.

Return to P with P(1)=1. Let B be the completed local ring of Xₙ at P in residue characteristic two and let b₀∈{0,1} lift the residue value of b. The fibre B/(2,b−b₀) is Artinian, of some nonzero length e, by the preceding paragraph. It follows that

    B is finite free of rank e over ℤ₂[[b−b₀]].                            (4)

Indeed lift a basis of the fibre and expand successively in 2,b−b₀ using completeness. These elements generate since this parameter ideal is primary for the maximal ideal. The 2n−1 equations followed by 2,b−b₀ form a system of parameters in a regular local ring of dimension 2n+1. They are a regular sequence, so the two parameters are regular on B. The two-variable Koszul resolution of the residue field then gives vanishing of Tor₁, hence no kernel for the minimal surjection from the free module. This proves (4).

If b₀=1 then (2) forces 2=0. If b₀=0 the actual ring is B/(2b), finite free of rank e over ℤ₂[[b]]/(2b). Its quotients by 2 and b meet in exactly the Artinian fibre of length e. Their ideals intersect in zero by freeness. The quotient by b is finite free over ℤ₂. It has a point over the integers of a finite extension of ℚ₂ by taking a field quotient after inverting 2 and using integrality. The reduction is the original point after extending the residue field because we used its complete local ring with local special fibre. This proves the lifting test. The necessity follows also directly from (2) and applies even when P(1)=0.

There can be high multiplicity even on this fixed algebra. Write r for the number of distinct irreducible factors of P. In (4),

    e ≥ 2^(r−1),        and e ≥ 2^r if db vanishes on the tangent space.

In fact eliminate the independent linear terms of the characteristic-two equations and the parameter b−b₀, leaving s=r−1 or r variables and s equations in the square of their maximal ideal. For the parameter ideal I generated by those equations, length modulo Iʲ is e binomial(j+s−1,s), since the graded ring of an ideal generated by a regular sequence is polynomial over the quotient. It is at least the length modulo the 2j-th power of the maximal ideal. Comparison of leading coefficients gives the bounds. A large rank alone does not prove large ramification of every individual branch.

For P squarefree compare the [separate mod-4 obstructions](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md#3-the-obstruction-over-ℤ4). Each root trace of an irreducible factor must vanish separately for a lift over ℤ/4. For a ramified lift only their **sum** has to vanish. For example (u²+u+1)(u³+u²+1) gives a brick which lifts through some finite ramified extension although it has no lift even modulo four in the unramified base.

## 4. One factor and the cubic field

For P irreducible of degree n≥2 the low equations have independent derivatives, since their common kernel has dimension one. Thus B≅ℤ₂[[t]]. The differential of b on the tangent generator is

    Tr(√α+1) = Tr(α) + n mod 2,                P(α)=0,

by the two tangent polynomials in [the multiplication calculation](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md#2-quadratic-products). In particular for trace zero and odd degree there is exactly one lift to ℤ₂ in these coordinates. The full ring is ℤ₂[[b]]/(2b).

For P=u⁴+u+1, irreducible by testing the two linear factors and u²+u+1, first use a parameter t on the special fibre. To check the following low-order terms one can multiply the polynomials in (1) modulo t⁴ in characteristic two.

    p=P + (u²+1)t + (u+1)t² + (u³+u²+u+1)t³,
    h=P + u² t    + u t²    + u³ t³.

In particular t is a parameter by its nonzero first variation. The displayed p has constant term 1+t+t²+t³. Thus the displayed uniformizer and p(0)−1 differ by an invertible change of variable. In either parameter b has order three modulo 2. At p(0)=1 the lift modulo four in the low equations is

    p=P+2u,          h=P+2u³

using the indicated coefficient lift of P. Indeed the cross terms of P² give (P²−P(u²))/2=u⁵+u⁴+u, canceled by the displayed correction modulo two after division by two. It follows that b(0)≡2 mod 4 in the coordinate p(0)−1.

Therefore the series b has a distinguished cubic factor with constant term of valuation one by Weierstrass preparation, and its remaining factor is a unit. The cubic is Eisenstein. The horizontal quotient B/(b) is a complete discrete valuation ring of residue field 𝔽₂ and ramification index three. For its uniformizer π the unit 2/π³ has a cube root by Hensel lifting from 1. Its field is exactly ℚ₂(∛2). On the other hand at any ℤ/8 lift the parameter p(0)−1 would be even, so b≡2 mod 4, contradicting (2). This proves the example.

All deformations in this note concern the brick in the pinned leaf. They do not change the integral ARC witness, whose mark is in the separate delay component.
