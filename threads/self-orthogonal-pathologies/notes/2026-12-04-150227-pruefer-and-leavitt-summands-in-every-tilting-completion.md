# Prüfer and Leavitt summands in every representative of one tilting class

Date: 2026-12-04T15:02:27+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Over every field there is a connected algebra of global dimension four with ten simple types and an oversized self-orthogonal module of projective dimension three such that every representative of its large tilting class has both of the following direct summands.

* A countably infinite-dimensional indecomposable module arising from a Prüfer module in the filtration category of a two-element semibrick.
* A countably infinite-dimensional module with no indecomposable direct summand. Every nonzero direct summand of this module is isomorphic to the whole module.

In particular no representative of this class is a direct sum of indecomposable modules. The second summand cannot be pure-injective by [the countable kernel decomposition](2026-12-04-142452-pure-injective-summands-of-tilting-completions.md). The same two summands already occur for a single simple injective test on a connected three-simple algebra of global dimension two.

## A semibrick on the three-arrow Kronecker quiver

Let H be the path algebra of s⇉t with three arrows a,b,c. Use covariant diagrams, taking opposites for right-module conventions if needed. Let U₁ and U₂ be the cokernels, respectively, of the monomorphisms Pₜ→Pₛ labeled a and Pₜ²→Pₛ labeled b,c. Their source dimensions are both one. The first has target k², with a=0 and b,c the two coordinate inclusions. The second has target k, with a=1 and b=c=0. Each endomorphism ring is k and any map between them in either direction is zero by the arrow equations. Neither admits a nonzero map to the regular module: mapping to Pₜ kills all target images, and mapping to Pₛ first kills the source by the vanished arrows, then their joint images at the target. Both have projective dimension one. Their Euler quadratics are −1, so each has two-dimensional self-Ext¹.

Put U=U₁⊕U₂ and B=U^⊥ in Mod H. An object of B has both a and the column (b,c) surjective. Vanishing also of Hom(U,−) means both are bijective, by the two projective presentations. Call such modules local. Write K for the kernel of the cotorsion pair with right class B.

