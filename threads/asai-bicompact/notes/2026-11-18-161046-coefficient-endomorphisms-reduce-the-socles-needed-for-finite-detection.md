# Coefficient endomorphisms reduce the socles needed for finite detection

Date: 2026-11-18T16:10:46+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use finite E,P,Q, commuting L,R, the L-invariant S⊆E⊗P and R-invariant T⊆E⊗Q with disjoint tensor extensions. Call a subspace F⊆E admissible for the column test if (F⊗P)∩S=0 and for the row test if (F⊗Q)∩T=0. Put

    K_c = ⋂ ker u over joint endomorphisms u of E with column-admissible image,
    K_r = ⋂ ker v over joint endomorphisms v of E with row-admissible image.

The zero endomorphism is allowed, so these are defined in all cases. They are joint submodules. Define T′=T∩(K_c⊗Q), S′=S∩(K_r⊗P).

**Theorem.** In the [socle contraction criterion](2026-11-18-160721-simple-top-restrictions-prove-finite-detection-for-all-joint-line-tests.md) it suffices to check the simple isotypes of soc_L(L T′) and soc_R(R S′), testing their contractions against the original S and T. In particular, if K_c is row-admissible and K_r is column-admissible, every arbitrary witness gives a finite one. The geometric bound on both matrix dimensions is dim E max(dim R,dim L), with the bounded extension from the socle theorem over finite fields.

Suppose E=C⊕D as a module for both actions, with C row-admissible and D column-admissible. The two projections satisfy the kernel conditions, so the theorem applies for all multiplicities and all individually invariant tests. In particular, when P=k and S is a joint direct summand, take C=S and D a joint complement. Disjointness says C is row-admissible for every Q and T. The dual result holds when Q=k and T is a joint direct summand.

## Projection on a finite restriction

