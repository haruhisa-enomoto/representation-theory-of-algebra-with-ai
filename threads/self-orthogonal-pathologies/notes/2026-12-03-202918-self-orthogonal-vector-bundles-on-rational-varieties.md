# Self-orthogonal vector bundles on smooth projective rational varieties

Date: 2026-12-03T20:29:18+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem (SOP-028).** There is a smooth projective rational variety X over ℚ with a full exceptional collection and infinitely many pairwise nonisomorphic, absolutely indecomposable vector bundles E₁,E₂,… such that

    Extᵖ_X(Eᵢ,Eⱼ) = 0      for all i,j and all p > 0.

The same variety and bundles have these properties after any extension of ℚ. Their classes lie in a rank-three direct summand of the integral Grothendieck group. In particular, finite sums of distinct Eᵢ have arbitrarily many indecomposable summands on this one X, whose K₀ is free of fixed finite rank.

Over every field k of positive transcendence degree over 𝔽ₚ there is also a smooth projective k-rational variety of finite Grothendieck rank carrying an infinite such family. Over **every** field k and for every integer L ≥ 1, some smooth projective k-rational variety W admits a vector bundle with more than L·rank K₀(W) pairwise nonisomorphic indecomposable summands and zero positive self-Ext. In this last assertion indecomposability is over k and W may depend on L.

## Passing from modules to vector bundles

Let A be a split basic algebra with acyclic quiver. Its vertices admit the topological order required in Orlov's definition, in either convention for composing paths. Orlov constructs an exact functor u from finite right A-modules to coherent sheaves on a smooth projective X. The derived functor is fully faithful, each simple goes to a line bundle, and X is a tower of projective bundles starting at ℙ¹. In particular every u(M) is a vector bundle filtered by the images of the simples, and its rank is dimₖ M. [Orlov, *Geometric realizations of quiver algebras*, Definition 2.1 and Theorem 2.6, arXiv v1](https://arxiv.org/pdf/1503.03174v1#page=11)

Full faithfulness identifies Extᵖ_A(M,N) with Extᵖ_X(uM,uN) in every nonnegative degree. In degree zero this preserves endomorphism rings and reflects isomorphisms. Negative derived Hom vanishes between bundles placed in degree zero. Thus a mutually self-orthogonal family of indecomposable modules gives indecomposable bundles with zero derived Hom in every nonzero degree, in both orders.

If the tower has successive bundle ranks d₁,…,dₕ, including ℙ¹ as the projectivization of a rank-two space, the projective bundle formula gives K₀(X) free of rank r = ∏ dⱼ. The same formula holds after every field extension. The tower is geometrically integral and rational, since each bundle trivializes on a dense open of its base. Any r+1 distinct bundles in an infinite family as above already give an oversized presilting object.

The map u on K₀ is split injective over ℤ. Indeed, writing Pⱼ for the indecomposable projectives of A, the jth coordinate of a left inverse at [F] is the Euler pairing χ_X(uPⱼ,F). At F = uM this equals dimₖ Hom_A(Pⱼ,M), the multiplicity of the jth simple in M.

## One variety in characteristic zero

