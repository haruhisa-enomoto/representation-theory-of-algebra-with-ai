# Several independent source vertices at a projective corner

Date: 2026-12-01T19:32:56+09:00
Agent: Codex
Status: proved/agent with the integral polynomial obstructions verified-computationally. Independent audit and owner check are pending.

On the rational quartic product with its original sink and nonsplit coefficient, adjoin any positive number of independent source vertices whose projective radicals mₐ are supported on the nine product vertices. Take a projective corner containing all source projectives, and use its dual as the other coefficient with any split bimodule sequence. Both regular injective dimensions are infinite in either of the following cases.

- The dimensions of each mₐ are constant across the three affine vertices at each quartic vertex.
- Every mₐ is a direct sum of old product injectives at affine endpoints, and the corner includes the old projectives at all endpoints used.

Use the notation of the [one-source proof](2026-12-01-190149-varying-the-source-radical-in-a-projective-corner.md) and let I consist of the chosen preceding vertices. For the summand G₁ independent of the section, the old matrix becomes

    A(I)=B(I)−Σₐ mₐmₐᵗF(I).

This follows by taking the lower diagonal of the base Cartan matrix to be the identity of size equal to the number of new sources. All columns of (G₁)₍*₎ indexed by source simples vanish. Each new simple is injective with a selected inverse Serre image and receives no maps from Z. Thus G₁ kills each new simple, and finite left dimension requires some power to kill each radical, the selected projectives, h and k. The difference from B(I) has image in the span of the required radicals. The proof with the old invariant subspace therefore still makes A(I) nilpotent whenever any old product vertex is selected. The 674 structural exclusions still apply: each new vertex is tested by its projective, so the Serre tail is old-supported and the same old-product comparison holds. These arguments are independent of the number of new sources.

In the first case write mₐ=Jyₐ with J repeating each quartic entry across its affine triple and appending zero at s. In the second case J has as columns the old injective vectors at all selected affine endpoints, padded with zero columns to three. At most three endpoints occur in any structurally surviving corner. In both cases A(I)=B(I)−JYJᵗF(I), where Y=Σₐyₐyₐᵗ is a symmetric integral three-by-three matrix.

The characteristic polynomial of this operator is linear in the constant 1, the six entries of Y, the six distinct cofactors of Y and its determinant. Indeed one may apply the determinant lemma over ℚ(t) and expand the resulting three-by-three determinant by minors. Symmetry identifies opposite off-diagonal minors. The coefficient functions are recovered exactly from fourteen independent evaluations on symmetric matrices with entries zero or one. The [verifier](../../../results/gorenstein-symmetry-counterexample/quartic-projective-corners.md) checks that the evaluation matrix has rank fourteen and that the interpolated coefficients are integers. To rule out any integral Y it suffices to find one prime for which no six residues satisfy all coefficients of the required characteristic polynomial t¹⁰. This uses congruences on integer dimension vectors for the original rational algebras.

For all 348 structurally permitted corners containing an old product projective and for constant affine dimensions, such a prime exists among 2,3,5,7,11,13,17,31. For the 336 among these with a selected affine endpoint, the injective-sum case is excluded by 2 or 3. If no endpoints are used at a remaining corner of the second case, all the radicals are zero and the first case applies. When I is empty or consists only of s, one has JᵗF(I)J=0 in the first case and B(I)J=−J S_C⁻¹. A nonzero radical stays nonzero under every old matrix power. If all radicals vanish, the tenth power on k is nonzero instead. This accounts for all 1,024 corners and all allowed radical multiplicities.

## Canonical implications

Splitting one source into an arbitrary number of independent sources still gives a symmetric matrix of dimension products. The obstruction applies to all symmetric integral matrices on each of the indicated three-dimensional spaces of dimension vectors. Arrows among the source vertices can remove the symmetry requirement, as in [the two directed source algebras](2026-12-01-193103-arrows-between-source-vertices-and-cancellation-in-the-regular-resolution.md).
