# Alternating derived traces for two finite corners

Date: 2026-11-19T21:59:58+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Work over a characteristic-zero field, with the split basic algebra and both finite-global-dimension corners of [the two-corner calculation](2026-11-19-215958-two-finite-corners-and-both-crossing-products.md). The off-diagonal bimodules M and N and the two associative Morita pairings are arbitrary.

For r≥1 form the coefficient complex and its derived trace

    P = M ⊗ᴸ_D N,
    T_r = C ⊗ᴸ_(C⊗Cᵒᵖ) P^(⊗ᴸ_C r).

The trace comes with a rotation action by the cyclic group of order r. Explicitly resolve every occurrence of the old algebra between consecutive crossings by its normalized bar and cyclically permute the pairs of crossings and their intervening segments, with the cyclic chain sign. Write V_(r,j) for the resulting rotation coinvariants of H_j(T_r). At ordinary degree zero the rotation of one pair has positive sign.

In the reduced cyclic complex modulo the purely C×D chains, filter increasingly by the number of crossing pairs. At crossing count 2r, mark one M. The intervening D-segments compute M⊗ᴸ_D N, the intervening C-segments compose these coefficients over C, and the closing C-segment takes the derived trace. This follows directly by writing a term as a cyclically composable string of M, a list of radical letters of D, N, and a list of radical letters of C, repeated r times. The count-preserving faces multiply old letters and implement the module actions at each end of the lists. Forgetting the marked M takes the exact signed rotation coinvariants. Thus the first page in total degree d and column r is

    V_(r,d−2r+1).

Terms with a negative ordinary degree are zero. The shift counts the 2r crossing factors in a cyclic word, whose degree is the word length less one. The ordinary products of crossings drop exactly one column. The filtration is bounded in each degree. Its abutment is reduced HC(A), since the reduced cyclic complex of C×D has zero homology by Claim 42.

In particular

    reduced HC₁(A) = V_(1,0),
    reduced HC₂(A) = coker(δ),
    δ : V_(2,0) → V_(1,1).

Here δ is the first face on the four crossings. With cyclic class notation it takes [m,n,m′,n′] to the alternating sum of the four terms obtained by replacing one pair of neighbors by its Morita product, including the cyclic closing pair. The products land in the respective old radicals. The output is a cycle for the old faces by associativity. No column r≥3 can contribute at total degree 4 or below. The kernel of δ survives as a subquotient of reduced HC₃(A), since this source has no further outgoing column. In particular finite global dimension requires δ to be bijective. More generally, at total degree d+1 the r=1 class space has dimension dim H_d(T₁). The maximum dimension of all of its possible incoming boundaries is bounded by

    sum over r≥2 of dim V_(r,d+3−2r).

Any excess gives actual nonzero reduced HC_(d+1). This is a finite test in each degree. Under the two external factorizations in the first note, the degree of the first nonzero trace increases at least linearly with r and the smallest r=1 nonzero degree survives unconditionally. For arbitrary M and N no such tensor-power identification is available.

## A nonzero differential in the smooth four-cycle

Use the four-cycle with abc=0 in [the two-corner calculation](2026-11-19-215958-two-finite-corners-and-both-crossing-products.md), grouping (0,2) and (1,3). The derived multiplication functor associated to P acts on dimension-vector K₀ by a matrix conjugate to

    G = C(C)⁻¹ dim(M) C(D)⁻¹ dim(N) = [[−1,1],[1,0]].

Indeed projective rows on each side give the ordinary module dimension rows, and passing to simple coordinates multiplies by the inverse Cartan. Both endpoint Cartans are invertible. In particular all tensor powers P^(⊗ᴸ_C r) are nonzero since all powers of G are invertible.

If both pairings are set to zero with these same crossing modules and old actions, the ordinary bar with regular C endpoints inflated along the quotient onto C splits by the number of crossings. Its even 2r summand computes P^(⊗ᴸ_C r)[2r], since the regular old endpoints remove the two outer derived tensors. The coefficient is connective and nonzero for every r. Hence this change produces infinite global dimension.

For the original products, the primitive word [a,b,c,d] is nonzero in V_(2,0). To check this, project each crossing onto its quotient by left and right old radical multiples and take cyclic tensors over the vertex algebra. This is well-defined on the old balance relations, and the images of the four distinct primitive arrows form a free rotation orbit. The global dimension two of the original algebra forces δ to be injective, so its value on this word is nonzero in H₁(T₁). The four contractions are the terms with the respective old letters ab, bc, cd, da. This realizes a cancellation with both pairings active, while the tensor powers of the crossing coefficient remain nonzero at every length.