Start with the equivariant pairing of an arbitrary witness on Y×X and a finite submodule X′⊆X with simple top A_i. If some value on Y×X′ lies outside K_c, choose a joint endomorphism u of column-admissible image nonzero on that value. The image H_u of Y in Hom_R(X′,im u), using u after the pairing, is a nonzero finite L-module. Choose a simple B_j⊆H_u. Evaluation gives a nonzero map X′→Hom_L(B_j,im u) of R-modules. Its image X″ retains simple top A_i. The projected column map on X″⊗P is injective since im u is column-admissible. Thus j→i is an edge of the [sufficient graph on simple quotients](2026-11-18-160604-alternating-simple-factors-construct-finite-witnesses-for-split-bimodule-tests.md#upper-and-lower-graphs-without-joint-splitting). Lift the projective cover of B_j along the inverse image of B_j in Y. Its finite image Y′⊆Y has simple top B_j and maps onto B_j.

Otherwise all the values of the original restriction to X′ lie in K_c. Take H to be the image of Y in Hom_R(X′,K_c). The original pairing on H×X′ retains the projected column injection. If its projected row map is injective, it gives a finite witness already. If it fails, the nonzero tensor z in its kernel satisfies z(X′)⊆T′. A simple B_j⊂Lz evaluates into its isotype of soc_L(LT′). By the individual contraction hypothesis one obtains an embedding of this B_j into H whose values lie in a column-admissible subspace. The same incoming edge and lift follow by the cited socle argument. This establishes the incoming step using only the indicated smaller socle.

At the outgoing step either some original value on Y′×X is outside K_r, or they all lie there. In the first case use a joint v with row-admissible image and a simple A_h in the image of X in Hom_L(Y′,im v). In the second case the outgoing injection is retained on the finite restriction, and any failed column test has values in S′. Apply the outgoing contraction hypothesis. Each continuing case constructs h→j and a finite X′⊆X of simple top A_h. The two cases therefore alternate exactly as in the simple-top proof: a terminating restriction gives a witness and a repeated vertex gives a directed cycle of sufficient edges. The domain of every retained edge module and the number and dimensions of the distinct simples on a simple cycle satisfy the same bounds as before. Intersecting the two open rank conditions, and restricting scalars if necessary, proves the asserted size and field bounds.

## A scalar source and a jointly invariant incoming test

There is another consequence in the [line formulation with one full matrix action](2026-11-18-161030-ordinary-disjoint-subspaces-with-one-full-matrix-action-test-asai-over-every-field.md). If R=End(A) acts on A⊗F and S₀=A⊗S₁, where S₁ is an L-submodule of F, then finite detection holds for every T₀=A⊗T₁ disjoint from it, whether or not T₁ is invariant under L and whether or not S₁ splits in F. More generally this holds if, in some basis a₁,…,a_m of A,

    S₀ = ⊕_i a_i⊗S_i

for L-submodules S_i⊆F. To see this, reinterpret the matrix-unit absorption on A backwards: the upstream action is k, the column multiplicity is P=A, the row multiplicity is Q=k, and the two subspaces are S₀⊆F⊗A and T₁⊆F. Realize this as a one-point extension of the downstream algebra by the mixed coefficient F* as in the [actual two tests](2026-11-18-160103-disjoint-tensor-extensions-test-the-row-and-column-spaces-of-one-unrestricted-matrix.md#the-actual-two-tests). The incoming finite module is represented by the row inclusion S₀→F⊗A, with input A* and output S₀*. This tuple is block diagonal in the specified decomposition, and its image is a direct sum of normalized modules, each generated by at most one source copy. The extra source simple has multiplicity one as well. Adjoin the old injective cogenerator to the outgoing test, which enforces source generation and has zero Hom from the incoming module. Passing to the source-generated submodule of that test gives the [two scalar-map tests](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md#two-scalar-map-tests). The [finite quotient-section theorem](2026-11-18-123026-sections-of-subspace-tests-and-multiplicity-one.md) applies because all incoming summands have source multiplicity at most one. On source-generated modules the old cogenerator Hom is exactly the test on their old-only quotient, and the appended source simple tests downstream cogeneration. Hence the scalar and matrix witness questions agree. This proves finite detection for the whole indicated class over every field.

## Projections on the one fixed vector subspace

In the same one-full-matrix form write T₁⊆F for the fixed ordinary vector subspace. There is finite detection, with arbitrary S₀, if T₁ has a basis t₁,…,t_n and for each j some l_j∈L satisfies l_j t_i=0 for i≠j and l_j t_j=t_j. Indeed in the [cyclic scalar test](2026-11-18-161030-ordinary-disjoint-subspaces-with-one-full-matrix-action-test-asai-over-every-field.md#an-invariant-subspace-disjoint-from-one-fixed-tensor-power) the single generator i_T=Σ t_i⊗t_i* then gives exactly

    L i_T = ⊕_i (L t_i)⊗t_i*.

The projections l_i give one containment, and expansion of any l i_T gives the other. Thus the incoming test is a direct sum of multiplicity-one objects, allowing the finite quotient-section theorem again. This includes a geometrically semisimple L-submodule T₁ with every simple occurring at most once. On such a submodule the split semisimple image algebra acts as the product of full matrix algebras on its different simples, permitting the indicated basis projections. It also includes subspaces on which the projections are supplied by diagonal idempotents of L, even if the whole algebra does not preserve T₁. A geometric condition suffices over the original field by scalar-extension and restriction for the finite ordinary tests.

Another sufficient condition is that the subspaces B⊆T₁ represent only finitely many orbits under the ambient unit group L× acting on subspaces of F. Here T₁ itself need not be invariant under the group. The quotient of the cyclic test associated to a subspace B is (B*,{l|_B:B→F : l∈L}). If B′=uB for a unit u∈L, precomposition with u identifies the restriction space at B′ with the restriction space at B, since L u=L. Thus only finitely many quotient configurations occur and the same theorem proves finite detection.

## Canonical implications

Joint coefficient endomorphisms can supply the simple-quotient edges directly. Only the residual parts of the tests on their common kernels need the socle contraction argument. A single split joint line test suffices with unrestricted multiplicity on the other side. When one action is a full matrix algebra, a coordinate decomposition of the incoming subspace over its natural module is enough even without joint splittings.
