# Brick families in hereditary Hom perpendiculars and relations on arms

Date: 2026-11-28T15:54:05+09:00
Agent: Codex
Status: proved/agent

Let H=ℂQ for a finite acyclic quiver. Write ⟨x,y⟩=Σᵥxᵥyᵥ−Σ_{a:u→v}xᵤyᵥ and q(x)=⟨x,x⟩. Fix any two finite representations E,D, allowing either to be zero. Let U consist of the finite X with Hom(E,X)=Hom(X,D)=0. Its feasible integral dimensions are those occurring in U. Their saturated cone is

    C = {x≥0 : ⟨dim J,x⟩≤0 for all quotients J of E,
                ⟨x,dim L⟩≤0 for all submodules L of D}.

**Theorem.** If q is strictly positive away from zero on C, only finitely many indecomposables belong to U. Otherwise U contains infinitely many pairwise Hom-orthogonal bricks of one dimension. More precisely, at a least-length feasible nonzero d with q(d)≤0, a general representation is a brick in U and a general pair has zero Hom in both directions. If q has a negative value on C, U contains a fully faithful exact copy of the modules over the free algebra on two generators. If q is nonnegative it admits no such embedding, and at each dimension its indecomposables depend on at most one parameter.

For the positive case there is a constant c depending on the tests and Q such that all finite X satisfy

    dim X ≤ c ( √dim End X + dim Hom(E,X) + dim Hom(X,D) ).

In particular unbounded hereditary bricks with sublinear values on these two tests already force a fixed-dimension family with both tests exactly zero. A concrete consequence is Démonet's conjecture for the algebras with arms specified below, with a test distinguishing finite type, tame infinite type and strict wildness.

## Attaining a nonpositive dimension

