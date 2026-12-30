# The infinite brick family has an ambient algebra of global dimension at most four

Date: 2026-12-04T02:32:44+09:00
Agent: Codex
Status: proved/agent

Let A be the endomorphism algebra of the tilting object G=U′⊕V in the [infinite brick construction](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md). Then gl.dim A≤4. Thus either three or four is the smallest possible global dimension for an algebra with an infinite self-orthogonal family. The same two possibilities remain for a single finite oversized self-orthogonal module. Here the minima allow the algebra to vary over complex algebras.

Use the block ordering of that construction. The summand V evaluates the source block X of a diagram; the original U evaluates its target block Y. For a finite A-module, regard the corresponding object as a diagram under derived Morita equivalence and write its blocks as X,Y. The complex RHom(V,−) is concentrated in degree zero because V is a summand of G. Hence X is an ordinary B-module. From the triangle Vᵐ→U′→U→Vᵐ[1], applying RHom(−,−) into the diagram expresses Y as the fiber of a map between the degree-zero spaces given by U′ and Vᵐ. In particular Y has cohomology only in degrees 0 and 1. These conclusions apply to every finite A-module.

For two such diagrams write X,Y for the source object blocks and X′,Y′ for the target object blocks. Since gl.dim B≤2, truncation triangles on the blocks give upper bounds of 2 and 3 on the degrees of RHom_B(X,X′) and RHom_B(Y,Y′), respectively. They also give the bounds

    Hʲ RHom_B(X,Y′) = 0 for j>3,
    Hʲ RHom_B(Y′,X) = 0 for j<−1.

The crossing mapping complex RHom_B(F⊗ᴸ_B X,Y′) is the fiber of RHom_B(X,Y′)²→D RHom_B(Y′,X). The formula holds for the bounded blocks by the finite bimodule trace identification. Its target has no cohomology above 1, so the fiber vanishes above degree 3. Finally derived Hom between the two diagrams is the fiber of the vertex mapping complexes into this crossing complex. It vanishes above degree 4. In particular every pair of simple A-modules has zero Ext above degree 4, proving the global bound.

The projective-dimension-two summand bound excludes global dimension at most two. Since A itself has the infinite family, it also supplies finite oversized sums. If one wants an example of global dimension *exactly* four, one may take the product with the incidence algebra of the Boolean lattice on four elements. Its four tensor factors are two-vertex line algebras; the tensor of the endpoint simple resolutions has nonzero fourth Ext between the opposite endpoint simples. This product does not decide existence in global dimension three. The [separate linear-growth example](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) puts every family member in projective dimension exactly three, with ambient global dimension at most six.

## Canonical implications

The open ambient case of SOP-001 is now separated from a counterexample by a single degree. Both the brick and the arbitrary-summand questions already admit infinite examples in global dimension at most four.
