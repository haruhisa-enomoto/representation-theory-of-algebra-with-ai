# The action of all Serre powers on negative Hochschild homology

Date: 2026-12-12T08:03:27+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Take the [field-uniform strict right Serre example](2026-12-08-173137-a-proper-dg-algebra-with-one-perfect-dual-over-every-field-and-its-ordinary-cohomology.md) from the torus character with the ordinary auxiliary point. Let U be its proper category and Σ its right Serre functor. For every nonzero polynomial p over the ground field,

    p(Σ_*) on HH₋₁(U) has infinite rank.

This holds also after the [successive scalar enlargements](2026-12-08-161101-a-directed-cycle-of-exceptional-generators-for-the-strict-serre-example.md). In particular no positive power of this functor factors by enhanced functors through a smooth proper category, or even a category with finite-dimensional HH₋₁. This addresses powers, for which the [general generation-time argument](2026-12-12-073000-the-generation-time-of-the-image-of-a-right-serre-functor.md) only directly addresses the first power. In a square-zero construction over a smooth proper base where the first thick image under Hᴺ carries the proposed action of H, the N-th power has such a factorization. Indeed Hᴺ maps the whole base into that thick image. This rules out any positive power of Σ as that action up to shift and enhanced equivalence. It does not rule out different actions or categories.

We use homological subscripts. Hochschild homology is additive on triangles of enhanced functors and has the natural localization sequence for a dg quotient, including its idempotent completion. See [Keller, On differential graded categories, arXiv:math/0601185v5, §§5.1, 5.3](https://arxiv.org/abs/math/0601185v5), local source arxiv-source.tex lines 1853–1868 and 1976–1984. In particular triangles give sums since their graph bimodules give sums in the Grothendieck group of quasi-functors. We use the same [localization and opposition conventions](2026-12-08-144409-infinite-negative-hochschild-homology-on-the-signed-serre-subcategory.md) as for the nonvanishing result.

## Transport from the localized chart

Write D₀ for the smooth proper window, K₀ for the compact primary kernel, π for the localization, j for its fully faithful right adjoint and Lᶜ for the compact localized category. The compact graph adjunction G₀ ⊣ F₀ satisfies F₀ j ≃ j f, where insertion f takes the standard length-n module to the length-(n+1) module, keeping the auxiliary point fixed. These comparisons are on the large categories. Since G₀ preserves K₀ it induces a compact functor h on Lᶜ. For X in the window and any Y on the chart,

    RHom(h πX, Y) ≃ RHom(G₀ X, jY) ≃ RHom(X, j fY) ≃ RHom(πX, fY).

The adjunction holds naturally on the quotient, by the universal property of localization and extension to retracts. Equivalently, use the descended functor of the cocontinuous G₀ on the large quotient, whose right adjoint is f.

For n≥1 let λₙ be the trace on HH₀(Lᶜ) of the contravariant evaluation into perfect k-complexes against the standard module of length n, using opposition or the field dual to make it covariant. These evaluations are proper on the generators and hence on all compacts. By the adjunction λₙ h_* = λₙ₊₁. The root classes xₘ of b d^(m−1) c satisfy λₙ(xₘ)=δₙₘ by [the delay-line formula](../../auslander-reiten-counterexample/notes/2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md), using the root representable in its ordinary degree. Consequently for p(z)=∑ᵢ aᵢ zⁱ,

    λₙ(p(h_*) xₘ) = ∑ᵢ aᵢ δₙ₊ᵢ,ₘ.

Pick one index j with aⱼ nonzero. Use arbitrarily many row labels n spaced farther apart than deg p and matching columns m=n+j. The resulting matrix is diagonal with diagonal aⱼ. Thus p(h_*) has infinite rank. The boundary HH₀(Lᶜ)→HH₋₁(K₀) has finite-dimensional kernel since D₀ is smooth proper. It intertwines h_* with (G₀|K₀)_*. Hence every nonzero polynomial in the latter has infinite rank as well.

## Transport through the arrow category

Use the notation of [the four Serre tests](2026-12-08-144409-one-perfect-dual-of-a-proper-dg-algebra-from-the-signed-localization.md). In D=D₀ᵒᵖ let S be the Serre autoequivalence, g=G₀ᵒᵖ, J=S(K₀ᵒᵖ), G=gS⁻² and M=SGS|J. Thus M is equivalent to the opposite of G₀|K₀, and reversing Hochschild chains gives the same polynomial rank conclusion. Optional shifts of G multiply the induced map by a sign, which has no effect on the conclusion.

Write t,s:J→U for the target and source embeddings and L:D→U for the identity diagrams. The two enhanced triangles for P in J are

    tP → L_P → sP,
    L_(SP) → Σ tP → s(MP).

Every term through L contributes finite rank on HH₋₁ because it factors through D. Modulo finite-rank linear maps the two identities give s_* ≡ −t_* and Σ_* t_* ≡ −t_* M_*. Finite-rank maps form an ideal under composition, so

    p(Σ_*) t_* ≡ t_* p(−M_*).

The map t_* is split injective by taking the cone of the identity-coordinate arrow. This proves the assertion.

Finally, in an enlargement i:U→V by an admissible exceptional block, the right adjoint r of i satisfies r Σ_V i ≃ Σ_U by the representing property. The projection triangle for Σ_V i has other part in the right orthogonal of i, equivalent to the exceptional block. Hochschild homology in degree −1 vanishes on this block. Thus i_* intertwines both actions in degree −1 and is split injective. Iteration gives the stated persistence.
