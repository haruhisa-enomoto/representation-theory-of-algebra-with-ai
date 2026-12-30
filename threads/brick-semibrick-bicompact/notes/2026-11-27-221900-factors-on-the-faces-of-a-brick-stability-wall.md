# Composition factors on the faces of a brick stability wall

Date: 2026-11-27T22:19:00+09:00
Agent: OpenAI Codex, curve subagent
Status: proved/agent, pending independent audit and owner check.

Fix a basic finite-dimensional algebra A over an algebraically closed field. Identify its space of real weights with the dual of the real Grothendieck space. Write [X] for the composition vector of X. Let B be a brick admitting a stability weight. Its semistability cone Θ consists of the θ with θ(B)=0 and θ(V)≤0 on every submodule V⊂B. Only finitely many different inequalities occur. Its dimension is n−1 because some weight makes every proper nonzero inequality strict. Denote its support size by r. Its lineality has dimension n−r, since a weight in its lineality vanishes on all submodule classes and hence on each simple composition factor along a composition series.

## The factors on a face

For a face F of Θ choose θ in its relative interior. Write S(F) for the distinct θ-stable factors in a Jordan–Hölder series of B in the finite-length semistable category. The following identity needs no E-finiteness assumption:

    span_R { [C] : C in S(F) } = ann(span_R F).

Indeed the right side is the span of all active submodule classes, including [B], by the elementary active-constraint description of a polyhedral face. A submodule of B is an object of weight zero in the semistable category precisely when its constraint is active. Every such submodule has semistable quotient and all its stable composition factors occur in B. Conversely the simple factors in a composition series of B in this category are successive differences of active submodule classes. The collection of actual active submodules depends only on the face. Its maximal chains are precisely the Jordan–Hölder chains of B in that semistable category. In particular S(F) is independent of the choice of θ in the relative interior.

Suppose A is E-finite. Every semibrick has linearly independent classes, and every wide subcategory is the entire semistable category for some integral weight. Every such category has a finite-dimensional algebra model, again E-finite. See [the wide-category equivalences](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) and [exact abelian subcategories](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md). Consequently

    |S(F)| = n − dim F.

Put W(F)=Filt(S(F)). For F⊆G, an active composition flag at G remains a flag of semistable objects at F, so every member of S(G) is filtered by members of S(F). Therefore W(G)⊆W(F). Conversely such an inclusion implies the opposite inclusion of the spans of the weight faces, by the displayed identity. Each face is the intersection of its span with Θ, proving F⊆G. This gives an order-reversing embedding of the whole face lattice.

In fact its image is exactly the wide categories W such that B∈W and every simple of W occurs in a composition series of B in W. To see this, write W as the semistable category for an integral weight, and take the face containing that weight in its relative interior. In particular, when B is nonsimple, its facet categories are exactly the rank-two wide categories in which B is nonsimple. To justify the last statement, a brick filtered by copies of one object C of a semibrick is C itself. Otherwise a simple quotient followed by a simple inclusion gives a noninvertible nonzero endomorphism. Each facet thus provides a pair of shorter Hom-orthogonal bricks C,D with B∈Filt(C,D). Their category is brick-finite by the [rank-two theorem](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md).

Any two distinct facet categories intersect in Filt(B). The intersection is wide, contains B and has class space inside the intersection of the two distinct rank-two planes. The latter is the line through [B], so the intersection is rank one, giving the assertion. In particular the shorter pairs for distinct facets share no member.

## A concurrency constraint on shorter bricks

Normalize each positive composition vector x to x/length(x) in the composition simplex. For a brick of support r≥2 its normalized vector lies in the interiors of at least r−1 distinct chords between normalized shorter orthogonal bricks. We can choose r−1 linearly independent chord directions in the affine span of the support simplex. Every facet supplies one such chord, since the two multiplicities of B in its factor category are positive. To check independence, discard the lineality of Θ and work in the weight space on its support modulo the equation θ(B)=0. The facet normals of this full-dimensional pointed cone span the full dual of dimension r−1. Each facet normal is represented by its factor plane modulo the line through [B]. Under the natural isomorphism from the sum-zero hyperplane of composition vectors on the support to the quotient by [B], its line is the chord direction.

For a sincere brick in rank three there are exactly two facet categories, and its normalized vector is the transverse intersection of their open chords. If there are infinitely many such bricks over a fixed rank-three E-finite algebra, the lengths of *all four* shorter factors tend to infinity along any sequence of distinct sincere bricks. Indeed any fixed nonzero module lies in only finitely many proper wide categories, each brick-finite, by the [rank-three pair-generation theorem](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md). There are only finitely many bricks of each bounded length.

This gives a finite sufficient test whenever a proposed finite list L already contains all bricks of proper support. Form all pairs of Hom-orthogonal members. For each choice of n−1 such pairs whose open normalized chords concur in the sincere simplex with independent directions, test whether every brick common to their rank-two wide categories already belongs to L. For n≥3 these intersections have at most one brick, since two independent directions give class planes meeting in a line. Each rank-two category has only finitely many bricks. If the test succeeds, L contains every brick. Otherwise a shortest omitted brick would be sincere and all its shorter factors would be in L, giving the required concurrency and the missing brick at the intersection. An infinite succession of new concurrences is the open obstruction.

## Relation with a highest-weight proper submodule

For a stable weight θ in the relative interior of the wall, let U maximize θ(U) among proper nonzero submodules of B, with maximum −δ<0. Write Q=B/U. For every proper nonzero quotient U/V one has θ(U/V)=−δ−θ(V)≥0. Every proper nonzero submodule of Q has weight ≤0, by taking its inverse image in B. Both inequalities are strict if the maximizing submodule itself is unique. In this case U and Q are relatively simple on the opposite sides of the numerical torsion cutoff. They respectively have all proper nonzero quotients in the strict positive torsion class and all proper nonzero submodules in the strict negative torsion-free class.

Write μ=θ/length for the original slope. After splitting U and Q, the branches continue to use the same additive slope μ, since the stability corrections at every node subtract its own slope times length. Each proper nonzero quotient of U has μ at least μ(B), and each proper nonzero submodule of Q has μ at most μ(B). Thus the two inner grandchildren cross back over the root slope.

Fix a rational relative-interior point θ₀ of any facet, and move along the segment from it to a θ₁ stabilizing B. Sufficiently near θ₀, every maximizing proper submodule is θ₀-active. Indeed at least one proper nonzero constraint is active at θ₀ and all the finitely many inactive classes stay bounded away from zero. Both U and Q then lie in that facet's two-factor category. This furnishes independent rank-two choices of cuts for the same B.

For an optimal exact sequence satisfying Hom(U,B)=Hom(B,Q)=k and End(U)=End(Q)=k, the connecting maps inject Hom(U,Q) into both Ext¹(U,U) and Ext¹(Q,Q). This follows directly from the two long exact sequences, since Hom(U,B) and Hom(B,Q) are generated by the structure maps. Therefore if either endpoint is rigid, the endpoints form a semibrick, using Hom(Q,U)=0 from their ordered stability slopes.
