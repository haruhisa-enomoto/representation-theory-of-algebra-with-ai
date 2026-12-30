# Brick-finiteness research routes

**Campaign paused on December 29.** The [ledger](LEDGER.md) states the
question and the [catalog](CLAIMS.md) gives the precise results.
The entries here record where the arguments stop.

## Uniformity over the weights

For an E-finite algebra A, let U_g denote the two-term presilting
of integral class g. Put E(g,h)=dim Hom(U_g,U_h[1]) in the homotopy
category. By [Claim 6](CLAIMS.md#6-finite-coverage-of-every-rational-plane) it suffices to bound E(g,g+d) and
E(g+d,g) independently of g for each d in one lattice basis.
Finite coverage of each individual plane gives no common bound
as the planes vary. [Real continuity](CLAIMS.md#84-the-real-e-pairing) controls normalized
dimensions. The required bound is on the unscaled integers.

Equivalently fix a positive integral length r. The number of stable
slopes g[X]/r[X] is finite for each integral g. The [elliptic
realization](CLAIMS.md#89-elliptic-realization-and-the-tensor-minimum-at-multiplicity-one) over ℂ expresses this number as a tensor
nilpotence index. For each g the exceptional twists form a finite
set containing all b-torsion for every reduced slope denominator b.
A bound on the number of slopes must also control distinct slopes
with the same denominator.

## The simple target

Use the [minimum model](CLAIMS.md#71-the-equal-class-test-in-a-lower-torsion-interval) over an algebraically closed field.
The equal-class Hom test requires the source to be in K. A stage
S of [B⊂F](CLAIMS.md#150-a-simple-epimorphic-target-from-operators-on-long-labels) has S/B in t on the left and D(S/B) in f on
dualizing the right module. Here D is vector-space duality.

**Which maps descend?** A B-map between S-modules is S-linear
when its source lies in t or its target lies in f. A map from a
negative label to a positive one may fail this test. The
[deviation calculation](notes/2026-12-15-233518-lifting-through-the-torsion-radical-and-finiteness-of-the-double-centralizer.md)
and the [common category](CLAIMS.md#169-exact-retraction-and-the-two-signs-in-the-common-category) specify the available comparisons.
In particular an infinite semibrick constructed over an intermediate
algebra can restrict to copies of one decomposable B-module
[at an elementary step](CLAIMS.md#179-tensor-rank-and-maps-between-quotients-at-an-elementary-loss).

**What is uniform?** The [stage construction](CLAIMS.md#176-killing-first-extensions-from-every-module-at-late-stages) gives, for a
fixed negative label N, an embedding into another negative label
that kills Ext¹_B(Y,N) by pushout for every Y over sufficiently late
stages. The threshold depends on N. To apply this when N varies
with the stage requires further control. The
[trace quotient](CLAIMS.md#174-finite-subspace-type-of-the-visible-bricks) for a fixed N has a finite poset of
visible bricks and can still be indecomposable with radical maps.

**How small are the weights?** Write θ for the strict separator.
The [cutoff estimates](CLAIMS.md#163-two-slope-cutoffs-on-the-simple-target) and [transfer](CLAIMS.md#164-quantitative-transfer-near-the-separator) rule out
‖g−sθ‖=O(1/s) for integral g and unbounded positive s.
Simultaneous Dirichlet approximation on n−1 ratios generally gives
only O(s^(−1/(n−1))). Additional information is available from
[the ordered projective group](CLAIMS.md#154-states-and-least-matrix-ranks-on-the-simple-target), [total slope](CLAIMS.md#165-a-total-slope-cutoff-and-intervals-of-greater-width) and
[one-sided extreme rays](CLAIMS.md#181-an-exposed-face-and-one-sided-lists-of-rank-n1).

## Escape or stabilization

The interval limit R comes from natural operators on shrinking
torsion intervals. Its [alternative](CLAIMS.md#147-the-interval-limit-and-the-dichotomy-for-its-simples) concerns dimensions of
simples of those interval algebras. The smallest simple dimension
of the stages inside F tends to infinity in **both** alternatives.
The [short-object argument fails in type D₄](notes/2026-12-12-202328-correction-to-the-short-extension-argument-for-torsion-intervals.md).

- Under [escape](CLAIMS.md#148-the-ring-epimorphism-to-the-interval-limit-under-escape), B→R is an injective ring epimorphism
  with Tor₁ᴮ(R,R)=0. The ideal of projectively trivial maps in
  the finite tilt is nonzero and idempotent.
- Under [stabilization](CLAIMS.md#149-stabilization-and-projectively-trivial-maps), that ideal is nilpotent and R has
  finite image in F. A [single stage bounding tensor images](notes/2026-12-12-224121-the-image-of-the-interval-limit-and-maps-between-tilting-generators.md)
  characterizes this alternative. Testing [only labels on one side](notes/2026-12-15-232025-uniform-bounds-on-tensor-images-and-faithfulness-on-finite-diagrams.md)
  already gives a bound in both alternatives.

The [finitely presented bimodule dichotomy](CLAIMS.md#161-finite-presentations-over-the-enveloping-algebra-of-f) and
[endomorphism test](CLAIMS.md#162-endomorphisms-of-the-simple-target) apply to F in either case. Further
calculations concern [deformations at the largest stage of a label](notes/2026-12-29-201012-deformations-of-the-inclusion-into-a-largest-stage.md)
and [common stages for matrix actions](notes/2026-12-29-201012-simultaneous-stages-for-matrix-actions.md).

## One varying subspace

After duality use the [maximal negative row model](CLAIMS.md#188-a-minimum-model-maximal-at-its-only-negative-row).
Write M_g for the presilting cokernel. At a suitable positive
vertex, the [subspace description](CLAIMS.md#189-a-single-varying-subspace-controls-compatibility) gives an ideal I,
modules K_g=IM_g in a fixed additive category, and a subspace
U_g of V_g=Ext¹(S_i,K_g). Compatibility in one direction asks
whether the restriction and projection map

    Hom(K_g,K_h) → Homₖ(U_g,V_h/U_h)

is onto. Open orbits give surjectivity for g=h. A counterexample
requires failure for some g,h in every neighborhood of θ.
Adjoining [a single operator](CLAIMS.md#187-a-rank-one-choice-at-every-socle-line) removes this variation.

The available tests are [determinants](notes/2026-12-29-201012-determinant-tests-for-a-single-subspace.md),
[ranks at a local stabilizer](notes/2026-12-29-201012-strict-ranks-at-local-stabilizers.md),
[quotients of the marked submodule](notes/2026-12-29-201012-quotients-of-the-mark-at-the-maximal-negative-row.md)
and [the corresponding finite algebras](notes/2026-12-29-201012-finite-algebras-of-marked-quotients.md).
At a positive extreme ray, the [least enlargement](CLAIMS.md#184-a-smallest-rank-n-enlargement-and-its-effect-on-a-ray) can
split the ray. The [common source for the two localizations](notes/2026-12-29-201012-common-source-for-localization-and-the-one-sided-algebra.md),
[partial inverses on a simple](notes/2026-12-29-201012-partial-inverses-on-a-simple-in-the-kernel.md)
and [tilting when there is no intermediate stage](notes/2026-12-29-201012-tilting-past-enlargements-with-no-intermediate-stage.md)
track this change.

## Infinite modules and finite witnesses

For a brick-infinite algebra a maximal non-functorially finite
torsion class gives [an infinite brick built as a union](CLAIMS.md#105-every-brick-infinite-algebra-has-an-infinite-brick-which-is-a-union-of-finite-bricks).
[Claim 106](CLAIMS.md#106-a-generic-brick-or-independent-embeddings-at-a-maximal-class) separates the generic case from the case of
independent embeddings. The latter leaves the implication open.
Even realizing k(t) as an endomorphism field over algebraically
closed k does not force finite dimension over that field
[by Claim 80](CLAIMS.md#80-endomorphism-realization-and-the-rank-of-a-rational-function-field). A finite witness would be two nonzero
modules X,Y of equal class with Hom(X,Y)=0, by [Claim 9](CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
