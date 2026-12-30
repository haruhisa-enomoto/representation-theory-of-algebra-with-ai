# Weighted Euler characteristics and higher compositions of Type I modules

Date: 2026-12-08T08:01:08+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent review and owner check are outstanding.

Let k have characteristic zero and let H be a split basic finite-dimensional k-algebra of finite global dimension. Let t:H → k vanish on its Jacobson radical. Denote by Γ the [four-term dg algebra](2026-12-08-075931-the-trace-differential-and-the-category-generated-by-the-type-i-modules.md#a-four-term-algebra) with DH in degree −1, H in degrees 0 and 1, and DH in degree 2. The sole differential is τ(a)(b) = t(ba) from degree 1 to degree 2. The additional three terms form a square-zero ideal. Its perfect category occurs in the singularity category of an ordinary finite-dimensional nonnegatively graded algebra Λ with Λ₀ of finite global dimension. Under this realization, extension of scalars from H agrees with the exact bimodule construction on ordinary modules. All complexes over H below are complexes of right modules. Put Z_P = P ⊗ᴸ_H Γ in this category.

## Which perfect complexes give counterexamples?

Let O(P,Q) be the ordinary Hom complex of bounded complexes P,Q of finite projectives. Maps between their images, with their differentials and composition, can be calculated as Hom_H(P,Q ⊗_H Γ). This is tensor–Hom adjunction on projectives. In particular the complex of maps is the direct sum

    O(P,Q) ⊕ D O(Q,P)[1] ⊕ Cone(O(P,Q) → D O(Q,P))[−2].                 (1)

The arrow is induced by Q ⊗_H τ. Indeed Hom_H(P,Q ⊗_H DH) is D Hom_H(Q,P) by termwise duality for finite projectives. The extra two summands are an ideal with pairwise zero products. Composition with ordinary maps is by the two bimodule actions, with the usual signs for complexes.

For a degree-zero endomorphism f of P the induced trace t_P(f) is the alternating sum of the t-traces of its component matrices. Namely, decompose each term into copies of e_i H and apply t to the sum of the diagonal entries. This follows first on the free module from the definition of τ, then on summands by inserting the inclusion and projection. The sign in term j is (−1)ʲ from duality of complexes. The result vanishes on null-homotopic maps by cyclicity. The degree-zero comparison in (1) is the pairing (f,g) ↦ t_P(gf) on self-maps.

**Criterion.** For a nonzero perfect P, a Gorenstein-projective representative of Z_P is an ARC counterexample if and only if both of the following hold.

1. Hom(P,P[i]) = 0 in the homotopy category for every i ≠ 0.
2. The form (f,g) ↦ t_P(gf) on End(P) is nondegenerate.

Indeed ordinary positive self-maps survive in the first summand of (1). Suppose they vanish and Hom(P,P[j]) is nonzero for some j < 0. Since the preceding comparison has domain H⁻ʲ O(P,P) = 0, the dual of Hom(P,P[j]) injects into the cohomology of the third summand in degree 2−j. This gives a positive self-map. When all nonzero-shift maps vanish, the only possible positive groups are the kernel and cokernel of the degree-zero comparison, in degrees 1 and 2. The identity survives for any nonzero P. Every object in this realization has a finite Gorenstein-projective representative since Λ is Iwanaga–Gorenstein. Here a graded representative exists by taking P in internal degree zero and using the graded bimodule and graded syzygies. Its positive Ext into Λ vanishes, and its positive self-Ext is exactly its positive singular self-Hom. These facts prove both implications.

Define a linear functional ℓ_t on K₀(per H) ⊗ k by ℓ_t([e_i H]) = t(e_i). For an exceptional complex P, which means that O(P,P) has only its scalar identity in cohomology, the comparison is multiplication by

    χ_t(P) = ℓ_t([P]) = Σ_{j,i} (−1)ʲ m_{ji} t(e_i),

where m_{ji} is the multiplicity of e_i H in Pʲ. If χ_t(P) ≠ 0, its image has just the scalar self-maps in degrees 0 and −1. If χ_t(P) = 0, its image has one scalar self-map in each of degrees −1, 0, 1 and 2. In particular the trace detects exactly which exceptional complexes give the minimal graded Type I pattern.

This gives a simultaneous choice for any finite collection. Prescribe some exceptional inputs to have positive self-Ext after passage to Λ, and prescribe others to be counterexamples. There is such a trace if and only if none of the classes in the second set belongs to the k-span of the classes in the first set. Indeed ℓ_t must vanish on that span. Each of the remaining nonvanishing conditions excludes a proper hyperplane in its annihilator, and k is infinite. Every functional on K₀ occurs since the projective classes are a basis. The Euler form of an exceptional complex against itself is one. Hence its class in K₀ ⊗ k is nonzero and some functional detects it.

## Changing the derived presentation

The category with its extension-of-scalars functor depends, up to standard derived equivalence, on per H and ℓ_t. More precisely, suppose a standard derived equivalence from per H′ to per H is represented by a two-sided tilting complex T, where H′ is also split basic of finite global dimension. Give H′ the trace t′ vanishing on its radical with t′(e′_i) = ℓ_t([e′_i T]). There is an equivalence per Γ(H′,t′) → per Γ(H,t) intertwining extension of scalars with this derived equivalence.

Represent T by a bounded H′-H-bimodule projective complex. This is possible since H′ ⊗ Hᵒᵖ has finite global dimension. Put C = Hom_H(T,T) and N = Hom_H(T,T ⊗_H DH). The left action H′ → C is a dg algebra quasi-isomorphism by the tilting property. Finite projective duality identifies N with DC as an H′-bimodule complex, so restriction gives a quasi-isomorphism N → DH′. By (1) the endomorphism algebra of T ⊗_H Γ(H,t) is a split square-zero extension of C by N[1] and the cone of C → N shifted by −2. Restrict the first summand C to H′, keeping the same square-zero ideal. This gives a quasi-isomorphic dg subalgebra. Inside the ideal one can first replace the source of the cone by H′ and then project its target and the other copy of N onto DH′. Both maps of cones are quasi-isomorphisms of H′-bimodules and hence give quasi-isomorphisms of the square-zero extensions under H′.

The resulting H′ → DH′ is an ordinary bimodule map. Its trace at h ∈ H′ is the alternating matrix trace t_T(h). For radical h the strict action on each term is nilpotent. Passing to the projective tops in each term shows its t-trace is zero, since t kills the radical of H. On a primitive idempotent e′_i the alternating trace is ℓ_t([e′_i T]), by splitting off the image of that idempotent. This identifies the comparison with τ′. Finally T generates per H, so T ⊗_H Γ generates per Γ. Applying dg Yoneda and using the strict H′-action on this generator proves the asserted equivalence and compatibility on bounded projective complexes.

## A Kronecker family with prescribed exceptional indices

Put R = Hᵒᵖ equal to the path algebra of the two-arrow Kronecker quiver. For n ≥ 0 let P_n have vertex spaces kⁿ and kⁿ⁺¹ and arrow maps the two coordinate inclusions. These modules are exceptional. Equivalently their arrows multiply by x and y on adjacent spaces of homogeneous binary forms. A map P_m → P_n is multiplication by a form of degree n−m, and the hereditary Euler form gives zero positive self-Ext. [Kronecker maps and resolutions](2026-12-08-074044-exceptional-modules-and-maps-between-type-i-counterexamples.md#the-two-kronecker-factors-and-an-infinite-family-with-its-maps)

Given N ≥ 0, take vertex coefficients N+1 and −N on the dimensions of left R-modules. They define ℓ_t because dimension vectors are additive, and their values on projectives determine t. Then

    χ_t(P_n) = (N+1)n − N(n+1) = n−N.

On the resulting single ordinary algebra, all indices n ≠ N give graded Type I counterexamples. The image at N has one-dimensional first and second self-Ext and no higher positive self-Ext. All the inputs have zero positive self-Ext and start over a hereditary algebra.

More generally let f be any polynomial over k in finitely many variables. Its zero set on tuples of nonnegative integers can be prescribed as exactly the indices with those two positive self-extensions. Take d_i at least the degree in variable i and at least one. Use the tensor product, over all i, of d_i Kronecker path algebras for each i. Take the external tensor product of d_i copies of P_{n_i} in that group. These modules are exceptional by the ordinary Künneth formula. Their vertex dimensions include the products, independently in each variable, of n_iʲ(n_i+1)^{d_i−j} for 0 ≤ j ≤ d_i. In one variable, division by (x+1)^{d_i} gives the successive powers of x/(x+1). Thus the d_i+1 polynomials are independent and form a basis in degrees at most d_i. The products therefore span the required multivariate polynomials. A vertex weight expressing f gives the assertion by the criterion. The input tensor algebra has finite global dimension, by the projective resolutions of its simple modules. This includes an arbitrary finite prescribed set of exceptions along the single integer index n.

## When the endomorphism algebra is formal

For the ordinary dimension weight on input modules, the dg endomorphism algebra of the regular image is formal if and only if H is semisimple. Here formal means quasi-isomorphic as a dg algebra to its cohomology with zero differential. In fact, in a minimal A∞ model the only possible operation beyond ordinary multiplication is ternary, for every trace t in the theorem.

To see the last statement, split off the contractible pairs from degree 1 to degree 2. For the chosen primitive idempotents let e_i* be the coordinate functional on H/rad H. For m_i = t(e_i) ≠ 0 these pairs are e_i ↦ m_i e_i*. Define a contracting homotopy s on degree 2 by s(φ) = Σ_{m_i≠0} φ(e_i)e_i/m_i, and set s = 0 in the other degrees. Take as cohomology representatives the indicated complementary kernel in degree 1, the annihilator of these e_i in degree 2, and the full terms in degrees −1 and zero. This is a contraction with ds+sd equal to identity minus projection onto the representatives. In the transfer formula internal vertices multiply and internal edges carry s. After one use of s its output belongs to the degree-one ideal. Further multiplication by a degree-zero element keeps it in degree one. Further multiplication by any other degree gives zero. Thus two uses of s on one branch vanish, and outputs of uses on two different branches multiply to zero. Every binary tree with at least four leaves uses s at least twice. It follows that m_n = 0 for n ≥ 4 in this model. The ternary operation is given by the two trees with just one internal edge. [Keller, transfer to a minimal model, §2.5](https://arxiv.org/abs/math/0510508v3)

For a nonzero class of an arrow, take a ∈ e_j(rad H)e_i outside (rad H)². Take a functional φ with φ(a) = 1 which kills (rad H)², the vertex idempotents and a complement of ka in the arrow space. Regard a as an element of degree zero and φ as one of degree two. Suppose m_i and m_j are nonzero. Then aφ = e_j* and φa = e_i*, the respective boundaries of e_j/m_j and e_i/m_i in degree 1. With the convention a v − u a for du = aφ, dv = φa, the triple Massey product ⟨a,φ,a⟩ contains

    (1/m_i − 1/m_j) a       in the degree-one copy of H.               (2)

Its indeterminacy is a ker τ + (ker τ)a. This lies in (rad H)² since the idempotents in ker τ occur at vertices other than i and j. Hence m_i ≠ m_j gives a triple product which excludes zero. This obstructs formality. For a dg quasi-isomorphism the value of this triple product modulo its indeterminacy is preserved, while in a dg algebra with zero differential two zero products admit zero as both homotopies. [Massey products and the formality obstruction, Denham–Suciu, §5](https://arxiv.org/abs/math/0512497v4)

For the ordinary dimension weight we have t(h) = Trₖ(L_h on H), so m_i = dim e_i H. All m_i are positive integers. If H is not semisimple, take a nonsemisimple connected block. Some two vertices joined by an arrow have different m_i in this block. Otherwise connectedness of the ordinary quiver would make every row sum of the block Cartan matrix equal to an integer m. At least one row sum is greater than one, since the radical is nonzero and the block is split basic. Thus m > 1 would be an integer eigenvalue of a unimodular integer matrix. Its monic characteristic polynomial has constant coefficient ±1, a contradiction. Equation (2) gives nonformality. If H is semisimple, τ is an isomorphism, and the dg subalgebra H ⊕ DH[1] with zero differential maps quasi-isomorphically into Γ. For the path algebra on a single arrow a = e₂ae₁ the row sums are 1 and 2. The indeterminacy is zero and (2) is a/2. This already occurs among the maps of the two projective inputs, each of which separately gives a scalar Type I example.

## Canonical implications

For exceptional complexes the weighted Euler characteristic decides the Type I condition. The entire category generated by their ambient regular image is invariant under standard derived equivalences transporting this functional. With the ordinary dimension weight its regular generator has a nonformal endomorphism algebra over every nonsemisimple split basic input of finite global dimension. A ternary product suffices to detect this in characteristic zero.
