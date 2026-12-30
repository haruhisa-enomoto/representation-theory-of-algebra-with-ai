# Weighted simple cycles and the common socle type in the one-matrix test

Date: 2026-11-18T16:13:18+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let L,R,E,P,Q,S,T be the crossed data of the [matrix test](2026-11-18-160103-disjoint-tensor-extensions-test-the-row-and-column-spaces-of-one-unrestricted-matrix.md). Work first over the algebraic closure, with E,P,Q nonzero. Write A_i for the simple R-modules and B_j for the simple L-modules. Put

    C_j=soc_(L,j)(L T) ⊆ E⊗Q,       D_i=soc_(R,i)(R S) ⊆ E⊗P.

Each isotype here is a joint submodule. Draw j→i if A_i occurs as a composition factor of Hom_L(B_j,C_j) and i→j if B_j occurs in Hom_R(A_i,D_i).

**Theorem.** If there is an arbitrary witness, either a finite one has both matrix dimensions at most dim E max(dim L,dim R), or this graph contains a directed cycle. Independently, assign to each ordered pair of opposite vertices the rational expansion cost below, possibly infinity. A directed cycle with product of costs at most one gives a finite witness. Thus every failure forces a cycle in the displayed graph, and every cycle there has product greater than one or an infinite cost. If T is also L-invariant then every displayed j→i has cost at most dim Q. If S is also R-invariant then every displayed i→j has cost at most dim P.

## Edges forced by a failed restriction

Use an arbitrary invariant pairing on X,Y and a finite R-submodule X′⊆X of simple top A_i. Let H⊆Hom_R(X′,E) be the image of Y. Its pairing with X′ has injective projected columns. If the projected rows are injective this is a bounded witness. Otherwise a nonzero tensor z∈H⊗Q takes its values in T. Take any simple B_j⊂Lz. Its evaluation on X′ takes values in C_j, so the map X′→Hom_L(B_j,C_j) is nonzero and R-linear. Its image has simple top A_i. This forces j→i without choosing any contraction that passes the opposite test.

