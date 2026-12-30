# The Rees ring of quantum integer-valued polynomials is a path groupoid

Date: 2026-12-16T15:17:22+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [two ways of filling the mapping torus](2026-12-16-151423-filling-the-mapping-torus-at-its-homotopy-fixed-points.md) give a geometric answer to a question suggested by **the filtered circle**. The variable of the degree filtration can move along a path. When one retains both its initial and its final value, one gets an affine groupoid with an inverse. The restriction at one end has the braided Hopf structure on Gaussian divided powers. The distinction from an ordinary family of groups matters, even over characteristic zero.

The background is [Harman and Hopkins, Quantum integer-valued polynomials](https://arxiv.org/abs/1601.06110v1), including their question about the antipode, and the discussion of a possible quantum filtered circle at the end of [Moulinos, Robalo and Toën, A universal HKR theorem](https://arxiv.org/abs/1906.00118v3). See locally `references/items/arxiv/1601.06110v1/source/main.tex`, lines 112–127, 411, 474–485 and 803–810, and `references/items/arxiv/1906.00118v3/source/HKRsubmitted2020.tex`, lines 5402–5475. The latter explicitly anticipate a role for a braided category. Our results concern the named polynomial ring with its degree filtration and the gluing space in ARC. They give neither a general quantum HKR theorem nor an exclusion of other deformations, stack constructions or coefficient categories.

## 1. A groupoid over the line

Put q=1+ab over any commutative ring R. For integers a,b take the [space P(a,b)](2026-12-16-151423-filling-the-mapping-torus-at-its-homotopy-fixed-points.md) and the paths with both endpoints in B=BS¹,

    B ×ʰ_{P(a,b)} B.

Use the [word computation](2026-12-16-150151-twisted-divided-powers-are-the-cohomology-of-paths-in-the-arc-gluing-space.md) with Z=ℙ(1⊕L^a), section 1, source projection and target L times the b-th power of the tautological line. If δ_j is the tautological class at the j-th letter we now have

    δ_j² = a x_{j−1}δ_j,          x_j=x_{j−1}+bδ_j.

These are the only changes to the relative James proof. The unit faces set the corresponding δ_j to zero. The elementary symmetric functions e_i of the δ_j remain a free basis over R[x], x=x₀. Write y for the final class, [n]=[n]_q and G(n,i) for the Gaussian binomial. The result, as an algebra of functions on arrows, is

    source x,           target y=x+b e₁,                  e₀=1,
    Δ e_n = Σ_{i+j=n} e_i ⊗ e_j,                 ε e_n = 0 for n>0,       (1)
    e_m e_n = Σ_i q^{i(i−1)/2} G(m+n−i,m) G(m,i) (a x)^i e_{m+n−i}.       (2)

Here 0≤i≤min(m,n), and the tensor uses target on the first factor and source on the second. To check the product, first take a,b indeterminate and invert b. Then bδ_j=x_j−x_{j−1}, so the original formula for changes in Chern class gives (2). The polynomial identity holds before inversion since the word rings are free over the parameter ring by the squarefree basis. In particular

    e₁ e_i = a[i] x e_i + [i+1]e_{i+1},      y e_i=qⁱ x e_i+b[i+1]e_{i+1}. (3)

The formulas give a commutative Hopf algebroid, that is, an affine groupoid, for **all** a,b, by the same polynomial argument. Indeed for generic parameters the algebra is just the polynomial ring on the two ends x,y by (3), and the groupoid is the pair groupoid. Composable strings have free bases over the source, by (1). The inverse is polynomial, given by exchanging x,y and solving

    Σ_{i+j=n} e_i S(e_j)=0                  (n>0),              S(e₀)=1.    (4)

All structure identities thus descend from the generic case. The algebra is free over either endpoint polynomial ring.

The finite-order distributions in the word basis have generators x,D and relation D x−q x D=b. The normalized cochains of the nerve of the affine groupoid reduce to the two columns with dt=b c and tc=qct, using the opposite cup as in the [descent argument](2026-12-16-150151-twisted-divided-powers-are-the-cohomology-of-paths-in-the-arc-gluing-space.md#4-descent-gives-the-path-differential). Indeed (3) changes the linear coefficient of yⁿ to b[n]x^(n−1), with the splitting complex unchanged. This recovers the actual differential for the [ordinary modules](2026-12-16-151423-filling-the-mapping-torus-at-its-homotopy-fixed-points.md#3-all-these-marked-diagrams-occur-over-ordinary-finite-algebras).

## 2. The parameter of the filtration is the first endpoint

Put A=ℤ[q,q⁻¹]. In the notation of Harman and Hopkins let ℛ_q be the polynomials in T over ℚ(q) taking values in A on all [m]_q with m∈ℤ. The degree filtration has the basis

    B_n(T)= ∏_{j=0}^{n−1}(T−[j]) / [n]!,         B_n([m])=q^{n(n−1)/2}G(m,n).

This is their binomial basis multiplied by a unit. Nonnegative test values already give the basis by triangular interpolation, and negative integers have Laurent values by the product formula. Consider the Rees ring

    ⊕_{d≥0} x^d (ℛ_q)_{≤d} ⊂ ℛ_q[x].

It has exactly the presentation (1)–(3) with a=1,b=q−1 and

    e_n=xⁿ B_n(T),                  y=x(1+(q−1)T).                        (5)

Indeed (3) follows from the product definition, and comparison over ℚ(q) or multiplication on the basis gives (2). Thus this is the path cohomology formula of **filling just the basepoint loop**. The universal ring has a weight grading with x and e₁ of weight one. It also makes sense in the abstract basis before inverting q, including q=0.

In the evaluation (5) at [m] the arrow takes x to qᵐ x. Composition adds the two step counts. This can be seen by substituting qᵐ x as the second source in (1), or over ℚ(q) using the endpoints. For nonnegative m the interpretation is literally following the second section m times. The filtration parameter changes along the path. For q=1 it stays constant and (2) is the Rees Hopf algebra of **ordinary integer-valued polynomials**. Its relative classifying stack is the integral filtered circle of Moulinos, Robalo and Toën in the coordinate on the line, before dividing out scalings. At q=1 and a=1 this is the case b=0 in (1). The ARC groupoid instead uses a=q−1,b=1. Its q=1 fibre is the divided-power infinitesimal groupoid of the affine line.

There is an explicit map of the two groupoids. On arrows, from the first to the second, pull back e_n to (q−1)^n e_n and x to x. This is induced by the power map on the sphere bundles of the two fillings. The second ring is the subring of the first freely spanned over A[x] by these scaled basis elements. At q=1 it is important to specialize the abstract free bases. The inclusion can cease to be injective after specialization.

## 3. Reversal and the bar involution

The bar involution of Harman and Hopkins sends q to q⁻¹ and T to −qT. Extend it to the Rees ring by sending x to q⁻¹ x. It is a semilinear automorphism of the groupoid, and on the distinguished arrow coordinates it satisfies

    bar(e_n) = S(e_n).

Indeed for m steps it changes the step count to −m at the inverted parameter. Inversion at the original parameter reverses the path starting now at qᵐ x. Both operations on e_n give the same polynomial at the original arrow, namely

    (−1)ⁿ xⁿ G(m+n−1,n)

for m≥1, by factoring the negative exponents in the product formula. Equality on these values suffices by generic polynomial interpolation. The semilinear map scales both endpoints by q⁻¹ and respects composition by addition on generic step counts. Its square is the identity. It differs from inversion on the coefficient ring and the endpoints. This explains a sense in which the bar on coordinates is path reversal, while keeping an honest inverse over the coefficient ring.

The ordinary bialgebra law on ℛ_q corresponding to addition of step counts is T↦T⊗1+1⊗T+(q−1)T⊗T. It preserves the ring by (1) after setting the first x to 1 and the second x to 1+(q−1)T on the first arrow. Inverting 1+(q−1)T allows the ordinary antipode by the same reversal, since its powers supply the denominators of the second starting scale. This localization changes the ring.

## 4. Two obstructions and the Hall product

In fact ℛ_q does not admit an ordinary commutative Hopf algebra structure over A. Over ℚ(q) any such law on the affine line is addition with a shifted origin. To see this, translations are polynomial automorphisms in one variable after extension to an algebraic closure. Thus the law has degree at most one in each variable and the slope of translation is everywhere nonzero, hence constant. The counit forces both slopes to be one. As the ring and its tensor square are free over A the result descends. With c the counit value on T, T−c is primitive. Now specialize q=−1 over ℚ. We have T²=T by (3) and 1,T still independent. A nonzero primitive w=T−c with w²=±w is impossible by squaring its coproduct.

Even a **filtered braided** bialgebra on this degree-filtered ring, with ordinary underlying algebra and braiding on the ordinary tensor modules over A satisfying the tensor compatibility axioms, cannot work. Again specialize to q=−1 over ℚ. Filtration preservation with the total tensor filtration forces w primitive, since the part of degree zero is just scalars. Multiplicativity of the coproduct on w² then forces the braiding to send w⊗w to −w⊗w. Compatibility with multiplication now sends w²⊗w to w⊗w² by two crossings. But w²=±w gives the opposite sign by one crossing, a contradiction. This concerns a braiding defined through the specialization, with the given filtration.

On the other hand setting x=0 in the **source** of the Rees ring gives Γ_q, with e_m e_n=G(m+n,m)e_{m+n}. This is the Hall product counting subspaces over a finite field at prime-power q. It has the braided coproduct e_n↦Σ e_i⊗e_{n−i} in graded modules with braiding on weights i,j equal to q^{ij} times the switch, for q invertible. Compatibility is the Gaussian Vandermonde identity, obtained by grouping the words of a Gaussian binomial expansion at a cut, or by counting a subspace by its intersection with a fixed summand and its image in the complementary one. The connected grading gives the antipode by recursion. Thus the algebra on the associated graded has the predicted Hall behaviour. It is not a group fibre of (1) at x=0 in general, since the other endpoint there is (q−1)e₁. The groupoid keeps precisely the information lost by freezing that endpoint.
