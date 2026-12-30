# The one-top part of the fifth relative cyclic group

Date: 2026-11-19T14:59:20+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. The cyclic bound here uses characteristic zero.

Take the previously specified three separate components with X_i a brick, one bottom P_ij=X_i⊗DX_j on each of the six off-diagonal ordered pairs, c_ij copies of this same P_ij at each off-diagonal top, and arbitrary diagonal tops. The bases may now have arbitrary finite global dimension. Write t_ij=dim Ext^j(X_i,X_i) with both X's over component i, so t_i0=1 and τ_i=t_i1. The following refines the earlier [degree-five count](2026-11-19-144327-the-fifth-cyclic-group-after-increasing-the-number-of-top-summands.md):

    dim HC₅(R relative to B) ≥
        Σ_(i≠j) c_ij (τ_i+τ_j)
        − Σ_(i<j) Σ_(p+q=3) t_ip t_jq
        − 2 Σ_i τ_i.

In particular when all components are hereditary and c_ij≥1, the right side is at least 2Στ_i. Changing the diagonal modules alone cannot give a smooth source in characteristic zero as soon as one τ_i>0. This applies even if the earlier inequalities in degrees two, three and five involving the diagonal modules all allow vanishing.

Use a normalized minimal model relative to the vertex idempotents, splitting B and its augmentation. In positive letters the only possible higher face is the ternary bimodule cocycle on one bottom and two ordinary inputs, replacing that bottom by a top. Indeed its homological degree is one; four inputs with a positive letter already exceed the top degree. On purely B inputs the strict section allows all higher faces to vanish. The binary new face merges two bottoms into a top. All ordinary B-action and internal B-bar faces preserve the types of the letters. Thus each nonordinary face adds exactly one top.

In the relative cyclic word complex, take the words with one bottom, its reciprocal off-diagonal top, and precisely one ordinary B radical letter, in degree five. For each choice of the top, the homology of the ordinary cut differentials in that degree has dimension τ_i+τ_j. Choose representatives by putting a one-bar Tor₁ cycle at one cut and a zero-bar representative at the other. All of them are actual cycles: a merge requires two bottoms and the ternary face requires two ordinary inputs. Rotation creates no stabilizer since the top is distinguished. Project onto this one-bottom, one-top type modulo ordinary boundaries to detect their independent classes before accounting for incoming chains.

For a full boundary project first to words with no top. Its source there must be closed for the ordinary differential if the boundary has only positive top count. Consequently contributions to the projected component from no-top sources factor through their ordinary bar homology (changing representatives changes the projection by ordinary boundaries). Sources with one or more tops contribute only ordinary boundaries to the projection, since every nonordinary face adds another top. A zero-top source in degree six has two possibilities for reaching the specified projection. A ternary η-face uses two reciprocal bottom letters with three total cut degrees, contributing at most Σ_(p+q=3) t_ip t_jq at each unordered pair. A β-merge uses three cyclically composable bottoms with one cut degree, contributing Στ_i on each of the two oriented triangles. All other lengths or ordered component patterns give zero projection. Tensoring the cut complexes computes these spaces, using exactness of cyclic coinvariants in characteristic zero. This proves the bound without charging any diagonal-top words against the one-top cycles.

A local refinement discards the subspace of any off-diagonal top multiplicity space spanned by two-step bottom products. In this quotient there is no incoming β contribution. For a hereditary reciprocal pair with τ_i+τ_j>0, any remaining copy of its matching P top yields nonzero fifth relative cyclic homology regardless of the other components or diagonal tops.

For any smooth proper connective source over the specified field the map to the split semisimple top is an isomorphism on additive invariants by Raedschelders–Stevenson, arXiv:1903.02849v4, theorem labelled th:motives, TeX lines 1095–1104. The ordinary finite-global-dimension base has the same property and the maps agree on its section, so all relative cyclic groups vanish. [Source](https://arxiv.org/abs/1903.02849v4).
