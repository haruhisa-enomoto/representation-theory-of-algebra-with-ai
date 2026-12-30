# A finite chain of multiplication tables preserves truncated extensions

Date: 2026-12-05T13:45:19+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let B be any nonzero finite-dimensional unital k-algebra. For each m≥2, form an algebra Aₘ(B) on m+1 ordered vertices 0,…,m. For i<j, the space of arrows **including composites** from i to j is a copy of B. Composing b on i→j with c on j→l gives cb on i→l. At each vertex the endomorphisms are just k. Thus Aₘ(B) is the algebra of triangular (m+1)-by-(m+1) matrices with scalar diagonals and B in every strict triangular entry. Choose the lower triangular convention for covariant left modules. Taking opposites gives the right-module statement. The dimension is (m+1)+binom(m+1,2)dim B.

On a finite left B-module X, the functor F puts X at every vertex and lets each entry b act by its given action on X. This exact functor has the following properties.

* It is fully faithful. Its image consists exactly of the diagrams in which each arrow labelled 1 between consecutive vertices is an isomorphism.
* For p<m it identifies Extᵖ_B(X,Y) with Extᵖ_A(FX,FY) by the natural map on Yoneda extensions.
* Its image is closed under extensions, kernels, cokernels and summands. A full extension- and summand-closed exact subcategory of finite B-modules retains its exact structure and relative projective and injective objects under F.
* On finite modules F has a left and a right adjoint. A full additive subcategory admits left or right approximations in mod B exactly when its image admits the corresponding approximations in mod A.
* The global dimension of A is exactly m whenever dim B>1. Every nonzero FX then has ordinary projective dimension m.

Thus **three scalar vertices and the multiplication table of B suffice** to transfer F17, F18 and F19b to global dimension two. For instance choose the rational 50-simple algebra in the [interval construction](2026-12-05-130439-syzygy-intervals-and-unequal-counts-of-relative-injectives-and-projectives.md). The exact subcategories with counts (50,51) and (50,ℵ₀) have these same counts inside A₂(B) over ℚ and ℂ. For two-sided first-extension approximations, use the tensor square of the tubular canonical algebra in the [continued-fraction example](2026-12-05-130439-continued-fraction-approximations-on-a-product-of-tubular-weighted-lines.md). The Kronecker squaring family passes the same way if one wants exactly one side. Earlier [finite-dimensional encoding](2026-12-05-115317-a-three-simple-algebra-of-dimension-22-for-relative-counts-and-two-sided-approximations.md) keeps the algebra dimension small. The construction here is canonical for B and explains the finite-global-dimension phenomenon by the length of a chain.

## The role of the arrows labelled one

In a diagram with invertible consecutive 1's, identify the consecutive spaces by those maps. Composing b with a unit on either side now identifies the operators labelled b on every adjacent step. Composing b then c agrees with the action of cb, and 1 acts as the identity. This recovers a left B-module and describes all maps. In a short exact sequence of diagrams, if the two outer terms have invertible 1's then so does the middle term by the short five lemma. The restrictions to kernels and cokernels of morphisms between such diagrams also have invertible 1's. Direct summands inherit this property. In particular F induces an equivalence of exact categories onto its image, with inherited short exact sequences.

Write U=F(B), a left A- and right B-bimodule. Its underlying right B-module is free of finite rank m+1. We have F(X)=U⊗_B X. Its right adjoint is Hom_A(U,−). Its left adjoint is Hom_{Bᵒᵖ}(U,B)⊗_A−, by finite projective duality on the right B-side. All three functors take finite modules to finite modules. Factor an arbitrary map from a finite tester into the image family via its adjoint map out of the left adjoint of the tester. A left approximation there gives a left approximation of the original tester by the unit of the adjunction. The right version uses the right adjoint and counit. Full faithfulness gives the converse by evaluating at FX.

## The projective resolution moves to the right one level at a time

Let K₀X=X, and recursively put

    Kⱼ₊₁X = ker(B⊗ₖ KⱼX → KⱼX),

where b⊗v maps to bv. Give B⊗ₖ KⱼX its left regular action in the first coordinate. Write Pⱼ for the A-projective represented by level j. A diagram which is zero before j and is constantly the B-module KⱼX from j onwards is covered by Pⱼ⊗ₖ KⱼX. At level j this is the identity. At each later level it is the action map B⊗ₖ KⱼX→KⱼX. Its kernel is exactly the next constant diagram, beginning at j+1 with Kⱼ₊₁X. At j=m the map is an isomorphism. Consequently FX has the projective resolution with terms Pⱼ⊗ₖ KⱼX, j=0,…,m. The differentials between projectives at distinct levels lie in the radical. Since dim KⱼX=(dim B−1)ʲdim X, the last term is nonzero if dim B>1 and X≠0. The resolution is minimal. Every A-module has projective dimension at most m, by resolving in increasing order of the first nonzero level. This proves the global dimension assertion.

On applying Hom_A(−,FY), the cochain in degree j is Homₖ(KⱼX,Y). Its differential sends φ to the restriction to Kⱼ₊₁X of the B-linear extension b⊗v↦bφ(v). These are precisely the cochain groups and differentials obtained by applying Hom_B(−,Y) to the ordinary free B-resolution with terms B⊗ₖ KⱼX. The former cochains stop in degree m. This identifies the two cohomologies in degrees p<m. To see that the identification is the map induced by F on extensions, apply F to the free B-resolution and compare with the A-projective resolution. The comparison in degree j sends the generators KⱼX at vertex j to 1⊗KⱼX there, and extends A-linearly. At later vertices the map is the identity on B⊗KⱼX, and the natural kernel inclusions give commutativity with every differential. On Hom this is the stated identification by restriction to the generators.

In degree m there is a functorial short exact sequence

    0 → Extᵐ_B(X,Y) → Extᵐ_A(FX,FY)
      → Homₖ(KₘX,Y)/Hom_B(KₘX,Y) → 0.

The last quotient measures removing the next differential from the B-cochains. Its kernel on Homₖ(KₘX,Y) before truncation is precisely the B-module maps. This makes the effect of the finite ambient global dimension explicit.

For a small example take B=k[ε]/(ε²), m=2, X=k=B/(ε). The spaces KⱼX are all isomorphic to k and all the differentials on Hom_B(−,k) vanish. In the full subcategory of diagrams with the unit arrows invertible, the self-extension groups are k in **every** degree. In the ambient algebra the self-extension groups are k in degrees zero, one and two, and zero from degree three on. These are exactly the same three-vertex diagrams and short exact sequences on the image. Higher Yoneda extensions in the ambient category may use objects outside the image. This concrete discrepancy is what allows complicated relative homological behavior inside an algebra of global dimension two.

For B=k×k, the step X↦ker(B⊗ₖ X→X) interchanges its two one-dimensional simple modules. Thus at even m their images have zero positive self-Ext and one mixed Ext in degree m in each direction. At odd m only the equal pairs have one k in degree m, with all other positive extensions zero. This is the four-cell orientation calculation at m=3 in multiplication-table form.