Take the connected 142-simple factor A of the rational 35-level algebra. Arrows strictly increase level, and within a level the semisimple quotient is split. The modules Uₜ, t ≥ 1, are pairwise nonisomorphic and mutually self-orthogonal. Their endomorphism rings are local with residue ℚ. In K₀(mod A) there are c,b,e generating a rank-three direct summand such that [Uₜ] = c + tb + 5t²e. Construction and connected factor · [Integral coordinates of the classes](../../boundedness-counterexample/CLAIMS.md#107-integral-obstructions-to-tilting-completion-on-pairs-of-summands)

Apply u once to A and put Eₜ = u(Uₜ). The split injection on K₀ gives the same class formula with u(c),u(b),u(e) in a direct summand of K₀(X). The rank of Eₜ is the sum of the coordinates of [Uₜ]. It grows quadratically, since all coordinates are nonnegative, have degree at most two, and one is 5t²+t. Each Eₜ has a filtration whose quotients belong to a fixed set of 142 line bundles.

Under any scalar extension, the Euler pairings against the base changes of the uPⱼ still recover the original coordinates. Thus the classes remain distinct and the subgroup remains split. Cohomology of the bundles Eᵢᵛ ⊗ Eⱼ commutes with scalar extension, so the Ext vanishings persist. Here Eᵛ denotes the dual bundle. Each scalar-extended endomorphism ring has a nilpotent ideal with quotient the new ground field, obtained by tensoring its old radical. It remains local. This proves the assertion on one rational model over ℚ.

## Descent of families over a finite extension

Let F/k be finite Galois of degree d. Suppose Y over F is a tower of projective bundles over a point with Grothendieck rank r, and that Y has m pairwise geometrically nonisomorphic, absolutely indecomposable vector bundles B₁,…,Bₘ with all positive Ext zero between ordered pairs. The Weil restriction W of Y to k is smooth, projective, geometrically integral and k-rational. Indeed W_F is the product of the d conjugate varieties. The external product of conjugates of a very ample line bundle descends with its permutation action and is ample. A dense open of Y is isomorphic to an open in affine space, whose Weil restriction is open in affine space over k. The product W_F is itself a tower, with K₀ of rank rᵈ. For the projection p from W_F to W, the composite p_*p^* on K₀ is multiplication by d because p_*𝒪 is free of rank d. Thus rank K₀(W) ≤ rᵈ.

For each tuple of d indices take the external tensor product of the corresponding conjugate bundles on W_F, one per factor. These mᵈ products have zero mutual positive Ext by the Künneth formula. They are indecomposable after algebraic closure. Indeed their endomorphism rings there are tensor products of finite-dimensional local algebras with scalar residue, and the sum of the radical-factor ideals is nilpotent with scalar quotient. Restricting a product bundle to one factor at geometric points of the others gives copies of the one bundle on that factor. Krull–Schmidt therefore distinguishes the mᵈ tuples.

Galois conjugation permutes the tuples. For each orbit choose one product B and an indecomposable summand of p_*B. Such summands are vector bundles since p is finite étale. After extension to F each is a nonzero summand of the direct sum of the conjugates of B, by the Galois base-change formula. Different orbits have disjoint supports in this Krull–Schmidt decomposition, so the chosen summands are pairwise nonisomorphic. Their positive Ext vanishes by scalar extension. This gives at least mᵈ/d indecomposable types on W. For an infinite family over F one can take the constant tuples instead. For each i the product of all conjugates of Bᵢ has canonical descent data by permutation of factors, and the descended bundles remain absolutely indecomposable and pairwise geometrically nonisomorphic.

## Positive characteristic and finite fields

For k of characteristic p and positive transcendence degree, the positive-characteristic interval construction is split and directed over F = k in characteristic two and F = k(√−1) otherwise. This is a finite Galois extension of degree at most two. Use the family over F before restriction of the algebra to k. Each chosen module has local endomorphism ring with stable quotient F. The kernel of the quotient is proper, hence is contained in the radical, so the residue field is F. After base change the modules remain indecomposable. Distinct modules remain nonisomorphic as well. For instance the endomorphism ring of a pair has semisimple quotient F × F, with its two projections, and tensoring its nilpotent radical preserves that quotient over every extension. Apply Orlov over F and the constant-tuple construction above. [Positive-characteristic family and its stable endomorphisms](2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md#infinitely-many-syzygies-in-199-levels)

To get arbitrary finite excess in characteristic p, start over an algebraic closure K of 𝔽ₚ(t). Fix the resulting projective bundle tower of rank r on K₀, and choose m > 2Lr members of its infinite family. The tower, its defining vector bundles and these m bundles descend to a finitely generated 𝔽ₚ-subalgebra of K after localization. Each stage is again a projective bundle of the same rank. After shrinking the base, all positive Ext between the chosen bundles vanish on every geometric fiber. Indeed these groups are the cohomology of finitely many bundles Bᵢᵛ ⊗ Bⱼ on a projective flat family, and only degrees up to the fiber dimension occur.

Shrink further so that the degree-zero relative Hom spaces are vector bundles commuting with base change. In their total spaces the equations f² = f, f ≠ 0,1 detect decomposable bundles, and the equations fg = 1, gf = 1 detect isomorphic pairs. The images of these loci are constructible and omit the geometric generic fiber. A further nonempty open therefore retains geometric indecomposability and pairwise nonisomorphism on all fibers. A closed point gives a tower and m such bundles over a finite field k₀. This specialization uses only a finite selection.

For any ground field k of characteristic p take F = k k₀ in an algebraic closure of k. The extension F/k is finite Galois. Apply the descent construction to the tower over F. Its orbit count satisfies mᵈ/d > Lrᵈ ≥ L·rank K₀(W), since 2ᵈ ≥ d. The sum of the resulting distinct bundles proves the finite assertion.

## The phantom question

This gives both an infinite presilting family and arbitrarily oversized finite objects on smooth projective varieties. Each constructed bundle has positive rank, so its class in K₀ is nonzero. Every object of an admissible phantom with zero K₀ maps to zero in the ambient K₀. Existence of a nonzero presilting complex inside such a geometric phantom remains open. [Geometric phantom obstructions](../../boundedness-counterexample/CLAIMS.md#62-mxy-wall-bricks-and-positive-square-zero-cells)
