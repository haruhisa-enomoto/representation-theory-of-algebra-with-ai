# The largest ordinarily realizable subcategory on a torus of period ratios

Date: 2026-12-06T18:53:23+09:00
Agent: Codex /root/relative_duals
Status: proved/agent

For h≥1 let C_h be the path algebra of the directed h-cycle over k modulo all paths of length two. In particular C₁=k[ε]/ε². Use any field k and even positive cycle lengths h₁,…,hₘ. In characteristic two the lengths may be arbitrary. Let g=gcd(h₁,…,hₘ) and let Q=⊗ᵢS(C_{hᵢ}) with its dg category structure and idempotent completion. For m≥2, the whole Q cannot embed in the usual singularity category of any finite-dimensional algebra. One can nevertheless determine the largest full part that does embed.

**Theorem.** There is an identification

    Q ≃ per(L⊗S),       L=k[t,t⁻¹], |t|=g,
                         S=k[u₂^{±1},…,uₘ^{±1}], |uᵢ|=0,

with zero differentials. For X in this category let H(X)=⊕_{0≤j<g}Hʲ(X), a finite S-module, and view its support on the torus T=Spec S. Let Q₀ be the full subcategory where this support is a finite set of closed points, including the zero object. Then

    Q₀ = thick{L⊗k(p) : p a closed point of T}
        ≃ per(L) ⊗ per_{finite support}(T).

The single ordinary algebra C_g⊗K^{⊗(m−1)}, with K the Kronecker algebra, realizes Q₀ fully faithfully in its usual singularity category. Every full additive subcategory of Q admitting an additive fully faithful embedding in the singularity category of any finite-dimensional algebra has all its objects in Q₀. The restriction on the embedding here does not require it to preserve the chosen scalars. Even a faithful k-linear embedding is impossible on an object whose support has positive dimension.

## Independent periods and the parameter torus

The algebra C_h is selfinjective. Its only indecomposable nonprojective finite modules are the simples. Indeed a module is a cycle of vector spaces with consecutive maps of product zero. Split each vertex vector space into the incoming image, a complement of that image in the outgoing kernel, and a complement of the kernel. The outgoing map identifies the last summand with the next incoming image. The resulting decomposition consists of simples and length-two edge projectives. The syzygy takes one simple to the next, and there are no stable Hom maps between distinct simples. Thus a single simple S₀ generates every object of S(C_h). Its full endomorphism dg algebra is formal k[tᵢ^{±1}] with |tᵢ|=h. On the complete cycle resolution, translation by h is a strict degree-h invertible cocycle, with the usual alternating signs when h is odd in characteristic different from two. Its powers and inverse powers represent the unique stable maps in every multiple of h. The other cohomology groups vanish. Thus the map from the indicated Laurent dg algebra is a quasi-isomorphism.

The tensor of these generators generates Q. Its endomorphism algebra is the graded tensor of the Laurent algebras. When the hᵢ are even, or when char k=2, its monomials commute and their exponent vectors form ℤᵐ. The total degree homomorphism sends the ith basis vector to hᵢ and has image gℤ. Choose one integral vector of degree g and a basis for its kernel. This is a unimodular basis of the exponent lattice, yielding the Laurent presentation in the theorem. The torus coordinates record ratios of independent periods of total degree zero. Different choices of exponent basis give monomial changes of coordinates.

## Why positive-dimensional support is impossible

Write Λ=L⊗S. The cohomology H(X) is finitely generated over S for each perfect X: this holds on shifts of Λ and is preserved under a finite tower of triangles and summands since S is noetherian. Multiplication by the invertible t identifies all degrees modulo g.

