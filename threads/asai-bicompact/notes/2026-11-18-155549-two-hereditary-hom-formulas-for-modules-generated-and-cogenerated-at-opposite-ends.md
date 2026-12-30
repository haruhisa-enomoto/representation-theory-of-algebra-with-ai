# Two hereditary Hom formulas for modules generated and cogenerated at opposite ends

Date: 2026-11-18T15:55:49+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let Ω be a finite split basic triangular algebra with upstream algebra A, downstream algebra C, and mixed (C,A)-bimodule M. Use left modules. Form the bipartite quiver Q on the two disjoint sets of basic vertices, with a basis of f_j M e_i as arrows i→j. Write h_ji for their number. In a module S let U_i,Z_j be its upstream and downstream spaces. The joint arrow column at i and joint row at j are

    α_i : U_i → ⊕_j Z_j^(h_ji),           β_j : ⊕_i U_i^(h_ji) → Z_j .

Assume the columns are injective and the rows are surjective. For any fixed finite Ω-module L let l_i=dim e_i L and m_j=dim f_j L. There are fixed hereditary modules H_in(L), H_out(L), given by a projective cokernel and an injective kernel respectively, such that

    dim Hom_Ω(L,S) = dim Hom_Q(H_in(L),S|Q)
                         − Σ_j m_j (Σ_i h_ji dim U_i − dim Z_j),

    dim Hom_Ω(S,L) = dim Hom_Q(S|Q,H_out(L))
                         − Σ_i l_i (Σ_j h_ji dim Z_j − dim U_i).

Neither generation nor cogeneration is required of L. In families with these normalization conditions and locally constant displayed hereditary Hom ranks, the actual Ω-Hom spaces are vector bundles with those fibres on reduced parameter bases. The constructions spread after fixing the finitely many coefficient matrices and their ranks.

## Maps into the normalized module

For a map L→S the component at i is p_i:L_i→U_i. The component at j has the form q_j=β_j v_j with v_j:L_j→⊕_i U_i^(h_ji). Every q_j has such a lift. For a basis arrow h:i→j write h_S and h_L for its two matrices. For a downstream generator d:j→l let D_d be the fixed block matrix on the row domains, obtained by expanding each dh in the mixed basis. Thus d_S β_j=β_l D_d. The linear equations on the unknowns p_i,v_j are

    h_S p_i − β_j v_j h_L = 0,
    β_l (D_d v_j − v_l d_L) = 0 .

They enforce the mixed and downstream actions. The upstream ones follow. Given c:i→k, apply every h:k→j to c_S p_i−p_k c_L. The mixed equations for hc and h give zero, and α_k is injective. Hence the equations suffice, using a fixed set of generators over the diagonal idempotents.

Choose bases of the components of L. The unknowns are now vectors in copies of U_i. The equations take values in copies of Z_j, by a matrix of linear combinations of the h_S with fixed scalar coefficients. This matrix is Hom_Q(−,S|Q) applied to a fixed map from sums of sink projectives to sums of source projectives. Its cokernel H_in(L) therefore has Hom into S|Q equal to the solution space in lifted variables. The lifts over the zero Ω-map are exactly p_i=0 with all v_j taking values in ker β_j. Their stated dimension gives the first formula.

## Maps out of the normalized module

Write a map S→L as (p_i,q_j) with p_i=t_i α_i where t_i:⊕_j Z_j^(h_ji)→L_i. Extension along α_i is possible for every p_i. For c:i→k let A_c be the fixed matrix on the column codomains with α_k c_S=A_c α_i, induced by expansion of hc. The required equations are

    q_j h_S − h_L t_i α_i = 0,
    (t_k A_c − c_L t_i) α_i = 0 .

These enforce mixed and upstream commutation. For downstream d, the mixed identities on every dh and h show that d_L q_j−q_l d_S vanishes on every arrow image at j. Surjectivity of β_j finishes the argument.

With bases as above the variables are functionals in copies of Z_j*, and the equations take values in copies of U_i*. Each entry is a fixed linear combination of precompositions by the h_S. Use Hom_Q(S|Q,−) on the corresponding map between sums of vertex injectives, from the sinks to the sources. With H_out(L) its kernel, the solution space is exactly Hom_Q(S|Q,H_out(L)). Extensions over the zero Ω-map are q_j=0 and t_i factoring through coker α_i. This gives the second formula.

In both computations the lifts form an exact sequence to the true Hom space with a bundle kernel on the normalized locus. If the hereditary evaluation has constant rank, its kernel is a bundle, and the indicated subbundle of redundant lifts has a locally free quotient. Local splittings of α_i or β_j identify that quotient with the true Hom equations, compatibly with base change. Pass between a geometric triangular algebra and its basic algebra by the corresponding full idempotents when necessary. The row and column conditions, namely generation upstream and cogeneration downstream, are invariant under this passage.

## Canonical implications

Arbitrary fixed tests against a triangular module normalized at both ends can be evaluated on the hereditary quiver of its mixed elements. The correction terms are linear in the dimension vector and are independent of the diagonal actions of the varying module. The two rank tests [for existence of those actions](2026-11-18-133156-hereditary-rank-conditions-for-reconstructing-the-triangular-diagonals.md#the-two-linear-rank-conditions) are still required when one starts with an arbitrary hereditary representation.
