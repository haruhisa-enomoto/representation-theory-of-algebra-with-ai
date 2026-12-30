# Fully faithful left adjoints whose right adjoints fix a silting generator

Date: 2026-12-08T12:51:37+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent, without independent audit or owner check.

## A two-object hereditary bulk example

Over Q take the star with one core, a countable collection of sinks indexed by n≥0 and one arrow from the core to each sink. In the module category of all such diagrams put V=(Q→Q by 1 at every sink) and W=(Q²→Q by ℓ_n=(1,n) at sink n). Sending each sink to its successor, retaining the core and making the first sink zero, is fully faithful on the derived category. This follows equally from its exact adjunction with restriction of the tail. For the map V→W with core component a nonzero vector in ker ℓ_n the kernel is the simple S_n at that sink. The quiver category is hereditary, by its usual two-term vertex-arrow resolution with coproducts of vertex projectives, so the cone contains S_n[1] as a summand. The quotient of V or W by its S₀ submodule gives its forward translate, up to the constant core basis change (x,y)→(x−y,y) for W. Consequently the forward translate is a strict fully faithful endofunctor of thick(V,W): its entire image has zero value at sink 0, whereas S₀ belongs to the category.

This category is not proper. The complex for RHom(W,V) has cokernel the product of one scalar deformation space at each n, modulo a space of dimension at most two. Indeed the target in the vertex-arrow complex is ∏_n (Q²)*. The sink endomorphisms remove each line Qℓ_n independently, while the core contributes a diagonal copy of (Q²)*.

The independence of the sinks gives a general explanation. Consider a derived comma gluing with core and independent branch categories and an object G=(V,Y_n,a_n:E_n V→Y_n). Mapping out of and into G gives the product-of-mapping-complexes triangle for diagrams. There is a triangle

    ∏_n fib[End(Y_n)→Hom(E_n V,Y_n)] → End(G) → End(V).

If both outer End spaces under discussion, namely End(G) and End(V), have finite total cohomology, all but finitely many of these fibres are acyclic. Fix such an n. Cone(a_n) is left orthogonal to Y_n. Exactness and retract closure in both entries give Hom(Cone(a_n(X)),Y_n(Z))=0 for all X,Z in thick(G). If X is supported only at branch n, its cone is X_n and this proves X_n=0. Thus independent branches cannot put nonzero purely localized objects at infinitely many sites inside a proper finite-generated hull, even if those branch objects have zero Grothendieck class.

## Finite jets of a functor fixing a silting generator

Let C be an idempotent-complete proper enhanced category with silting generator G. Let F⊣T be enhanced exact, with F fully faithful and TG isomorphic to G. Then F is an equivalence. This argument is over any field.

Represent the category by a finite-dimensional minimal strictly unital A-infinity algebra A=H*(End G) in degrees [−d,0]. Under a chosen identification TG≅G the functor T is induced by a cohomologically unital A-infinity endomorphism f of A, using an enhanced quasi-inverse to the inclusion of the selected generator model. Write f also for its map on the uncurved (unreduced) bar coalgebra. The Taylor component in arity r has degree 1−r, hence is zero for r>d+1. The A-infinity equations in arity r have degree 2−r in unsuspended notation and are vacuous for r>d+2. Thus an endomorphism is determined and all its equations and products can be checked on the finite tensor-length truncation C₀=B_{≤d+2}(A). It suffices to permit cohomologically unital morphisms, so strict unit normalization of an auxiliary inverse is unnecessary.

Choose N such that U=im(f^N:C₀→C₀) is stable under f. This is a dg subcoalgebra and f restricts to a dg coalgebra automorphism of U. The composition g of f^N:C₀→U, (f|U)^(−N−1) and the inclusion U→C₀ is a dg coalgebra map. It preserves tensor-length filtration because for each truncation separately the images have stabilized after increasing N. Its induced linear term preserves 1 because f does. Extend its Taylor components to the full tensor bar coalgebra. The degree bounds already stated verify every remaining A-infinity equation. The identity f^N=g f^(N+1) holds on the full bar coalgebra because it holds on C₀ and both maps are determined by these Taylor components. Therefore ker T^N=ker T^(N+1). Since TF≅Id, every nonzero K∈ker T would give F^N K∈ker T^(N+1) outside ker T^N. Hence ker T=0. The cone of the counit FT X→X belongs to ker T, and essential surjectivity follows.

The same finite-jet reasoning works for a finite generating collection with a finite degree bound on nonzero Taylor components and their equations. For example this applies to a relative basic enhancement with all nonidentity degrees ≤1 and with an acyclic subquiver of degree-one classes. Long composable strings then lose at least one unit of degree per block of as many objects as there are vertices. One must still require the functor to respect the chosen summands (or first take a suitable power). A generator with an oriented cycle of degree-one classes need not satisfy a finite jet bound.
