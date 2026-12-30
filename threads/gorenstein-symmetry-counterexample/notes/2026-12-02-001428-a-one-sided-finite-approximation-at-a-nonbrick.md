# A one-sided finite approximation at a nonbrick

Date: 2026-12-02T00:14:28+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check pending.

Over ℚ we construct, for every m≥3, an ordinary algebra E of dimension 8m+17. Of its m simple-indexed injectives on the right, exactly m−1 have finite projective dimension, with respective values 4,5,…,m+2. All m of the corresponding injectives over the opposite algebra have infinite projective dimension. The projective summands of the generator give projective injectives. There is one additional injective on each side and it too has infinite projective dimension. Thus the construction realizes a simultaneous discrepancy at arbitrarily many matching vertices. Finite left regular dimension still fails at two specified vertices.

## The graded Frobenius base and generator

Take a directed m-cycle and three arrows x,y,z at each step. Products of two differently labelled arrows vanish, and all three equal-label products starting at the same vertex coincide. These relations kill all paths of length three. The resulting algebra R has dimension 5m and is Frobenius: pairing an idempotent with its length-two path, and each arrow with the next arrow of the same name, gives a nondegenerate Frobenius functional by summing the length-two coefficients. Use right modules with arrows acting from i to i+1. Write Pᵢ,Sᵢ for the projective cover and the simple at i.

Let B=k[t]/(t²), X=B⊕k, Y=B and define three maps X→Y by

    x(b,c)=b,     y(b,c)=tb,     z(b,c)=ct.

These give a proper R-module U with top X at vertex 0 and radical Y at 1. Its endomorphism ring is B. Indeed x forces the upper row of a top endomorphism to be the bottom map on B followed by projection, y forces that bottom map to be B-linear, and z then kills the off-diagonal lower entry and makes the action on k the residual scalar. The maps span the target and have zero joint kernel.

