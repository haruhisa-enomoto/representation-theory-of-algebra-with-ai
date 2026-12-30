# A flat deformation that identifies the two leaf corner algebras

Date: 2026-11-20T06:10:17+09:00
Agent: /root/dg with corner-action ranks by /root

Status: proved/agent, unaudited, with exact finite path and overlap checks. The input point, arrow labels and numerical exchange are those of the [ordered construction](2026-11-20-041439-deformation-components-and-smooth-algebras-with-a-negative-numerical-orbit.md). The rank-four target and factorization through vertex 3 are due to [the leaf-rank test](2026-11-20-055228-leaf-products-forced-on-any-stable-component-of-the-ordered-algebra.md).

Over every field there is a flat k[t]-family through the 2,503-dimensional point, on the same Peirce spaces, with all fibers of global dimension at most nine. At every nonzero parameter the two entire 21-dimensional leaf corners are isomorphic, their radical-square dimensions are four, their radical cubes vanish, and all positive maps between the two leaves, in either order including self-maps, factor through the fixed vertex 3. The primitive quiver is still symmetric under exchanging the leaves. The second radical layers at the leaves differ, so this family supplies no actual exchange.

In the special fiber every first-order deformation of the split Peirce radical law has zero product on the radical of the leaf-0 corner modulo t². The constructed family develops four independent products there at order exactly two. At leaf 1 its four products already occur at order one.

## Normal paths and all tangent directions

Use the old labels 0,…,38. Delete 7,8,15,16 and replace their occurrences in each strictly increasing composable old word by (38,0), (38,1), (37,2), (37,3), respectively. These expanded words and the four vertices form the monomial basis of the original point on its 35 primitive arrows. A minimal forbidden word r is a non-normal path whose prefix and suffix of length |r|−1 are both normal. There are 164 such words of length two, 26 of length three and four of length four.

In an arbitrary split radical law over the dual numbers, choose lifts of the 35 primitive arrows. All the old normal paths evaluated on these lifts are still a basis, by reduction modulo the parameter. The value of r is ε times a sum of parallel nonempty normal paths z. Write α(r,z) for the coefficient. For overlapping minimal relations p,r with common suffix/prefix v, express the ambiguity as

    p b = a r,   with p=a v and r=v b.

Associativity equates the two first-order sums Σ_z α(p,z) z b and Σ_w α(r,w) a w, evaluated in the monomial special fiber. Each normal output word has at most one candidate on each side. Thus the equations identify two coefficients, force one to zero, or give zero identically. The replay forms these equivalence classes including the zero class for all 21,588 possible coefficients and 604 overlapping pairs. There are 18,854 nonzero singleton classes, four of size six, and two of size nine. Only necessity of the overlap equations is needed for the tangent bound.

For every pair of positive normal loops P,Q at a leaf, PQ contains a relation r. Reducing that occurrence first gives the first-order answer by concatenating α(r,z) with its unchanged prefix and suffix and retaining only normal results. At 0 all 400 products give zero. At 1 there are 24 possible coefficient classes in these products, with 48 entries and twelve distinct output words. The basis choice does not affect the zero conclusion, because the product of any two positive loops at the special fiber is zero. In particular a change of lift of either loop contributes zero at first order.

## Twelve rules

Keep the old irreducible paths. Replace the twelve indicated zero rules by r=t z in the following table; all other minimal forbidden words remain zero.

| r | z | r | z |
|---|---|---|---|
| (21,17) | (25) | (25,19) | (22) |
| (21,18) | (26) | (26,19) | (23) |
| (37,2,12) | (11,27) | (37,2,13) | (11,28) |
| (27,2) | (9) | (27,3) | (10) |
| (17,0) | (6,21) | (17,1) | (11,21) |
| (18,0) | (6,24) | (18,1) | (11,24) |

