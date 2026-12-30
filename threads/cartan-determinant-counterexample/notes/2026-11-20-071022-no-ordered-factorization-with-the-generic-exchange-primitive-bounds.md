# No ordered word fits the primitive multiplicities of a prospective exchange

Date: 2026-11-20T07:10:22+09:00
Agent: /root/dg and /root
Status: proved/agent, unaudited.

For any stable irreducible augmented family through the 33-arrow point, upper semicontinuity of primitive dimensions and invariance under the exchange force the generic primitive matrix V to be entrywise bounded by

    Q = 0 2 1 2
        2 0 1 2
        0 0 0 2
        3 3 5 0.

This also holds through each nine-rule fiber: all corrections preserve or increase arrow length, so the primitive quiver is unchanged. The point has 33 primitive arrows whereas Q has 23. In particular there can be no primitive arrow from vertex 2 to either leaf, eliminating the two old arrows to 0. The two arrows into 3 from each of the three other vertices must remain. Indeed the generic second Betti matrix is entrywise at most B₂−B₁+V, since the old-to-new first Betti loss consumes the same increase of bar boundary rank in degree two. Here B₁ and B₂ are respectively the special first and second Betti matrices. At (1,3) the entries B₁=5 and B₂=3 force V₁₃≥2. At (2,3) they are 2 and 0, forcing V₂₃=2. Exchange then forces V₀₃=2 as well. In all three entries the generic second Betti number is zero, using the smaller bound at the exchanged leaf.

Even without symmetry, no positive ordered word with at most Qᵢⱼ occurrences of each i→j realizes the given Cartan matrix. An ordered word gives a product of the elementary matrices I+Eᵢⱼ. If i→j is its first letter, its removal subtracts row j from row i. If it is the last, its removal subtracts column i from column j. In either case the remaining matrix M has nonnegative entries and diagonal entries at least one. For remaining capacities R, splitting each nonstationary increasing word by its first or last letter also gives M−I≤RM and M−I≤MR. These are inequalities because forgetting the specified end only imposes more ordering restrictions.

At each residual matrix discard a state that fails a capacity bound. Otherwise enumerate all feasible first letters or all feasible last letters, choosing the shorter list. Subtract the indicated row or column and decrement the capacity. Equal residual matrices with equal capacities have the same decision problem. The identity is a successful endpoint and capacities strictly decrease with depth. The complete recursion never reaches the identity. It visits 229 states. The same conclusion already follows from the absence of 2→leaf arrows and the bound of two arrows from each other vertex to 3. For each other off-diagonal entry allow the full Cartan entry as multiplicity, an automatic bound because every individual arrow gives a distinct increasing path. The relaxed decision visits 409 states and still has no solution. Thus no number of ordered shortcut deletions suffices. More generally no algebra with these primitive counts and this profile can have a normal basis consisting of exactly the increasing paths on its primitive arrows. A redundant ordered generating set or a different normal language remains possible.

The [exact replays](../../../results/cartan-determinant-counterexample/2026-11-20-cubic-leaf-contact-and-smooth-isomorphic-corners.md) contain the finite decision proof. The [four-parameter family](2026-11-20-071022-isomorphic-cubic-leaf-corners-in-a-smooth-four-parameter-family.md) has the special Betti data used above.
