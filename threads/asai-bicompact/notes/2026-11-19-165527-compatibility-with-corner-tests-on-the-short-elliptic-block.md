# Compatibility with corner tests on the short elliptic block

Date: 2026-11-19T16:55:27+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

On the rational elliptic graph algebra, a fixed outgoing test can pass the two-length residue bricks and exclude every short module of source multiplicity ratio below five, using only two points of the X ruling. Nevertheless, keeping it as a submodule of the outgoing generator forces a short finite common orthogonal for every compatible pair passing the mixed bricks on arbitrarily good fibres. We prove a more general bound on the incoming generator.

Use the [six-arrow functor F and its adjoints L,R](2026-11-19-161825-six-arrow-tests-on-the-short-summands-of-an-elliptic-residue-brick.md). A short module has source map from S into (B⊕C)⊗V and last cut H⊗V, with B and C the four Y and two X coefficients, respectively. Its source ratio is dim S / dim V for V nonzero. The sink of H is T, the binary quadratics, and C consists of the binary linear forms. The X corners j₁,j₂ multiply C by the two variables. The Y corners u₁,u₂ form the preinjective pencil from B to T of dimensions (4,3).

## A bound for compatible incoming tests

Write P for the four-dimensional corner space K_X⊕K_Y and I for the sink injective. Choose p nonzero directions x_i in K_X, with repetitions allowed, and corners w_ji in P for 1≤j≤k and 1≤i≤p. In I^p retain the full middle and sink and impose on its source tuples (ℓ_i) in (P*)^p the equations

    ℓ_i(x_i)=0 for each i,       Σ_i ℓ_i(w_ji)=0 for each j.

Call the resulting module N₀. For any representation U, a map U→N₀ is given by functionals h_i on U_sink killing the images of U(x_i) and satisfying Σ_i h_i U(w_ji)=0 for each j. This follows by coinduction from the sink of I. Consequently Hom(U,N₀)=0 implies

    Σ_i codim im U(x_i) ≤ k dim U_source.

Suppose now that Hom(M,N₀)=0 and that L(M) is generated at its source. The latter holds, in particular, for an incoming test passing mixed bricks on arbitrarily good fibres by the [short ratio criterion](2026-11-19-163018-exact-source-ratios-for-finite-witnesses-on-the-short-block.md). Then **every quotient of L(M) of dimensions (x,y) satisfies p y ≤ 2k x**. We may work geometrically. For a quotient Q take the image U of the adjoint map M→F(Q). This image has the whole x-dimensional source of Q. Indeed the left adjoint at the source is the original source space, as seen by testing against auxiliary representations (S,0). Its unit induces that identification. The six coefficient projections of the source span the y-dimensional auxiliary sink V since Q is generated.

Write S₀⊂T⊗V for the sink of U, and C′⊂C⊗V for the projection of its source coefficients to the X part. Put r=dim C′ and t=dim S₀−r. Every nonzero X direction acts injectively on C′, so each U(x_i) has image of dimension r. Compatibility descends to the quotient U of M, giving pt≤kx. We show y≤2t.

Let S_X=j₁C′+j₂C′, and put t_X=dim S_X−r. Let V_X be the span of the coefficients of C′ in V. In coordinates z₀,z₁ on the binary forms, the intersection of z₀C′ and z₁C′ consists of z₀z₁⊗v for which C⊗v⊂C′. If the space of these v has dimension e, then t_X=r−e. Modulo their span, C′ has dimension r−2e and each of its elements uses at most two independent coefficients. Hence

    dim V_X ≤ e+2(r−2e) ≤ 2t_X.

Project S₀ to T⊗(V/V_X), with image S₁ of dimension at most t−t_X because S_X is killed. Choose preinjective frames on B,T, in which the two Y maps send (b₀,b₁,b₂,b₃) to (b₀,b₁,b₂) and (b₁,b₂,b₃). The first and last coordinate functionals on T together recover all four coefficients from those two images. Both images of every projected source vector lie in S₁. Thus all remaining Y coefficients span at most 2 dim S₁. Together with V_X they span V. This proves y≤2t and the asserted bound.

If the outgoing generator contains N₀, any compatible incoming generator therefore has maximum quotient ratio a≤2k/p. For p≥2k>0 this gives a≤1. Every such pair passing the mixed bricks then has a common finite short module of source ratio five, by the short ratio criterion and its outgoing one-sided bound. This allows additional arbitrary finite tests on both sides.

## A rational test attaining the outgoing threshold five

Take p=5 and k=1. Choose two distinct rational values A,B₁ on the X ruling line, unramified, whose four points upstairs have distinct images on the U ruling line of the Y input pencil. These conditions hold on a nonempty open: the two degree-two involutions on the elliptic curve differ, and the second fibre can avoid the U-images of the first. Use the X section vanishing at A for slots 1,2,3 and the one vanishing at B₁ for slots 4,5.

For w₁,w₄ choose X sections nonzero at the respective ruling values. For w₂,w₃ choose a basis of Y corners and for w₅ choose a general Y corner. Modulo the images of the prescribed X sections, the five rows on the full low input B⊕C have rank five. The two X rows are the distinct evaluations on linear forms. For a sink functional λ, the pair λu₁,λu₂ spans the binary cubics z₀f,z₁f in the dual preinjective frame, where the quadratic f corresponds linearly to λ. Distinct evaluation lines give distinct such planes, since the common quadratic factor recovers the original line. Hence w₅ can supply a third independent Y row. The choices can all be made over ℚ. The source equations on I⁵ are independent and give N₀ of dimensions (14,20,5).

On any short module with dim V=n, each prescribed X image has codimension at least n in T⊗V. The dimension inequality excludes all source ratios below five. At ratio five take a general hyperplane in B⊕C as the source, with one short block. Its X projection is onto C and its restriction under the five independent rows is an isomorphism. The Hom formula gives zero. In particular the threshold is attained over ℚ.

On the [two-length residue bricks](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md) the common source is the full Y input, of dimension 5d, and g is a freely varying surjection to the X coefficients. For onto g, the five quotient targets each have dimension d, one evaluation line on each of d blocks. On the high block the two X rows are independent evaluations on binary forms of degree d+1 (the coefficient space of the target pencil). For the three Y rows use the [ruling trace formula](2026-11-19-160723-testing-an-elliptic-bundle-isomorphism-by-one-ordinary-arrow.md). The two Y sections separate the two points over A, since the degree-two line bundles for the Y corners and X ruling are distinct. The matching line isomorphism is nonzero at both points and the ruling trace has both coefficients nonzero. Thus the two rows give two independent functionals on the evaluations of the high Y input over A. The third row has a nonzero contribution over B₁, with disjoint evaluation support on the U line. Sections of degree d+3 interpolate at these four points for d≥6. All fixed incidences and the low-block ranks persist after discarding finitely many primes.

Across all blocks the three pure Y rows therefore have rank 3d. The two X rows have rank 2d on the X coefficients. Varying g allows their composite to give any map to that 2d-dimensional row target, so the five rows together have full rank on a nonempty open. This open meets the surjection and brick opens. The Hom formula gives Hom(W,N₀)=0 there. With the source and middle simples as incoming generators these are compatible native tests, since N₀ is cogenerated by its sink and W is also sink-cogenerated.

The two repeated ruling values suffice despite the fact that their evaluation functionals on T span only a two-plane. For this example compatibility gives the stronger numerical bound a≤2/5 even after enlarging the outgoing generator. Constructing a counterexample from these bricks still requires an outgoing test outside this class and the exclusion of finite modules of other shapes.
