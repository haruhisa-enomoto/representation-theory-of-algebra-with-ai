# Homological quotients of symmetric algebras and infinite self-orthogonal generators

Date: 2026-12-07T20:16:04+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let k have characteristic zero. Every finite-dimensional k-algebra B is a homological quotient of a symmetric algebra H of dimension O(dim B). Inflation keeps the underlying vector spaces, preserves Hom and every positive Ext, and takes every nonzero finite B-module to a nonprojective H-module. In particular any infinite self-orthogonal family in mod B gives a self-orthogonal subcategory in mod H containing all projectives and infinitely many nonprojective indecomposables. The construction applies to families with nonzero maps between distinct members as well as to semibricks.

## From the first stable point to an arbitrary self-orthogonal subcategory

**Transfer theorem.** Let L be a finite-dimensional algebra over a field k. Suppose a finite L-module X has graded endomorphisms in the singularity category equal to k in degree zero and zero in all other degrees, and Extⁱ_L(X,L)=0 for i>d for some d≥0. There is a finite-dimensional algebra Δ and a one-dimensional Δ-module S, depending only on (L,X,d), with the following property. For every finite-dimensional k-algebra B and every subcategory 𝒞 of finite B-modules satisfying Extⁱ_B(U,V)=0 for all U,V in 𝒞 and all i>0, put A=Δ⊗ₖB. Then

    add(A, {S⊗ₖU : U in 𝒞})

is self-orthogonal and contains every projective A-module. Each nonzero indecomposable in 𝒞 gives a nonprojective indecomposable ARC witness, and distinct isomorphism classes give distinct witnesses. Thus an infinite family over one B gives an infinite family over one A. The theorem allows arbitrary global dimension of B and arbitrary projective dimensions in 𝒞.

**Proof.** Set M=Ωᵈ_L X. Dimension shifting gives Extⁱ_L(M,L)=0 for i>0. For a source with this vanishing, positive Ext agrees with singular Hom and degree-zero stable Hom agrees with degree-zero singular Hom. Since M is a shift of X in the singularity category, it is nonprojective, has stable endomorphism ring k, has zero positive self-Ext and has no negative singular self-maps. Put Δ=End_L(L⊕M)ᵒᵖ, let e project onto L, and take S=Δ/ΔeΔ. The endomorphism-algebra theorem gives RHom_Δ(S,S)=k and RHom_Δ(S,Δ)=0, including degree zero. Fable’s first point supplies X with d=3 over ℚ. [Syzygy comparison](../../self-orthogonal-pathologies/notes/2026-12-05-145423-one-auslander-reiten-witness-gives-infinitely-many-relative-injectives.md) · [Endomorphism-algebra theorem](2026-12-06-110247-phantom-singularities-stratifying-simples-and-subbimodule-compression.md#1-stratifying-endomorphism-recollements-and-universal-simple-witnesses) · [Fable’s first point](../../../results/auslander-reiten-counterexample/arc-sop-hidden-theories-fable.html)

Now write F(U)=S⊗ₖU. Künneth gives Extⁱ_A(F(U),F(V))≅Extⁱ_B(U,V) and Extⁱ_A(F(U),A)=0 for every i≥0. The first identity in degree zero makes F fully faithful. The second in degree zero precludes projectivity for nonzero F(U), since any nonzero finite projective maps nontrivially to A. The positive-degree identities give self-orthogonality after adjoining A. This tensor step alone applies whenever a pair (Δ,S) with these two derived Hom properties is given. The following symmetric construction applies to the same one-dimensional S.

## The quotient

Use finite left modules. The input is a finite-dimensional algebra Δ with a character χ: Δ → k whose simple S satisfies RHom_Δ(S,S) ≃ k and RHom_Δ(S,Δ) = 0. The 205-dimensional algebra supplies this in characteristic zero. The argument works over any field admitting such an input. Set

    R = Δ ⊗ₖ B,       H = R ⋉ DR,       D = Homₖ(−,k).

Use the quotient H → R → B given by projection followed by χ ⊗ 1. For a B-module X let X′ be its inflation. As an R-module it is S ⊗ X. Künneth identifies RHom_R(X′,Y′) with RHom_B(X,Y) and gives RHom_R(X′,R) = 0. Dualizing a resolution by finitely generated projectives gives DR ⊗ᴸ_R X′ = 0. The action map H ⊗ᴸ_R X′ → X′ is therefore an isomorphism. Indeed on restriction to R its source splits as X′ ⊕ (DR ⊗ᴸ_R X′) and the action is projection. Derived adjunction now gives

    Extⁿ_H(X′,Y′) ≅ Extⁿ_B(X,Y)                     (n ≥ 0).

These are the maps induced by inflation, as both identifications use the action and restriction maps. Taking X = B and Y = DB and dualizing gives Tor_n^H(B,B) = 0 for n > 0. The degree-zero multiplication B ⊗_H B → B is an isomorphism since H → B is onto. Thus the quotient is homological.

Every map X′ → H lands in DR: composing with the projection to R gives an R-linear map X′ → R, necessarily zero. Every H-map H → Y′ kills DR, since DR acts by zero on Y′. Thus all maps between inflated modules factoring through projectives vanish. A nonzero X′ cannot be projective, and its ordinary and stable endomorphism rings agree. Finally H is symmetric by the usual trivial-extension pairing, so Extⁿ_H(X′,H) = 0 for n > 0. This proves the assertion about adjoining the projectives.

## Three choices of modules

* **Symmetric powers.** Over ℚ or ℂ take the [four-simple algebra of dimension 228](../../self-orthogonal-pathologies/notes/2026-12-05-115317-a-228-dimensional-infinite-semibrick-and-smaller-integer-comparisons.md). The labels are Sym²ʲ(k²) for j ≥ 0. The corresponding modules have the same vector space at each of four vertices, scalar endomorphisms and zero Hom between distinct labels. All positive Ext vanish on all pairs. The symmetric algebra H has dimension 93,480 and twenty simple types, because the inputs are split basic and the ideal DR is square-zero. Its witnesses have dimensions 4, 12, 20, … and precisely the original action through B.
* **Centered intervals.** Take the [eight-simple algebra of centered type A intervals](../../self-orthogonal-pathologies/notes/2026-12-05-140243-finite-global-dimension-bricks-from-centered-type-a-intervals.md) over ℚ or ℂ, using its left-module presentation. An interval has vectors eᵢ for −j ≤ i ≤ j, a weight operator h eᵢ = i eᵢ, a shift x eᵢ = eᵢ₊₁ zero at the right endpoint, and a marked middle vector e₀. The cited eight-simple ordinary realization gives scalar bricks with one-dimensional Hom for **every** ordered pair and vanishing positive Ext. Its symmetric H has forty simple types. Even the maps between distinct interval labels survive modulo projectives.
* **Projective planes.** For a prime p take the augmentation subspace of the permutation representation on the points of the projective plane over 𝔽ₚ. It has dimension p(p+1). Double transitivity gives two orbits on ordered pairs of points, so removing the constants leaves an absolutely irreducible representation over ℚ or ℂ. The [finite-image realization for SL₃(ℤ)](../../self-orthogonal-pathologies/notes/2026-12-05-154931-finite-projective-planes-give-an-infinite-self-orthogonal-semibrick.md) puts these representations into a single ordinary algebra B, preserving Hom and giving zero positive Ext between them. Inflating to H gives one symmetric algebra for all primes. The number p(p+1) is the dimension at each old vertex of B.

If a cited family is presented by right modules, take its coefficient algebra opposite before applying the construction.
