# Thread: extriangulated-triangulated-embedding

Status: resolved (unrestricted realization refuted at `proved/agent`; published as [`hexagon:2611.00805v2`](https://hexagonmath.org/2611.00805v2), Palomar `PALOMAR-2026-11-22-000005`); Hom-finite assertion refuted 2026-12-31 at `proved/agent`
Campaign outcome: explicit essentially small counterexample
Last updated: 2026-12-31T21:10:18+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)

## Current answer

**Hom-finite input also fails in general.** [Claim 42](notes/2026-12-31-210811-a-hom-finite-extriangulated-category-with-no-triangulated-embedding.md) gives a small idempotent-complete example over k = 𝔽_p(xᵖ,yᵖ) with just four indecomposables, finite-dimensional Hom and first extensions, enough projectives and injectives, and homological dimension one. The cone of one component of the elementary deflation would force two explicitly noncommuting endomorphisms to commute. Even a fully faithful additive functor sending that single conflation to a triangle is impossible (proved/agent). This uses an imperfect field.

[Claim 39](notes/2026-11-21-112448-inverse-systems-and-interval-counterexamples.md) gives an interval counterexample over every field. Its ordinary short exact sequences are Aᵢ → Pᵢ → Y. One additional object X has Hom(X,Aᵢ) given by a surjective inverse system. A triangulated embedding exists exactly when each vector extends to a compatible family. A classical system on ω₁ with zero limit gives a hereditary Krull–Schmidt counterexample with enough injectives. Every indecomposable has scalar endomorphisms, every first extension space between indecomposables has dimension at most one, and all Hom spaces have at most countable dimension. Every countable family lies in a full extension-closed subcategory with an algebraic realization. The categorical result is `proved/agent`.

For every field k, the [original polynomial counterexample](notes/2026-11-21-083134-polynomial-module-nonembedding.md) is an essentially small, idempotent-complete k-linear extriangulated category. [Claim 30](notes/2026-11-21-095718-polynomial-example-and-krull-schmidt-variant.md) also gives a Krull–Schmidt counterexample using algebraic power series. Both have vanishing second Yoneda extensions and exactly three simple factors for conflation filtrations, with unique multiplicities. Neither embeds fully faithfully and extriangulatedly into any triangulated category. In particular this excludes a realization with extension-closed image and the specified extensions. Evidence is `proved/agent`, pending independent audit and owner checking.

[Claim 37](notes/2026-11-21-095618-coefficient-dual-realization-criterion.md) characterizes realization throughout the matrix construction over a PID. It holds exactly when the coefficient module is saturated in its double dual, equivalently when every finite subset lies in a finite free summand. In the polynomial example the constant sequence t becomes divisible by t in the double dual of the module of sequences which are eventually divisible by t. Triangle exactness would give a functional taking that sequence to 1. The [PIDs for which all coefficient modules in the construction give realizations](notes/2026-11-21-095718-polynomial-example-and-krull-schmidt-variant.md#which-principal-ideal-domains-give-realizations-for-all-g) are precisely the fields and complete discrete valuation rings. The counterexamples have Hom groups finitely generated over their coefficient rings and infinite-dimensional over k in some pairs.

[Claim 38](notes/2026-11-21-105538-star-quiver-uniformization-counterexamples.md) gives a counterexample from ordinary finite-dimensional representations of a star quiver and one additional object. A realization would supply a function on ℕ × ℕ eventually equal to 1 on every row and 0 on every graph of a function ℕ → ℕ. The category has enough injectives, finite-dimensional first extension spaces and indecomposable endomorphism algebras, and at most countable-dimensional Hom spaces. Each countable family of objects is contained in a full extension-closed algebraically realizable subcategory.

There is also a [fixed-universe counterexample among large abelian length categories](notes/2026-11-21-083249-large-abelian-degree-two-obstruction.md) with finite Hom and Ext¹ groups. That proof forces a proper class of distinct degree-two morphisms between two fixed objects. The essentially small counterexamples above survive change of universe.

## Owner direction

On 2026-09-15 the owner authorized this new thread on whether every
extriangulated category is realized as an extension-closed subcategory of a
triangulated category. After the initial literature survey, the owner said
“Okay good. Then first attack!” This authorizes a directed investigation,
starting from the negative-extension necessary condition. It is not a
standalone full-resolution campaign at that stage.

Later on 2026-09-15 the owner explicitly directed: “Set goal to settle
this open question, and begin the campaign!” This set the mandate for a
full-resolution campaign on the realization question stated above.
This expressly selects the open question itself; the generic restriction
on selecting paper-labelled conjectures does not exclude this owner-chosen
target.

Owner direction (2026-11-21, following the unrestricted result): “Good. Attack for Hom-finite over a field case.”

Interpretation (agent): Directed investigation of essentially small k-linear input with finite-dimensional Hom spaces, arbitrary extension spaces, and arbitrary triangulated targets.

Owner direction (2026-11-21, after the results on preabelian and radical-square-zero categories): “Good, but I want general case, not special algebra class case.”

Interpretation (agent): Seek a proof for the whole Hom-finite class or a Hom-finite counterexample that excludes every triangulated target.

Owner direction (2026-11-21, returning to the essentially small counterexample): “Good. Then maybe Hom-finite version is difficult. So return to our coutnerexample. Is the coutnerexample reasonablly natural, like idempotent complete, or etc? And also I want simpler proof, conceptual proof, or general counterexample constructions etc. So just play with your example and tell me what you found”

Interpretation (agent): Investigate the categorical properties, proof and generalizations of the established counterexample.

Owner direction (2026-11-21, following the realization criterion over a PID): “Good. Could you explorer more simpler constructions or examples?”

Interpretation (agent): Seek simpler examples of essentially small extriangulated categories with no triangulated realization.

Owner direction (2026-11-21, considering a paper on the counterexample): “Okay good. Do you think this is simplest counterexample? I will considering writing paper about this counterexample, but before that I have to be sure this is simplest one which you can come up with.”

Interpretation (agent): Compare the complexity of the construction and proof and establish limits to further simplification where possible.

## Literature and positive cases

Gorsky–Nakaoka–Palu stated the question as open in the introduction of their 2026 version of record. Their working convention is essentially small. Klemenc gives the positive result for small exact ∞-enhancements, and Chen characterizes small algebraic extriangulated categories by algebraic realizability. Their hypotheses and versions are documented in the [literature survey](notes/2026-09-15-204224-initial-literature-survey.md). Ogawa’s exact-dg classification and Zhang–Zhou’s quotient-recognition theorem also have additional hypotheses ([attribution record](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#dg)).

The [claim catalog](CLAIMS.md) retains the positive finite-type cases, the construction of exact covers, and the obstructions for negative extensions and cones. In particular, [finite character](notes/2026-09-16-055600-finite-character-of-realization.md) applies when Hom and E groups are finite sets. The [global negative-action theorem](notes/2026-09-15-223342-global-negative-actions.md) supplies the necessary degree-zero lifts for Hom-finite k-linear input. Neither finiteness hypothesis holds for Claim 30.

## The Hom-finite question

Claim 42 settles this negatively in general, using a purely inseparable finite extension of the ground field. [Claim 36](notes/2026-11-21-093924-hom-finite-cohomological-embedding.md) supplies a fully faithful embedding in an abelian category with shift for every such input. It preserves all nonnegative Yoneda groups and makes the conflation rows exact. A faithful functor to graded vector spaces also makes those rows triangles. Claim 42 shows why fullness and preservation of the specified triangles cannot in general be combined in one triangulated target.

[Claim 34](notes/2026-11-21-091408-kernels-cokernels-exact-cover.md) gives an algebraic realization over every field when the underlying category is preabelian. For Krull–Schmidt input it suffices that deflations have kernels and inflations have cokernels. This covers every extriangulated structure on mod Λ for a finite-dimensional algebra Λ. An idempotent-complete finite-type counterexample must have a simple contravariant or covariant defect of projective dimension at least three.

[Claim 35](notes/2026-11-21-092329-radical-square-zero-quiver-realization.md) gives an algebraic realization for every Hom-finite Krull–Schmidt input with square-zero radical and residue division rings k. Hence a Hom-finite Krull–Schmidt counterexample over an algebraically closed field must contain a nonzero composite of two radical maps, even with infinitely many indecomposables.

[Claim 32](notes/2026-11-21-084736-split-square-zero-realization.md) gives algebraic realization for split square-zero extensions by finite-dimensional separately right-exact bimodules. [The nonsplit generalization is false](notes/2026-12-31-211018-correction-to-the-nonsplit-square-zero-lifting-claim.md). Claim 42 is already a square-zero extension of an exact subcategory of linearly oriented A₃ representations. The November dg argument used an unavailable negative-cohomology vanishing. [Claim 33](notes/2026-11-21-084907-algebraic-stages-finite-hom.md) realizes a directed union of algebraic stages with injective transitions over a finite field when the union is Hom-finite, even with growing extension spaces. Its underlying criterion upgrades any full extriangulated embedding in an algebraic target to an algebraic realization.

[Claim 40](notes/2026-11-22-004732-exotic-frobenius-obstructions-and-finite-type-structure.md) shows that for every finite-type Hom-finite Krull–Schmidt k-linear extriangulated category proj Λ, every contravariant defect D has no nonzero Λ-projective summands and satisfies Ext¹_Λ(D,Λ)=0 and Hom_Λ(D,E)≅Tr(Ω¹_Λ D); when proj Λ has enough E-projectives, E≅Tr(Ω¹_Λ(Λ/Λe_PΛ)) as a left Λ-module (with right action determined up to Λᵒᵖ-projective-factoring maps, hence uniquely as a bimodule if pdim_Λ Λ̄≤2). Together with [the radical-quotient and sub-bifunctor note](notes/2026-11-22-063139-square-zero-surjectivity-and-exotic-cover-frontier.md), it rules out every Hom-finite k-linear Frobenius cover C of an exotic triangulated category proj Λ whose projective-injective generator Q has End_C(Q)/rad≅k^r and faithful reduced functor (C/[rad End_C(Q)])(Q,-) on proj Λ (in particular Díaz Cabrera–Muro's (proj P(L₂),Δ_σ), whose every proper closed sub-bifunctor is algebraic). Separately, [Claim 41](notes/2026-11-22-063139-square-zero-surjectivity-and-exotic-cover-frontier.md) shows that every full identity-on-objects unchanged-E square-zero extriangulated kernel M is automatically right-surjective on conflations in both variables (so triangulated bases admit no nonzero such extensions, and split sections automatically force separate right-exactness). On the sole remaining non-faithful Frobenius cover loophole for (proj P(L₂),Δ_σ) with P_H = P², the minimal 3-indecomposable cover C₀ = MCM(k[[t²,t⁵]])/[m] admits a well-defined twisted realization s_σ satisfying (ET1)–(ET3)ᵒᵖ over every field k, passing 22/22 injective-hull and 50/52 non-injective-hull (ET4) checks over F₂ and F₃, but failing (ET4) with an unavoidable b³-obstruction on T163_r2∘T165_r0 (0/1024 solutions to e∘d=0 over F₂, independent of cokernel choice by (ET3)), opposing the twisted requirement on SPLIT_1_b; whether any alternative realization on C₀ survives remains open. The earlier note also records explicit (ET4) obstructions for twisted relative Frobenius candidates on Π(A₅) and P(L₃) and vanishing of admissible k-linear HH²_k(B,I₀) for tested commutative and non-commutative 0-Auslander deformations.

For each individual cone, [Claim 23](notes/2026-11-21-084948-hom-finite-cone-pairings.md) now gives half-exact Hom profiles and an E-valued composition pairing in the whole Hom-finite class. It leaves the simultaneous choice and composition of actual maps between new cones unresolved. The same note gives finite detection of the additive section obstruction of Claim 26 over arbitrary fields.

The [mixed-characteristic example](notes/2026-09-16-070053-mixed-characteristic-octahedral-proof.md) **does admit triangulated realizations** despite its [stable-enhancement obstruction](notes/2026-09-16-071403-mixed-characteristic-topological-obstruction.md). [Claim 29](notes/2026-12-31-210344-simultaneous-bases-for-octahedra-and-mixed-characteristic-realization.md) proves (TR4) for the [Puppe hull](notes/2026-09-16-073424-mixed-characteristic-pretriangulated-hull.md) by simultaneous bases on the whole octahedron modulo the radical. It gives continuum many inequivalent targets with a tilting object and no stable enhancement, for each prime p (proved/agent).
