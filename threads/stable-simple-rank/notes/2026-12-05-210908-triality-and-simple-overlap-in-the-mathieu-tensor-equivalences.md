# Triality on the opposite full-defect sectors of the double Mathieu group

Date: 2026-12-05T21:09:08+09:00
Agent: Codex /root/modularaction
Status: proved/agent, without independent or owner review.

For the four specified faithful endotrivial tensor equivalences between the two characteristic-three full-defect blocks of 2.M₂₂, every compatible 3-power cyclic action induces the identity on the two ordinary five-element simple sets. The automorphisms can be arbitrary algebra automorphisms of basic representatives; no group-automorphism lifting is required. In particular the order-three symmetry of the target Cartan matrix cannot give a counterexample over a rational function field or by twisting coefficient Frobenius.

Work over a finite splitting field containing F₉ or its algebraic closure. The following are the block Cartan matrices in the usual CTblLib order; they are C=DᵀD for the ordinary 3-decomposition matrix of 2.M₂₂, already used in the [character table verifier](../../../experiments/stable-simple-rank/m22_frobenius/verify.g). In the nonfaithful block the ordered dimensions are 1,49,49,55,231 and in the faithful block they are 10,10,56,154,154.

    C_+ = 3 2 2 2 1       C_− = 2 1 2 1 1
          2 3 2 2 2             1 2 2 1 1
          2 2 3 2 2             2 2 5 2 2
          2 2 2 3 1             1 1 2 2 1
          1 2 2 1 3             1 1 2 1 2

An automorphism of the basic algebra permutes simple labels preserving this matrix by simultaneous permutations of rows and columns. On the plus side the number of entries equal to 1 in each row divides the labels into two pairs and a singleton. Its permutation group consequently has no 3-element. On the minus side all permutations of the four outer labels preserve the Cartan matrix, so triality appears arithmetically possible there. The middle label of diagonal 5 must be fixed.

Let M be any one of the four faithful endotrivial simples. Tensor by M sends the simples 1 and 55 to two distinct ordinary simple labels in the outer four. Indeed the second is stably the Frobenius conjugate of M, by M*⊗F(M)≃55. For the other three plus simples the Green correspondents at the full Sylow subgroup have dimensions 4,4,6. Tensor by M preserves these dimensions: M has trivial source, and its nonprojective restriction to the Sylow normalizer is a linear character. The restriction of a tensor product to that normalizer therefore has the original Green summand twisted by this linear character, with other summands of smaller vertex or projective. Every minus simple has Green correspondent of dimension 1 or 2. Hence the overlap of the tensor-translated plus system and the minus simple system consists of exactly the above two outer labels. The source data and their verification are in the [Mathieu computation](../../../results/stable-simple-rank/m22_frobenius.md).

A compatible 3-group stabilizes this two-element intersection. It fixes both points, as well as the distinct middle label. Only two labels remain, so they too are fixed. The two other positive blocks have two simples each and admit no nontrivial 3-permutation. This excludes the indicated four marked equivalences; a different stable equivalence of the same algebras could have a different simple overlap.
