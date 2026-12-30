# Fiberwise joins, Euler classes and the regular extensions of a map

Date: 2026-12-06T16:20:10+09:00
Agent: Codex
Status: proved/agent for the ordinary–singular realization and the regular bounds. The sphere-bundle Gysin sequence and the multiplicativity of the ordinary Euler class are classical.

The topology of a family of fibers gives two kinds of information about passing to the singularity category. The reduced chains of the fibers, with their transport, determine the maps to projectives. The augmentation determines which ordinary cohomology classes disappear. Fiberwise join multiplies both pieces of data. This is valid for arbitrary finite fibers, before specializing to a class or to a sphere.

## The augmented family of chains

Work over a field k. Fix a triangulated finite base Y, its poset of nonempty faces and the algebra R of that poset. A perfect complex here is a bounded complex of finite projectives up to quasi-isomorphism. Every bounded complex of finite diagrams is perfect because R has finite global dimension. For a map p:E→Y consider the covariant diagram of chains

    J(σ) = C_*(p⁻¹(|σ|);k),       ε:J→k,       C=cofib(ε).

Chains have nonpositive cohomological degrees. We use spaces and models for which these inverse images are of finite CW type. To realize a strict finite algebraic map, suppose also that the total space and all these inverse images admit a common finite triangulation as subcomplexes. A simplicial map of finite complexes is one case; finite polyhedral bundles with compatible triangulations are another. With this hypothesis each face of E belongs to the inverse image of a unique smallest closed base face. Sending a face to this carrier defines a poset map; on the inverse image of a closed base face it has exactly the prescribed subcomplex. The map of nerves represents p: on a nested chain of faces, both maps land in the carrier of its largest face and the straight-line homotopy stays there. This permits maps with nontrivial smooth fibers without requiring the original formula to be simplicial.

Let U,V be local systems of finite-dimensional vector spaces on Y. Derived left Kan extension of p*U along the map of faces is J⊗U, with pointwise tensor, by the bar over the inverse image of σ. On that poset U is identified with its value at σ by transport. The counit is ε⊗U. The graph construction realizes ordinary cochains RHom_R(U,V)→C*(E;p*Hom(U,V)) as ordinary-to-singular comparison on the resulting modules, over any field. Its fiber on this pair is RHom_R(C⊗U,V). The whole part of the regular dual coming from the source block equals RHom_R(C⊗U,R). If a fixed scalar coefficient orthogonal to its own regular algebra is available, this is the entire regular dual and its largest cohomology degree is the least possible for any exact realization of the same functor on face modules. [The graph, its two regular columns, and optimality](2026-12-06-162010-the-adjunction-counit-and-the-least-possible-regular-ext-bound.md)

## Joins in each fiber

Let p₁:E₁→Y and p₂:E₂→Y be finite fiber bundles as above, or finite coherent diagrams of spaces over closed faces for which both the product and the fiberwise join are modeled over each face by their fiber product and homotopy pushout. For bundles we use the usual double mapping cylinder of E₁←E₁×_Y E₂→E₂. On each closed face the inclusions of point fibers are equivalences. Consequently the natural map from the chains of the fiber product into J₁⊗J₂, given by the two projections and the chain diagonal, is a quasi-isomorphism on every face and is natural in that face. Chains send the double mapping cylinder to a homotopy pushout. The square of diagrams of complexes relevant to the join is therefore

    J₁ ⊗ J₂   ──1⊗ε₂──→   J₁
       │                    │
    ε₁⊗1                    ε₁
       ↓                    ↓
       J₂      ───ε₂───→    k .

The join's chain augmentation goes from the homotopy pushout of the three upper-left objects to k. Take the cofiber of this arrow by first taking cofibers along the rows and then between rows. One obtains canonical equivalences

    C_join ≃ C₁⊗C₂,       (k→C_join) ≃ (k→C₁)⊗(k→C₂).

Tensor is over k pointwise. This proves the assertion with the actual map from k, and it iterates with its natural associativity. The same square handles arbitrary reduced fiber homology with monodromy and higher extension data. The proper finite graph assertion for the resulting map uses a finite carrier model of its total space as above. The identity for the augmented diagrams alone needs no such triangulation.

