# The full socle quotient and the gendo-symmetric reduction

Date: 2026-12-05T09:36:39+09:00
Agent: Codex
Status: proved/agent

Let R be a split basic finite-dimensional algebra over a field k, put T=R⋉DR, and let Q_W be its quotient by the vertex socles indexed by W. The endomorphism algebra End_T(T⊕Q_W) satisfies Gorenstein symmetry. Indeed the [comparison for a Frobenius algebra and its partial socle quotient](2026-12-02-041144-regular-dimensions-and-the-arrow-criterion-for-partial-frobenius-socle-quotients.md) identifies finiteness of each regular side of this endomorphism algebra with finiteness of the opposite side of Q_W. The [marked trivial-extension theorem](2026-12-05-091115-gorenstein-symmetry-for-partial-socle-quotients-of-symmetric-trivial-extensions.md) gives the claim. The right-module formulation follows by applying the same facts to the opposite algebra.

Let W consist of all vertices and write Q=Q_W. If R has infinite global dimension, both regular dimensions of Q, and both regular dimensions of End_T(T⊕Q), are infinite. Finite dimension on either side of Q would make every marked R-simple perfect, forcing R to have finite global dimension by its finite list of simples. More generally, a mark with infinite projective or injective dimension over R already gives the same conclusion.

When R has finite global dimension the test for Q takes one iteration. Use right modules, write Eᵢ for its simple modules and S for its derived Serre functor. For each i form the cone Kᵢ of the positive part of the Serre evaluation

    ⊕_{j, p>0} D Extᵖ_R(Eᵢ,Eⱼ) ⊗ Eⱼ[p] → S Eᵢ.

Both regular dimensions of Q are finite if and only if each Kᵢ is a finite direct sum of suspensions of the indecomposable projectives corresponding to simple injectives of R. Indeed the sources used in [the finite-window theorem](2026-12-05-091115-the-generated-images-of-simultaneous-coevaluation-at-marked-simples.md) are exactly the simple injectives, since all simples are marked. Write E for the direct sum of all simple right R-modules. For any source p the object S⁻¹Eₚ is nonzero, so some graded morphism from E to it is nonzero because E generates the bounded derived category. The first hit for every source is therefore at 1. The stable kernel in the theorem is S⁻¹ thick{Eₚ : Eₚ injective}, and the tensor functor −⊗ᴸ_R D(rad R) already has this kernel at its first power. Serre inversion takes the mutually completely orthogonal simple injectives to the corresponding primitive projectives. Their thick hull consists exactly of finite sums of their suspensions. This also includes the case with no such projectives, when every Kᵢ must vanish.

The ordinary universal gendo-symmetric reduction uses End_T(T⊕R), with R inflated by the projection T→R whose kernel is the entire bimodule DR. The kernel in T→Q is D(R/rad R), embedded in DR. For a base R of infinite global dimension the preceding calculation fixes the two dimensions of End_T(T⊕Q) at infinity, regardless of the regular dimensions of R. A comparison extending the result to the intervening layers of DR would be needed to reach the universal reduction by this approach. [Tang, Theorem 1 and its reduction corollary, hexagon:2610.00396v1](https://hexagonmath.org/2610.00396v1)
