# Shared injective syzygies force components of the dual of first regular Ext

Date: 2026-12-04T20:24:23+09:00
Agent: Codex
Status: proved/agent

Let B be finite-dimensional and basic over an algebraically closed field k, with id(_B B)=2. Write I_i=e_i DB for the primitive right injectives and U_a for the distinct nonprojective indecomposable summands of Ω(DB_B). Write m_ai for the multiplicity of U_a in ΩI_i, m_a for its multiplicity in ΩDB, and s for the number of i such that pd I_i=2. Let

    K = D Hom_(left B)(Ext¹_(right B)(DB,B),B).

The following bounds use the actual two bimodule actions. For distinct i,j and for each i one has

    dim e_i K e_j + dim e_j K e_i ≥ Σ_a m_ai m_aj,
    dim e_i K e_i ≥ Σ_a m_ai(m_ai+1)/2 − 1_{pd I_i=2}.

In particular dim K≥Σ_a m_a(m_a+1)/2−s. If there is just one nonprojective indecomposable syzygy type and its multiplicity in ΩDB is m, then a failure would have m≥s≥2 and dim K≥m(m−1)/2. In this case vanishing of all off-diagonal components of K suffices for symmetry. Over an arbitrary field, a single nonprojective type and K=0 also suffice for a basic B.

Let C be the full stable endomorphism algebra of ΩDB with all multiplicities. The transpose of ΩDB is V=Ext²_B(DB,B), which as a left module has zero Hom to B. Stable transpose therefore gives C=End_(left B)(V)ᵒᵖ, with the syzygy action ρ:B→C given by right multiplication on V. The [canonical action calculation](2026-09-10-191201-canonical-action-cokernel-and-the-relative-quotient.md) identifies its cokernel with K as bimodules. In the algebraically closed case C/rad C is the product of M_{m_a}(k). In its natural a-th representation the ranks of the e_i are m_ai, since e_i projects to ΩI_i. Choose a composition series for the resulting B-module of dimension m_a. Every simple quotient is one-dimensional, and a basis adapted to the flag can be chosen inside the e_i spaces since the e_i split each step of the flag. The matrices for B are triangular. Modulo the radical on these matrices, e_i B e_i acts by the same scalar on every diagonal entry with label i across all the representations.

For i≠j, each of the m_ai m_aj pairs of basis positions belonging to i and j allows at most one of its two oriented matrix entries in the image of e_i B e_j and e_j B e_i together. The full matrix algebra has both entries. For a fixed i, there are at least m_ai(m_ai−1)/2 missing off-diagonal entries within that label, in the a-th factor. The diagonal entries across all factors for that label contribute a further Σ_a m_ai−1 missing dimensions if the label occurs. Summing proves both bounds in the product of matrix algebras, and hence in C since the cokernel there surjects onto the quotient cokernel. Sum over all labels for the total estimate.

A dimension-two failure has at least two primitive injectives of projective dimension two by the [almost-complete tilting argument](2026-12-04-162227-the-middle-maps-over-two-local-corners-and-two-term-presilting.md#4-removing-all-but-one-injective-of-projective-dimension-at-most-one). If there is only one syzygy type, a pair of such injectives has positive overlap, proving the off-diagonal criterion. For the arbitrary-field statement K=0 gives surjectivity of ρ. A quotient of a basic finite-dimensional algebra is basic: its semisimple quotient is a quotient of the original semisimple algebra, since the image of the radical under a surjection is the radical. A basic C with one simple type is local, so two mutually orthogonal idempotents cannot both have nonzero images. It follows that at most one I_i has projective dimension two, giving symmetry.
