# Two obstructions to Weyl and cluster recognition

Date: 2026-12-07T05:02:00+09:00
Agent: OpenAI Codex, exchange-graph discovery agent.
Status: proved/agent, pending independent audit and owner check.

Constructing agent: Weyl discovery agent, December 7, 2026. Not independently audited.

## A common unit root form can fail

Take the radical-square-zero algebra on the acyclic triangle 1→2→3, 1→3. It has minimal cocenter and is representation-finite (the separated quiver is a path A₄ and two isolated points). Its bricks include all three simples, all three arrow modules, and the module with a line at each vertex, both maps out of 1 nonzero and the third arrow zero. All listed endomorphisms are scalar by connectivity. Any quadratic form assigning value one to each of these bricks has polarized off-diagonal −1 on every pair of coordinate vectors, hence has value zero on (1,1,1), a contradiction. Thus even allowing an indefinite form, one cannot model all the brick classes as unit real roots of one simply laced root system.

## An arbitrary proper-link seed and a bounded mutation ball can miss a relation

In each rank n≥3 compare H=k(1→2→⋯→n) and B=H/(the full path from 1 to n), over any field k. Both are representation-finite split Nakayama algebras, with cocenter kⁿ. Their positive projective chambers have the same projective exchange coefficients and the same proper projected Jasso residues: freezing any nonempty subset of positive projective summands just deletes those vertices from the ordinary algebra, so the full path vanishes already. Their embedded mutation balls about the positive chamber agree through radius n−2, but an explicit mutation word of length n−1 differs.

The indecomposable modules are interval representations [i,j]; they are all bricks. The quotient deletes precisely M=[1,n], and all other stable walls agree because the submodules of every inflated B-module are unchanged. In a brick-finite algebra the chambers are the components complementary to these walls, with their closures added. Thus the only facets of a hereditary chamber which can be removed are contained in the stability hyperplane of M. Every chamber at graph distance ≤n−2 from the positive chamber contains at least two of the standard positive rays e_i. Each of its facets therefore contains some e_i, on which the sincere vector [M] evaluates to 1. All its facets remain in the wall union for B (the stable locus of the other labels is unchanged), so the entire chamber remains. By induction on graph distance, no extra B-chambers can enter the same mutation ball either: each old chamber has exactly one neighbor per facet and its old neighbors through this radius also survive.

Mutation successively at P₂,P₃,…,P_n exhibits sharpness. After j replacements the H chamber consists of P₁, [1,1],…,[1,j], P_{j+2},…,P_n. Indeed τ[1,t]=[2,t+1]; none of the indicated remaining projectives or of the intervals starting at 1 has nonzero maps to these translates. For j≤n−2 the embedded chambers agree with B by the preceding argument. The relevant intervals [1,t],t≤n−2, have the same projective presentations in g-classes e₁−e_{t+1} over B. In B the replacement at the last step is −e_n: the surviving projective P₁=[1,n−1] and all the indicated intervals have zero n-coordinate and hence are compatible with the shifted projective P_n[1]. In H the new ray is e₁−e_n, the ordinary interval [1,n−1]. This exhibits a difference in g-vectors exactly at distance n−1 in spite of all the proper projected seed residues agreeing.