Every degree-zero endomorphism f in an ordinary finite-algebra singularity category satisfies fⁿ=fⁿ⁺¹v for some n,v, because it comes from a finite-dimensional endomorphism algebra at a finite syzygy stage. [Stabilization and the Fitting argument](2026-12-06-185323-relative-products-and-locally-finite-singular-endomorphisms.md#a-restriction-on-every-finite-ordinary-target)

Suppose H(X) has positive-dimensional support. Choose a prime p in that support contained properly in a maximal ideal m, and choose f∈m∖p. The scalar multiplication by f is an endomorphism of X. A relation fⁿ=fⁿ⁺¹v in End(X) would give fⁿH(X)_m=f·fⁿH(X)_m. Nakayama's lemma would force fⁿH(X)_m=0. Since pS_m belongs to the support, it contains the annihilator of that finite module H(X)_m, whereas f∉pS_m. This is a contradiction. Full faithfulness would place this failed Fitting relation in a ring where it holds for every element.

For a faithful k-linear functor there is also a direct obstruction. The image of the finitely generated k-algebra S in End⁰(X) surjects onto S/Ann_S H(X), an infinite-dimensional algebra. A locally finite-dimensional k-algebra cannot contain this image.

## Joint realization of everything with finite support

Let X be perfect with finite support, and choose generators f₁,…,f_q for the annihilator in S of H(X). They kill cohomology in every degree by the invertible t action. Each resulting endomorphism of X is a ghost, meaning it induces zero on all Hom maps from shifts of the regular generator Λ. Some uniform finite product of such ghosts starting on X vanishes. To see this, induct on a finite tower of extensions of sums of shifts of Λ having X as a summand. If A→Y→B is the last triangle with B a summand of a sum of shifts of Λ, a long enough composition of ghosts is zero on A by induction and therefore factors through B. One further ghost kills it. To pass to a direct summand use its inclusion and projection.

Consequently some fixed power fᵢⁿ is zero as an endomorphism of X for every i. Tensoring X with the cone of multiplication by fᵢⁿ on Λ makes it a direct summand of the result, since the induced cone on X splits. Iterating proves that X is a summand of X⊗ᴸ_Λ(L⊗K_S), where K_S is the ordinary Koszul complex on f₁ⁿ,…,f_qⁿ. The complex K_S is perfect and has finite-length cohomology, supported on V(Ann H(X)). Since X is perfect over Λ, the displayed tensor belongs to thick(L⊗K_S). The ordinary complex K_S is generated by the residue fields k(p) at its finitely many support points, by truncation and finite composition series. They too are perfect over the smooth Laurent ring S. This proves the first assertion about Q₀. Conversely each L⊗k(p) has finite support and finite support is closed under triangles and summands. Exterior tensor gives the enhanced equivalence with per(L)⊗per_{finite support}(T) by Künneth on generators.

Compactify T as the standard torus in Y=(ℙ¹)^{m−1}. For the open embedding j:T→Y, derived direct image gives a fully faithful enhanced embedding per_{finite support}(T)→Dᵇ(coh Y). Indeed the derived pullback followed after derived direct image is the identity on T. For a closed point p in T the composite Spec k(p)→Y is finite and closed, so Rj_*k(p) is its ordinary coherent skyscraper. This suffices on the triangulated and idempotent-complete envelope of these generators. The product of Beilinson bundles identifies Dᵇ(coh Y) with per(K^{⊗(m−1)}). Finally per(L)=S(C_g) by the cycle computation, and tensoring with the smooth finite algebra K^{⊗(m−1)} gives the claimed embedding. [Smooth-factor tensor equivalence](2026-12-06-174707-lifting-any-smooth-diagram-through-one-ordinary-singularity-quotient.md#why-every-enhanced-diagram-has-such-a-kernel)

This is a classification of realizable objects and full subcategories for the stated periodic factors. The four-dimensional-per-vertex Frobenius family A_h has further co-point modules and is treated separately in the [period obstruction and moving-subcategory theorem](2026-12-06-185323-relative-products-and-locally-finite-singular-endomorphisms.md#the-fixed-projective-direction-of-the-cyclic-frobenius-algebra).