For the semibrick {U₁,U₂}, successive universal extensions send a module Y to its B-envelope E(Y). Its quotient by Y is filtered, possibly infinitely, by the two bricks. The construction gives E(H) equal to the regular module of the universal localization, restricted to H. The corresponding Prüfer module I=E(U₂) is indecomposable; its endomorphism ring is local and the nonunits are exactly the endomorphisms killing the embedded U₂. These are the semibrick envelope, localization and Prüfer results of F. Lukas, versioned source lines 731–780 and 795–818. Both E(H) and I belong to K: they are in B, while their filtrations from H or U₂ put them in the left perpendicular of B by extending splittings along the filtration. [Lukas, *Prüfer modules in filtration categories of semibricks*](https://arxiv.org/abs/2402.13142v4)

The countable construction uses finite terms at every step since there are only two tests and each first Ext between finite modules is finite-dimensional. The only maps from the bricks to I have image in its U₂-socle; in particular Hom(U₁,I)=0 and Hom(U₂,I)=k. If I had finite dimensions (x,y), its vanishing first Ext from both bricks and the hereditary Euler form would give x−y=0 and x−2y=1. This is impossible. Thus I has countably infinite k-dimension.

## The local regular module

Via a, identify the two spaces in a local object. The operators b,c give an isomorphism V→V². Its inverse consists of two operators x₁,x₂. Thus the category of local modules is the module category of the Leavitt algebra L on x₁,x₂,y₁,y₂ subject to

    yᵢxⱼ = δᵢⱼ,          x₁y₁+x₂y₂ = 1,

where y₁=b and y₂=c. Maps commuting with the given maps commute with their inverses. The object corresponding to the free rank-one L-module will be denoted J. The reflection of H into local objects is the sum of two copies of J, since maps from H to a local representation evaluate its two identified vertex spaces. By the description of E(H), this gives J∈K. Its endomorphism ring is L or its opposite according to sidedness. Its k-dimension is countable and infinite: words in the four generators span, and the positive words include infinitely many independent words, as seen in the representation prefixing and removing letters on infinite binary sequences.

Every nonzero element z of L satisfies uzv=1 for suitable u,v. For a word α write x_α for its product of the x letters and y_α for the reversed product of the corresponding y letters. Expand z as a finite sum of x_α y_β. With N at least the longest β-length, the identity is the sum of x_γ y_γ over words of length N. Hence some zx_γ is a nonzero polynomial in positive words. After collecting like terms, multiply on the left by y_α for a shortest word with nonzero coefficient. The result is a nonzero scalar plus words of positive length. To kill all the latter while preserving the scalar, multiply on the left by y_δ and on the right by x_δ, where δ is a long run of 1s followed by a single 2, with the run longer than every remaining word. For any of those nonempty words η, δ is not a prefix of ηδ. The relations therefore give y_δ x_η x_δ=0. Rescale to obtain the identity. The same property holds in the opposite ring.

The monoid of isomorphism classes of finitely generated projective L-modules is generated by [L] with the sole defining relation [L]=2[L], by the graph-monoid theorem on the single vertex with two loops. Thus every nonzero direct summand of J is again isomorphic to J and J≅J⊕J. Its full embedding in Mod H preserves all these assertions. [Ara–Moreno–Pardo, *Nonstable K-theory for graph algebras*, Theorem 3.5, versioned TeX lines 537–547](https://arxiv.org/abs/math/0412243v3)

## Coinduction and summands in every representative

Form A=H[U]. The simple S at its new source is injective. Its projective cover has kernel U on the old vertices, so pd S=2 and gl.dim A=2. Let j be right adjoint to deletion of the source. The kernel of the large tilting class of S contains jI and jJ, and j preserves their endomorphism rings. Indeed every object in S^⊥ has the form jY⊕S⁽ᴵ⁾ with Y∈B. For such Y, Extᵖ_A(jX,jY)=Extᵖ_H(X,Y); direct sums of S are injective. This is the one-point calculation in [the simple-injective reduction](2026-12-04-143809-detecting-perpendiculars-and-the-finite-kernel.md), valid for infinite modules as well. The actual spaces remain countably dimensional since U is finite.

Let T be any tilting representative of this class, so its additive closure under arbitrary coproducts and summands is the kernel. For a splitting of jI into a coproduct of copies of T, the identity of jI is a pointwise finite sum of endomorphisms through the individual copies. If every term were a nonunit, every term would kill the same nonzero vector in the embedded U₂ on the old vertices. The identity does not. Thus jI splits off one copy of T.

For a splitting of jJ into any coproduct, at least one component of the composite endomorphism is nonzero. Multiplying this component on both sides as in uzv=1 gives a splitting through its one target summand. In particular jJ splits off T. Moreover, if T itself were a sum of indecomposables, applying this argument to the coproduct of those indecomposables would split the decomposable nonzero module jJ off one indecomposable. This proves the assertion already for the test S. The argument uses only the endomorphism rings, the common vector for jI, and membership in the kernel.

Finally take a six-simple algebra C of global dimension four with at least ten mutually compatible distinct modules of projective dimension three; use their sum W. Such a split algebra exists over any infinite field. Over a finite field perform the whole construction over a finite extension with sufficiently many elements and then restrict the scalar field of the algebra itself. [Six-simple family in projective dimension three](2026-12-04-053553-local-bricks-of-projective-dimension-three.md)

Use W⊕S on C×A and add one new source by the regular module of C×A to make the algebra connected. Inflate the test and jI,jJ by zero at this source. Old projectives remain projective, and derived Hom from an inflated module is computed by restriction on the target; this holds for infinite projective resolutions and modules as well. The right perpendicular of the inflated test therefore consists precisely of modules with old restriction in the earlier class. Both displayed summands still belong to its large kernel, with identical endomorphism rings. The final algebra has ten simple types and global dimension four, since the newest simple has projective dimension one and the old projective resolutions persist. Its test has at least eleven summands and projective dimension three. The preceding arguments apply to every tilting representative for it. The existence of an infinite-dimensional indecomposable summand for an arbitrary oversized test remains open.
