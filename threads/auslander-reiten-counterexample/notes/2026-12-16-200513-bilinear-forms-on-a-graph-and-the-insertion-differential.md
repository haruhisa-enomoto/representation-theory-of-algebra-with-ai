# Exterior differentials from bilinear forms on a graph

Date: 2026-12-16T20:05:13+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [matrix example](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md) is the cubic of an alternating square quiver. We work here with the signed incidence-tree transformation A of the [lattice calculation](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md). Use the periodic exterior multiplication model with the even variable suppressed. Thus for an alternating cubic a in an exterior algebra E on finitely many degree-one letters the differential is multiplication by A(a), with leading term a. Filter by exterior degree, with higher degree later. All changes of generators below respect the filtration, are parity preserving, and can be made homogeneous by restoring the periodic variable u. For instance add uʲ when replacing a letter by an expression of length 2j+1. An exterior automorphism carrying one multiplier to another gives a filtered chain isomorphism.

## 1. Bilinear forms with a letter on each edge

Let G be a finite simple graph. Put a column X_v of exterior letters at each vertex v and a single exterior letter z_e at each edge e. All these letters are distinct. Order the two ends of each edge. Given any rectangular scalar matrix M_e put

    β_e = X_vᵀ M_e X_w,               a = Σ_e z_e β_e,                    (1)

where the ends have order v,w. We allow any commutative coefficient ring. For an even expression b in positive degrees write

    H(b) = 1 − exp(−b) = b − γ₂(b) + γ₃(b) − ⋯.

Use exterior divided powers as in [the one-letter rule](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md#1-grouping-the-trees-one-letter-at-a-time). This notation uses no denominators. For b a sum of even monomials b_j of positive degrees we have 1−H(b)=∏_j(1−b_j). Divided powers commute with any parity-preserving exterior substitution by odd expressions, by lifting to independent integral coefficients, proving the identity over ℚ and descending a polynomial identity.

**Reduction.** If every vertex of G has valency at most two, A(a) is equivalent under a filtered automorphism inducing the identity on associated graded to

    Σ_e z_e H(β_e).                                                       (2)

In particular arbitrary changes of basis at vertices can be used in studying these differentials over any field, even though A was defined on the individual cubic monomials in a chosen basis.

Indeed treat first all z_e in the one-letter rule. Each monomial contains just one edge letter, so the result is (2). At any subsequent step a vertex letter t meets terms still divisible by a z_e incident at its vertex. This holds initially and persists because the rule only joins products of terms, keeping all their letters in any nonzero contribution. Write the current multiplier as F₀+t b with F₀,b free of t. Partition the terms of b into b₁,b₂ each divisible by a fixed one of the incident edge letters, allowing zero parts. Then H(b)=b−b₁b₂=b(1−b₁). The operation is the automorphism t↦t(1−b₁), fixing all other generators. This proves the reduction.

When G is bipartite order the ends consistently. Treat the matrices as a representation of the quiver with arrows from the second part to the first. Independent basis changes act on the columns of letters via the two dual conventions required by X_vᵀ M_e X_w. Formula (2) makes this interpretation intrinsic to the representation with its edge labels.

## 2. Paths and intervals

There is an integral argument even for graphs of larger valency when every edge matrix is a partial matching with coefficients. This means at most one nonzero entry per row and per column. Draw the individual vertex letters as vertices of a new graph and the nonzero entries as its edges, labelled by the original z_e. Suppose this graph is a forest.

Assign to each incidence tree in A(a) one of its constituent triples. Its exterior term is divisible by that triple with its coefficient, by the definition as signed substitutions. Include singletons with coefficient one after this division. Grouping assigned terms writes A(a) as a sum over entries h, each of the form

    z_e m_h X_{v,i} X_{w,j} c_h

where m_h is the entry, and c_h is an even unit with scalar term one. This expression requires only removing the assigned letters and the corresponding factor of the product of coefficients. No cancellation of nonunits is used. For each component of the forest choose at a root the unit 1 and propagate units s_t along edges so that s_t s_{t′}=c_h on the edge h between t,t′. Then t↦t s_t at the vertex letters, fixing z_e, carries a to A(a). It is invertible since it induces the identity on the associated graded of a finite filtration.

Here is the corresponding argument when such strings occur alongside another summand in (2). Write β_e=B_e+D_e where D_e involves only the forest letters, and B_e only the remaining letters. Then

    H(β_e)=H(B_e)+exp(−B_e) H(D_e).

The second term is a sum of the original matching terms times even units with scalar term one, by expansion or telescoping the product. Whenever the B part of (2) has been changed into Σ z_e B_e by changes of its vertex letters and unit rescalings of individual z_e, the other terms retain this property. The same forest argument then handles every D_e simultaneously. This includes strings that wind several times around a cycle and stop.

Over fields a representation of an alternating path is a direct sum of interval representations. More generally for an alternating simple even cycle every representation over an algebraically closed field is a direct sum of strings of this forest type and bands. A band consists of invertible maps on equal dimensions, identities except on one edge, with one invertible Jordan block there. See the string and band classification, for example [Herschend](https://arxiv.org/abs/0902.2050v2), local `references/items/arxiv/0902.2050v2/source/article.tex` lines 133–154, 320–333 and the definitions preceding the classification, or [Crawley-Boevey](https://arxiv.org/abs/1308.6410v2), `references/items/arxiv/1308.6410v2/source/arxiv-source.tex` lines 297–326 and 349–368. Here a nonbacktracking finite walk is a path on the covering line, and a primitive cyclic walk goes once around. The two readings of a band exchange the monodromy with its inverse. It follows in particular that the path always gives collapse over a field. Scalar extension of fields commutes with each page.

## 3. The odd diagonal cycle

Suppose G is an odd simple cycle and all its matrices are identity matrices of the same size up to an edge scalar. In fact the following proof also allows diagonal matrices with unit entries. Over an arbitrary commutative ring, first handle the unit-entry case, permitting an overall scalar on any edge. Rescale letters to make all the diagonal units one except at a chosen edge, by propagation along the path that remains. Dropping edge scalars for the moment, write the remaining pairing as xᵀ D y with D diagonal and invertible. The ends x,y have even path distance after the edge is deleted. Thus simultaneous application of P to x,y, and of P and P⁻ᵀ alternately along the path, preserves all other pairings. P may have even exterior entries with constant matrix the identity. This gives an automorphism by the associated graded test.

We can arrange to change β=c xᵀ D y to H(β), with c its overall edge scalar. Set P=I+N for N strictly upper triangular, N_{ij} divisible by y_i x_j for i<j. Then Nᵀ D N=0 since the entries from each row have a common letter. The term xᵀ Nᵀ D y is also zero by repeated letters. The desired increment is therefore

    c Σ_{i<j} D_{ii} x_i N_{ij} y_j.

Each higher term of H(β) is a signed product over at least two distinct pairs, with factors c D_{ii} x_i y_i. Assign it to its first two indices i<j and use the corresponding remaining product, with the required sign and coefficients, for N_{ij} after taking out c D_{ii} x_i and y_j. It has the required divisibility. This constructs the change without dividing by c.

Repeat for each edge. Each change fixes all other pairings and their H, by the substitution property in §1. Hence the full multiplier (2) becomes equivalent to a. Over a field arbitrary diagonal entries including zeros give the same conclusion by treating incomplete columns as the forest from §2. This argument concerns the diagonal case on an odd cycle. Arbitrary bilinear forms there need not admit these bases.
