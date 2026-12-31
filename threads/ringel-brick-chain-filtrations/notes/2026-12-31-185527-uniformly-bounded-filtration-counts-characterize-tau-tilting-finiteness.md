# Uniformly bounded filtration counts characterize τ-tilting finiteness

Date: 2026-12-31T18:55:27+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field and use finite right modules. Let b(M) count the actual brick chain filtrations of M and let n be the number of simple types. A brick has division endomorphism ring.

**Theorem.** The following conditions are equivalent.

1. There is an integer m with b(M)≤m for every M.
2. The lattice tors A has finitely many maximal chains.
3. A is τ-tilting finite.

The supremum of b(M) equals the number of maximal chains, with infinite values read as infinity. For n≥3 and finite supremum m one also has

    (n−2) |tors A| ≤ 2m−4.

This settles the implication left open after [Claim 22](2026-09-06-183408-families-and-global-brick-chain-counts.md). The branch count below treats all ranks at least three. The separate input for rank two is the subsequent rank-two theorem.

## Comparing maximal chains and filtrations over any field

We give the comparison directly to retain the arbitrary-field scope. Along a maximal chain in tors A, the actual torsion parts of M give a finite flag by inclusion. Each adjacent change comes from a cover. Indeed a fixed part L has interval fiber

    [tors(L), {}^⊥(M/L)].

A maximal chain in a complete lattice contains joins and meets of all its subsets. Hence each attained part has a first and last occurrence. The last occurrence of one part and first of the next give a cover, since any intervening element could be inserted in the chain.

For a cover U<T the category W=T∩U^⊥ is filtered by a single brick. Here are details of the usual cover argument. The category contains a nonzero object by removing the U-radical of an object of T outside U. Choose G in W of least positive length. Images of maps in W lie in W, so G is a brick. Each nonzero Y∈W receives a nonzero map from G since T=U∨tors(G). The map is monic by minimality. Its quotient Y/G still belongs to W. Otherwise lift a nonzero U-subobject of that quotient to a submodule Z of Y. Then Z∈W by extension closure of T and submodule closure of U^⊥. Since T=U∨tors(Z), there is a nonzero map Z→G. This restricts nontrivially to G and hence splits off G, leaving a nonzero U-subobject in Y, impossible. Inducting gives the assertion.

The change of M-parts at this cover has quotient in W. Earlier brick labels have zero Hom into later ones by the torsion pairs separating their covers. Hence the flag is a brick chain filtration.

Conversely take such a filtration with labels B₁,…,B_r in order of increasing submodules. Write T₀=0, T_i=tors(B₁,…,B_i) and L_i=T_i∩{}^⊥B_i. Then

    T_{i−1} ≤ L_i < T_i

and the strict comparison is a cover. Indeed a torsion class between L_i and T_i strictly above L_i contains an object mapping nontrivially to B_i. The image lies in this class and its complementary quotient of B_i belongs to L_i by the brick property. Thus the class contains B_i. The M-part at T_i is exactly the i-th submodule since the remaining factors receive no maps from its generators. Likewise the M-part at L_i is the preceding submodule. A maximal chain containing all these covers therefore induces the prescribed flag.

Any finite collection of distinct maximal chains induces distinct flags on one module. For each pair choose incomparable torsion classes, one from each chain, possible by maximality. Choose a module in each of the two differences and sum all these witnesses. The two chosen classes give incomparable actual parts of that sum, by full membership on opposite summands. They cannot occur together on one flag. This proves the comparison, including the infinite case.

## Counting branch points

In any bounded poset with m<∞ maximal chains, the sum of (number of upper covers minus one) over all vertices with at least two upper covers is at most m−1. Indeed first take finitely many such vertices with any finite selection of at least two upper covers each, and adjoin the endpoints. In the induced finite subposet these remain covers. Distinct maximal chains there extend to distinct maximal chains in the original poset. In a finite bounded poset the number of maximal chains minus one equals

    ∑_{x<top} p(x) (d⁺(x)−1),

where d⁺ counts upper covers and p(x) counts saturated chains from the bottom to x. This follows by counting the edges in the tree of saturated prefixes. As p(x)≥1, the bound follows by varying the selection. Dually the total excess for lower covers is at most m−1.

Every functorially finite torsion class has at least n incident covers in tors A. Indeed mutation gives degree n in the Hasse quiver of the functorially finite classes and these arrows remain covers in the full lattice. We use [Démonet–Iyama–Reading–Reiten–Thomas, §4](https://arxiv.org/abs/1711.01785v4), local arXiv source lines 1660–1743 and 1762, including the Adachi–Iyama–Reiten mutation theorem and the Demonet–Iyama–Jasso full subquiver property. Their conventions allow arbitrary fields and one can pass to the opposite algebra. The same results identify τ-tilting finiteness with finiteness of the functorially finite classes and then identify them with all torsion classes.

For n≥3 every such vertex contributes at least n−2 to the combined excess, and bottom and top contribute at least n−1 each. Hence finitely many maximal chains force finitely many functorially finite torsion classes. Now all classes are functorially finite and

    (n−2)|tors A| + 2 ≤ 2(m−1).

## Ranks at most two

If A is E-infinite it admits an infinite semibrick over the ground field by [brick-semibrick-bicompact, Claim 9, §2 of the proof](../../brick-semibrick-bicompact/notes/2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md#2-the-finite-module-consequences). Arbitrarily large finite subfamilies already contradict a uniform bound, since the direct sum of r such bricks admits the r! filtrations given by permuting the summands.

If n≤2 and A is E-finite, [the arbitrary-field rank-two theorem](../../brick-semibrick-bicompact/notes/2026-11-22-090115-arbitrary-field-rank-two-bisection-and-bilateral-wall-bending.md) gives brick-finiteness. This implies finiteness of tors A directly, since every member of a torsion class is filtered by bricks of that class. To see the last fact use the image and cokernel of a nonzero noninvertible endomorphism and induct on length. Thus bounded counts force τ-tilting finiteness also in these ranks.

Finally τ-tilting finiteness makes tors A finite in every rank, proving the reverse implication and the theorem.

## Canonical implications

The uniform boundedness question is affirmative over every field. The comparison of maximal chains and the supremum in Claim 22 also holds in this scope.
