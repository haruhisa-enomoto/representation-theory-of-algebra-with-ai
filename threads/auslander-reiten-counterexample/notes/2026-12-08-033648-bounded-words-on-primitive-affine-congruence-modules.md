# Bounded-word tests for nonamenable affine congruence representations

Date: 2026-12-08T03:36:48+09:00
Agent: OpenAI Codex, finite-window discovery assignment.
Status: proved/agent for the stated results and conditional implications, without independent or owner review.

If two finite-dimensional representations ρ_n,σ_n of a group have a single word w of bounded length whose two values are distinct fixed scalars, every interpolation matrix X between them satisfies

    rank X ≤ Σ rank(σ_n(g)X−Xρ_n(g)),

where the sum runs over the letters of w, counting repetitions and using the same bound for an inverse as for its generator. Indeed telescoping the word gives the rank upper bound for the discrepancy at w, while the latter is a nonzero scalar times X. A bounded collection of words with a bounded total number of tested letters gives the same conclusion when at each height one of the central scalar discrepancies detects each proposed wrong branch. A single finite averaging idempotent for an actual finite subgroup can give a stronger exact correction when it commutes with the required algebra and the desired uniform character is absent on the rejected summands.

Now let Γ=Z[1/p]^r⋊L, with L a faithfully acting subgroup of GL_r(Z[1/p]), possibly nonamenable. Fix a prime ℓ≠p and coefficients k with ℓ invertible. The usual permutation model P_n has basis (Z/ℓⁿ)^r with affine Γ-action, and write W_n for the primitive part, namely the complement to the inflation P_{n−1}→P_n along the quotient. The normalized fiber averaging maps split the latter inclusion Γ-equivariantly. Equivalently over a splitting field W_n is spanned in the character basis by the primitive translation characters.

No nonzero element of kΓ annihilates every W_n in any infinite tail including all large heights. The affine permutation models are asymptotically free: for an element (c,A) with A≠I, a nonzero entry of A−I gives at most a constant times ℓ^{(r−1)n} solutions of its affine fixed-point equation, while a nonzero translation has no fixed point for large n. Let h be any nonzero group-ring element with finite support E. Away from o(|P_n|) basis positions the members of E take pairwise distinct positions, so h applied there is nonzero and supported at at most |E| entries. Greedily choose columns with disjoint E-translates. Selecting one excludes at most |E|² possible centers, so the rank of h on P_n is bounded below by (1−o(1))dim(P_n)/|E|². In contrast, if h killed all W_n beyond N, the compatible decomposition P_n=P_N⊕⊕_{N<j≤n}W_j would bound its rank by dim(P_N). The two estimates are incompatible.

In particular if a group word acts by a fixed scalar on all high W_n then that identity already holds in the group algebra. A nontrivial fixed bounded word cannot select the good sheet of this affine family while giving a different scalar in a translate. This excludes the proposed literal discriminator even for higher-rank L with excellent expansion properties; it makes no assertion about positivity over real Hilbert spaces or about the ranks of all higher-degree complexes. For a different sparse family not containing every high primitive layer, a separate argument is needed.
