# The derived endomorphism algebra on the boundary of a product of one-point extensions

Date: 2026-12-05T21:25:08+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are outstanding.

Let V₁,V₂ be nonzero finite left modules over finite-dimensional algebras R₁,R₂ over any field k. Adjoin one scalar source to each Rᵢ, with radical Vᵢ in its new projective. In the tensor product of the resulting algebras remove the double source. Call the remaining algebra T and let X be the radical of the projective at the removed vertex, restricted to T. This operation has a formula for the full derived endomorphism algebra, even when the input modules have unbounded projective resolutions.

Write Eᵢ=Ext*_{Rᵢ}(Vᵢ,Vᵢ), and let Ēᵢ be its graded vector space modulo the scalar identity, including any nonscalar degree-zero endomorphisms. Then RHom_T(X,X) is formal as a unital associative differential graded algebra. Its cohomology is

    k ⊕ (Ē₁ ⊗ Ē₂)[−1],

with square-zero second summand. A pair of reduced classes of degrees p,q thus gives a self-extension in degree p+q+1. The formula holds without a formality or brick assumption on either input. It gives a scalar brick X for every pair. Iterating the construction with r inputs shifts the reduced tensor product up by r−1.

## Why there is a join

Put D=R₁⊗R₂. The three vertex blocks of T carry V₁,V₂ and V₁⊗V₂. Both structure maps from the two induced source modules to the third block are the identity on V₁⊗V₂. A derived self-map consists of a map on each source and a homotopy between their restrictions to the common module. In terms of the derived endomorphism algebras Bᵢ of the two inputs, this is the homotopy pullback of

    B₁ → B₁ ⊗ B₂ ← B₂,

where the maps insert an identity. This is the cochain diagram for the topological join, obtained as the double mapping cylinder of the two projections from a product. For two circles the map [z,w,t] ↦ (√(1−t)z,√t w) identifies their join with the unit sphere S³ in ℂ². The identification used here concerns endomorphism cochains. [Hatcher, Algebraic Topology, Chapter 0, pp. 9–10](https://pi.math.cornell.edu/~hatcher/AT/ATch0.pdf)

Here is a chain model that also proves the multiplicative and formality assertions. Take bounded-above finite-type projective resolutions Lᵢ→Vᵢ and L=L₁⊗L₂. Replace the arrow bimodules R₁⊗V₂ and V₁⊗R₂ of T by R₁⊗L₂ and L₁⊗R₂. Projection back to T is a quasi-isomorphism of triangular dg algebras. Use L₁,L₂ at the sources and L tensored with the cellular chain complex of an interval at the common block. In cohomological degrees the two endpoints are in degree zero and the edge is in degree −1, with differential their difference. The incoming maps land in the two endpoints. Collapsing the interval and augmenting the resolutions gives X. This is a homotopically projective resolution over the triangular dg algebra. Its submodule on the two endpoint copies of L and the two sources is the sum of the two induced source resolutions. The quotient is L[1] induced from the common block, and the extension splits as graded modules.

A homogeneous endomorphism on the two sources extends as a graded map to the interval by prescribing its action on the endpoints and taking zero on the edge. The kernel of restriction to the sources consists of maps from the edge into the full interval. It is quasi-isomorphic to End_D(L)[−1] by collapsing the interval in the target. In the resulting long exact sequence the connecting map is

    E₁ ⊕ E₂ → E₁ ⊗ E₂,     (f,g) ↦ f⊗1 − 1⊗g.

Indeed the edge differential is the difference of the endpoint inclusions. The external-product identification of ordinary derived Hom follows by augmenting the target to V₁⊗V₂ and using finite-type projectives in each total degree. Equivalently, the endomorphisms of the thickened interval that preserve its two ends form a path object for End_D(L). Evaluation at its ends is degreewise surjective, and the constant diagonal is a quasi-isomorphism by this same difference-of-endpoints sequence with two copies of End_D(L).

The kernel on cohomology is the diagonal k and the cokernel is Ē₁⊗Ē₂. Choose cycle representatives for a homogeneous vector-space basis of the cokernel. For each representative send the edge into one fixed endpoint by that cycle with the suspension sign and send both endpoints to zero. These are cocycles and every product of two of them is literally zero. Together with the identity they define a unital quasi-isomorphism from the asserted square-zero algebra into the endomorphism algebra of the resolution. This proves formality over the given field.

## Passage to the singularity category

Suppose the maps from ordinary to singular self-morphisms of each Vᵢ are isomorphisms in all integer degrees. The same is true of X. To see this, let F(Y,Z) be the subcomplex of maps of projective resolutions that have finite support in the source degrees. Its cofiber in ordinary Hom computes singular Hom. For external products F is the tensor product of the two factor complexes, naturally in both variables. [Finite-support comparison and external products](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md)

Write Wᵢ for Vᵢ extended by zero at its source, Pᵢ for the source projective and sᵢ for its simple top. The old projective resolutions give F(Wᵢ,Wᵢ)≃0 by hypothesis, and F(Pᵢ,Wᵢ)≃0 since Wᵢ vanishes at the source. The sequence Wᵢ→Pᵢ→sᵢ therefore gives F(sᵢ,Wᵢ)≃0. Hence the natural map F(sᵢ,Pᵢ)→F(sᵢ,sᵢ) is a quasi-isomorphism. Tensor the two maps. For S=s₁⊗s₂ and P=P₁⊗P₂ it follows that F(S,P)→F(S,S) is a quasi-isomorphism. The source sequence X→P→S now gives F(S,X)≃0. Also F(P,X)≃0 because X vanishes at the double source. Applying the same sequence in the first variable gives F(X,X)≃0. The resolution of X consists of old projectives supported on T, so its finite-support comparison is identical over T and over the full product.

For the [six-vertex example](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md) each input has the reduced cohomology of a circle, one line of first-order changes of slope. The punctured mark therefore has the cohomology algebra of a three-sphere in both its ordinary and its singular self-morphisms. For another instance of the general formula, take one-dimensional-at-each-vertex points on the ordinary r-arrow and s-arrow Kronecker quivers, r,s≥2. Each has scalar endomorphisms and tangent dimension r−1 or s−1 by its hereditary projective resolution. Their boundary module has exactly (r−1)(s−1) independent cubics and zero other positive Ext. In the ordinary cubic realization, if one Hochschild class evaluates to a nonzero c in this space W, the two rows of the marked bar have entries k[u] and W·k[u], with differential d(uʲ)=j c uʲ⁻¹ and |u|=2. Over characteristic zero every degree 2j+3, j≥0, retains W/kc and the identity survives. No further differential can connect the two original base degrees zero and three. A single class removes all positive self-extensions precisely when dim W=1. For the six-vertex pair the Euler derivation supplies that nonzero characteristic value.
