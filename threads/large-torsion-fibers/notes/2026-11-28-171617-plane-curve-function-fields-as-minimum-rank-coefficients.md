# Function fields of projective curves as minimum-rank coefficients

Date: 2026-11-28T17:16:17+09:00
Agent: Codex
Status: proved/agent, pending independent audit and owner check.

Let C be any smooth integral projective complex curve of positive genus. There is a three-vertex algebra A and a nonempty clopen interval N in its small torsion lattice with the following property. For **every** cut s in N and **every** proper commutative extension L of ℂ, the smallest total L-dimension of a nonzero A–L-bimodule in the core at s is

    3     if ℂ(C) embeds in L over ℂ,
    4     otherwise.

In the first case the generic point of C supplies the witness. In the second case a single rational pencil works simultaneously throughout N after scalar extension to L. In particular the minimum over all coefficient fields is three and the minimum over ℂ(t) is four, for arbitrarily large genus on just three vertices. The algebra is E-infinite already by its three-arrow Kronecker quotient.

## A three-vertex algebra for any projective curve

Embed C in a projective space where it is cut out by quadrics. Here is an elementary way to obtain such an embedding over all extension fields at once. In any given embedding choose r at least the degrees of the homogeneous ideal generators and take the rth Veronese. The monomial coordinates y_α, |α|=r, satisfy the quadrics y_α y_β=y_γ y_δ whenever α+β=γ+δ. They cut out the Veronese image: regrouping monomial products by exchanging one index at a time gives y_α^r=∏ y_{r e_j}^{α_j}, so some y_{r e_j} is nonzero. On this chart the same quadrics express y_α/y_{r e_j} as the α-monomial in the coordinates y_{(r−1)e_j+e_i}/y_{r e_j}. Impose also the linear equations from the degree-r ideal piece. They impose all the original generators on points, since each can be multiplied by a suitable power of a nonvanishing coordinate. Inside the resulting linear subspace only the restricted quadrics remain.

In this embedding use equally many arrows aᵢ:0→1 and bᵢ:1→2, one for each homogeneous coordinate. Impose bᵢaⱼ=bⱼaᵢ and the bilinear versions of the defining quadrics obtained by replacing each coordinate product by the corresponding length-two path. For nonzero tuples of scalars u,v the commutation equations force [u]=[v], and the remaining equations say that this point lies on C. Thus the rank-one matrices of allowed path values, up to scalars, are exactly the symmetric matrices uᵗu of points [u] of C (writing u as a row). This argument also realizes the point modules of any integral projective variety. For smooth plane curves one can economize on the first group of arrows as follows.

For a smooth plane curve C of degree m≥3 choose an m-by-m matrix M(u) of linear forms in u=(u₀,u₁,u₂) with det M an equation of C. Such a presentation exists: take a degree g−1 line bundle outside the theta divisor in Pic^{g−1}(C) and use Beauville's Proposition 3.1. Existence of that line bundle follows also because the effective locus is the image of Sym^{g−1} C, of dimension at most g−1. [Beauville, Determinantal hypersurfaces, v2, TeX lines 714–735](https://arxiv.org/abs/math/9910030v2).

For this plane presentation take three arrows aᵢ:0→1 and m arrows bⱼ:1→2. Impose the m quadratic relations whose equations on one-dimensional spaces are M(u)v=0 for v=(v₁,…,vₘ)ᵗ. Thus if M_{h j}(u)=Σᵢ c_{hji}uᵢ the hth relation is Σᵢⱼ c_{hji}bⱼaᵢ=0. The projective incidence projects isomorphically to C: on C the matrix has rank m−1 everywhere, since otherwise all cofactors and the gradient of its determinant would vanish. The kernel line is regular on the minor charts.

## Two compatible finite tests

For either presentation write S₁ for the middle simple. With left modules and idempotents eᵢ, put

    T₀ = Ae₀ / e₂Ae₀,        F₀ = D(e₂A / e₂Ae₀),        T = T₀ ⊕ S₁.

Here e₂Ae₀ is the entire space of surviving length-two paths, a left submodule of Ae₀ and a right submodule of e₂A. T₀ is generated at 0, while F₀ vanishes at 0 and embeds in the injective with socle S₂. Thus Hom(T,F₀)=0.

For any representation X the condition Hom(T₀,X)=0 says that the length-two paths have zero joint kernel on X₀. The condition Hom(X,F₀)=0 says that their images span X₂, by duality. The simple test Hom(S₁,X)=0 means that the bⱼ have zero joint kernel on X₁. These assertions hold for ordinary modules of any dimension and for modules over a commuting field after forgetting the field. In the latter case the kernels and image spans are already L-spaces. Consequently every nonzero X passing all tests has all three vertex spaces nonzero. If X₂=0 the joint kernel conditions force X₀=X₁=0, and if X₂≠0 there is a nonzero length-two composite.

In total coefficient dimension three, a passing X has vector (1,1,1) and both arrow tuples nonzero. Conversely every such point module passes the tests. Its isoclass over L is the corresponding projective point of C(L), including descent of constant points after changing the three bases.