Take G=R⊕(⊕Sᵢ)⊕U and E=End_R(G) with ordinary composition. Since R is Frobenius, the two Hom spaces between R and U each have dimension five. Maps from and to the sum of the simples have dimensions two and three, respectively, for U. The other contributions give dim E=5m+3m+5+5+2+3+2. As in the [relative injective test](2026-12-01-233615-relative-resolutions-over-a-quantum-exterior-algebra.md#the-finite-side-test), the right injective indexed by a nonprojective summand T has second syzygy Hom_R(G,τT) up to projectives. Its later projective steps are the successive right add(G)-approximations of τT.

## A lower bound confined to one pair of vertices

Here is a test allowing arbitrary finite lists of nonsimple proper summands at other colours, and even the omission of simple summands. Grade R by path length. A nonsimple indecomposable proper module is killed by rad²R because a map from a projective nonzero on its essential socle splits. It is concentrated on one edge after choosing a top: the separated quiver has one three-arrow component per colour, and radical-only summands are ordinary simples. Normalize its top in degree zero. Fix one edge and denote its total nonsimple marked representation by V. Write H=End_K(V) in the ordinary three-arrow Kronecker category K.

For a nonsimple target Z on that edge with zero socle in degree zero, any finite proper G-resolution implies finite projective dimension of the right H-module Hom_K(V,Z). One can construct graded right approximations by taking homogeneous bases of maps from all summands, choosing only nonzero maps, and lifting projective covers. A shifted generator starting in negative degree has zero image because all generators are generated in their initial degree. At degree zero only summands starting at the chosen colour can be needed; a simple there cannot map in because the target has zero socle there. A projective or nonsimple proper generator starting in degree zero has zero socle there, so the same assertions hold for the next kernel by induction. Applying homogeneous degree-zero Hom from V to the resulting resolution is exact by the approximation property in each degree. Its terms are projective H-modules: a degree-zero map to a later starting degree vanishes, a same-degree map from V to the ambient projective is zero since its image must lie in the radical, and the remaining same-degree summands lie in add(V). A finite ordinary relative dimension ensures termination up to add(G) also for these possibly redundant graded approximations by ordinary dimension shifting and the fully faithful Hom_R(G,−). At the terminal term, an ungraded summand in add(G) splits gradedly from sums of shifts of marked generators: take a graded approximation onto it, split the underlying map and extract the degree-zero component of the section. Minimal homogeneous approximations can equally be used throughout. This proves the lower bound.

The first two Kronecker preinjectives used below are I₁ with top k³ and bottom k, the arrows being coordinate projections, and I₂ with top the trace-zero subspace of (k³)³, bottom k³ and arrows the three projections. Their dimension vectors are (3,1) and (8,3). For a marked simple at colour i, τ_R Sᵢ is I₂ at i. For the regular proper U above, τ_R U is the ordinary Kronecker translate on its own edge. For these targets the Kronecker almost-split sequences remain almost split over R. Maps from projectives lift, maps from proper modules outside the edge factor through the bottom simple if nonzero, and maps on the edge factor by the Kronecker sequence. For the top simple target all proper maps onto it originate on that edge. The sequence is still nonsplit because the embedding of the edge is full for m≥3. These descriptions also apply to the dual U over the reversed cycle. About the adjective regular: the three-arrow quadratic form on dimension (3,2) is −5, so neither real transjective family contains U. For any nonprojective indecomposable Kronecker module N, Hom_K(V,τN)=D Ext¹_K(N,V); this is AR duality, and any map from an injective to τN vanishes, since a quotient of a hereditary injective is injective and τN has no injective summand.

## Which relative resolutions terminate

Hom_K(U,I₁)=DY, the linear dual of Y. Choose the functional on B extracting the coefficient of t. It gives U→I₁ with the three top coordinates obtained by applying the functional after x,y,z. This top map is invertible, the bottom map is surjective, and the kernel is S₁. The map generates Hom_K(U,I₁) as a right B-module. All simple-source maps lift by bottom surjectivity, and the projective-source maps lift by surjectivity. Thus I₁ has relative dimension exactly one at this edge.

At a colour with no proper marked summand, a nonsimple target T with top dimension a and radical dimension b has right approximation Pᵢᵃ⊕Sᵢ₊₁ᵇ→T by its cover and the inclusion of its full radical. Its kernel is (rad Pᵢ)ᵃ: a preimage lies in the radical of the projective part and its other component is determined there. All other proper marked maps into T factor through that radical. Here rad Pᵢ is I₁ at the next colour. Starting at τSⱼ=I₂, j≠0, the number of empty-colour transitions before reaching colour zero is the positive cyclic distance l from j to 0. Relative dimension is l+1, because the surviving nonsimple at each transition is outside add(G), and the final I₁ has relative dimension one. Adding the first two projective steps gives l+3.

At colour zero,

    Hom_K(U,I₂) = ker((DY)³ → DX).

The map sends three functionals to their sum after precomposition with the respective arrows. It is surjective by their jointly injective top map. Here DY is B-free, but DX has a k-summand. Thus the kernel has infinite projective dimension over B, since B is self-injective and k is nonprojective. The same-colour lower bound proves infinity for the simple-indexed injective at zero.

For the injective at U, dualize the two-vertex Hom and arrow sequence for Ext¹_K(U,U), using the left B-action on its target. With a=dim X and b=dim Y this gives a sequence of right B-modules

    0 → D Ext¹_K(U,U) → (DY)^(3a) → (DX)^a ⊕ (DY)^b → DB → 0.

DB and DY are projective, while DX has a k-summand. Consequently the leftmost term is nonprojective and has infinite projective dimension. The lower bound proves that the injective at U also has infinite projective dimension. This failure persists after arbitrary changes of the marked modules on other edges and arbitrary changes of the marked simples, as long as U is the only nonsimple proper summand on its edge.

Over the opposite algebra the coloured construction has top X′=DY≅B and bottom Y′=DX≅B⊕k at its distinguished edge. The incoming I₁ already gives D Y′≅B⊕k as test module, so it has infinite relative dimension. Thus all simple-indexed injectives starting on other edges encounter an infinite relative resolution. At the distinguished edge the I₂ test has a surjection (B⊕k)³→B; its kernel has three stable simple summands. For U′, projectivity of D Ext¹ would imply a stable isomorphism k⁶≅k³ from the displayed sequence with (a,b)=(2,3), since DB is projective. This is impossible. Every reflected simple-indexed injective and the injective indexed by U′ therefore has infinite projective dimension. The remaining m projective-indexed injectives on either side are projective.

## A restriction on a replacement coefficient

On a marked edge in the same setup let V now be any sum of regular Kronecker modules, with X,Y its top and bottom and H=End_K(V). Suppose the top simple is also marked. Finite left regular dimension forces both the cokernel of X→Y³ and the left H-module Ext¹_K(V,V) to have finite injective dimension: their duals occur as the degree-zero tests at I₂ and τV above. The following stronger restriction concerns the actual H-action on the bottom.

There is an injection H→End_k(Y), since a representation endomorphism zero on the bottom vanishes on the top by the joint kernel condition. Its quotient has finite injective dimension over H. Indeed in the Kronecker cochain complex

    H → Hom_k(X,X) ⊕ Hom_k(Y,Y) → Hom_k(X,Y)³

the X-emitting summand maps by postcomposition with the jointly injective arrow map X→Y³. Its cokernel Hom_k(X,coker(X→Y³)) has finite injective dimension. Quotienting by this summand and its image leaves the sequence

    0 → H → End_k(Y) → Hom_k(X,coker(X→Y³)) → Ext¹_K(V,V) → 0.

The asserted finiteness follows. This reasoning works verbatim with d arrows and Yᵈ.

If H has finite left regular injective dimension this forces both X and Y to have finite left injective dimension. If H is Iwanaga–Gorenstein they also have finite projective dimension. If instead Y has infinite injective dimension, it must be a faithful brick as a left H-module. For the brick assertion pass to Dᵇ(H-mod)/Kᵇ(H-inj), where Y is nonzero. The action inclusion H→Y⊗DY is an isomorphism there. For any endomorphism h of the H-module Y, postcomposition and precomposition by h agree on the image of H, so they agree on Y⊗DY in the quotient. In a basis of the vector-space factor DY, this says that the diagonal action by h on copies of Y equals the scalar matrix of the dual of h on that factor. Off-diagonal entries must vanish and diagonal entries must agree, since the identity of Y survives. Hence h is a scalar on the underlying vector space. In particular a local split H has no such nonsimple Y: the composition of a simple quotient with a simple subobject gives a nonzero nonscalar endomorphism. The explicit dual-number construction demonstrates the failure at the regular injective even though its incoming test terminates on just one side.