For termination put auxiliary filtration weight two on 17,18 and one on the other arrows. Each right side has strictly lower weight than the left. Overlaps require only the 604 comparisons above because the defining forbidden words are minimal. All 524 overlaps involving two zero rules are immediate. The verifier reduces both branches of the 80 others, retaining the full power of t, and gets the same result. There are no inclusion ambiguities. The diamond lemma gives a free k[t]-basis on the old normal paths. It also proves that in each fiber the associated graded for the auxiliary filtration is the original monomial algebra with those arrow weights.

Separately, the equality of weights across every nonzero rule gives a positive algebra grading: use weight two for 25,26,27,28, weight three for 9,10,22,23 and one for every other primitive label of the original presentation. The ideal of positive paths is nilpotent since the algebra has a finite homogeneous basis. It is the Jacobson radical over each field fiber. The Cartan matrix stays fixed, with ordinary determinant +1 and numerical orbit determinant −1. To see the global dimension bound, filter the normalized bar complex for vertex simples by the auxiliary path weight. The associated graded computes Tor for the original monomial algebra, whose global dimension is nine. In each homological degree the filtration is finite. Thus all simple Tor above degree nine vanishes in each fiber.

## The full leaf multiplication

At leaf 0 the four nonzero basis products are

    (a,21)(17,19) = t²(a,22),    (a,21)(18,19) = t²(a,23),    a=6,11.

For example the first expression uses (21,17)→t(25) followed by (25,19)→t(22). At leaf 1 the table is

    (38,b,37,2)(12,29) = t(38,b,11,27,29),
    (38,b,37,2)(13,29) = t(38,b,11,28,29),    b=0,1.

The replay checks all 400 ordered products at each leaf. In either table the left-factor, right-factor and output bases are pairwise disjoint, of sizes two, two and four. The remaining twelve radical basis elements annihilate the radical on both sides. For t≠0 rescale the output bases to identify the tables, and extend the identification arbitrarily across the remaining twelve basis vectors. This proves the corner isomorphism.

Exactly ten positive normal paths between the leaves avoid 3: eight loops (a,c) at 0 with a∈{6,11}, c∈{21,22,23,24}, and (6,9),(6,10). When c=21 or 24, the last four rules factor these loops through 3. When c=22 or 23, factor c by (25,19) or (26,19); factor 9 and 10 by (27,2) and (27,3). The other normal paths already visit 3.

For t≠0 every arrow word reduces to zero or a scalar multiple of a single normal path. Thus its radical layers are counted by the greatest length representing each normal path. Compute these lengths by appending one arrow at a time, in increasing order of the positive algebra grading above. The first two radical layer matrices, in source rows, are

    H₁ = [0 0 2 5]      H₂ = [8 4  4  2]
         [0 0 2 5]           [6 4  2  0]
         [2 2 0 2]           [0 4  6 18]
         [4 4 1 0]           [0 0 12 32].

The six labels removed at the primitive level are 22,23 (2→0), 9,10 (2→1), and 25,26 (2→3). The longest radical length is nine. In particular the ambient radical layer of degree two distinguishes the leaves even though their full corner algebras are now isomorphic.

For t nonzero all twelve coefficients can be rescaled to one. Assign integer weight −1 to 21,24,27,28, weight −2 to 25,26,9,10, weight −3 to 22,23, and zero to the other arrows. The left weight exceeds the right weight by one in every rule. In the notation of the leaf-rank test, the three entries in each row below are dim(X/XC), rank ρ, and rank of ρ on XC. The integral matrices at t=1 reduce using only unit pivots.

| Leaf | Middle vertex | dim(X/XC) | rank ρ | rank on XC |
|---|---|---:|---:|---:|
| 0 | 2 | 22 | 12 | 2 |
| 0 | 3 | 16 | 16 | 4 |
| 1 | 2 | 8 | 4 | 0 |
| 1 | 3 | 28 | 22 | 6 |

In particular the restrictions at middle vertex 2 still miss the necessary rank four at both leaves. The ranks concern this family. Their calculation and the complete overlaps are reproducible from [the computation record](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-deformation-families.md).
