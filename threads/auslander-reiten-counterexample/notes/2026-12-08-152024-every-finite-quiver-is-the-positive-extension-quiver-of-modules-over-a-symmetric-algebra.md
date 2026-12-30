# Every finite quiver occurs as the positive extension quiver of modules over a symmetric algebra

Date: 2026-12-08T15:20:24+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent over every field, without independent or owner review.

Let G be any finite quiver, with v vertices and e arrows. Oriented cycles, parallel arrows and loops are allowed. One finite-dimensional symmetric algebra E admits a functor from the finite-dimensional representations of G to its stable category, written U↦W_U. Every nonzero U has a nonprojective stable image, indecomposables remain indecomposable, and different isomorphism classes have different images. For all pairs U,V one has

    Ext¹_E(W_U,W_V) = Ext¹_{kG}(U,V),       Ext^j_E(W_U,W_V)=0 for j≥2.

The maps here are natural, and are induced in degree one by sending ordinary short exact sequences to stable triangles. Isomorphism and decomposability refer to the ordinary representatives with projective summands removed. The original Hom space embeds with a natural retraction, and the complement in stable degree zero is the square-zero bimodule D_k Hom_{kG}(V,U) ⊕ Ext¹_{kG}(U,V). For G without loops its vertex simples therefore become nonprojective self-orthogonal modules. The number of arrows in each ordered direction is precisely the dimension of their first extension group and there are no higher positive groups. Adding all projectives to any compatible subfamily preserves all its positive vanishings. This is an ordinary symmetric realization of every possible finite directed pattern of first extensions among scalar-labelled counterexamples.

The dimension of E is 2(3v+e)dim A, where A is any normalized ordinary scalar ARC counterexample over k. One may use the field-independent integral A. The underlying algebra E then arises from one finite free integral order for fixed G. No coefficient extension is required for its vertex marks.

## An acyclic bipartite quiver retains all extensions

For each vertex i of G use two vertices i₀,i₁ in a new quiver, with an arrow d_i:i₀→i₁. For each original arrow a:i→j put an arrow i₀→j₁. The new quiver has 2v vertices, v+e arrows, and no path of length two. Its path algebra D is hereditary of dimension 3v+e. Send U to the representation L_U with the vector space U_i at both i₀ and i₁, identity on each d_i and the given matrices on the other arrows. Choose finite right modules with the convention that paths multiply in traversal order.

Morphisms of these diagrams are exactly morphisms of representations of G. The essential image consists of diagrams with each d_i invertible, since its inverse identifies the two vector spaces. This condition is closed under extensions by the short five lemma on every arrow, and kernels and cokernels of maps between such objects again have invertible d_i. Hence the embedding is exact, fully faithful and induces isomorphisms on Ext¹, including equivalence of representatives of extensions. Both categories are hereditary. For kG even when G has cycles one has the usual length-one projective resolution of any representation, by subtracting paths beginning in a fixed first arrow. Equivalently the finite-dimensional representation category has the same vanishing of higher Yoneda products: an extension of finite-dimensional representations has finite-dimensional middle term; the usual hereditary two-extension factorization can be made using pushouts of its finite end terms. Only the hereditary finite algebra D and the explicit Ext¹ comparison are needed for the assertion about E.

Apply the [symmetric transfer for perfect complexes](2026-12-08-144924-quiver-representations-and-tilting-complexes-as-modules-over-one-symmetric-algebra.md) to D and E=T(A⊗D). Every L_U is perfect over D. The formula for positive maps becomes exactly the displayed Ext¹ comparison since D is hereditary, and the formula for stable degree zero gives the remaining statements. At vertex i the original simple is sent over D to the two-dimensional representation of d_i with its identity map. It has the elementary presentation

    0 → ⊕_(a:i→j in G) P_(j₁) → P_(i₀) → L_i → 0.

Its two projective terms yield explicit finite E-modules via the projectives of T(D); the cokernel of (f,inclusion into an injective) realizes the stable cone in ordinary E-modules. The perfect complexes and maps for these vertex simples are defined over ℤ. Removing projective summands can be performed separately in each fibre.

## Which sums are counterexamples

For a loopless G the stable endomorphism ring of the individual W_i is k[δ]/δ². For their direct sum the stable degree-zero endomorphism algebra has one vertex per W_i, one square-zero loop per vertex, and one radical arrow for each arrow of G, with the corresponding Hom convention. All products of two radical arrows are zero. Indeed the original Hom category on vertex simples is diagonal and its entire complement is the square-zero ideal of the transfer theorem. On the other hand the positive extension between two different summands is directed exactly as prescribed. Thus a sum of distinct W_i is self-orthogonal if and only if its vertex set contains no edge of the underlying unoriented graph. Each nonempty such sum, and each individual summand, satisfies the ordinary ARC vanishing and is nonprojective.

As a result, for any finite flag simplicial complex K there are nonprojective self-orthogonal modules over a single symmetric algebra whose self-orthogonal subsets are exactly the faces of K. Orient the nonedges of its graph in any way and apply the theorem to this G. Direction only chooses in which ordered Ext¹ the incompatibility is detected. More generally each fixed representation category of a cyclic quiver or of a free associative algebra on finitely many loops is obtained, on all of its finite modules and extension classes, by the same finite bipartite construction.
