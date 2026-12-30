# The trace of extensions and the singularity category

Date: 2026-11-28T04:23:23+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over a field k. Write mod A for finite left modules. For d≥1 form the k-space

    T_d(A) = (⊕_M Extᵈ_A(M,M)) / ⟨ [f*η]_M − [f_*η]_N ⟩,

using a small skeleton, all maps f:M→N, and all η∈Extᵈ_A(N,M). Stars in the first variable are pullbacks and stars in the second variable are pushouts. This is the ordinary k-linear coend of the extension bifunctor. Its dual consists of all systems of linear functionals on self-extensions for which pullback and pushout give the same value. For an additive category C with endofunctor L, write Tr(C,L) for the analogous quotient of ⊕_X Hom_C(LX,X) by the relations [fu]_Y=[u Lf]_X for f:X→Y and u:LY→X. Only these cyclic relations are imposed.

**Theorem.** In every positive degree there is an isomorphism

    T_d(A) ≅ Tr(D_sg(A), [−d]).

Here D_sg(A) is the bounded derived category modulo perfect complexes and the trace on it uses its underlying k-linear category with the shift. Thus these spaces are invariant under k-linear singularity equivalences commuting with shift. In degree one the dual space is naturally the space of natural transformations from the projection mod A→costable mod A to the Auslander–Reiten translate τ, considered as a functor mod A→costable mod A.

Suppose now that k is algebraically closed. The following conditions are equivalent.

1. A is E-finite.
2. For each brick B the canonical map Ext¹(B,B)→T₁(A) is injective.
3. At every nonprojective brick B, evaluation of the natural transformations above surjects onto costable Hom(B,τB).
4. For all bricks M,N and maps f:M→N, the two maps from Ext¹(N,M) taking η to f*η and to f_*η have the same kernel.

The equivalence in (2) still holds if one forms the coend using only bricks and maps between bricks, with the ordinary extension groups. In E-infinite type infinitely many bricks of the same vector have a nonzero self-extension killed by a single cyclic relation between bricks. In strictly wild type the kernels on individual bricks are unbounded in dimension, even with that restriction. In E-finite type all self-extensions of each brick survive both the passage to the singularity category and the subsequent cyclic quotient.

If T₁(A)=0, Démonet holds for **every quotient of A with at most three simple modules**. There is no bound on the rank or global dimension of A. This applies whenever every object in D_sg(A) is a finite sum of objects X with Hom(X,X[1])=0. It also applies whenever A is singularly equivalent to an algebra over which every finite indecomposable is rigid. The zero-space hypothesis concerns the source algebra A. A quotient need not induce a functor between the two singularity categories for this conclusion.

## Passing to syzygies

Choose projective resolutions and write ε_M∈Extᵈ(M,ΩᵈM) for the class of the first d steps. Every member of Extᵈ(M,N) is u_*ε_M for some u:ΩᵈM→N. Its image in stable Hom(ΩᵈM,N) is well defined, since maps extending across the preceding projective factor through a projective. This is a natural surjection of bifunctors if one precomposes the stable bifunctor with the projection to the stable category. Naturality in the first variable follows by lifting a map of modules to their projective resolutions.

On diagonals, the kernel of this surjection dies in T_d(A). Indeed if u:ΩᵈM→M factors through a projective, then

    [u_*ε_M]_M = [u*ε_M]_(ΩᵈM) = 0.

The second group is tested by pulling a positive-degree extension back through a projective. Conversely every cyclic relation in the stable category lifts: choose a module map for its stable map f, and choose an extension representative for the stable map u by the preceding surjectivity. Thus T_d(A)≅Tr(stable mod A,Ωᵈ).