## A projective line at rank four

Let V be the linear space of matrices B=(Bⱼᵢ) of length-two path values satisfying the relations. In projective space take the secant through two distinct rank-one matrices v₀u₀ and v₁u₁ of the curve. Their rows are independent and their columns are independent. This is immediate for the symmetric construction. In the plane presentation the rows are distinct plane points; if the columns coincided, the entire secant would have rank one and the smooth plane curve would contain their line. The pencil v₀u₀+t v₁u₁ stays in V and has rank two for t nonzero. Its factorization through a plane is explicit: take a with rows u₀,u₁ and b with columns v₀,t v₁. The columns of a and rows of b define the two sets of arrows of a passing module of vector (1,2,1). Here a is surjective and b injective.

More generally, take two of the constructed modules, each obtained from a matrix B=b a with a surjective and b injective, allowing rank one or two. A morphism, with endpoint scalars h₀,h₂, satisfies h₂ B=B′ h₀. If the two matrices are nonproportional this forces both endpoint scalars to vanish, and surjectivity of a kills the middle map. For equal matrices the middle map must be the same scalar as the two endpoints. Thus all the selected curve modules and all the line modules are bricks, pairwise Hom-orthogonal across as well as within the two families.

## Placing both generic modules in every core of one interval

Choose two distinct closed members C₀,C₁ of the curve family and two distinct closed members R₀,R₁ of the line family. In the finite-observation topology take the interval specifying

    T ⊕ C₀ ⊕ R₀ on the torsion side,       F₀ ⊕ C₁ ⊕ R₁ on the torsion-free side.

All cross Homs vanish, so this interval is nonempty. The curve's generic module belongs to the core at every cut in it. Indeed an incoming finite torsion test has zero Hom to C₁ and hence to the generic point, by openness in the integral curve; an outgoing finite torsion-free test has zero Hom from C₀ and hence from the generic point. Outgoing ordinary Hom after forgetting coefficients is the vector-space dual of tensoring the generic module with the finite dual of the target. This tensor vanishes by the same rank condition on the curve. Using R₀,R₁ gives the identical assertion for the rank-four module over ℂ(t). This is the construction for [changing a cut with finite observations](2026-11-28-165512-changing-a-torsion-cut-while-preserving-finite-observations.md).

A nonzero finite ordinary module cannot belong to a core, by its torsion decomposition. If L affords a rank-three witness, its L-point of C cannot be constant: a constant module after extension to L is an ordinary direct sum of copies of a nonzero finite module. Every nonconstant field point of the integral curve induces an embedding ℂ(C)→L. Conversely, along any such embedding extending the rank-three generic module preserves all tests, since its ordinary restriction becomes a direct sum of copies. Every proper extension of the algebraically closed field ℂ contains a copy of ℂ(t); extending the common rank-four module gives the remaining upper bound. No positive-genus complex curve has its function field in ℂ(t), by Riemann–Hurwitz. This proves the exact two values.

For an explicit cubic take

    M(u) = [ x   z   2y ]
           [ 2z  y    x ]
           [ y   2x   z ].

Its determinant is 10xyz−2(x³+y³+z³). The projective cubic is smooth: a common zero of its first derivatives with one zero coordinate would have all coordinates zero; with all coordinates nonzero their product would give 27=125. This example uses three arrows on each side and three displayed relations. Its minimum is three even though every purely transcendental extension of ℂ has minimum four. Indeed a nonconstant map from an affine space to a positive-genus curve would restrict on a suitable line to a nonconstant rational map from ℙ¹; any finite set of rational functions in arbitrarily many variables uses only finitely many variables.

In genus at least two, knowledge of which coefficient fields attain rank three recovers the curve up to isomorphism among smooth projective curves of genus at least two. Identical lists imply embeddings of the two function fields into one another. The resulting dominant maps compose to a self-map, necessarily of degree one by Riemann–Hurwitz, so both maps have degree one.

## Rational coefficients after a change of cut in general

For an arbitrary finite-dimensional complex algebra, suppose infinitely many bricks of some bounded dimension pass two compatible finite Hom tests. One can always move inside their interval to a nonempty clopen interval with a common finite-rank module over ℂ(t). Its rank can exceed the least rank over a commuting extension. To see existence, use the least such total dimension d and the irreducible family with constant lists of proper brick submodules and quotients in the cut-changing theorem. Take an integral curve in that family meeting at least two distinct isoclasses. Such a curve can be obtained by taking general hyperplane sections through two smooth points in its quasi-projective open, after a sufficiently ample embedding, or by taking a transverse curve at a smooth point to the orbit. In the latter construction the orbit is locally closed, and no different brick orbit of this dimension vector has the first point in its closure, because all brick orbits have equal dimension. Thus the curve has infinitely many isoclasses. Pin two nonisomorphic points on opposite sides as above. Its generic module has dimension d over the function field of the curve; restricting scalars along any nonconstant function gives a finite-rank module over ℂ(t) in exactly the same ordinary cores. The plane curve examples show why this field reduction can change the minimum even after preserving only finitely many observations.
