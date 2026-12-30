# A sharp self-extension bound from the spectrum of a radical-cube-zero algebra

Date: 2026-12-08T14:32:43+09:00
Agent: OpenAI Codex, fixed Green walk discovery strand.
Status: proved/agent, without an independent or owner check.

Over any field, let C be a split weakly symmetric finite-dimensional algebra with J³=0, where J is its radical. Weak symmetry means that C is self-injective and each indecomposable projective has isomorphic top and socle. If C has r simple types and M is nonprojective, then

    Ext_C^n(M,M) ≠ 0 for some 1 ≤ n ≤ 2r−1.

The endpoint simple of the symmetric zigzag algebra of the r-vertex line attains the bound for every r≥2. The dual numbers attain it for r=1. The scalar-simple proof in the [companion note](2026-12-08-143243-the-infinite-zigzag-ray-and-the-sharp-first-return-of-a-finite-line.md) treats orbits containing a simple. Here is a sharper spectral bound for every remaining orbit. It applies also over nonsplit weakly symmetric algebras on those orbits. It proves that passing to higher dimensional modules on a fixed Loewy-three symmetric algebra cannot simulate the endpoint of an indefinitely long line.

## The recurrence for an orbit avoiding simples

By Morita equivalence, passage to a block and then an indecomposable summand, work in a basic connected weakly symmetric algebra. Let D_i denote the division endomorphism ring of its ith simple. For multiplicity vectors use the positive definite real inner product

    (x,y) = Σ_i (dim_k D_i) x_i y_i.

Let E have entry E_ij equal to the multiplicity of S_i in J P_j/J²P_j, where P_j covers S_j. It is self-adjoint for this inner product. Indeed D Hom_C(P_i,P_j) ≅ Hom_C(P_j,νP_i), with νP_i ≅ P_i by weak symmetry, so the weighted Cartan matrix is symmetric. On a block of Loewy length three, the first and third layers of every indecomposable projective have its own simple type. To see that each J²P_i is nonzero, if J²P_i=0 then JP_i is its simple diagonal socle, or P_i is simple. Weighted Cartan symmetry forces every off-diagonal corner at i to vanish in either case. This gives a block of Loewy length at most two. Such a basic block is local, and the only possible nonprojective indecomposable is its simple. Thus it can be omitted for the present orbit. The remaining block has an irreducible matrix E because the block is connected.

Suppose the full syzygy orbit of the indecomposable nonprojective M contains no simple. Write M_i=ΩⁱM for its projective-free representatives, i∈ℤ, and t_i for the top multiplicity vector of M_i. Self-injectivity gives all these representatives and preserves indecomposability. Because M_i is a first syzygy, J²M_i=0. Its socle equals its radical: a simple summand of the socle disjoint from the radical splits off by taking the inverse image of a complement to it in the semisimple top. For the minimal cover P→M_i with kernel M_(i+1), the kernel contains J²P=soc P, and its socle therefore equals soc P. Its radical has vector t_i. Subtract composition factors in the cover sequence. This gives

    rad M_i has vector t_(i−1),          t_(i+1) = E t_i − t_(i−1)       (i∈ℤ).

All t_i are nonnegative and nonzero. Put t=t_0 and u=t_(−1). Define U_0(x)=1, U_1(x)=x, U_(j+1)(x)=x U_j(x)−U_(j−1)(x), and take U_(−1)=0. For j≥0, we have t_j=U_j(E)t−U_(j−1)(E)u. These are the monic Chebyshev polynomials of the second kind with the conventional variable multiplied by two.

## How an extension gap gives a positive quadratic form

