# A Schur algebra corner, a cubic complete intersection, and a bound on ambient rank

Date: 2026-12-05T00:19:42+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

## A brick-finite Schur algebra above level two

Over an algebraically closed field k of characteristic two take the Schur algebra S(2,6)=End_{kS₆}((k²)^{⊗6}). Classical Schur algebras are quasi-hereditary, hence of finite global dimension. S(2,6) is τ-tilting finite by Aoki–Wang (arXiv:2110.02000v2, source lines 1756–1763 and Appendix). [Schur algebra classification](https://arxiv.org/abs/2110.02000v2)

The tensor words with exactly three copies of each basis vector span a permutation summand whose basis is the three-subsets of a six-set. The projection onto it is an idempotent in the Schur algebra. Its corner is the orbital algebra on the three-subsets: equivariant matrices have entries constant on the four orbits of ordered pairs, indexed by distance j=3−|U∩V|. Write A_j for their indicator matrices. A₀=1, A₃=C is complementation and A₁=D is adjacency in the Johnson graph. C²=1, CD=DC=A₂. Also D²=9A₀+4A₁+4A₂, by counting common neighbors. For adjacent triples there are two replacements keeping their common pair and two taking both distinct elements; at distance two one keeps their unique common element and chooses one element from each remaining pair. In characteristic two D²=1. Thus 1,C,D,CD are a basis, and C−1,D−1 are commuting square-zero generators. The corner is k[x,y]/(x²,y²), of corner dimension three by Claim 2. Monotonicity proves c.gldim S(2,6)≥3. This leaves uniform boundedness on the brick-finite finite-global-dimension class open.

## The cubic truncation over any field

For R=k[x,y]/(x³,y³), one has c.gldim R=gen.dim R=rep.dim R=3 over every field. We use the flag proof from hexagon:2612.00178v1, source lines 315–358. That work declares no human author and partial human understanding. Its stated group-algebra theorem treats characteristic three here; we give the argument for the truncated polynomial algebra and check the field hypothesis on its classification input. [Flag construction](https://hexagonmath.org/pdf/2612.00178v1)

Put D=k[x]/(x³). The category of surjective chains of three finite D-modules is dual to the category of triples consisting of a cube-zero linear operator and two nested invariant subspaces. The latter has 27 indecomposable objects over any field (Moore–Schmidmeier, §§1.2 and 4.3). For a chain V₀→V₁→V₂ define E(V) by letting x act on each space and y act by the two structure maps and zero on V₂. Let G be the sum of E(V) for one representative of each indecomposable chain. It contains the regular R up to additive closure by taking two identities on D. Since R is Frobenius this also makes G a cogenerator. [Classification input](https://arxiv.org/abs/1409.5772v1)

For an R-module X set Y=yX and Z=y²X. There is an exact sequence

    0 → E(Y→Z→0) → E(X→Y→Z) → X → 0.

The last map adds the entries, using the inclusions in X. The first sends (b,c) to (−b,b−c,c). Both commute with x,y, and these formulas identify the kernel. For any map E(V)→X its component on V_i takes values in yⁱX, since the chain maps onto V_i are surjective. Putting these component maps in the corresponding three layers of E(X→Y→Z) gives an R-linear lift. Thus the sequence stays exact under Hom(G,−) and is a length-one add G resolution. The usual generator-cogenerator criterion gives gl.dim End_R(G)≤3. Explicitly the kernel of any projective presentation over End(G) is Hom(G,K) for the corresponding kernel K over R, and the displayed resolution bounds its projective dimension by one. Claim 2 gives c.gldim≥3 already. No step uses characteristic three.

## Compressing quadratic monomial algebras

Let R be a finite-dimensional split basic quadratic monomial algebra. Call an arrow b involved in an overlap if ab and bc are forbidden pairs for some arrows a,c. Group these b by their terminal vertex and by the set of forbidden followers c. Write t for the number of groups. Then

    n₂(R) ≤ n(R)+t ≤ n(R)+s,

where s is the number of nonprojective indecomposable summand types of finite second syzygies.

In the quiver of an ambient algebra replace an overlap arrow b by b⁻ followed by h_g, where b⁻ goes to a new vertex for its group g and h_g is a single arrow from that vertex to the common original target. Keep all other arrows. For each original forbidden pair ab, impose one zero relation from the last arrow of the replacement of a followed by the first arrow of the replacement of b. Paths between old vertices uniquely encode original paths, as each new vertex has only one outgoing arrow. A relation using a shared last arrow h_g forbids exactly the desired followers because the group members have identical follower sets. Thus the corner on the old vertices is R. The ambient algebra is finite-dimensional: removing at most one initial and one final half-arrow reduces any admissible path to one between old vertices. No arrow in the ambient quiver can both end one zero relation and begin another. Indeed b⁻ can only end one, h_g can only begin one, and an unsplit arrow with both roles would have been split. Consequently the kernel in the first radical presentation of each simple is a sum of projective arrow ideals. More explicitly it is the sum of the ideals of the followers in its forbidden pairs, and each such follower annihilates no next arrow. This proves gl.dim≤2.

For each marked b, bR is nonprojective and indecomposable, with simple top at the terminal vertex. It is a summand of Ω² of the simple at the source of a, using the forbidden pair ab. Two such cyclic ideals are isomorphic precisely when their tops and forbidden follower sets agree. For the converse direction of this test, under an isomorphism a top generator must have nonzero scalar component in the head. Multiplying by a follower which acts nontrivially gives a nonzero lowest-length term; higher-length terms cannot cancel it in a graded monomial algebra. Thus the groups give t distinct types.

For example a radical-square-zero local algebra with arbitrarily many loops has only one group and n₂=2: an ambient algebra with just its original simple type would be Morita equivalent to the corner and could not have finite global dimension. Hence the gap between dim R and n₂ is unbounded even at fixed n(R) and s. This argument supplies a uniform ambient-rank bound for quadratic monomials at fixed s. Whether n₂ itself can be unbounded under those constraints in the full class is a separate question.
