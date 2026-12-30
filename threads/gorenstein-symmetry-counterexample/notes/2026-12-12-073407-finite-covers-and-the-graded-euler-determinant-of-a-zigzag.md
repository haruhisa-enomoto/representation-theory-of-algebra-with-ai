# Finite covers and the graded Euler determinant of a zigzag

Date: 2026-12-12T07:34:07+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let Γ be any finite connected loopless graph, allowing parallel edges, with G=π₁Γ free of rank r≥2. Consider the zigzag algebra and a tuple of finite projective twisted complexes with the auxiliary gradings and Hom data used in the [unitary local-system calculation](2026-12-08-114710-unitary-local-systems-on-subdivided-graphs-and-the-graded-euler-form.md). We do not assume that Γ is subdivided or that the output preserves lengths. The coefficient field of the zigzag is arbitrary.

Let φ:G→G be the homomorphism obtained by reading the output deck labels. Then:

1. If φ is injective, it is an automorphism. Some power is inner. After passage to a common positive power in the weight substitution, the signs and the changes of path length on all closed walks are trivial.
2. If φ is not injective, the output graded Euler determinant is identically zero on scalar characters, with path length still an indeterminate. In particular every tuple with nonsingular scalar-character determinant falls under part 1.

Thus the [proper subgroup criterion with automatic formality](2026-12-08-114710-silting-and-formality-for-graded-zigzag-configurations.md) cannot supply a strict fully faithful functor on these graphs. Neither assertion proves generation in the automorphism case. The noninjective case requires separate control of the enhancement.

## The necessary divisibility

