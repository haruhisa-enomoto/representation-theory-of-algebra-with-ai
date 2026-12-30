# One auxiliary slot for all intervals of a 17-vertex presentation

Date: 2026-12-12T19:17:27+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

The [21-vertex presentation](2026-12-12-185252-a-presentation-with-21-vertices-and-relations-of-lengths-at-most-eight.md) admits a simpler choice of operators. Use **one** auxiliary slot of the same size as a tag, share it among all intervals and read the answer with the existing single-tag extractor. The result has 17 vertices, relations of length at most six, and all internal comparisons fit in twelve steps. This refers to H⁰ of the [smooth connective dg algebra](2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md). The remaining [elimination](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md), [localizations](2026-12-12-182911-two-localizations-of-the-same-three-layers.md) and [ordinary realization](2026-12-12-181653-one-omitted-object-gives-strictness-through-passage-to-an-ordinary-algebra.md) apply unchanged.

## The altered lists

Keep the five levels with line 0,…,12 and the same four outside vertices. Use short length 2 and long length 6. For W=kᵐ⊗kᵐ take

    H = (⨂_{a=1}^12 Wₐ) ⊗ W′,                Wₐ=W′=W.

Write Π for first-tag projection on W′. Drop all separate auxiliary projections for intervals. All G_J act by identity on W′, which is outside their active slots. Keep the other rules for projection products. The transposes have length five, supports and tests (2) length at most four before padding.

For any I of length 2 or 6 use b blocks Q_{I,r}, 1≤r≤b, and tests Q_{I,r} G_I=0. Each old equation on I has its own output pair (r,y), with y a **single tag**. Its word coefficients form row y of block r on the first active slot of I, the other active slots of I having output tag 0. Use zero on all other rows. Use Π on W′ and identity on the remaining factors outside I. For (3) stack all blocks Q_{I,r} directly over I⊆J and r. There is no additional projection on either side.

For either sign in one block, use a diagonal mask Z with entry N_{yx} at (x,y) on the active slots of I and W′, for its zero-one array N. The active index x is a word of |I| tags. Pair the first slot of I with W′ position by position. Use the operators L_j=∑ f_i at all active positions of I, and R_j=∑ x′_i, U_j=∑ x_i f′_i at the two pairs, as in the earlier proof. Thus L is a product over 2|I| positions, while U,R each have two factors. Use binary definitions, adjoining one position at a time for L. The product U L Z R gives the desired matrix. In fact R fills W′ from tag 0, Z applies the selected entries, L sends all active inputs of I to the first tags and U transfers the auxiliary tag to the first slot of I.

Use the short laws L_j d_i=f_i and d₁ L=L on active positions, f_i U_j=d₁ f′_i and f′_i R_j=d′₁ on pairs, and Π Q_{I,r}=Q_{I,r}=Q_{I,r} Π. Use the previous commutations for the indicated supports. In particular when J and I are disjoint, G_J commutes with the operators used in the construction of every Q_{I,r}, since its active slots avoid both I and the common W′.

The number b can be chosen **before** m. For fixed b the number of named letters before adding unused tags is O_b(m), since only the position units vary in number with m. For either list the number of equations is bounded by

    n m² + n_b (m+1)

with n independent of b. The terms of order m² come only from position products and commutations, slides, unused tags, commutations of scalar letters or label projections with uniform constants and the tests of the incoming constant equations. The numbers of positions, scalar letters, label projections and incoming row families are all independent of b. Each named block, mask or product introduces at most linearly many laws in m, since the commutations use only one position index. Block products in (3) cost a function of b only. A sum in a definition, in a transpose or in (4) gives one equation regardless of its number of terms. Choose b>n, then m large. The available b m² rows suffice.

Assign rows, set the short coefficients and then impose (4) on each short block and sign. Here D_x D′_y has four active and two auxiliary factors. This sets the long coefficients as before. Use the same inverse minor (3), then set (1) last. All entries of the internal lists still use the same zero-one difference convention.

## The assignment calculation

The proof of normalization and reading in the earlier note goes through at cost twelve as follows. The unit derivation, support, split and commutator comparisons use at most six surrounding letters, since multiplication and projection definitions are binary and the support equations have at most four letters. The diagonal sum T in (4) now has length six, so using (4) next to T costs twelve. The products in T² are reduced at length twelve by short products and commutations on diagonal units.

Write Λ_{I,r} for the value on the block test after normalization. In place of (5) use simply

    value on Q_{I,r} G_J = G_{J₊} Λ_{I,r} G_{J₋}.

The two splits and disjoint commutation use at most four letters, even leaving room for the two left factors Q M in the stack calculation. Hence for the column V of these values one has V=Q M V by (3). Reading at first auxiliary output forces first auxiliary input since every block uses Π. Thus every dependency of the old interval rows with their contexts is still a row dependency in the stack. Unused rows vanish as before. The comparisons for K triples and the step and extra rules use at most five letters before the indicated laws.

For the last comparison of item 4, let I start at a. In one block Q_I write S_y=T_{a y} and let T_x be the two tag extractors for a word x on I. In the context of G_I B we may use

    S_y Q_I = ∑_x (Q_I)_{yx} T_x Π.

Indeed for each sign take S_y U L Z R G_I B. Using the two identities for f_i U_j and absorbing d₁ against L gives L S′_y Z R G_I B. The two primed selectors and L,R,G_I,B leave exactly six places for (4). After the two diagonal selections the words are L D_x S′_y R G_I B of length ten. Peel one L_j at a time and multiply it with its diagonal factor, reducing length eleven back to ten at each step. Expanding the two factors of R and multiplying by the primed selectors gives the formula. At length twelve the only further reductions use products or commutations of two named units.

Move Π through G_I to B. Expanding the support of B, absorbing Π against the first-vector projection and then contracting the support again costs at most 6+6=12. Split G_I and use the two tests (2) successively as before. This completes the length check. The one-coordinate paths use the same row definitions and are unaffected.

In particular the single slot and the direct stack give all the hypotheses of the transfer over any field. The [one-file proof](2026-12-12-gorenstein-symmetry-simplified-proof.md) gives the full argument with this choice.
