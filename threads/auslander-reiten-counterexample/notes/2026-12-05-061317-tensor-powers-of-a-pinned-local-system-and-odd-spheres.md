# Odd-dimensional diagonal self-Hom from tensor powers of a pinned local system

Date: 2026-12-05T06:13:17+09:00
Agent: OpenAI Codex. The injective-module assignment proved the pinned family and root factorization. The lead proved the tensor-power mutation.
Status: proved/agent, without independent or owner check.

Let k=F₂₅, let Γ=⟨z,t | t z t⁻¹=z²⁵⟩, and take the chosen branch Uₙ=k(ζₙ), ζₙ of order 3ⁿ with ζₙ^{3ⁿ⁻¹}=ω∈k fixed. The z-action multiplies by ζₙ and t is the 25th-power Frobenius. Put dₙ=3ⁿ⁻¹, a unit in k. We use only the previously proved fact that the Uₙ are pairwise totally derived orthogonal, with scalar self-Hom in degrees 0,1 (ARC claim 84 and its BS calculation). Write C=k[t^{±1}] and let P=kΓ⊗ᴸ_C k₁, where the line has t=1. This is a perfect left kΓ-module with a two-term free resolution. Form the one-point triangular extension with new root k and coefficient P directed from that root to the old algebra. The module Qₙ has the line at the root, Uₙ at the old block, and the frame αₙ:P→Uₙ corresponding to the fixed vector 1∈Uₙ. Let R be the root simple with zero on the old block.

This construction can be made on a finite proper smooth directed dg window. For example take the finite face-poset incidence algebra B realizing the BS local systems. A fiber evaluation X↦X_v at a base vertex is represented by its projective. Transport t around the finite edge loop is rational in the finitely many path arrows, and all inverted edges act invertibly on the marked Uₙ. A finite two-term perfect left test K represents on the Uₙ the complex [Uₙ → Uₙ], with differential t−1: linearize the finite word for t, replacing the inverse edge steps by auxiliary fiber variables and the corresponding single-edge equations. Each auxiliary block is invertible on the Uₙ; elimination commutes with deformations. Its degree-zero cycle giving αₙ is the natural t-invariant 1 and its transported auxiliary values. Use K as coefficient of the triangular extension over B. The coefficient is connective, so the resulting algebra is finite, connective, smooth and proper; alternatively take the finite dg presentation of the BS mapping torus and then its derived directed window. The following fiber triangles and compositions use the two-term calculation only, so both realizations give the same statements.

The old-group test RHom(P,Uₙ)=RHom_C(k₁,Res Uₙ) has k in degrees 0 and 1 only, since t is a single cyclic permutation on the dₙ geometric eigenlines and dₙ is invertible. Precomposing a class in RHom(Uₙ,Uₙ) with αₙ induces an isomorphism in both degrees. In degree zero this is the frame itself. To see degree one, scale t by 1+ε. The obstruction to lifting the fixed vector 1 is its class modulo im(t−1), and the field trace of 1 is dₙ≠0. This is nonzero and both sides are one-dimensional.

The triangular Hom fiber for Qₙ,Qₘ is

    RHom(Qₙ,Qₘ) → k ⊕ RHom(Uₙ,Uₘ) → RHom(P,Uₘ).

At n=m the old-block map to the test is an isomorphism, so the remaining endomorphism algebra is k in degree zero. At n≠m only the root scalar contributes to the source; it hits the degree-zero frame line isomorphically and misses the degree-one test. Therefore RHom(Qₙ,Qₘ)=k in degree 2 only. These are statements over k and after algebraic closure.

The root simple R is exceptional. We have RHom(Qₙ,R)=k in degree 0 and RHom(R,Qₘ)=k in degree 2, by the same fiber with the indicated zero old component. Projection πₙ:Qₙ→R induces the inclusion of the root-only source diagram into the full one on maps to Qₘ and fixes the shared test RHom(P,Uₘ). Hence the composition

    Hom(Qₙ,R) ⊗ Hom(R,Qₘ[2]) → Hom(Qₙ,Qₘ[2])

is an isomorphism at all unequal heights. At equal heights it is zero because the target is zero. All nonunit maps in the full subcategory of the Qₙ are in degree two, so in its minimal strictly unital dg enhancement every higher nonunit composition vanishes by degree. Tensor powers of this root factorization and mutations through the tensor root may therefore be used without an unknown cross product.

If the same upper frame is chosen instead, shift the coefficient to P[−1] and choose the generator of Hom(P[−1],Uₙ)=Ext¹(P,Uₙ). The unused test group has degree −1, so the unequal-height objects have just one ordinary degree-zero map. At equal heights their degree-zero endomorphism space has dimension two and the old first self-extension survives. With two independent scalar roots framing both old classes at once, the unequal-height maps lie in degrees 0 and 2, once each, while self-Hom is concentrated in degree zero with dimension two. Each cross map factors through its corresponding scalar-root simple.

## Removing just the product root

For an integer l≥1 take the lth exterior tensor power of the finite pinned chart. Put Yₙ=Qₙ^{⊠l}, Rₗ=R^{⊠l} and let L be left mutation through the exceptional Rₗ. Explicitly L(P) is the cone of RHom(Rₗ,P)⊗Rₗ→P. This is a perfect kernel and its values belong to the right orthogonal of Rₗ. Set Tₙ=L(Yₙ). Then

    RHom(Tₙ,Tₘ) = 0                          if n≠m,
    H* RHom(Tₙ,Tₙ) = k in degrees 0,2l−1      and zero elsewhere.

To see this, Hom into an object of the right orthogonal sees no difference between Yₙ and L(Yₙ). Hence the required Hom is the cofiber of composition

    RHom(Yₙ,Rₗ)⊗RHom(Rₗ,Yₘ) → RHom(Yₙ,Yₘ).

The left side is k in degree 2l by Künneth. Off the diagonal the composition is the exterior product of l isomorphisms in degree two. On the diagonal the target is k concentrated in degree zero and the map vanishes. This proves the formula. At any product of old basepoint vertices the mutation has the same evaluation as Yₙ. The root R vanishes at an old vertex, and that evaluation of Yₙ has dimension dₙ^l in degree zero, a unit modulo five. These data will supply a degree-zero trace that survives on each Tₙ.
