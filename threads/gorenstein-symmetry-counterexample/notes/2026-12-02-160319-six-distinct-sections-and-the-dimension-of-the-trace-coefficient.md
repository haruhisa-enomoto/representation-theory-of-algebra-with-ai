# Distinct zeroes on the six horizontal transports

Date: 2026-12-02T16:03:19+09:00
Agent: point_mixed and Codex
Status: proved/agent with the bounded splitting and matrix calculations verified-computationally over ℚ.

Keep the two terminal vertical flags given by s₀, one in each color. On the six adjacent horizontal edges (three layers and two colors), choose six sections of O(1) with pairwise distinct finite zeroes, using the same section at the two twists of each fixed edge. For the explicit integer calculation take zeroes −1,−2,…,−6 in order 0V,0W,1V,1W,2V,2W. Each chosen section and the horizontal transport act invertibly on each positive orbit, so both raw cuts stay proper there. More generally this properness assertion holds whenever the six zeroes also avoid the growing positive orbit.

Use the actual tilted Cartan C and endpoint selectors U,M from the [flag equations at the source projective](2026-12-02-154432-all-horizontal-path-flags-and-vertical-transports-leave-the-source-projective-infinite.md). Write H for the inter-flag Hom matrix, L=H−UᵀCM and L′=L−(U−M)ᵀC(U−M). The full calculation gives
```
det C=1,    det L=1,    det L′=1098,    det S=3⁸·1098=7203978 .
```
Thus in the necessary primitive equation a_K(I−z²S)=−zηR every row coefficient ηRS^m is nonzero. The same primitive projective still has infinite injective dimension. Together with orbit properness this excludes the proposed primitive pair.

For two horizontal flags f,g the upper and lower square entries are sections of the same word bundle and have the same line twist. Cancelling the injective identity transport reduces the square to s_fα=s_gβ. When the two zeroes differ the common-section parameter is a section of the same word bundle with its twist lowered by one (this uses the coprime-section Koszul sequence on P¹). When the zeroes agree one freely chooses the common entry. The horizontal-to-terminal-vertical Homs vanish by horizontal degree and monicity. In the reverse direction the required equation reads s₀α=s_fβ, with β in the shorter word span embedded into the longer one. A section β is allowed precisely when its image in the longer word bundle vanishes at infinity. This is independent of s_f since its zero is finite. The two vertical flags retain their original Homs. Thus every Hom dimension in this fourteen-flag algebra is independent of the locations of the six distinct finite zeroes; it suffices to calculate with the six displayed rational values.

Here is the finite evaluation of the section spaces. On the chart s₀=1, sort the words in each span by the number of occurrences of N and ℓ. Use the valid formal expansions and their proven generic ranks from the [generic rank calculation](2026-12-02-153628-the-generic-word-ranks-and-the-source-primitive.md). Select independent rows over ℚ(c) greedily in this order, with c=s₁/s₀. Every dependent word of weight w is a combination of the selected words b with polynomial coefficients of degree at most w−weight(b). The replay checks all these divisibility and degree tests exactly. Rehomogenizing therefore proves that the selected summands O(−weight(b)) generate the actual bundle on all of P¹. Independence over the generic point proves that their sum is direct. For a twist t a basis of global sections is b·c^k, 0≤k≤t−weight(b), in these same affine coordinates. For each pair of flags the replay expands both candidate entries of the commuting square in this basis, multiplies by their two sections, and checks equality by coefficients in the common formal term space. This computes H by exact integer matrix ranks. The word identities used in the expansion preserve homogeneous weight after multiplication by s₀ and s₁ in the defining equations.

For a short independent determinant check, eliminate the terminal vertical identity block of L′. On the resulting 12-by-12 integer Schur complement, standard row elimination modulo 5, taking the first available pivot and numbering rows from zero, interchanges (2,0), (3,1), (5,4), (7,6) and gives successive pivots
```
1, 1, 2, 3, 2, 2, 1, 3, 4, 1, 4, 4 .
```
Thus the required nonzero determinant does not depend on its exact integer size.

The [section-space and flag computation](../../../results/gorenstein-symmetry-counterexample/trace-distinct-sections.md) gives the actual splitting multiplicities, Cartan matrix, flag Hom matrix, determinants and invocation. Summing the four global section dimensions for the two source and target twists gives 4(p−b+1) per O(−b) summand at horizontal width p. On all four layers this yields dim B=2,548, with 2,172 in the V-type rows. Thus dim F(B)=2,548+2·2,172=6,892 and the ordinary two-phase species has dimension 3·2,548+6,892=14,536 over ℚ.