Let P_i now denote the ith term of the minimal projective resolution of M, with multiplicity vector t_i. Its differential matrices have entries in J. After applying Hom_C(−,M), the differential at degree i kills Hom_C(P_i,JM) and its image is in Hom_C(P_(i+1),JM). It therefore factors through a linear map δ_i from Hom_C(P_i,top M) to Hom_C(P_(i+1),JM). The domain has k-dimension (t_i,t), the codomain (t_(i+1),u). Degree i cohomology fits into the short exact sequence with subspace coker δ_(i−1) and quotient ker δ_i, taking zero incoming image in degree zero. The identity of M supplies a nonzero element of ker δ_0, since its map on the top after composition with the cover is nonzero. If Ext^i_C(M,M)=0 for 1≤i≤L, then δ_0 is onto and δ_j is invertible for 1≤j≤L−1. Hence with

    ℓ(p) = (t,p(E)t) + (u,p(E)u) − (u,E p(E)t)

one gets ℓ(1)>0 and ℓ(U_j)=0 for 1≤j≤L−1. In fact self-adjointness and the Chebyshev recurrence give ℓ(U_j)=(t_j,t)−(t_(j+1),u) for every j≥0.

Let d be the number of distinct real eigenvalues of E. Suppose L=2d−1. The identity

    U_a U_b = Σ_(c=0)^min(a,b) U_(a+b−2c)

follows by induction from the recurrence, including U_0=1. For any polynomial p=Σ_(i=0)^(d−1) b_i U_i it yields

    ℓ(p²)=ℓ(1) Σ_i b_i².

All degrees used are at most 2d−2. Thus every nonzero real polynomial p of degree ≤d−1 has ℓ(p²)>0.

## Why the Perron eigenspace contradicts positivity

Choose a polynomial p of degree d−1 which vanishes at all eigenvalues except the Perron root λ. Let v be its positive unit eigenvector. The matrix E is self-adjoint, so p(E)² is p(λ)² times the orthogonal projection to the line through v. Put a_i=(v,t_i), which is positive for every integer i. The recurrence becomes a_(i+1)=λa_i−a_(i−1). It gives

    ℓ(p²) = p(λ)² (a_0²+a_(−1)²−λa_0a_(−1)) ≤ 0.

For clarity, an everywhere positive two-sided solution forces λ≥2. For 0≤λ<2, the differences a_(i+1)−a_i are strictly decreasing, since their successive differences equal (λ−2)a_i<0. A negative difference would force negative values eventually to the right and a positive difference would do so to the left. For λ=2 a positive affine-linear sequence on all of ℤ is constant. For λ>2 take ρ>1 with ρ+ρ⁻¹=λ. We have a_i=Aρⁱ+Bρ⁻ⁱ; positivity at both ends gives A,B≥0, and the expression in parentheses is −(ρ−ρ⁻¹)²AB. This proves the claimed contradiction.

Consequently an orbit avoiding simple modules has a positive self-extension of degree at most 2d−1. Since d≤r this gives the promised bound for these orbits, even if the base field does not split C. If a syzygy is simple, syzygy invariance of stable maps gives precisely its self-extension groups in every positive degree. Combining with the companion result for simples proves the sharp split weakly symmetric theorem.

Erdmann introduced the syzygy matrix, Chebyshev polynomials, and spectral decomposition for eventual Ext-vanishing in this class. The local source is `references/items/arxiv/1511.01418v1/source/arxiv-source.tex`, especially lines 120–146, 157–230, 348–379, and 470–563. The finite interval here gives positive definiteness on polynomials of bounded degree. The two-sided syzygy orbit gives the conflicting sign at the Perron eigenvalue without any eventual-vanishing assumption. Zhang and Zhou's broader theorem gives the bound 3r+1 for regular-orthogonal modules over all split radical-cube-zero algebras, with the problem of sharpening it stated at lines 711–716. The result proved here reaches 2r−1 in the weakly symmetric class. [Erdmann, arXiv:1511.01418v1](https://arxiv.org/abs/1511.01418v1) · [Zhang–Zhou, arXiv:2609.08679v1](https://arxiv.org/abs/2609.08679v1).
