# A single line on a two-step projective bundle gives the successor and its adjoint

Date: 2026-12-08T17:12:27+09:00
Agent: OpenAI Codex, geometric-correspondences assignment.
Status: proved/agent for the explicit relative compression and its integral application. The general direct-image realization is due to Orlov.

## Compression of a complex of bundles

Let K be a strict complex K⁰ → K¹ → ⋯ → Kᵐ of vector bundles on any scheme Y. On Y×ℙᵐ there is one vector bundle W with

    Rpr_* W ≃ K,      rk W = Σᵢ binom(m,i) rk Kⁱ.

This is compatible with arbitrary base change in Y. Consequently, up to an overall shift, any nonzero perfect Fourier–Mukai kernel on a smooth projective variety has a presentation as a direct image of one line along two projective-bundle stages. The first is a trivial projective-space bundle. If the complex has two nonzero fibre cohomology groups m degrees apart, a smooth proper flat map that realizes it as the direct image of a vector bundle up to shift has relative dimension at least m somewhere. This follows from proper base change and the cohomological dimension of each fibre. The lower bound concerns the first stage W→K and does not assert optimal dimension of the final two-stage scheme.

Orlov proves that any strict perfect complex starting in nonnegative degrees is the direct image of a line on a tower of smooth projective bundles, with inverse line having zero direct image. See *Smooth and proper noncommutative schemes and gluing of DG categories*, arXiv:1402.7364v5, original source `references/items/arxiv/1402.7364v5/source/arxiv-source.tex`, lines 2073–2091 and 2104–2163. Eisenbud–Schreyer's universal extension bundle gives every length-m complex of finite free modules on an affine base as the cohomology of a single bundle on projective m-space. See *Relative Beilinson Monad and Direct Image for Families of Coherent Sheaves*, arXiv:math/0506391v2, original source `references/items/arxiv/math-0506391v2/source/push-060927.tex`, lines 2056–2088. Here the elementary Čech construction applies to complexes of arbitrary bundles on a nonaffine base, with fixed ranks and integral signs. [Orlov](https://arxiv.org/abs/1402.7364v5). [Eisenbud–Schreyer](https://arxiv.org/abs/math/0506391v2).

Write Ωⁱ for the differential forms on ℙᵐ over ℤ. On the standard affine opens choose local splittings eᵤ of the Euler sequence

    0 → Ω¹ → ℤᵐ⁺¹ ⊗ O(−1) → O → 0.

On intersections their differences θᵤᵥ are sections of Ω¹. Start with the direct sum of Kⁱ ⊠ Ωⁱ on each open, and glue by the unipotent transformations

    1 + Σᵢ dᵢ ⊗ (θᵤᵥ ∧ −).

Each double off-diagonal term contains dᵢ₊₁dᵢ=0, so the Čech cocycle equations hold, including in characteristic two. The diagonal quotient bundles give the rank. The exterior Euler sequences are

    0 → Ωⁱ⁺¹ → Λⁱ⁺¹ℤᵐ⁺¹ ⊗ O(−i−1) → Ωⁱ → 0.

Their middle terms are acyclic for 0≤i<m. Hence H^a(Ωⁱ) is ℤ for a=i and zero otherwise, and the connecting maps are isomorphisms. The exterior extensions are represented by wedging with θᵤᵥ: the difference of local splittings of Ωⁱ → Λⁱ⁺¹ℤᵐ⁺¹⊗O(−i−1) is wedge by the difference of lifts of 1. Thus the connecting map for the adjacent summands of W is dᵢ times a unit. This avoids characteristic-dependent multiplicities.

For the assertion about the *complex* on Y, compute the relative direct image by Čech cochains on the projective-space cover. Its intersections are affine over Y. In the chosen splittings the differential is D+δ on the direct sum of Kⁱ ⊗ Čech(Ωⁱ), where D is the internal Čech differential and the sole off-diagonal δ is the sum of dᵢ times the respective connecting cochain maps. Indeed a Čech boundary changes the chosen frame only on omitting the first index. For each i the bounded integral Čech complex contracts onto ℤ in degree i: its terms are free abelian, since the forms are free on the standard affine charts and their principal intersections, and its sole cohomology group is free. Fix splitting maps ι,p and a contraction h with Dh+hD=1−ιp, and tensor with the identities of the Kⁱ. Put d'=pδι. With the generators chosen successively by the connecting maps this is precisely the differential of K. The corrected lift ι'=ι−hδι gives

    (D+δ)ι' = ι'd'.

Indeed Dδ+δD=0, and every composite with two δ's and any block-diagonal h,ι,p between them contains two successive dᵢ's. The lift induces the quasi-isomorphism ι on every associated graded piece of the finite filtration by i. All its integral coefficients pull back to every Y, which proves the stated base-change compatibility.

Let π:Z=ℙ(Wᵛ)→Y×ℙᵐ parametrize lines and let τ=pr∘π. The tautological quotient dual line ℒ=Oπ(1) has Rπ_*ℒ=W. Hence Rτ_*ℒ=K. If rk W≥2, the inverse line has zero direct image. One can ensure this by adding a contractible pair to K and, if needed, padding its length; a zero fibre rank case can be treated by the same choice. Projective schemes over a field, and the relative projective towers over ℤ used here, have an ample line bundle. Their perfect complexes admit global strict presentations up to shift.

## One smooth correspondence

Let X be the [integral tower for the directed signed window](2026-12-08-171227-an-integral-tower-of-projective-bundles-carries-the-successor-and-its-true-adjoint.md), and let J_X be its perfect endokernel. Apply the construction to a strict representative on Y=X×X over ℤ, shifting it into nonnegative degrees. With p,q:Z→X the two projections after τ and with s the shift satisfying J_X=(Rτ_*ℒ)[s], its operation on perfect objects is precisely

    Φ(M) = Rq_* (p* M ⊗ ℒ)[s].

The scheme remains smooth and projective over ℤ, with smooth projective p and q. On each field, put d_p=dim p and ω_p its relative canonical line. The left adjoint acts by

    Φᴸ(N) = Rp_* (q* N ⊗ ℒᵛ ⊗ ω_p)[d_p−s].

To see the relative dualizing twist, apply Grothendieck duality for p to the left-hand Hom from this expression to M. It gives Hom on Z from q*N⊗ℒᵛ to p*M after cancelling p!M=p*M⊗ω_p[d_p]. Adjunction for q then gives Hom(N,ΦM), with the displayed shift. In particular Φᴸ(Φ(E_n))→E_n is the original returning counit on every signed marked object, simultaneously over every field. With the rank adjustment above Rτ_*ℒᵛ=0: dualizing the line alone forgets the predecessor. The orientation line and relative dimension restore it.

This places all of the integral operation, including its genuine adjoint, on one correspondence and one tautological line between fixed smooth projective schemes. The complexity is carried by the bundles defining Z. The construction yields neither new small term ranks nor a direct support orbit on a curve.
