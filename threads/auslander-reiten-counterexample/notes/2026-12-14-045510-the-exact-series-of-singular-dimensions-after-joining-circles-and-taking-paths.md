# Counting every singular map in the path construction and realizing the resulting series

Date: 2026-12-14T04:55:10+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

Here is a converse to the recurrence for a [nonperfect join](2026-12-14-044302-finite-support-maps-on-a-nonperfect-join-forget-the-attaching-classes.md). The circle construction is a suspension by a pair of points as in the [suspension discussion of claim 79](2026-12-10-094016-smash-products-mapping-cones-and-cofibration-fibration-koszul-duality-on-module-pairs.md) (§2 and the proof of (2)⇒(4)). We use it on an additional disjoint union to turn [arbitrary Tor ranks](2026-12-14-045343-tor-series-are-exactly-the-negative-singular-dimensions-on-one-dimensional-arc-witnesses.md) into the coefficients of the generating function. The path construction below is the ordinary one from [the two-circle case](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) or [the higher odd case](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md). Work with finite right modules over finite-dimensional algebras over a fixed field k of characteristic zero.

## What exactly can the construction give?

Fix s≥2, put d=2s−1 and t=d−1. Take s ordinary circles Vᵢ over Rᵢ, meaning finite modules with bounded regular dual and ordinary self-extensions k in degrees zero and one only. Require at least one framing by HH¹ and assume the maps ℓᵢ:Eᵢ→Sᵢ from ordinary to singular self-maps induce isomorphisms in all nonnegative degrees. This is the exact test for obtaining ARC counterexamples by the join and path procedure, by [the circle criterion](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md) and its higher version in the cited periodic construction. Form the join (T,X) and, using any framing of X, its inflation N_X over the period-t quotient L→T of that construction. Let M be any syzygy of N_X high enough to violate ARC. In singular cohomology its self-maps agree with those of N_X. Put

    bᵢ(z) = Σ_{n≥0} dim H^{−1−n}Sᵢ · zⁿ,
    D(z)  = Σ_{n≥0} (dim H^{−n}S_L(M) − [n=0]) · zⁿ.

These are ordinary power series of dimensions over the integers, in particular D records stable endomorphisms in degree zero after removing the unit. Call Σ dim Torₙ^R(V,U) zⁿ a Tor series, allowing any finite right and left modules over any finite-dimensional k-algebra R.

**Theorem.** One has

    D(z) = ( ∏ᵢ (1+z² bᵢ(z)) − 1 ) / ( z² (1−zᵗ) ).                      (1)

The possible series D are precisely

    D(z) = B(z)/(1−zᵗ),                      B any Tor series.           (2)

All can be attained with every h(Vᵢ)≤1, with the second syzygy the first to violate ARC, and with formal singular dg algebra in which the complement of the unit is square-zero. In particular

    dim End_st(M) = 1 + Σᵢ dim H⁻¹ Sᵢ

in general. Statements (1) and (2) concern dimensions, not multiplicative rigidity of an arbitrary input.

### Count by the degree lost

Each reduced ordinary factor has just its degree-one generator. In the corresponding reduced singular factor that generator survives, with all further classes in negative degrees. Count a class in degree a by z^{1−a}. The generating function for the factor is then 1+z²bᵢ(z). By [comparison on the join](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md), iterated s−1 times, the reduced factors tensor together and shift by [1−s]. Thus selecting one class in each factor gives a class on the join in degree d minus the sum of the individual losses. The comparison on X injects in cohomology, with the identity and the term of zero loss its entire image. All groups in question are finite-dimensional in each degree by bounded duals. The series of losses in the cokernel is therefore the numerator in (1).

A class of loss a≥2 contributes to H*I_T(X) in degree d−a+1=t+2−a by the comparison triangle. Formula (4) of the finite-support calculation gives a class in each of the degrees 2−a,2−a−t,2−a−2t,… after passing to N_X and removing the unit. This proves (1) and the formula for the stable dimension. The shift by two is independent of the number of circles.

Each bᵢ is a Tor series by the theorem on negative dimensions. Tor series are closed under sums, products and multiplication by z, by products of algebras, external tensor products and the two simples on an arrow respectively. Expanding the numerator and cancelling z² now proves necessity in (2).

## A circle made by joining two pairs of points

Use an infinite-grade scalar point (Δ,P) with E_Δ(P)≃k from the two-circle construction and the one-dimensional reduction. Its singular cohomology is k by its vanishing regular dual. Given B(z) from R,V,U, use (1) of the theorem on negative dimensions with r=0. It gives a one-dimensional simple M₀ over Γ, of height at most zero, ordinary self-maps k in cohomology, and singular cohomology

    k ⊕ ⊕_{n≥0} Torₙ^R(V,U)[n+2].

