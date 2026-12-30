# Self-orthogonality for split self-injective algebras of radical cube zero

Date: 2026-12-04T03:07:05+09:00
Agent: Codex
Status: proved/agent for the bound 2s+1. The qualitative self-injective case follows already from Zhang–Zhou.

Let A be a split finite-dimensional algebra with radical J satisfying J³=0, and let s be its number of simple modules. Suppose Extᵖ_A(M,A)=0 for every p>0. If Extᑫ_A(M,M)=0 for 1≤q≤2s+1, then M is projective. In particular every all-degree self-orthogonal module over a split self-injective algebra with radical cube zero is projective, so the maximum summand count there equals s.

Zhang and Zhou prove the same projectivity test through degree 3s+1 and state the self-injective consequence. Their proof transfers a syzygy sequence to the hereditary separated quiver and applies its Euler form. They discard the members that become projective over A/J². One can keep those members by using factorization through A-projectives before passing to the separated quiver. We give the argument with right modules, applying their conventions to the opposite algebra. [Zhang–Zhou, *The Auslander–Reiten Conjecture for Algebras with Radical Cube Zero*, arXiv:2609.08679v1, local ARCfor-radical-cube-zero-algebras.tex, lines 141–155, 551–619 and 713–716](https://arxiv.org/abs/2609.08679v1)

Pass to a split basic algebra and take a minimal projective resolution. If M has finite positive projective dimension d, then Extᵈ_A(M,A) is nonzero. Indeed a split embedding of an indecomposable summand of the final projective into A, extended by zero on its complement, cannot extend over the preceding radical differential. Thus a nonprojective M under our hypotheses has infinite projective dimension. For every i from 1 to 2s+1 choose one nonprojective indecomposable summand Uᵢ of ΩⁱM. Each lies in the radical of the preceding projective and is annihilated by J².

For i≥j in this range, dimension shifting gives

    Ext¹_A(ΩⁱM,ΩʲM) ≅ Ext^(1+i−j)_A(M,M) = 0.

The shifts in the second argument use Extᵖ_A(M,P)=0 for projective P and p>0. For i>j one likewise has Extⁱ_A(M,ΩʲM) ≅ Ext^(i−j)_A(M,M)=0. Hence every map ΩⁱM→ΩʲM extends along the inclusion into the preceding projective: this is the description of Extⁱ as the cokernel on maps out of ΩⁱM. Extending a map Uᵢ→Uⱼ by zero on the complement and projecting back to Uⱼ shows that every such map factors through an A-projective. Every map from Uᵢ to an indecomposable A-projective has image in its radical. Otherwise it surjects onto the simple top and therefore onto the projective itself, contrary to indecomposability and nonprojectivity of Uᵢ. It follows that every map Uᵢ→Uⱼ, for i>j, has image in UⱼJ.

Use a top and a radical copy of each vertex and, for every arrow of A, an arrow from its top source to its radical target. A module U annihilated by J² gives a representation F(U) of this separated quiver on U/UJ and UJ, with the maps induced by multiplication. After vertexwise linear splittings, a morphism of separated representations lifts to an A-map respecting both layers. If the top map is zero, the radical map is zero because the arrow images span the radical. Thus the preceding paragraph gives Hom(F(Uᵢ),F(Uⱼ))=0 for i>j. This uses nonprojectivity over A alone and includes the case where Uᵢ is projective over A/J².

Every extension of separated representations here yields an A-extension by placing the two layers in degrees zero and one, with all products of two radical arrows acting by zero. An A-linear splitting gives a separated splitting by taking its degree-zero part. Hence Ext¹(F(Uᵢ),F(Uⱼ))=0 for i≥j, by the preceding dimension shifts and passage to summands. The separated quiver is hereditary and has 2s vertices. On the 2s+1 dimension vectors of the F(Uᵢ) its Euler matrix is triangular with strictly positive diagonal, since the entries below the diagonal vanish and each identity contributes on the diagonal. This contradicts its rank bound 2s. It proves the assertion.

## Canonical implications

In SOP-005 neither an oversized nor an infinite self-orthogonal family can occur over a split self-injective radical-cube-zero algebra. The problem for arbitrary algebras of radical cube zero, including finite global dimension, remains open.
