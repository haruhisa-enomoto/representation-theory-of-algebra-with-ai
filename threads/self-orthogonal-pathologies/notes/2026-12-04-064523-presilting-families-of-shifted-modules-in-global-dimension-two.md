# Presilting families of shifted modules in global dimension two

Date: 2026-12-04T06:45:23+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over any field with n simple types and global dimension at most two. A family of pairwise nonisomorphic shifted indecomposable modules with zero mutual Hom in all positive shifts has at most

    ⌊(n+2)²/8⌋

members. In particular such families satisfy the original bound n for n≤4, and no infinite presilting family can consist of shifted modules. More generally the same conclusions hold in arbitrary finite global dimension when the individual modules being shifted have projective dimension at most two.

## Separating the degrees by the Euler pairing

Take a nonempty finite subfamily. Write its objects as M[s], group them according to the shift s, and order the k nonempty groups by increasing shift. Write rᵢ for the size of group i. In each group the ordinary modules are mutually self-orthogonal, so their perfect classes are linearly independent by the [projective-dimension-two Euler tests](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md). Let Vᵢ be the rational span of the **unshifted** classes in K₀(per A)⊗ℚ. Then dim Vᵢ=rᵢ, and each of these module vectors x satisfies χ(x,x)=dim End(M)>0.

The Euler pairing χ is nondegenerate on the ambient n-dimensional rational space. Indeed finite global dimension identifies perfect and finite-module Grothendieck groups, and pairing the projective classes with the simples gives a diagonal matrix with the nonzero endomorphism-division-ring dimensions on its diagonal. For j>i we have χ(Vⱼ,Vᵢ)=0. In fact for modules N[t] in group j and M[s] in group i, t>s. Each Extᵃ(N,M) for a≥0 is Hom(N[t],M[s][a+t−s]), a positive shift, and hence vanishes. Selecting one module vector per group already gives a triangular pairing matrix with nonzero diagonal, so k≤n.

Here is a linear algebra argument retaining two whole groups at a time. Choose a module vector x of positive self-pairing in some other group and discard the rest of that group. Set

    W′ = {u : χ(u,x)=0},       π(y)=y−χ(y,x)x/χ(x,x).

The restricted pairing on W′ is nondegenerate. An element of W′ left orthogonal to W′ is left orthogonal to the entire space W=W′⊕ℚx. Project all the earlier groups by π and keep the later ones, which already belong to W′. Projection is injective on each earlier group because χ(x,y)=0 there, whereas χ(x,x)≠0. For earlier vectors a,b, we have χ(πa,πb)=χ(πa,b)=χ(a,b). For a later c we have χ(c,πb)=χ(c,b). Thus the dimensions, the pairings within each retained group, and all the required vanishings from later to earlier survive. This removes one group and one ambient dimension.

If k≥2, keep any two groups i<j and repeat the operation on the others. In the remaining nondegenerate space of dimension n−k+2 the later group lies in the left orthogonal of the earlier group. It follows that

    rᵢ+rⱼ ≤ n−k+2       for every pair i≠j.

If only two shifts occur, this alone gives the original bound n for every n. Summing over all pairs gives Σᵢrᵢ≤k(n−k+2)/2. The quadratic on the right is at most (n+2)²/8. For k=1 the direct bound r₁≤n also implies the stated estimate. Since every finite subfamily obeys the same bound, it holds for arbitrary families.

For n=5 a violation in this class would require exactly three shifts with two modules apiece. With k=4 the pair sums are at most three, permitting at most one doubleton and five members altogether. The other values of k follow directly from the bounds. In the only remaining pattern the two-by-two ordinary Hom dimension matrix of **each** pair must be singular. If one group had nondegenerate restriction of χ, discard that whole group and project the earlier groups along its two-dimensional space onto its left orthogonal. The same projection proof works using the invertible pairing matrix in place of the nonzero scalar. The other two two-dimensional groups would be semiorthogonal in a nondegenerate space of dimension three, which is impossible. Since the two diagonal entries are positive, singularity also requires nonzero Hom in both directions between the two modules within each shift.

## Canonical implications

For SOP-003, an infinite presilting family in global dimension two must have infinitely many indecomposable objects with standard cohomology in at least two degrees. The finite excess question for shifts of modules can first arise at five simples and requires at least three occupied shifts. Presilting families of arbitrary complexes in global dimension two remain open.