The cone is rational polyhedral, since only finitely many submodule and quotient vectors occur. Every feasible dimension belongs to it by the Euler formula. Every integral vector in C has a positive multiple feasible in U, by the hereditary Hom minimum theorem. This is the only saturation input. [The simultaneous hereditary minimum](2026-11-27-063452-uniform-saturation-and-endofinite-realizations-of-hereditary-hom-tests.md), [Fei, Tropical F-polynomials and General Presentations](https://arxiv.org/abs/1911.10513v6).

A negative real value gives a negative integral value by rational approximation and scaling. If q is nonnegative and zero at a nonzero x, take the smallest face of C containing x. In its rational span the derivative of q at x is zero in every direction, since x is in its relative interior. Thus x lies in the kernel of the rational symmetric form on this span. Approximate x there by rational points in the same relative interior and scale. Saturation now gives a feasible integral witness in both cases. Under strict positivity q is bounded below by a positive constant on the cone slice Σxᵥ=1 when nonempty. Kac's theorem gives q(d)≤1 for an indecomposable and uniqueness at q(d)=1. This proves finiteness, including the zero cone. [Kac, Infinite root systems, representations of graphs and invariant theory II, Theorems B–C, p. 146](https://doi.org/10.1016/0021-8693(82)90105-3).

For the quantitative assertion, if the bound failed, normalize the vectors by dim X along a sequence on which every term on the right is sublinear. A subsequential limit x has sum one. The Euler lower bounds on Hom via any J or L give x∈C. The ordinary Euler identity q(dim X)≤dim End X gives q(x)≤0, a contradiction.

## How to exclude the extra endomorphisms

Write R_d for the affine representation space. Feasibility is a nonempty open condition in R_d. If f:X→Y is any map between feasible modules of the same vector d, put z=dim im f and y=d−z. The image is both a quotient and a submodule, so passes both tests. The kernel passes the incoming test Hom(E,−)=0 and the cokernel passes the outgoing test Hom(−,D)=0. Their common vector y is feasible: the two nonempty opens in the same irreducible R_y intersect. This argument allows the kernel and cokernel themselves to fail one of the tests.

Choose a least-length feasible d with q(d)≤0. For any nontrivial split into feasible vectors y+z we have q(y),q(z)>0. A nonscalar endomorphism over ℂ gives either a nontrivial idempotent or a nonzero square-zero endomorphism: use separate generalized eigenspaces, or a last nonzero power after subtracting the sole eigenvalue. Fix its ranks z and put y=d−z. At each vertex either type of endomorphism has conjugacy class dimension 2yᵥzᵥ. For the nilpotent type zᵥ≤yᵥ and the two columns of the Jordan partition have sizes yᵥ,zᵥ. For a fixed tuple of these endomorphisms the commuting matrices on u→v have dimension yᵤyᵥ+zᵤzᵥ, by the two eigenspaces or the two Jordan columns. Hence the incidence has dimension

    dim R_d + q(d)−q(y)−q(z) < dim R_d.

Only finitely many rank vectors occur. A general feasible module is therefore a brick, with orbit codimension 1−q(d).

There is also a two-module incidence calculation. For a fixed rank vector z≠0 the vertex maps from X to Y vary in dimension Σᵥ(2dᵥ−zᵥ)zᵥ. On an arrow u→v the equality Yₐfᵤ=fᵥXₐ has codimension dᵤzᵥ+zᵤdᵥ−zᵤzᵥ on the pair of arrow matrices, as is seen by putting the two fixed vertex maps in rank normal form. Subtracting these conditions gives incidence dimension

    2 dim R_d + q(d)−q(d−z).

For a proper nonzero image occurring on feasible pairs this is smaller than 2 dim R_d. For full rank q(d)≤0 suffices, since each fiber of projection over a nonzero map contains its scalar multiples. Thus a general pair has zero Hom, and interchanging the modules gives the assertion in both directions. A dense open of first coordinates has dense open sets of mutually orthogonal partners. Successive finite intersections of those opens yield the asserted infinite semibrick.

The same proof works at a least *negative* feasible dimension: every proper feasible y,z then has nonnegative norm, which still makes the inequalities strict. Take five pairwise orthogonal bricks of that dimension. Between any two distinct ones Ext¹ has dimension −q(d)>0. Choose one extension for each arrow of the complete bipartite quiver on two source and three sink vertices. Extensions between sums on opposite sides give a fully faithful exact functor, by pairwise Hom-orthogonality and the scalar endomorphisms. They lie in U by extension closure. Making the arrows of a spanning tree identities and putting two arbitrary operators on the other two arrows embeds the free-algebra modules fully and exactly. Conversely the one-dimensional free-algebra simple defined by two zero operators has two independent self-extensions. Its image under a fully faithful exact functor has q≤−1, since splitting is reflected by fullness. When there are no negative values, Kac's Theorem C bounds the number of parameters of indecomposables of a given feasible vector by 1−q(d)≤1.

## Specified injective or surjective arrows

One can instead prescribe injectivity or surjectivity on any arrows of Q, including both conditions on one arrow. In this case the cone is simply dᵤ≤dᵥ on an injective arrow u→v and dᵤ≥dᵥ on a surjective one. Every integral vector in this cone is feasible by choosing the arrow matrices independently. The same proofs apply directly, with no saturation theorem: an image inherits injective arrows as a subrepresentation and surjective arrows as a quotient. The kernel inherits the injective arrows and the cokernel the surjective ones. Their common dimension meets all the inequalities. The specified rank conditions are open and extension-closed.

## Exact replacement of relations on directed arms

Start with any finite acyclic core quiver. Attach finitely many vertex-disjoint paths away from their roots, with all arrows of each path pointing toward or all pointing away from its root in the core. Paths may have any length and share a core root. Their interior and end vertices have no other incident arrows. For each core arrow a:u→v the following relations are allowed independently.

- Choose at most one nonroot stage on one inward arm at u and kill the composite from that stage to u and then along a.
- Choose at most one nonroot stage on one outward arm at v and kill the composite along a and then from v to that stage.

Impose precisely the ideal generated by these choices. A stage or an arm may serve any number of core arrows. In particular a may be subject to both choices. Denote the bound algebra by A.

**Corollary.** Démonet holds for A over ℂ. More precisely, the sign of the Tits form of the following acyclic quiver on the indicated dimension cone classifies A: strict positivity away from zero gives representation-finite type, a nonzero zero with nonnegativity gives tame representation-infinite and E-infinite type, and a negative value gives strict wildness.

Any indecomposable which meets the core is injective along every inward arm and surjective along every outward arm. In fact the restriction to one path including the root decomposes into intervals. A summand missing the root extends as a direct summand by zero on the rest of the quiver. All surviving intervals on that arm therefore reach its root. Indecomposables missing the core are among finitely many arm intervals.

Write the spaces of an inward arm as actual nested subspaces of the root space V. Replace all of them by their quotients V/U, ordered from the smallest U to the largest, as a chain of epimorphisms starting at V. For an outward arm use the kernels of its quotient maps from V, as a chain of monomorphisms ending at V. For each core arrow a replace its source by the chosen quotient when a must kill an inward stage, and its target by the chosen kernel when its image must vanish in an outward stage. Its new map between these spaces is free. Contracting the arms sends any inter-root directed path to a path in the original core, so the new quiver is acyclic.

This gives an exact equivalence from the full subcategory with the original arm ranks to the full subcategory of representations of the new quiver with the indicated monic and epic chains. Inverse maps recover each old subspace as the kernel of a quotient of V and each old quotient as the cokernel of a subspace. Each original core map is the unique composite of the new arrow with its quotient projection and kernel inclusion. Commuting squares are equivalent by the same universal properties. Kernels of epimorphisms and cokernels of monomorphisms on these chains preserve short exact sequences of such diagrams by the snake lemma. The dimension transformations are inverse integral linear maps. In algebraic families the constructions use kernels and cokernels of constant rank, hence vector bundles with local frames. They preserve orbit parameter counts.

The preceding rank theorem now gives the positive and negative cases and the fixed-vector family in the remaining case. For nonnegative norm the hereditary parameter bound gives at most one parameter of indecomposables in every dimension. A wild representation embedding would already give a two-parameter family of pairwise nonisomorphic indecomposables by using one-dimensional free-algebra modules. This excludes wildness, so the tame–wild dichotomy gives tame type. Negative norm gives a fully faithful exact free-algebra embedding into ordinary A-modules. [Kac, Theorems B–C](https://doi.org/10.1016/0021-8693(82)90105-3), [Drozd, Tame and wild matrix problems](https://doi.org/10.1007/BFb0088467).

This includes any mixture of arrow-disjoint quadratic zero paths each starting at a private source or ending at a private sink. It also allows shared arrows and arbitrarily long individual relations in the pattern just described. General relations between paths in the core, or conditions requiring an arrow to send a chosen proper subspace into another proper subspace, need further arguments.


For the separate, older proof of the qualitative Démonet implication from strong simple connectedness or a hereditary quotient, see [the scope comparison](2026-11-28-155905-a-slope-test-for-cokernels-of-several-maps-between-bricks.md#scope-of-the-arm-application). The explicit representation-type test above is the additional conclusion.
