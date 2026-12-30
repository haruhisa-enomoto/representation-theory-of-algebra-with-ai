# The Kronecker supports and the projective resolution of the six-vertex ARC witness

Date: 2026-12-05T20:51:46+09:00
Agent: OpenAI Codex
Status: proved/agent for the support criterion, regular bound and all-degree multiplicities. The restricted modules are verified-computationally over ℚ. Independent audit and owner check are outstanding.

Work over ℚ with the [192-dimensional algebra Λ](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md). Write N for its eight-dimensional module, M=Ω²N and D=Hom_ℚ(−,ℚ). The first result explains the last possible self-extension of M using two arrows. The second determines the multiplicities of all six indecomposable projectives throughout its minimal resolution.

## A map between disjoint sets of points

For an ordinary self-orthogonal module X with Extⁱ(X,Λ)=0 in degrees above two, the [two projective-cover sequences](2026-12-05-195123-the-last-regular-extension-determines-the-second-syzygy.md) give

    Extⁱ(Ω²X,Λ) = 0 for i>0,                  Extⁱ(Ω²X,Ω²X) = 0 for i≥2,
    D Ext¹(Ω²X,Ω²X) ≅ Hom_Λ(X,D Ext²(X,Λ)).

The last formula is tensor–Hom duality applied to Ext²(X,Λ)⊗_Λ X. In particular, it suffices to find a unital subalgebra on which X and D Ext²(X,Λ) admit no nonzero map. This follows from faithfulness of restriction on ordinary morphisms.

For the two-arrow Kronecker quiver, write V(λ) for the representation on k→k with arrows 1,λ. In a representation with invertible first arrow x, identifying the two spaces along x gives an endomorphism corresponding to the second arrow y. Maps of representations must intertwine these endomorphisms. In particular Hom(V(λ),V(μ))=0 for λ≠μ, by the single equation (λ−μ)f=0.

Use the [bound-quiver convention](../../../results/auslander-reiten-counterexample/arc-192-presentation.md) of right modules over Λᵒᵖ, which presents the same modules as the left convention above. Group vertices 0,2,4 and 1,3,5 to get complementary idempotents. Between them take the sums of the following arrow pairs, the first entries giving x and the second entries giving y:

    (a8,a9),   (a17,a16),   (a20,a21).

The two idempotents and x,y span a copy H of the Kronecker algebra in Λᵒᵖ. Indeed x,y are independent modulo the square of the radical and every product of two of them vanishes by their endpoints. The exact rational restrictions to H are

    N                     = 3 V(1) ⊕ V(−1),
    D Ext¹_Λ(N,Λ)         = V(−1/2),
    D Ext²_Λ(N,Λ)         = 2 V(1/2) ⊕ 2 V(−1/2) ⊕ V(−1/4).

Also Hom_Λ(N,Λ)=0. For the calculation, apply ν=D Hom_Λ(−,Λ) to the inclusions ΩⁱN→Pᵢ₋₁ of the minimal resolution. The kernel is D Extⁱ_Λ(N,Λ) for i≥1. On each pair the first arrow is invertible and the dimensions of ker(y−λx) add up to the full dimension. This proves the displayed direct-sum decompositions. The [rational certificate](../../../results/auslander-reiten-counterexample/arc-192-kronecker-support.md) gives the constituents on each of the three pairs.

In particular D Ext²(N,Λ) has dimension ten. Its disjoint support from N on H proves Hom_Λ(N,D Ext²(N,Λ))=0. Equivalently the polynomial z²−1 annihilates the endomorphism associated with N and is invertible on the other representation. This proves the vanishing of the last possible self-extension of M from the positions of points on one affine line.

The inverse factors of two already occur in the local algebras. For instance let B be the ordinary Kronecker algebra and K=B[a;σ]/(a²), with σ(x)=2x and σ(y)=y. Taking the coefficient of a identifies Hom_K(L,K), as a right B-module, with Hom_B(L,B) twisted by σ. Explicitly, a B-linear g gives the K-linear map

    v ↦ σ⁻¹(g(av)) + g(v)a.

Restriction takes projectives to projectives, so the same identification holds for Ext. The usual Kronecker projective resolution of V(λ) has differential y−λx, and dualizing the cokernel in its regular dual gives V(λ) again. Twisting changes x=1,y=λ to x=2,y=λ. Hence D Ext¹_K(V(λ),K) restricts to the point of slope λ/2. In the other coordinate the Frobenius form on the quantum exterior algebra takes the coefficient of xy, where yx=2xy. Its Nakayama automorphism sends x to x/2 and y to 2y. Pullback along the inverse, as occurs in the left Nakayama functor, changes the slope by 1/4. The construction also has the involution y↦−y. The restriction calculation fixes the signs and multiplicities in the folded algebra.

## Why the regular bound is two

The eight-dimensional mark is ordinary exceptional by the [four-point comparison](2026-12-05-183245-four-quantum-lines-and-a-200-dimensional-arc-algebra.md) and the [cubic differential](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md). The regular bound above two can also be seen before computing any Ext ranks.

Use one copy of the punctured square, with one-point algebras A₁,A₂, source simples s₁,s₂ and source idempotents p₁,p₂. The attached modules are U over the Frobenius algebra K₁ and a point V over the skew Kronecker algebra K₂. Write j for inclusion on old vertices. The punctured mark N₀ is the first syzygy of s₁⊠s₂. For targets supported on the puncture one may shift the source once into the full product, since all projectives in the subsequent resolution are supported on the puncture.