For any k-linear category C with additive endofunctor Ω, inverting Ω leaves Tr(C,Ωᵈ) unchanged when d>0. For u:ΩᵈX→X use f=u and the identity of ΩᵈX in the defining relation. It gives [u]_X=[Ωᵈu]_(ΩᵈX). In the stabilization every object is an integral shift of an object of C. Each morphism is represented, after enough common backward shifts, by a morphism of C, with equality detected after further shifts. To invert the trace comparison, shift a generator backward by a sufficiently large multiple of d and choose a representative u:ΩᵈY→Y in C at that level. Such multiples are cofinal. Two choices agree at a further common multiple, where their trace classes agree by the identity just proved. A finite cyclic relation lifts at a common such level, including its factors and their compositions. This gives the inverse map. Applying the Keller–Vossieck stabilization theorem to stable mod A proves the comparison with D_sg(A). Chen gives the filtered-colimit description in section 2 and the finite-module equivalence in section 4. [Chen, The singularity category via the stabilization](https://arxiv.org/abs/2511.15387v1).

With right modules one may instead use cosyzygies and duality. In particular every diagonal class of a module of finite projective or finite injective dimension is zero in positive degree. In the injective case apply k-duality to a Yoneda extension, interchanging the two cyclic terms, and use finite projective dimension of the dual.

## Which brick extensions remain visible

Let π be the projection to the category modulo maps through injectives. Auslander–Reiten duality gives D Ext¹(M,N)≅costable Hom(N,τM), naturally in both variables. Giving a functional on T₁(A) is the same as giving a family t_M:M→τM modulo injectives with (τf)t_M=t_N f for every f:M→N. This is precisely naturality of t:π→τ. Finite-dimensionality of Ext¹(B,B) identifies surjectivity of evaluation at B with injectivity into the coend. Here one only needs linear duality of vector spaces for the possibly infinite direct sum and quotient. [Krause, Auslander–Reiten duality](https://arxiv.org/abs/1604.02813v1).

Ordinary matrix trace gives a map from T₁(A) to the dual of the reduced cocenter. More explicitly, write a representative of η∈Ext¹(N,M) with off-diagonal matrices d(a):N→M. The two trace derivatives after acting by f:M→N are tr(d(a)f) and tr(f d(a)), hence equal for every a∈A. Inner changes of representative have zero trace on the diagonal. For basic A the derivatives vanish on the vertex idempotents and commutators. The [infinitesimal character of a wall brick](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md) is injective on its Ext¹. In E-finite type every brick is a wall brick. This proves (2) and (4), with the finite-dimensional family of ordinary trace functionals already sufficient for (3). For a left-finite semibrick the direct sum of the self-extension spaces injects into T₁(A) by the simultaneous character calculation. Indeed the map from radical classes onto the sum of maximal ideals in the universal commutative deformation rings is surjective, and passing to cotangent spaces and dualizing gives the simultaneous first-order assertion. [Simultaneous traces](2026-11-28-014029-finite-truncated-polynomial-embeddings-and-deformations-of-bricks.md).

Conversely use a brick B in a family of extensions of Q by U, with i:U→B and p:B→Q. For η∈Ext¹(Q,U), put ζ=p*η∈Ext¹(B,U). Then i*ζ=0 because pi=0. Consequently i_*ζ is always zero in the coend. In E-infinite type there is such a pencil with U,Q bricks and nonzero i_*ζ for each of the bricks in a nonempty open of the parameter line. Indeed the fully faithful exact embedding on a localization of k[t] sends the first Jordan-block extension at λ to the first derivative of its extension pencil and reflects splittings. Equivalently the tangent formula at the good fibres has rank dim Ext¹(Q,U)−1. Thus even the cyclic relation for i between just the bricks U,B kills a nonzero self-extension of B and gives unequal kernels in (4). [The pencil](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md) and [the tangent with fixed ends](2026-11-28-024557-extensions-with-fixed-ends-through-a-brick.md).

In strictly wild type use a full exact embedding from the three-arrow Kronecker category. At vector (m,m) take the three maps to be the identity, a diagonal matrix with distinct eigenvalues, and a cyclic permutation matrix. These define a brick. Its ordinary self-extensions all come from varying the three arrow matrices with the vertex spaces fixed: splitting at the two vertices leaves precisely those three off-diagonal matrices, modulo infinitesimal changes of basis. The space has dimension 3m²−(2m²−1)=m²+1. Such a class is of the form i_*p*η in the sequence with the sink space as subobject and the source space as quotient. After applying the embedding these classes remain linearly independent. For the coend restricted to bricks split the sink space into m copies of its vertex simple and write i_*p*η as the sum of the corresponding pushouts. Each is zero by piⱼ=0. This proves the claimed lower bound without an upper bound for the kernel in the other E-infinite cases.

Since the numerical trace factors through both of the maps

    Ext¹(B,B) → Hom_Dsg(B[−1],B) → Tr(D_sg(A),[−1]),

the first map is injective on wall bricks in all algebras in the stated field scope. In particular a nonrigid wall brick has both infinite projective and infinite injective dimension. The latter conclusion also follows by the dual argument. This extends the earlier homological conclusion for labels of classical tilting chambers to arbitrary wall bricks.

## Vanishing and quotients

If T₁(A)=0, the ordinary trace of every self-extension of every A-module is zero. This conclusion descends to every algebra quotient C: a C-extension is an A-extension by restriction and the trace on any element of C can be evaluated on an arbitrary lift in A. Thus every wall brick of C is rigid. In every rank C is E-infinite exactly when it has a nonrigid brick, since E-infinite type always supplies such a brick. In rank at most three a brick-infinite algebra over an algebraically closed field has infinitely many nonrigid bricks by [the ordinary rigidity theorem](2026-09-23-184522-finitely-many-nonconvex-wall-directions.md) and its [rank-three application](2026-09-24-045613-e-tame-rank-three-rigidity-and-brick-families.md), with the [E-infinite implication](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md) in the neighboring thread. This proves the quotient assertion.

A trace of an endofunctor on a finite direct sum is generated by the diagonal components: use inclusions and projections in the cyclic relation. Hence T₁(A)=0 under either rigid-generation hypothesis of the theorem. For example consider a cyclic Nakayama algebra on r≥2 simples having constant projective length L with 2≤L<2r. For an indecomposable of length l<L with top at i, its first syzygy has length L−l and top at i−l, indexing the cycle in the direction of the radical. A nonzero map from this syzygy into the module would have image with that top and the same socle as the module. Its positive length would be a multiple of r, bounded by min(l,L−l)<r. Thus every indecomposable is rigid. The result covers the rank-at-most-three quotients of every algebra singularly equivalent to this algebra or a finite product of these. When r<L<2r, the sum of the coefficients of all paths going exactly once around the cycle defines a nonzero functional on the reduced cocenter: cyclic rotations have equal coefficients and commutators have coefficient sum zero. Thus the ordinary reduced cocenter can be nonzero even when T₁ vanishes.

In syzygy-finite type this gives a finite computation of every T_d. Suppose the additive hull of D in stable mod A is closed under Ω and contains some syzygy of every module. Its stabilization equals D_sg(A), by the common-shift description above. With E=stable End(D),

    T_d(A) ≅ stable Hom(ΩᵈD,D) / span{a u − u Ωᵈa : a∈E}.

Indeed the trace of an additive category generated under sums and summands by D is computed at D: embed a summand in a finite power, take the sum of diagonal entries, and use cyclicity for independence of the splitting. For split radical-square-zero A one may take the sum of the nonprojective ordinary simples. That additive category is semisimple, so only the diagonal components at its simples survive and the only endomorphisms there are scalars. The dimension of T_d(A) is the number of closed directed paths of length d with specified starting vertex in its ordinary quiver, counted with arrow multiplicity. Syzygy on simples follows the arrows, and simple projective vertices can occur on no closed path. In particular every k-algebra singularly equivalent to a split loopless radical-square-zero algebra has T₁=0.

## Canonical implications

Démonet asks whether brick-infinitude forces some brick self-extension to die under these cyclic relations. One relation involving a monomorphism of two bricks is enough if it can be found. The singularity calculation establishes the assertion for rank-at-most-three quotients under the stated vanishing hypothesis and imposes a homological restriction on every nonrigid wall brick in all ranks.
