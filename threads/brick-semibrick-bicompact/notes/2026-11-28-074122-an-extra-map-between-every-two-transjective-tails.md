# An extra map between every two transjective tails

Date: 2026-11-28T07:41:22+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed. Let A be the algebra of one arrow 1→2 and a loop x at 2 with x⁴=0. It is E-infinite and admits a full finite additive copy of the two-arrow Kronecker preprojectives. Nevertheless **every** exact k-linear functor G:mod K₂→mod A nonzero on both simples satisfies

    dim Hom_A(GPₙ,GIₘ) ≥ n+m+1       for every n,m≥1.

Here Pₙ has Kronecker vector (n,n+1) and Iₘ has vector (m+1,m). The inequality is sharp at all pairs simultaneously. For an explicit functor the one extra dimension at every pair comes from the same square-zero endomorphism of one exceptional regular fibre.

## What fullness on one ordinary Hom space implies

For any faithful exact functor G between finite module categories, surjectivity on Hom(X,Y) implies fullness on Hom(U,V) whenever U is a quotient of a finite sum of X and V embeds in a finite sum of Y. Given h:GU→GV, compose with the epimorphism from copies of GX and the monomorphism to copies of GY. Lift the composite blockwise using fullness. It kills the kernel of the original epimorphism and has zero composite with the cokernel of the original monomorphism, by faithfulness and exactness. It therefore descends uniquely to the required map U→V. An exact functor nonzero on every simple is faithful, by applying it to the image of any nonzero map.

For n,m≥1, fullness on Hom(Pₙ,Iₘ) consequently implies fullness on the entire additive subcategory formed by all regular modules, the Pⱼ with j≥n and the Iⱼ with j≥m. Indeed multiplication of binary forms makes Pⱼ for j≥n a quotient of a sum of Pₙ, since the products of degrees j−n and n−1, respectively n, span the two vertex spaces. At a finite regular parameter a regular module has arrows (1,T). Maps from Pₙ defined by an arbitrary starting vector and its successive powers under T generate both vertex spaces. Interchange the arrows at infinity. A regular Jordan block with sufficiently long nilpotent shift contains any given Pᵣ by embedding consecutive monomials at both vertices. Its dual gives a regular module surjecting onto Iᵣ. This proves generation for the whole list. Finite duality and interchange of vertices give cogeneration by Iₘ. In particular a single Pₙ surjects onto each rank-one regular Rₛ and each Rₛ embeds in a single Iₘ. The familiar Hom(Pₙ,Iₘ) has dimension n+m by the binary-form calculation. [Transjective Hom spaces](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md#the-remaining-hom-spaces).

Fullness on one such pair therefore produces a family of pairwise Hom-orthogonal bricks parametrized by **all** of the projective line. Their dimension vector is constant by exactness. They form an algebraic family: write Rₛ as the image of the corresponding pencil P₁→I₁. Applying G gives exactly the images of a linear pencil GP₁→GI₁ of constant vertex ranks, hence vector subbundles of the constant target bundle. [The ordinary pencil of a Kronecker functor](2026-11-28-073732-kronecker-functors-as-images-of-two-ordinary-maps.md).

## The length-four algebra has no such family

Put R=k[x]/(x⁴). The [classification of nonsingleton semibricks](2026-11-28-022106-four-kronecker-bricks-without-a-fully-faithful-additive-image.md) shows that the only possibility for an infinite semibrick of one dimension vector is a subfamily of

    T_λ = (span(1,x+λx³) ⊂ R),       λ∈k.

The other member of their maximal semibrick has a different vector. The T_λ are pairwise Hom-orthogonal. In any algebraic family whose fibres are all of type T_λ, the isomorphism parameter is a regular scalar function. To verify this locally, choose a section of the source plane whose image generates the target as an R-module. It exists locally at each point by the generator condition. Use it as generator to identify the target with R and its image with 1. Choose a second section and subtract its constant term, then divide by its nonzero x-coefficient, shrinking the neighborhood. The resulting section is z=x+p x²+q x³ with regular coefficients. The parameter is q−p², since changing the generator from 1 to 1+pz gives the normal form with second element z/(1+pz)=x+(q−p²)x³. On overlaps these functions agree by uniqueness of the parameter. A regular function on the projective line is constant. Hence the family forced by fullness cannot exist. The faithful comparison on Hom(Pₙ,Iₘ) must miss at least one dimension at every pair.

The broader [projective-family obstruction](2026-11-28-022747-the-full-regular-category-and-the-projective-kronecker-pencil.md) already gives constancy for projective integral families of bricks over this algebra. The Hom-space descent identifies the obstruction at every individual pair of transjective indices.

## A single endomorphism at infinity

Take U=(0,k) and Q=(span(1,x)⊂R/(x³)). Use extension classes ξ₀,ξ₁ of Q by U described by the following pencil. In the middle term of sξ₀+tξ₁ the sink has basis w₀,w₁,w₂,z with xw₀=w₁, xw₁=w₂, xw₂=sz and xz=0. The two source generators map to w₀ and w₁+tz. The submodule U is the line kz. These upper triangular formulas give classes linear in s,t. The class ξ₀ has nonsplit sink extension. The class ξ₁ has split sink extension but no module section: a lift of w₀ from the quotient differs by a multiple of z, and its x-image is w₁, incompatible with the second arrow image w₁+z. Thus the two classes are independent and define the [exact two-extension functor](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md).

The modules U,Q are bricks, Hom(Q,U)=0 and dim Hom(U,Q)=1. At ξ₀ the middle term is T₀. There is a unique map U→T₀ up to scalar by its one-dimensional sink socle. A map T₀→Q is determined by a multiplier in R/(x³) taking both 1 and x into span(1,x), thus is a scalar multiple of the quotient. The [two connecting-map bounds](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md#the-two-connecting-maps) give extra Hom dimension at most dim Hom(U,Q)=1 for every n,m. Both transjective components are separately fully faithfully represented.

At (s,t)=(0,1), an endomorphism of B∞ sends w₀↦w₁+z, w₁↦w₂, w₂↦0 and z↦−w₂. It induces the map from the first source generator to the second and from the second to zero. It commutes with x, is nonzero, and has square zero. Precompose it with the G-image of any epimorphism Pₙ→R∞ and postcompose with the G-image of any inclusion R∞→Iₘ. This gives a nonzero extra map: if it lifted from Pₙ→Iₘ, the descent argument would lift the nonscalar endomorphism from R∞, a contradiction. Thus this single endomorphism generates the one-dimensional quotient at every pair.

The obstruction concerns exact functors on the whole finite Kronecker category and imposes no obstruction to the purely additive preprojective criterion for Démonet. It persists after discarding any finite prefix of either transjective component.
