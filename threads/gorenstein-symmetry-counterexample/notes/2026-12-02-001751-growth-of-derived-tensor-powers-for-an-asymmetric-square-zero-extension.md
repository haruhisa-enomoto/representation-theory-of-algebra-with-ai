# Growth of derived tensor powers for an asymmetric square-zero extension

Date: 2026-12-02T00:17:51+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check pending.

Let R be a finite-dimensional k-algebra with Rᵉ=R⊗ₖRᵒᵖ of finite global dimension, and let X be an ordinary finite bimodule. This hypothesis includes split finite-dimensional bases of finite global dimension: over a separable semisimple quotient, the simple bimodules after splitting are external products of simples, and tensoring their projective resolutions gives a finite bound. Put Xₙ=X⊗ᴸ_R⋯⊗ᴸ_R X with n factors, and Λ=R⋉X. If just one regular injective dimension of Λ is finite, then

    lim (n→∞) ∑ⱼ dimₖ Hʲ(Xₙ) = ∞.

Thus even a bounded subsequence of total cohomology dimensions excludes the targeted asymmetry, without any bound on cohomological shifts. The argument works for a bounded perfect bimodule complex whenever its tensor functor has the late outgoing comparison and its thick images descend strictly. An autoequivalence can also have growing powers, so growth alone is only a necessary condition.

## An open test with the coefficient as parameter

Let F_T=T⊗ᴸ_R− act on D=per R, with left adjoint L_T. For a fixed perfect left complex Z consider the property that the unit

    Z → F_T L_T Z

is an isomorphism. Regard the differentials of T as parameters on a variety of complexes with fixed bounded graded terms, each term a fixed finitely generated projective bimodule. The property is open on this variety. The left adjoint is given by the complex of right R-linear duals of T with values in R, tensored on the left. In a fixed projective model the coevaluation is given by the identity of T, and the resulting cone at Z is a bounded family of complexes of vector spaces of fixed dimensions with algebraic differentials. Acyclicity is open, by rank of the differentials. This argument also allows a product of finitely many varieties of complexes and their direct sum.

Shifting individual direct summands of T does not change this property at any Z. Indeed for T=⊕Tᵢ, F_T L_T Z is the sum of all Fᵢ Lⱼ Z. The unit is the sum of the individual units in the diagonal terms, with zero components in the off-diagonal terms. Shifts cancel in each diagonal term, and they only shift the off-diagonal terms. Thus the map is invertible exactly when its diagonal part is invertible and every off-diagonal term vanishes. This justifies ignoring shifts separately on the parameterized bimodule summands.

## Why a bounded subsequence gives a contradiction

Write F=F_X and Cₙ=thick(FⁿR). Use the orientation with finite left dimension, taking opposites if necessary. By the [regular comparison](2026-12-01-231905-periodic-words-in-a-split-square-zero-coefficient.md#the-comparison-to-test), there is N such that F preserves all graded maps from C_N to arbitrary targets. Hence for every n the counit (Fⁿ)ᴸFⁿP→P is invertible for P∈C_N. The adjunction triangle identity implies that the unit of (Fⁿ)ᴸ⊣Fⁿ at Z=FᵐR is invertible whenever m≥n+N. In the other direction, if that unit is invertible then FᵐR belongs to Cₙ, since the target of the unit lies in the image of Fⁿ. Strict descent makes the unit noninvertible for every n>m. This uses the actual unit, not only the Euler classes of its two terms.

Suppose infinitely many Xₙ have total cohomology dimension bounded by b. Each decomposes into at most b indecomposable complexes in per(Rᵉ). Up to independent shifts of these summands, they can all be represented on a finite list of bounded graded projective terms. Here are details of the boundedness. Write d for the global dimension of Rᵉ. A cohomology gap between consecutive nonzero degrees i<j of width j−i>d+1 splits a complex into its two truncations: all possible maps from the upper to the shifted lower truncation vanish by dévissage and the Ext bound d. Each indecomposable therefore has shifted cohomological amplitude at most (b−1)(d+1). Modules of dimension at most b have length-d projective resolutions with a uniform bound on every term, obtained by taking a free cover of bounded rank at each step and bounding the dimension of its kernel. Resolving the successive cohomologies and forming the truncation triangles gives uniformly bounded projective models of the complexes. A bound on projective dimensions as vector spaces permits only finitely many isomorphism classes of their terms, by Krull–Schmidt. Taking a subsequence and choosing identifications of terms gives points tₙ on a single finite-type product of complex varieties. Its points represent Xₙ after removing the individual shifts as above.

The Zariski closures of the tails of this subsequence stabilize by Noetherianity. Fix an index n after stabilization and put m=n+N. The open unit test with Z=FᵐR contains tₙ. It misses every tⱼ in the same subsequence with j>m, by the strict-descent test and shift invariance. This contradicts the fact that tₙ lies in the closure of that later tail. Thus every finite bound is eventually exceeded. The argument only uses the topology on parameter points over k and applies equally after base change. Opposite algebras reverse the tensor factors and preserve the total cohomology dimensions, proving the other orientation.