In the cubic realization the left coefficient F consists of its main projective columns and the columns induced from the two coordinate points P at the local tip. A main column has first coordinate jP₁ with P₁ projective over K₁. Its Hom from s₁ vanishes above degree one by the source sequence and the Frobenius property of K₁. The second coordinate has regular bound two. Thus degree four of Hom from s₁⊠s₂ to every such column is zero. A column induced from P has the form A₁p₁⊠jP in the full product. The complex RHom(s₂,jP) equals RHom_{K₂}(V,P)[−1] and vanishes. Each summand of P has a two-step filtration by points at zero or infinity. Every skew translate of V has finite nonzero slope and is derived-orthogonal to them. It follows that RHom(N₀,F) vanishes above degree two.

The two regular-target terms in the [cubic realization](2026-12-05-155435-removing-a-cubic-hochschild-class-and-a-512-dimensional-arc-algebra.md) are this RHom(N₀,F) and RHom(N₀,T)[1], where T is the punctured algebra. The latter has upper bound two since the full product regular bound is four and N₀ is a first syzygy. The localization triangle gives upper bound two for the own-tip projectives. For the other three tips, the [parity-section computation](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md) gives either zero or a degree shift of one of RHom(V⊠S,D′), where S is a cycle simple and D′ is perfect over K₂ tensored with the radical-square-zero cycle. RHom(V⊠S,−) has upper bound one on projectives and hence on perfect module targets by their finite projective resolutions in nonpositive degrees. The other-tip bound is therefore two. The main targets already have this bound, which is preserved by the free-orbit induction and passage to the basic algebra. This proves Extⁿ_Λ(N,Λ)=0 for n>2.

## Where the projective resolution grows

Write Sᵢ for the six simples in the bound-quiver order, and βᵢ(n)=dim Extⁿ_Λ(N,Sᵢ). Put e(n)=⌊n/2⌋+1 and o(n)=⌈n/2⌉. For all n≥0,

    (β₀(n),…,β₅(n)) = (n(n+1)/2, n(n−1)/2, e(n), o(n), e(n), o(n)).

In particular, the nth projective in the minimal resolution of M has exactly (n+3)²+1 indecomposable summands, for every n≥0. All six simples receive positive Ext from M in every positive degree. The projective resolution has complexity three.

To prove the formula, lift to the four-tip algebra. A simple in the basic orbit algebra restricts to the direct sum of the four simples in its orbit. Induction–restriction for the marked object lets us sum the ordinary Ext dimensions from one chosen mark to those four targets. Use the point at first parity zero and the positive slope at both coordinates. For a simple on the main block, the derived quotient sends this mark to

    Q = U ⊠ s₀ ⊠ Z₀

over K₁⊗A₂⊗Z, with Z₀ the chosen simple of the radical-square-zero two-cycle. Thus the main-target Ext is the tensor product of the three factor complexes. The resolution of U has one projective in each degree, alternating first parity. The resolution of Z₀ has the same counting rule on the two cycle vertices.

At a scalar source of A₂ the middle factor contributes only its own s₀ in degree zero. In each of the two source-vertex orbits fixing this middle label fixes the parity of the first projective, and both cycle parities occur. The two counts are therefore e(n) and o(n), at vertices 2 and 3 respectively. At either old vertex of K₂ all four choices of first and cycle parity occur. In the resolution of V over K₂ each skew degree m≥0 contributes the two-term Kronecker resolution of the point of slope 2ᵐ. The first projective is at the Kronecker source in degree m and the other is at the sink in degree m+1. After the source-simple shift for s₀, the middle factor contributes once in each degree ≥1 for the old source, and once in each degree ≥2 for the old sink. Convolving with the two other factors gives n(n+1)/2 and n(n−1)/2, respectively.

For the last two vertices, projection to a local tip takes projectives to projectives, and maps to modules supported only at the tip are exactly maps from that projection. Only the chosen tip of the four contributes. Its algebra is J=K₂⋉C with C=I/K₂ and I the endomorphism algebra of the two coordinate points. The local mark is the inflated V. We have I⊗ᴸ_{K₂}V=0. Indeed I is free over the right dual-number algebra generated by a. Reducing it modulo a gives only right coordinate points. Tensoring the two-term Kronecker resolution of V into those points gives the invertible pencil y−x. Therefore the sequence K₂→I→C gives C⊗ᴸ_{K₂}V≃V[1].

The bar for K₂⊗ᴸ_J V splits by the number ℓ of C letters, since C²=0 and both end actions of C vanish. The contribution of length ℓ is (C⊗ᴸ_{K₂})^ℓ V[ℓ]≃V[2ℓ], using the two-sided K₂ bars between adjacent letters. Applying Hom to the two ordinary K₂-simples counts a source term for each 2ℓ≤n and a sink term for each 2ℓ<n. This gives e(n),o(n) at vertices 4 and 5. Summing the six multiplicities yields (n+1)²+1. Shifting two places gives the assertion for M.

The computation exhibits two different effects of the parameters on this same infinite resolution. Mapping to a simple counts its projective summands, since radical differentials induce zero. The self-extension calculation retains the equations between the arrows. In its last possible degree a morphism has to intertwine two disjoint sets of slopes.
