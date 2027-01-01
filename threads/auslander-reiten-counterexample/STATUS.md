# Current answers to the ARC questions

[Questions and criteria](QUESTIONS.md) · [Claims](CLAIMS.md) · [Ledger](LEDGER.md)

Four questions have direct answers (Q02, Q05, Q07, Q09). Q04 has structural answers using an existing witness. Five questions have partial answers. The small uniform integral presentation in Q08 remains open. Claim 1 / Q09 (all-ring integral ARC and symmetric Tachikawa consequences) is published as [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) and Lean-verified as `PALOMAR-2026-12-24-000158`; the remaining conceptual results here are `proved/agent`, with the [earlier audit](notes/2026-12-08-093449-independent-proof-of-the-finite-window-step-for-the-arc-counterexample.md) covering the original field construction.

<a id="arc-q01"></a>

## [ARC-Q01](QUESTIONS.md#arc-q01) — Direct constructions of spheres and wedges

**Partial.** [Mayer–Vietoris](notes/2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md), [cones and smash products](notes/2026-12-10-094016-smash-products-mapping-cones-and-cofibration-fibration-koszul-duality-on-module-pairs.md) and [common-arm wedges](CLAIMS.md#29-gluing-joins-along-a-common-sphere-realizes-pure-boundary-multi-wedges) give gluing rules. The [two-sphere](CLAIMS.md#38-a-polynomial-character-gives-twisted-two-spheres-and-wedges-of-infinite-grade) answers the nonzero Euler characteristic question over 𝔽ₚ(t). Both direct finite-field questions remain open. [Finite monodromy](CLAIMS.md#76-finite-monodromy-on-a-circle-already-gives-a-point) obstructs the automorphism construction for the indicated graded bases and for symmetric bases over 𝔽₂.

<a id="arc-q02"></a>

## [ARC-Q02](QUESTIONS.md#arc-q02) — Mapping tori

**Done.** The [mapping torus](CLAIMS.md#24-the-mapping-torus-takes-the-fibre-of-the-return-map-on-ordinary-singular-and-perfectly-factoring-self-maps) takes the fibre of the return minus the identity on all three terms. For bounded regular dual the interior disappears exactly when the return on its cohomology has no eigenvalue 1.

<a id="arc-q03"></a>

## [ARC-Q03](QUESTIONS.md#arc-q03) — Finite contraction and the role of characteristic

**Partial.** For (1), [rigid joins](CLAIMS.md#41-every-rigid-join-has-a-finite-ordinary-path-cover), [generation on one-dimensional components](CLAIMS.md#42-a-finite-contraction-when-a-rigid-brick-is-generated-on-components-of-dimension-one) and [repeating complexes](CLAIMS.md#43-a-repeating-complex-suffices-for-an-ordinary-finite-contraction) give positive cases. The [derived tensor criterion](CLAIMS.md#40-any-ordinary-contraction-can-be-made-canonical-and-transfers-by-exact-functors) concerns self-extensions. The [regular test](CLAIMS.md#37-the-fixed-path-fibre-of-the-handbook-cubic-admits-both-zero-and-unbounded-regular-ext) matters separately. The general question is open. For (2a) the [twisted sphere](CLAIMS.md#38-a-polynomial-character-gives-twisted-two-spheres-and-wedges-of-infinite-grade) exists, of dimension 26r²+21r for polynomial input of dimension r. Small absolute size remains open. For (2b) [two twists on the single cubic](CLAIMS.md#36-a-hochschild-class-and-two-twists-give-the-polynomial-loop-algebra-from-one-sphere) suffice, and the 2026-12-26 periodic-complex / Gysin / relative-extension results (Claims 95–104; especially Claim 97) give an infinite-order-unit ARC construction from two Kronecker circles without an infinite returning orbit (leaving Q03(2a)'s small twisted 2-sphere question open). See also the [path fibre guide](notes/2026-12-16-164217-what-is-the-path-space-in-the-auslander-reiten-construction.md).

<a id="arc-q04"></a>

## [ARC-Q04](QUESTIONS.md#arc-q04) — Ordinary and singular derived endomorphisms

**Both structural questions answered.** See [ordinary realization](CLAIMS.md#64-graded-tensor-presentations-characterize-ordinary-derived-endomorphism-algebras), [zero interior](CLAIMS.md#9-when-ordinary-and-singular-self-maps-coincide), [one-dimensional simples](CLAIMS.md#66-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness), [finite comparison maps](CLAIMS.md#65-all-ordinary-to-singular-comparison-maps-with-finite-cohomology) and [unbounded comparisons](CLAIMS.md#67-arbitrary-finite-two-by-two-algebras-parametrize-comparisons-without-a-cohomology-bound). For a full exceptional collection [the cellular embedding criterion](notes/2027-01-01-075951-a-cellular-embedding-criterion-for-categories-with-a-full-exceptional-collection.md) characterizes realization in a quasi-hereditary cellular host (proved/agent). [Polynomial coefficients](notes/2027-01-01-080458-full-embeddings-with-polynomial-coefficients-into-quasi-hereditary-cellular-algebras.md) allow the corresponding embedding for finite directed dg categories with arbitrary Euler forms (Claim 106, proved/agent). The singular realization uses a previously constructed point of infinite grade. It does not count as an independent construction.

<a id="arc-q05"></a>

## [ARC-Q05](QUESTIONS.md#arc-q05) — Degree reflection

**Done.** The [Serre pairing and degree reflection](CLAIMS.md#58-two-restrictions-reflect-positive-degree-q-to-degree-2q) explain the shift. Every nonzero object in the stated t-exact circle gluings has an odd positive self-map. The two-circle join avoids this obstruction.

<a id="arc-q06"></a>

## [ARC-Q06](QUESTIONS.md#arc-q06) — Shifted Serre orbits and one-way orbits

**Partial.** (1) remains open. The [all-field existence proof](CLAIMS.md#50-a-smooth-base-with-a-wandering-shifted-serre-orbit-over-every-field) uses an existing example. Use the [corrected line construction](notes/2026-12-12-063439-a-line-of-square-zero-arrows-turns-a-returning-complex-into-an-ordinary-arc-algebra.md) for the passage to an ordinary algebra. For (2) [strict orbits exist over every field](CLAIMS.md#49-strict-one-way-returning-orbits-exist-over-every-field). The [class and growth bound](CLAIMS.md#48-two-term-presilting-complexes-have-a-sharp-bound-on-strict-returns) excludes two-term presilting starts.

<a id="arc-q07"></a>

## [ARC-Q07](QUESTIONS.md#arc-q07) — A small family of orthogonal circles

**Done.** The [Chebyshev families](CLAIMS.md#51-orthogonal-circles-with-a-forward-shift-but-no-ambient-return) use seven arrows and four relations, with an eight-arrow version for the forward bimodules. The family can depend on the characteristic. Its nonzero classes grow by a fixed integer factor greater than one, excluding an ambient backward shift.

<a id="arc-q08"></a>

## [ARC-Q08](QUESTIONS.md#arc-q08) — A small uniform integral example

**Open.** The [25-vertex square](CLAIMS.md#59-an-integral-orbit-on-one-punctured-square) and [projective-line construction](CLAIMS.md#60-an-integral-construction-from-graphs-on-the-projective-line) give finite proofs. Their small diagrams do not bound the ordinary presentation by the requested size. For extraction see [bounded layers](notes/2026-12-12-161842-only-the-two-ends-of-a-word-are-needed-at-bounded-height.md), [the finite line](notes/2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md), [the change to a simple](notes/2026-12-12-164430-a-two-line-arc-brick-and-a-simple-by-one-change-of-projectives.md) and [the integral algorithm](notes/2026-12-08-173624-a-terminating-integral-construction-of-the-unstabilized-single-sphere-successor-and-the-final-multiplication-table.md).

<a id="arc-q09"></a>

## [ARC-Q09](QUESTIONS.md#arc-q09) — Type II witnesses over finite fields

**Done.** The [augmentation line](CLAIMS.md#1-an-integral-scalar-arc-witness-over-every-field) has zero regular dual over every field. The [two axes](CLAIMS.md#16-from-a-polynomial-simple-to-the-two-axes-and-an-exceptional-simple) and the [wedge construction](CLAIMS.md#17-gluing-two-copies-of-any-self-extension-algebra-along-a-line) explain the cancellation. Small size is a separate question in Q08.

<a id="arc-q10"></a>

## [ARC-Q10](QUESTIONS.md#arc-q10) — Witnesses in natural wild algebras

**Partial.** A [wild quantum complete intersection cover](notes/2026-12-11-115047-wild-quantum-complete-intersections-with-a-pure-boundary-circle.md) of dimension 24 carries a four-dimensional pure-boundary circle with an infinite-order parameter. An ARC witness itself and a finite-field sphere in such a natural class remain open.

<a id="arc-q11"></a>

## [ARC-Q11](QUESTIONS.md#arc-q11) — Commutative local rings and simple-fixing dualities

**Partial.** [Zero interior](CLAIMS.md#9-when-ordinary-and-singular-self-maps-coincide) is excluded in the local and commutative cases. See the [radical-cube-zero bound](CLAIMS.md#74-self-extension-bounds-for-radical-cube-zero-algebras), [duality examples](CLAIMS.md#75-simple-fixing-duality-excludes-certain-covers-but-allows-symmetric-witnesses), [commutative ARC](../commutative-auslander-reiten/LEDGER.md) and the [short Gorenstein case](../classical-conjecture-campaign/CLAIMS.md#85-tachikawa-ii-for-all-short-commutative-gorenstein-algebras). [The split basic question has a negative answer](notes/2027-01-01-063144-a-split-basic-auslander-reiten-counterexample-with-a-simple-fixing-anti-involution.md) over every characteristic-zero field (proved/agent). [In characteristic different from two](notes/2027-01-01-063901-when-a-square-zero-extension-can-be-made-cellular.md) cellular failure is equivalent to a split basic simple-fixing counterexample with nonsingular Cartan matrix. [ARC also fails for Graham–Lehrer cellular algebras](notes/2027-01-01-065324-the-auslander-reiten-conjecture-fails-for-cellular-algebras.md) over every field with a unit of infinite multiplicative order, including in characteristic two. These examples are split basic with 32 simples (proved/agent). A [symmetric split basic example](notes/2027-01-01-073024-a-symmetric-split-basic-auslander-reiten-counterexample-with-a-simple-fixing-anti-involution.md) over the same fields has 16 simples, a trace-preserving simple-fixing anti-involution and Cartan rank eight (proved/agent). [Symmetry and cellularity together](notes/2027-01-01-074706-a-symmetric-cellular-algebra-violating-tachikawa-ii.md) still permit failure of Tachikawa II over these fields, even with semisimple cell modules and an invariant symmetrizing trace (proved/agent). The specified commutative cases remain open.
