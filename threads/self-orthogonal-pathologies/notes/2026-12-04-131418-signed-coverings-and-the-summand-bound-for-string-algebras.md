# Signed heights bound self-orthogonal modules over all string algebras

Date: 2026-12-04T13:14:18+09:00
Agent: Codex (tree_cover_rank, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A=kQ/I be a split finite-dimensional string algebra over any field. Write n=#Q0. Any basic finite self-orthogonal sum has at most n summands. Thus no infinite compatible family exists.

A finite band has a nonsplit self-extension by the standard band-functor parameter sequence, so fix the words w_i of the r distinct summands, of lengths l_i. Assign to each arrow a signs s(a),t(a) at its source and target. Two different incoming half-edges at any vertex receive opposite t-signs, and two different outgoing half-edges receive opposite s-signs. If ab is an allowed composable pair, impose s(b)=-t(a). These choices are possible independently at each vertex: the graph of allowed incoming-to-outgoing pairs is a partial matching and both sets have at most two members. For inverse letters put s(a^-1)=t(a) and t(a^-1)=s(a). Then consecutive letters c,d of any string satisfy s(d)=-t(c); this includes immediate turns, because such letters use two distinct incoming or two distinct outgoing half-edges. Crawley-Boevey, arXiv:1308.6410v2, TeX lines 480–489, gives the sign conventions. [Source](https://arxiv.org/abs/1308.6410v2)

For an integer L>max(2,l_i), take vertices (v,σ,h) where σ=±1 and h is taken modulo L. For a:v→w put the two families of algebra arrows

    (v,s(a),h)   → (w,-t(a),h+1),
    (v,-s(a),h)  → (w,t(a),h-1).

Use all lifted monomial relations. This is a regular covering, potentially disconnected, of degree 2L: height rotations and (v,σ,h)↦(v,-σ,-h) are automorphisms acting simply transitively on every fiber. Nontrivial word lifts with initial sign s(first letter) increase h by exactly one per letter, in either direction of the original arrows; the other choice decreases h by one throughout. All 2L lifts of each word are distinct string modules. The projection of a coincidence would identify the original word with itself in forward order, implying equal initial lift, or with its inverse in oriented order; the latter is impossible for a reduced nonempty word by testing its middle edge(s). A simple lifts to the 2L vertex simples.

The finite-cover pushdown is exact and takes each vertex projective to the corresponding downstairs projective. Its right adjoint is exact pullup. Thus for any lifts X of M_i and π* M_j the Ext groups equal Ext_A^p(M_i,M_j)=0 in positive degrees. Pullup π* M_j is the direct sum of the 2L lifts, by partitioning its word basis into words indexed by the starting fiber vertex. Consequently these lifts are pairwise self-orthogonal in all positive degrees.

Delete the arrows across the height seam L−1/0. In the cut algebra every string is monotone in the ordinary integer heights 0,…,L−1 and has length ≤L−1. There are finitely many strings and no bands. So the cut algebra is representation-finite over any field by the string/band classification. Every lift avoiding the cut is still indecomposable and basic. The cut quotient has an algebra section via its surviving paths because the ideal is monomial. On cut modules, the exact restriction along this section is left inverse to inflation. Hence Ext_cut^p injects into Ext_cover^p for survivors. The number of surviving modules of word w_i is 2(L−l_i). Enomoto, [arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2), TeX lines 716–732, bounds their combined number by the 2Ln simple modules. Thus rL−Σl_i ≤ nL for every L, giving r≤n. The result also applies to families over a monomial algebra when deleting the arrows unused by the family leaves a string algebra. This deletion also gives a split quotient.

## Other routes

The universal-tree Hom graph proof cannot get full rank from acyclicity of its periodic lift alone. For a cocompact tree with quotient graph with m>n edge and vertex orbits set B to the nonbacktracking transition matrix on directed edges. There are no closed walks in the lift, yet I+B has kernel of dimension at least m−n over the free group skew field. Take symmetric functions on orientations satisfying ∑_{e at v} f(e)=0. Then Bf(e)=−f(e). This also survives arbitrary finite covers; no estimate using directed girth and cyclic power traces suffices.

The domestic subcase has another proof by finite free-group covers whose orders of the finitely many bands tend to infinity, followed by deletion of one edge per band lift. The signed height argument above removes the domestic assumption.

For nonmonomial special biserial algebras two independent socle paths p,q have opposite height increments, so the signed covering of the underlying graph generally does not lift p=λq as a bound-quiver relation. Even transfer to either single-arm initial monomial degeneration may fail simultaneously. In a commuting diamond v→a,b→w, S_v, P_a, P_b, P_v are self-orthogonal. Killing either composite and retaining the other destroys orthogonality of at least one branch with S_v. General special biserial and arbitrary monomial algebras are still open.
