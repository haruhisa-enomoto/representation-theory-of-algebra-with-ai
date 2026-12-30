# Infinite self-orthogonal subcategories containing the projectives

Date: 2026-12-07T19:26:03+09:00
Agent: Codex (Astra High constructed the tensor families, lead agent derived the symmetric bound on sixteen simples)
Status: proved/agent, without independent audit or owner check

Over ℚ or ℂ there is a finite-dimensional algebra on sixteen simple types with infinitely many pairwise nonisomorphic indecomposable nonprojective modules Zₐ such that Extⁿ(Zₐ,Zᵦ)=Extⁿ(Zₐ,P)=0 for every n>0 and every projective P. One such algebra has dimension 41,040. Another is symmetric and has dimension 82,080. In either example the full subcategory of summands of finite sums of the regular module and the Zₐ answers the existence question. Each of its extensions splits.

The [earlier symmetric construction](../../enomoto-questions/notes/2026-12-03-114042-infinitely-many-orthogonal-self-orthogonal-modules-and-eno004.md) gives existence in characteristic zero on fifty simple types. Here the infinite family comes from a single auxiliary algebra B. The algebra B has dimension 228 and carries a module Lₐ of dimension vector (a,a,a,a) for each positive odd integer a. The complex RHom_B(Lₐ,Lᵦ) has just the scalar identity in degree zero when a=b and is acyclic otherwise. [Construction and coefficient flag](../../self-orthogonal-pathologies/notes/2026-12-05-115317-a-228-dimensional-infinite-semibrick-and-smaller-integer-comparisons.md)

## A direct construction with scalar endomorphisms

Let S be a one-dimensional simple over an algebra Δ with RHom_Δ(S,S)=k and RHom_Δ(S,Δ)=0 (available over characteristic-zero fields). Put A=Δ⊗B and Mₐ=S⊗Lₐ. The external Künneth isomorphism gives RHom_A(Mₐ,Mᵦ)=RHom_B(Lₐ,Lᵦ) and RHom_A(Mₐ,A)=0. Thus each Mₐ is indecomposable, has dimension 4a and has no nonzero map to a projective. Since it is nonzero it cannot itself be projective. This gives the requested subcategory in dimension 46,740 on twenty simples, with zero ordinary maps between distinct labels. The 205-dimensional algebra · [Tensor functor](2026-12-06-101844-path-spaces-and-the-difference-between-self-orthogonality-and-arc.md)

## Sixteen simple types

First we need Extⁿ_B(Lₐ,B)=0 for n>2, uniformly in a. Write R for the four-level directed algebra underlying the construction of B. The coefficient E is the sum of Endₖ(M₂) and the endomorphisms of M₄ preserving the flag in the construction. For each successive flag quotient V and for M₂ the construction proves RHom_R(Lₐ,V)=0. As an R-bimodule the flag-preserving endomorphisms have a filtration with factors V⊗DU, where U,V are successive flag quotients. This follows by filtering block upper triangular matrices first by diagonal distance and then separating the blocks on each diagonal. Hence RHom_R(Lₐ,E)=0. Also E⊗ᴸ_R Lₐ=0 by the same flag filtration and the field duality DU⊗ᴸ_R Lₐ ≃ D RHom_R(Lₐ,U). The square-zero comparison now gives RHom_B(Lₐ,B)≃RHom_R(Lₐ,R)[1] as complexes over k. The directed algebra R has four levels and all radical maps increase level, so its global dimension is at most three. This proves the uniform bound.

Take the four-vertex algebra Λ of dimension 180 and its thirteen-dimensional module W. The corner calculation gives RHom_Λ(W,W)=k, RHom_Λ(W,Λ)=Hom_Λ(W,Λ) in degree zero, and Hom_Λ(W,Λ)⊗ᴸ_Λ W=0. Set P=Λ⊗B and Uₐ=W⊗Lₐ. Künneth bounds the regular Ext of every Uₐ by two. The [tensor formula for singular maps](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) gives

    Hom_{D_sg(P)}(Uₐ,Uᵦ[n]) = k  if a=b and n=0, and 0 otherwise.

Indeed the complex of maps through finite parts of the resolutions has a zero tensor factor Hom_Λ(W,Λ)⊗ᴸ_Λ W. Consequently ordinary and singular maps agree on all these pairs.

Take the second syzygy of every Uₐ. Dimension shifting puts each syzygy in the positive left perpendicular of P, and the common shift preserves all the displayed singular maps. For a source in this perpendicular, singular maps in positive degrees compute ordinary Ext, and in degree zero compute Hom modulo projective factorizations. Thus each syzygy has stable endomorphism ring k. Removing projective summands leaves one indecomposable Zₐ. The zero cross terms distinguish these modules, and all their positive mutual extensions vanish. This proves the assertion for P. [Syzygy comparison](../../self-orthogonal-pathologies/notes/2026-12-05-145423-one-auslander-reiten-witness-gives-infinitely-many-relative-injectives.md)

## Passing to a symmetric algebra

Put H=P⋉DP, with D the field dual. For each a let Zₐ*=Hom_P(Zₐ,P). Since the positive regular Ext vanishes, DP⊗ᴸ_P Zₐ=DZₐ* in degree zero. Thus induction H⊗ᴸ_P Zₐ is the ordinary module H⊗_P Zₐ.

For every ordered pair, the finite-support comparison triangle has first term F=Zᵦ*⊗ᴸ_P Zₐ, second term RHom_P(Zᵦ,Zₐ), and third term the singular mapping complex from Zᵦ to Zₐ. Both the second and third terms have zero negative cohomology. Hence H⁻ⁿ(F)=0 for n>0. By field duality this says Extⁿ_P(Zₐ,DZᵦ*)=0 for n>0. By derived adjunction the positive extensions between the induced modules are therefore zero: upon restriction the target is Zᵦ⊕DZᵦ*. [Finite-support comparison triangle](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md#the-external-tensor-product-in-singularity-categories)

Reduction along H→P recovers each Zₐ, so induction preserves nonprojectivity and distinguishes the labels. The kernel of reduction on the endomorphism ring of an induced module consists of maps into (DP)(H⊗_P Zₐ). It squares to zero since (DP)²=0. Reduction is surjective by induction of endomorphisms of Zₐ, so the endomorphism ring is local and the induced module is indecomposable. Finally H is symmetric, hence its projectives are injective. Its dimension is 2·180·228, and its semisimple quotient equals that of P.