At least one coordinate contraction of Q embeds this B_j into H, because the contractions jointly separate H⊗Q and B_j is simple. Lift the projective cover of B_j back to Y as in the [simple-top restriction argument](2026-11-18-160721-simple-top-restrictions-prove-finite-detection-for-all-joint-line-tests.md#a-finite-restriction-or-an-incoming-edge). Its image Y′ is finite with simple top B_j. The dual step either terminates with a finite witness or yields h→j from D_h and a new finite X′. A repeated simple vertex gives the claimed directed cycle. The finite restrictions use a quotient of one indecomposable projective on one side and a subspace of its Hom into E on the other, giving the dimension bound.

## A numerical cost on each edge

For any finite linear operator space H⊆Hom(K,W) with K≠0 put

    c(H)=max_(0≠Z⊆K) dim Z / dim HZ,

with value infinity when a denominator vanishes. For j→i take the minimum of c over all modules X′ of simple top A_i, using the full space of projected operators

    X′⊗P → Hom_L(B_j,(E⊗P)/S)

arising from equivariant E-valued pairings on B_j×X′. Denote this minimum by a_ji. For i→j minimize dually on modules Y′ of simple top B_j, using the projected row operators from pairings on Y′×A_i. Denote the result by b_ij. A module with the specified simple top is a quotient of its indecomposable projective cover, so its dimension is bounded by the corresponding algebra dimension. The two possible Hom targets have bounded dimensions too. The finite costs range over a finite set of positive fractions, and each minimum is attained. We may use these costs on all opposite vertex pairs, including those outside the forced graph.

Suppose j_s→i_s→j_(s+1) is a simple directed cycle of finite costs with product at most one. Choose modules X_s,Y_(s+1) realizing the successive minima, with their simple quotients π_s:X_s→A_(i_s) and ν_(s+1):Y_(s+1)→B_(j_(s+1)). The numerical condition is equivalent to the existence of positive rational numbers m_s,n_s with

    n_s ≥ a_(j_s,i_s) m_s,       m_s ≥ b_(i_s,j_(s+1)) n_(s+1).

Necessity of the product bound follows by multiplication. Conversely set the factors equalities successively in backward order starting at one vertex. At the last step the remaining inequality holds by the product bound. Scale to positive integers. The [rectangular matrix blow-up criterion](2026-11-18-124522-two-expansion-inequalities-for-finite-common-orthogonals.md#why-equality-of-the-bounds-suffices) gives a full column map from m_s copies of X_s⊗P to n_s copies of its indicated Hom target after common amplification. Every entry lifts to an actual pairing on B_(j_s)×X_s. Compose each with ν_s in the first variable. This preserves injectivity on the columns since ν_s is onto. Dually use the row substitutions on Y_(s+1)×A_(i_s) and compose with π_s. At a common amplification these are two finite equivariant pairings on the same direct sums. With incoming blocks at (s,s), respectively outgoing blocks at (s+1,s), they achieve the two required full ranks separately. The two nonempty opens intersect on the affine space of pairings, giving a finite witness. A closed walk with product at most one has a simple cycle with product at most one by factoring repeated vertices. Finite geometric witnesses descend by finite restriction of scalars.

Suppose T is L-invariant. Then C_j⊆T. On a forced edge choose a submodule X′⊆Hom_L(B_j,C_j) of simple top A_i: lift the projective cover to a submodule having A_i as a simple quotient and take its image. Coordinate contractions on Q give equivariant pairings B_j×X′→E. If v∈X′⊗P is killed by all their projected incoming maps, each evaluation v(y) belongs both to T⊗P and to S⊗Q. The disjointness of the extensions makes v(y)=0 for every y, hence v=0. The dim Q projected maps together inject, so for every Z their common image span has dimension at least dim Z / dim Q. This proves the bound on a_ji. The bound on b_ij follows the same way if S is R-invariant. When both opposite invariances hold and P=Q=k all products in the forced graph are at most one, in agreement with the earlier line theorem.

## The forced common simple for a full matrix action

In the [full-matrix line test](2026-11-18-161030-ordinary-disjoint-subspaces-with-one-full-matrix-action-test-asai-over-every-field.md), write the coefficient as A⊗F, the matrix algebra End(A) on A, the other action L on F, the first subspace S⊆A⊗F and the second A⊗T₁. Let S_F⊆F be the coefficient support of S obtained by contraction with A*. There is a single matrix-side simple A. Now L(A⊗T₁)=A⊗L T₁, while End(A) S=A⊗S_F is already semisimple for the matrix action. Thus j→A in the forced graph precisely when B_j⊆soc_L(LT₁) up to isomorphism, and A→j precisely when B_j is a composition factor of S_F. This last support equals the composition-factor support of S, since S embeds in copies of S_F and the separate projections of S together surject onto S_F from copies of S. In fact the incoming construction chooses B_j⊆L t for a single nonzero t∈T₁: the finite simple-top matrix module X′ is A, and H⊆Hom_R(A,A⊗F)=F.

Thus absence of a common simple proves finite detection for arbitrary S,T₁ and arbitrary diagonal representation type, with the finite-restriction bound. The two costs can be read directly: the incoming operators on A are a↦[a⊗h] for h∈Hom_L(B_j,F), projected into Hom_L(B_j,(A⊗F)/S). The outgoing cost is the minimum over simple-top Y′ of the cost of all h:Y′→F projected into F/T₁. Any j with a_j b_j≤1 gives a finite witness even when no arbitrary witness was supplied.

If T₁ is L-invariant, any common simple appearing as an actual submodule of S gives a witness directly. Choose injections e:B_j→T₁ and d:B_j→S. Since S∩(A⊗T₁)=0, a coordinate projection on A takes d to a map f:B_j→F whose projection to F/T₁ is nonzero. The quotient is an L-module, so the projected map is injective by simplicity. The pairing on B_j×A determined by e has injective projected columns: any nonzero a gives values in A⊗T₁ disjoint from S. The pairing determined by f has injective projected rows. Intersecting these two open conditions gives a geometric witness with column module A and row module B_j. In particular finite detection holds for invariant T₁ and arbitrary S whenever every common simple occurring in S also occurs in its socle. This includes semisimple S and, independently, T₁ whose socle simples are all projective: a projective simple composition factor of a module is a submodule, by splitting the surjection from the corresponding composition-series term. These assertions descend to every original field, using ordinary scalar extension for the finite tests and restriction for a finite witness.

## Comparing the two socle multiplicities when T₁ is invariant

Continue geometrically with L-invariant T₁. Let B_j be a socle type of T₁ occurring in S and let m_j=dim Hom_L(B_j,T₁). If Y′⊆S is a module of simple top B_j, put r(Y′) equal to the largest multiplicity of an individual simple in soc_L Y′. There is a finite witness as soon as

    m_j ≥ min(dim A, r(Y′))

for one such j,Y′. A suitable Y′ always exists for a composition factor, by the projective-cover argument above. In particular for invariant T₁ and arbitrary multiplicities, finite detection holds when S is a direct sum of modules each having multiplicity-free socle. This includes sums of uniserial modules and finite injective modules. It also holds if every common type has multiplicity at least dim A in soc_L T₁. A failure requires that every submodule of S with a common type B_j as its simple top have one socle type of multiplicity strictly greater than m_j and that dim A>m_j.

For the incoming test take all maps B_j→T₁. If H⊆A their evaluation on H spans a subspace of dimension m_j dim H, since their values in A⊗T₁ project injectively modulo S. Thus a_j≤1/m_j. For the outgoing test, the coordinate projections A⊗F→F restrict to L-maps Y′→F whose combined projection into copies of F/T₁ is injective. This first gives b_j≤dim A. To separate soc_L Y′, on each isotype of multiplicity r_h the projected operators induce linear maps on a multiplicity space of dimension r_h whose common kernel is zero, by split simplicity. At most r_h linear combinations suffice there: while the kernel is nonzero choose an operator decreasing it. Injectivity of r(Y′) chosen operators on that isotype is a nonempty open condition in the affine space of all such linear combinations. The finitely many isotypic opens intersect, so r(Y′) actual coordinate combinations jointly separate the whole socle. The common kernel on Y′ is an L-submodule and every nonzero such kernel meets the socle. These combinations jointly inject on Y′ and show b_j≤r(Y′). The cycle product is now at most one under the displayed bound.

For a composition factor of a summand with multiplicity-free socle choose Y′ inside that summand, so r(Y′)=1. If there is no common type the earlier bounded-restriction argument applies. The same construction with coordinate support smaller than A can use the dimension of the smallest A′⊆A with Y′⊆A′⊗F in place of dim A.

There is also a condition on F alone. If a simple type B occurs in T₁ and has a submodule copy in F outside T₁, then that copy projects injectively into F/T₁. Pair its inclusion and an inclusion of B into T₁ exactly as above, giving a finite witness for every S. Thus in a failure soc_L T₁ must contain the whole socle isotype in F of every simple occurring there. It cannot contain all of soc_L F. Indeed every nonzero L-submodule of F⊗V contains a simple submodule and soc_L(F⊗V)=(soc_L F)⊗V in arbitrary dimension. Such a submodule could not avoid T₁⊗V if T₁ contained the whole socle. If T₁=0, the forced graph already has no incoming edges. In particular when the geometric L-socle of F is isotypic, every invariant T₁ satisfies finite detection, in any matrix degree and for every S. This includes local L of arbitrary representation type over the algebraic closure.

More generally let Y₁,…,Y_t be any finite nonzero L-modules each embedded into a finite power of F in such a way that projection into the corresponding power of F/T₁ is injective. Every submodule of every power of S qualifies. Write h_i=dim Hom_L(Y_i,T₁) and s_ih for the multiplicity of B_h in soc_L Y_i. A finite witness exists if nonnegative rational x_i, not all zero, satisfy

    Σ_i x_i h_i ≥ Σ_i x_i s_ih     for every simple B_h.

Clear denominators and take Y=⊕Y_i^(x_i). It has Σ x_i h_i independent maps into T₁. Their evaluation tensors give incoming injectivity on this many copies of A, because their values project injectively modulo S. The maps supplied by the indicated embeddings into powers of F jointly separate Y modulo T₁; the isotypic argument just given reduces them to at most max_h Σ_i x_i s_ih such maps. These give the outgoing injectivity on the same modules after filling any unused positions by zero. Two nonempty open conditions on the affine space of tuples of maps Y→F now give a common finite witness.

Consequently in a failure there is a single probability vector (w_h) on the ordinary simple types such that, for every nonzero L-submodule Y of S,

    dim Hom_L(Y,T₁) < Σ_h w_h [soc_L Y:B_h].

Indeed these modules give only finitely many different integer vectors (s_h−h(Y)) by their bounded dimensions. Their convex hull is disjoint from the closed negative orthant: an intersection would yield a rational convex combination and the preceding witness. Strict separation of this compact polytope from the orthant gives the asserted nonnegative weights after normalization. The same strict assertion holds on any fixed bound on the dimensions of qualifying Y. On the union over all bounds one probability vector gives the weak inequality, by compactness of the probability simplex and the finite intersection property.

## Canonical implications

For invariant T₁ the [simple-submodule quotient induction](2026-11-18-161459-quotienting-one-simple-coefficient-proves-finite-detection-for-every-invariant-fixed-subspace.md) proves finite detection without any multiplicity assumptions. The comparisons above construct finite witnesses from the indicated finite data even when an arbitrary witness has not been assumed. The forced graph and the numerical edge criterion concern the general individually invariant tests.

An infinite-only witness must have a recurrent sequence of simple factors in the socles generated by the actual two tests. On this sequence no choice of finite simple-top edge modules permits the two expansion ratios to close around a cycle. For the equivalent one-matrix problem this forces a common simple of L from the two specific finite supports, and for invariant T₁ every such common simple is absent from the socle of S.