All classes except the unit are of internal weight one. Put P in weight zero. Use the two modules

    Y=(P,M₀) over Δ×Γ,               Z=(P,P) over Δ×Δ.

Their ordinary cohomology algebras are k×k in degree zero. The reduced ordinary spaces are a line each. Their reduced singular spaces, obtained by dividing by the diagonal unit, are H*S_Γ(M₀) and k respectively. Indeed the quotient of k⊕H*S_Γ(M₀) is identified with H*S_Γ(M₀) by (a,b)↦b−a·1. Under these identifications both reduced ordinary maps take the generator to the unit.

Take the binary join W=Y⋆Z. Its ordinary self-maps are k in degrees zero and one, with its H¹ lifting since the central idempotents of Δ×Δ act as the two projections on Z. Use [the connecting class of the join](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md), which applies to arbitrary nonzero modules. The dual has height at most one. Indeed the three components of the dual are Y*[−1], Z*[−1] and (Y*⊗Z*)[−1], by the row formula in the join proof since the two reduced ordinary spaces have degree zero. Here Z*=0. The reduced singular space of W is H*S_Γ(M₀)[−1], by the reduced comparison formula, with the generator in degree one. Thus W has exactly the required comparison in nonnegative degrees and b_W(z)=B(z).

Use W for the first circle and s−1 pure circles, each of height one, for the rest. For instance take the twisted mapping torus of the simple over the dual numbers with parameter 2. Formula (1) now gives (2). The first syzygy index is two by the height formula of the higher periodic construction.

## Why the constructed answer has zero extra products

The grading is a single additional integer weight. At the other circles use weight zero. The ordinary circle classes are in weight zero, and all additional singular classes of W are in weight one. On the join the ordinary unit and top class are in weight zero. All singular classes outside that image have weight one since only one factor contributes extras. The full cohomology of I_T(X) consequently lies in weight one.

Here are details that the grading extends through the quotient. Use the weight-zero component of a lift of the top class. This is a lift because evaluation is homogeneous for the grading of cochains by change of weight. In degree three give Endₖ(T) this grading and use a weight-zero representative for the two-cocycle defining the square-zero extension. In higher degree use the directed algebra of the higher periodic construction: T×k and its projections are graded, with each component of the line module T carrying its given grading. Give the added sink columns their dual grading and take tensor and Hom gradings in the vertex bar resolution and its dual. The coefficient sequence is graded and its first injection is weight zero by the identity endomorphism description of coevaluation. The connecting maps are homogeneous, so take the part of weight zero of the defining two-cocycle. Thus the algebra L and the inflated module are graded and the generator of the period is homogeneous of weight zero. In all degrees the regular dual triangle and the finite truncations of N_X⊗ᴸ_L T respect this grading.

The layers for I_L(N_X) all have cohomology in weight one, so the same is true of the whole, using the long exact sequences and the upper bound on X*. Its ordinary endomorphism cohomology is scalar in weight zero. Hence H*S_L(N_X) and the singular cohomology of its graded syzygies have only the unit in weight zero, with all other classes in weight one. As in the proof of the theorem on negative dimensions, keep the identity and positive-weight cochains and quotient by weights ≥2. This proves formality and zero products on the complement of the unit.

## Extracting the input

Write Dₙ for the coefficient of zⁿ and put Dₙ=0 for n<0. Then Dₙ−D_{n−t} counts the new classes, with multiplicities, appearing at degree −n. In particular these differences are nonnegative. If D is eventually quasipolynomial then this nonnegativity is necessary and sufficient: the difference sequence is again eventually quasipolynomial and is a Tor sequence by the walk construction. If D is bounded, the possible sequences are precisely the nonnegative integer sequences nondecreasing along the t residue classes. Each then stabilizes separately and the difference series is a polynomial.

For example, for two circles D(z)=1/(1−z²) gives one extra stable endomorphism and one map in every strictly negative even degree, with no odd-degree map. The folded lines with adjacent pairs by themselves could not separate the two parities in this way. Taking B(z)=1/(1−z) instead gives Dₙ=1+⌊n/t⌋. With B(z)=1/(1−qz) for any positive integer q we obtain Dₙ=Σ_{0≤jt≤n} q^{n−jt}. These examples use only the two-point join, the one-point reduction and the ordinary path quotient developed in this route.