For r bundles with nonempty fibers, suppose the reduced fiber homology of the ith is zero below degree aᵢ, with aᵢ≥0. Then C_join has cohomology only in degrees ≤−Σ(aᵢ+1). If Σ(aᵢ+1)>dim Y the map k→C_join vanishes in the derived category of R. Indeed k admits its finite face-chain resolution of length at most dim Y. Thus RHom_R(k,C_join) has top degree <0. The iterated join augmentation splits in that category. Pulling back cochains is split injective on all local-coefficient mapping complexes, and RHom_R(C_join⊗U,V)[1] accounts for the extra summand. The splitting is a statement about complexes and their coefficient maps. It alone does not determine cup products between two elements in the extra summand.

## Sphere fibers

If every fiber has the homology of Sᵈ for d≥1 and all face transitions are equivalences, let ω be the rank-one system of its top homology. The cofiber C has only the homology system ω in degree −(d+1), giving C≃ω[d+1] canonically at that truncation. The morphism k→C is a class e∈H^{d+1}(Y;ω), the transgression of the oriented fiber. For an oriented vector sphere bundle this is its Euler class up to orientation. Indeed the cone of the chain projection to a closed base face is also the relative chains of the disk and sphere bundles there. The connecting arrow restricts the Thom class to the zero section, the usual definition of the Euler class. This also proves the identification over any coefficient field for a k-oriented vector bundle. [Husemoller, *Fibre Bundles*, the Gysin sequence, §17.7](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/husemoller.pdf#page=276)

The ordinary-to-singular long exact sequence in the graph is consequently the Gysin sequence. With constant orientations and scalar coefficients its triangle is

    C*(Y)[−d−1] ──cup e──→ C*(Y) ──p*──→ C*(E) → C*(Y)[−d].

The first arrow for general coefficients is precomposition with U→U⊗ω[d+1]. The full source regular complex is RHom_R(U⊗ω,R)[−d−1]. When Y is a closed k-homology n-manifold and U has rank v everywhere, each projective column has dimension v in the single degree n+d+1: the contrastar cohomology of a closed-manifold face is its local orientation line in degree n. The result includes nonorientable Y because the column is local. If the regular-orthogonal coefficient is used this is the sharp degree for the whole graph. [Projective columns on a homology manifold](2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md#the-contribution-from-a-face-and-its-link)

For oriented sphere fibers dᵢ, their join has sphere fiber of dimension Σ(dᵢ+1)−1, orientation system ⊗ωᵢ and class ∏eᵢ. This follows by tensoring the arrows just computed, which is the cup product in the category of local systems on faces. In particular the r-fold fiberwise join of one oriented bundle has split chain augmentation if and only if eʳ=0. This is an actual vanishing criterion for a morphism in the derived category. It neither requires nor asserts a section of the original topological bundle.

## A calculation over complex projective space

Let Y=ℂPⁿ and let E be the unit circle bundle of its tautological complex line. Fix an orientation with e=a, a generator of H²(Y;k); the choice of sign will not affect the calculation. The r-fold join of this bundle is the unit sphere bundle of the direct sum of r tautological lines, by taking the square roots of the join weights as the lengths of the components. All spaces and the projections admit compact semialgebraic models. Choose a semialgebraic triangulation of the base and triangulate the total space compatibly with the finite collection of closed inverse images. This gives the face model used above. The ring of the base is k[a]/(aⁿ⁺¹), and for r joins the actual comparison on the mark has the triangle

    C*(ℂPⁿ)[−2r] ──cup aʳ──→ C*(ℂPⁿ) → C*(E_join).

Thus for r≤n the kernel of ordinary-to-singular cohomology is the ideal (aʳ). For r≥n+1 the chain augmentation splits and ordinary cohomology injects. In each case the regular complex at any given base projective has one dimension in degree 2n+2r and no other degree. These are the entire regular groups when using the regular-orthogonal input, available in characteristic zero. [Bochnak–Coste–Roy, *Real Algebraic Geometry*, Theorem 9.2.1 on compatible triangulations](https://link.springer.com/book/10.1007/978-3-662-03718-8)

Take n=r=2. The ordinary groups are k in degrees 0,2,4 with a² nonzero. On passage to singularities a² vanishes and the surviving groups are k in degrees 0,2,5,7. Multiplication by a takes the degree-five line isomorphically onto the degree-seven line, by the module Gysin sequence. Replacing one line by a trivial complex line changes the Euler class to zero. The singular degrees become 0,2,3,4,5,7 and a² survives. Both rank-two bundles have the very same local regular column, a single k in degree eight. This computes a nontrivial change in the ordinary-to-singular comparison while holding fixed the fiber, the base, and every regular column. It is obtained by joining bundles whose Euler classes are specified in advance.