Fix orientations and a spanning tree. The input edge labels are 1 on the tree and the free generators on the other edges, inverted on reversal. The Euler matrix, divided by t, has diagonal c=t+t⁻¹, where t records path length. Its off-diagonal blocks are sums of ρ(g) over the corresponding edges. Here ρ is any representation of G by unitary matrices, with formal unitary variables also allowed. Denote the determinant by D(t,ρ). Write z for the scalar monodromies around the fundamental cycles in the one-dimensional case. In the output, opposite arrows of total path length two have opposite deck labels and the same Euler sign, as in the cited calculation. The Euler sign here uses differential degree. A forward arrow of output path length l with sign ε has normalized weight εt^(l−1)ρ(g') and its reverse has the inverse weight. Gauging along the tree expresses the new representation as

    Ψ_t(ρ) = δ(t) · (ρ ∘ φ),

where δ(t) is a scalar character with values signed Laurent monomials. The diagonal remains c times the identity by the prescribed Hom data. For any monomial unitary ρ with independent Laurent parameters, cellwise Euler additivity gives

    D(t,ρ) divides D(t,Ψ_t(ρ))

in the complex Laurent polynomial ring of t and those parameters. Indeed before taking determinants the output matrix is C* H C for input matrix H and the matrix C of signed cell sums, with the involution inverting all unitary parameters. This is an integral dimension count even in positive characteristic. An identity on the unit circles is an identity of Laurent polynomials. The divisibility holds for iterates by substitution.

## An irreducible factor that sees all cycles

For any such graph Δ with free rank b≥2, the Laurent determinant D_Δ(t,z) has an irreducible factor P for which the differences of the z-exponents span ℚᵇ. To show this, gauge the scalar labels to make the normalized input at one character equal to cI−Adj, with Adj the usual nonnegative adjacency. This is possible by giving all edges sign −1 and gauging the tree back to 1. The spectral radius λ of Adj is greater than two since the average degree is 2+2(b−1)/|V|. It is a simple eigenvalue with a strictly positive eigenvector p by connectedness. At the real root t₀>1 of t₀+t₀⁻¹=λ and this character the determinant has a simple zero in t. Thus a unique irreducible factor P passes through this point.

With unit phases on the edges, the quadratic form of λI−Adj_phases is the sum over edges v--w of

    p_v p_w |x_v/p_v − phase_vw x_w/p_w|².

It has a nonzero nullvector precisely when the phase holonomies are all trivial. So at t₀ the chosen character is the only unitary zero in the z-coordinates. If the differences of z-exponents of P failed to span, a nonzero integral cocharacter perpendicular to them would give a whole circle of zeros, a contradiction. Gauging and the constant sign change have no effect on this span.

In a Laurent product the convex hull of the z-exponents is the Minkowski sum of the two such convex hulls. One can see this by taking the leading faces in any linear direction, since the coefficient ring is a domain. In particular a nonzero polynomial depending, up to a monomial, on characters of rank less than b cannot be divisible by P. The same holds for a product of such polynomials if each factor separately has rank less than b, by primality of P.

If φ is noninjective its image has free rank less than r. Indeed the rank is at most r by generation, and an epimorphism of a finite-rank free group onto a free group of the same rank is an isomorphism. For the latter fact, free groups of finite rank are residually finite by completing a reduced path with distinct endpoints to finite permutations of the generator labels. A surjective endomorphism acts by injection, hence bijection, on the finite set of maps to any fixed finite group, so its kernel lies in every finite quotient kernel. Applying the factor assertion to Γ with scalar ρ proves part 2. In fact the obstruction applies whenever the abelianization matrix of φ has deficient rank.

## Splitting the output over a finite cover

Now suppose φ is injective with proper image H. The subgroup H has infinite index, because a d-sheeted connected cover has free rank 1+d(r−1). Choose a proper normal finite-index subgroup K of G such that HK≠G and H∩K is a free factor of K. Here is the construction. The connected finite core of the based covering for H can be obtained from the union of the finitely many generator loops in that cover. This connected union carries exactly H, by the defining property of the cover. View it on the rose for a basis of G. It has missing labelled edges since the index is infinite. Add at least one new vertex, connect it at a missing edge, and complete the partially defined permutations of the vertices for every label. This gives a connected finite covering with the core as subgraph. Its subgroup K₀ is proper and contains H. Let K be the intersection of the conjugates of K₀. The component over the core in the K-cover containing the basepoint is a subgraph carrying H∩K. Extending a spanning tree of the subgraph shows that this is a free factor. Also HK⊆K₀. Normality gives the free-factor assertion for each conjugate intersection as well.

Use a scalar character χ of K with independent Laurent variables on a free basis, and use ρ=Ind_K^G χ. Put d=[G:K], b=1+d(r−1). In the coset basis the input matrix is precisely the normalized matrix of the connected d-sheeted graph cover with character χ. This follows by lifting each labelled edge at each coset, the scalar entry being the change of the chosen coset representatives evaluated by χ. Thus the input determinant has the factor P above on b variables.

The output coset action breaks into H-orbits, each of size d'=[H:H∩K]<d. On each orbit the output matrix is the matrix of a connected d'-sheeted cover of Γ, with the additional fixed phases δ(t). Its fundamental group maps isomorphically by φ and conjugation onto a conjugate of H∩K in K. In particular its scalar monodromies are independent Laurent characters of χ up to the fixed t-monomials, since that subgroup is a free factor. Its determinant is nonzero: over independent characters the determinant of a graph cover is nonzero by the top t-degree from the diagonal before any phase substitution. Multiplying the independent character variables by fixed signed t-monomials and extending the character lattice by a split injection preserve nonzeroness. On the other hand this factor uses only 1+d'(r−1)<b independent characters of χ, after gauging a spanning tree. None of the orbit determinants can be divisible by P. This contradicts the input divisibility and proves surjectivity.

## The action after a power

For an automorphism φ, the scalar substitution on (t,z) is a Laurent automorphism with signs. The determinant is carried to an associate of itself: it divides its image and has the same number of irreducible factors counted with multiplicity. Its exponent support affinely spans ℚ^(r+1), by the full-rank factor in z and the two extreme t-powers from the diagonal, both at z-exponent zero. The linear substitution permutes the finite spanning set of differences of support exponents. A power therefore acts trivially on exponents and a further square removes all signs. Write ψ for the corresponding power of φ. We have removed δ on all loops, including for higher-dimensional ρ, since the phase substitutions are scalar.

Now for every finite-dimensional unitary ρ the input determinant divides D(t,ρ∘ψ). The extreme exponents in t and their coefficients agree, so the two determinants are equal. This equates the characteristic polynomials of the two adjacency matrices by substitution of c=t+t⁻¹. Traces of every positive power show that ψ preserves, with multiplicity, the conjugacy classes read on all closed walks of each fixed length.

For clarity, the trace functions on distinct conjugacy classes of a free group are linearly independent as functions on unitary representations of all finite dimensions. In a finite relation choose a cyclically reduced word of maximal positive length m in the free basis. Draw the labelled directed loop for this word with m distinct cyclic positions, using reversed edges for inverse letters. Cyclic reduction makes each label a partial permutation, so complete each to a permutation on these positions. Assign an independent unit phase to each edge of each completed permutation. The Laurent monomial of the loop uses m distinct edges with their prescribed signs. In a word trace of length at most m this monomial requires exactly those traversals, so only cyclic rotations of the chosen word contribute. Its coefficient is positive in its own trace. This eliminates every positive-length class, and the identity is immediate. Thus the trace argument really does preserve the indicated multisets.

Each class occurs in a finite such multiset and hence has finite orbit. After a common power, ψ fixes the conjugacy classes of the generators x_i and their products x_i x_j for i≠j. Write their respective generator images as w_i x_i w_i⁻¹. The lines w_i⟨x_i⟩ in the Cayley tree pairwise intersect. Indeed the cyclic word length of the product of the two images is 2+2a for the distance a between the lines: after shortening w_i⁻¹w_j on the left by powers of x_i and on the right by powers of x_j, the connecting word and its inverse survive in the cyclic reduction. The product has cyclic length two. A finite family of pairwise intersecting subtrees has a common vertex, for instance by choosing the furthest of their closest vertices to a fixed root. That vertex is a common conjugator. This proves the inner-power conclusion.
