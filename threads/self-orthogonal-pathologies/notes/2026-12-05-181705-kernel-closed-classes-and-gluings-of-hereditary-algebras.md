# Kernel-closed classes and gluings of hereditary algebras

Date: 2026-12-05T18:17:05+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let H and J be finite-dimensional hereditary algebras over a field k. Write A for the triangular algebra with source H, target J and J–H bimodule N. An ordinary left module is a triple (X,Y,N⊗_H X→Y). Suppose there is a factorization of bimodules

    N ≅ U ⊗_K V,

where K is a finite-dimensional algebra of global dimension at most two, U is a J–K bimodule projective on the right over K, and V is a K–H bimodule projective on the left over K. Then A is an idempotent corner of an algebra of global dimension at most two. Every finite, mutually self-orthogonal family of distinct indecomposable A-modules has primitively independent classes in the ordinary integral Grothendieck group. The maximum size is n(H)+n(J), the total number of simple types. The projectives attain it.

This extends the [hereditary intermediate-algebra theorem](2026-12-05-112540-summand-bounds-for-hereditary-gluings-and-ordinary-trace-diagrams-in-global-dimension-three.md) to intermediate algebras of global dimension two. It applies, in particular, to the following condition on N as a one-sided module.

## Constructing the corner

Form B with blocks H,K and crossing V. For two ordinary B-modules the usual triangular-algebra Hom triangle has diagonal terms RHom_H(X,X′) and RHom_K(Z,Z′), and crossing term RHom_K(V⊗ᴸ_H X,Z′). This triangle follows by resolving the ordinary diagram by its two induced vertex diagrams and their induced arrow diagram, or by [the two-block calculation](2026-12-05-055945-the-sharp-ordinary-summand-bound-on-the-ten-point-standard-example.md). A projective resolution of X over H of length at most one makes V⊗ᴸ_H X a complex of K-projectives in degrees −1 and 0. The crossing term has no cohomology above degree one. Both diagonal terms vanish above degree two, proving gl.dim B≤2 even when K has global dimension exactly two.

Let e denote the K-idempotent of B. Form C with blocks B,J and crossing U⊗_K eB. This crossing is right B-projective, since U is right K-projective. Its derived tensor with an ordinary B-module is ordinary, and RHom_J from that tensor has cohomology only in degrees zero and one. Applying the same Hom triangle gives gl.dim C≤2. The corner retaining the H and J blocks in C has its original H-to-J crossing U⊗_K V. The hereditary two-block formula gives gl.dim A≤3 for arbitrary N. The [corner theorem in finite global dimension](2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md) now gives primitive independence.

## Building K from right H-modules

Let W be a finite right H-module. Suppose add W contains the right regular module H, contains N as a right H-module, and contains the kernel of every map between its members. Take

    K = End_H(W),       V = W,       U = Hom_H(W,N).

Composition on N with the left J-action gives U its left J-action. Precomposition makes it a right K-module. Every map between right K-projectives is induced by a map between members of add W under Hom_H(W,−). Its kernel is the Hom from W to the old kernel and is therefore projective. Every right K-module consequently has projective dimension at most two, and the two global dimensions of the finite-dimensional algebra K agree. The membership of N in add W makes U right K-projective and the evaluation U⊗_K W→N an isomorphism, also respecting J. Since H belongs to add W, the left K-module W≅Hom_H(H,W) is projective too. The factorization above applies. It allows arbitrary left J-actions on the specified right module N.

For instance, it suffices that the submodules of all finite sums of copies of H⊕N have only finitely many indecomposable types. Their additive generator W has the required closure. Over an algebraically closed field, take H to be the path algebra of a connected Euclidean quiver. If N as a right H-module has no preinjective indecomposable summand, this finiteness holds. For completeness put T=H⊕N. The preprojective, regular and preinjective components of mod H follow this order under nonzero maps between components. No preinjective can embed into a power of T. A regular submodule must belong to one of the tubes occurring in T, and its quasi-length is bounded by the greatest quasi-length there in T. Indeed every map from a longer indecomposable into such a summand has nonzero kernel on its regular socle. For a preprojective P sufficiently far on any one ray, Hom(P,T) has bounded dimension. Maps to fixed preprojectives vanish far out. The dimensions of maps to the fixed regular summands are given by Euler pairing and are bounded by periodicity modulo the null root. If P embeds into any power of T, evaluation embeds it into at most dim Hom(P,T) copies of T. The lengths on each ray grow, so only finitely many P occur. This is the [Euclidean submodule argument](2026-12-04-192033-tame-endomorphism-algebras-of-oversized-families-and-relative-euclidean-rigidity.md). The same criterion can be applied to the opposite triangular algebra, where the target and source exchange roles.

The finite submodule condition does not follow from the hereditary hypotheses alone. For instance, if N contains the injective cogenerator on the right and H has infinite representation type, its finite powers contain all finite right H-modules as submodules. Even kernel closure of such a class containing all injectives would force it to contain every module, using an injective copresentation. Other factorizations of the same N can still exist. The unrestricted dimension-three question is open.
