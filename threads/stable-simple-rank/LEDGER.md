# Thread: stable equivalence and the number of nonprojective simples

Status: active
Active mode: full-resolution campaign
Last updated: 2026-12-29T18:48:18+09:00 by Codex /root
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Owner direction

Prove Auslander--Reiten--Smalø conjecture `C5` under a suitable field
assumption. The owner authorized this dedicated full-resolution campaign and
new thread on 2026-08-02, with algebraically closed fields as the intended
setting.

On 2026-08-05 the owner requested a conceptual, classification-free proof of
the representation-finite case, specifically through finite tau-category and
stable Auslander--Reiten combinatorics rather than Riedtmann's structure
theorem. The owner confirmed that the base field may be assumed
algebraically closed, so the stable AR translation quiver with arrow
multiplicities determines the stable Hom dimensions through its radical
layers.

Owner direction, 2026-12-05, on the field and sprint scope:

> Settle famous conj of "stable equiv alg has same number of non-proj simple". You can assume any field assumption you like: a goal is achieved for example if you prove it under C, or you refutes under F_9(t), prove under char-0 alg-closed etc. Use sprint method. No time limit until you settle conjecture. Good luck!

Interpretation (agent): a proof may choose the base field. A counterexample over a nonsplit or imperfect field also settles the goal.

Owner direction, 2026-12-05, on the choice of attacks:

> It seems that you shift toward a kind of "this local algebra, this dim, then conj holds" which never finish your goal. Be careful

Interpretation (agent): direct new attacks at the unrestricted count or at a construction capable of giving an actual unequal pair.

Owner direction, 2026-12-13, at the end of the December 12–13 session:

> pause, clean-up please

Owner direction, 2026-12-16, resuming the conjecture:

> settle "stable equiv implies equal number of non-proj simple" conjecture. You may assume any field assumption, like counterexample for C or proof for field with char 3 etc.

Owner direction, 2026-12-20, renewing the target and specifying the method:

> Settle stable equivalence simple count conjecture. You can assume any field assumption.

> Use as many as subagents as you like.

> Note that you should not pursue "this algebra this case is excluded", where any of such observations never close the goal. In every 30 minutes from now on, re-consider and assess method and explore repo's other threads and literature searches for fresh air.

Owner direction, 2026-12-20, revising the review interval:

> Okay from now on review time is 1 hour, instead of 30 minutes

Owner direction, 2026-12-20, after the temporary pause and the summary of implications:

> Okay good. From now on, work without any subagents. And your scope will be broaden: settle one of stable counting or resolving PIC. So explore both. You can assume any field assumptions. Good luck!

Owner direction, 2026-12-20, after the first joint review:

> Okay you don't have to do scheduled review from now on. But be careful do not pursue case analysis which never close the goal. And if you lean toward true, then obviously try to prove it, instead of hunting and narrowing possible counterexamples.

Interpretation (agent): work solo on both conjectures and seek a general
proof of either over a chosen field. Drop the scheduled reviews. Use
literature and related threads when the mathematics calls for them.

Owner direction, 2026-12-29, returning to the stable count:

> Settle "stable equivalent equal count of non-proj simple" conj under any assumptions you like.  You can use as many subagents as you like.

Owner direction, 2026-12-29, after the socle-quotient and grading results:

> Note that do not pursue e.g. "rad^4=0 case closed" "Loewy-length 5 case closed" "rank 4 rad^5=0 case closed" etc lots of small case analysis which never closes the goal.

Interpretation (agent): parallel attacks are authorized. Aim at the full
count over a chosen field. Use structural results as steps toward it
and avoid a sequence of separate size or Loewy-length cases.

### Campaign mandate

- **Exact target.** Choose a field `k` and let `A` and
  `B` be finite-dimensional `k`-algebras. If their stable module categories
  are equivalent as `k`-categories, prove that `A` and `B` have the same
  number of isomorphism classes of nonprojective simple modules.
- **Scope.** Literature discovery, scratch theory, and focused computation are
  authorized. A theorem for a smaller algebra class or a stronger kind of
  stable equivalence is progress rather than completion.
- **Resolution standard.** A proof must cover every finite-dimensional algebra
  over the stated field and every stable equivalence in the stated sense. A
  refutation requires a checkable pair of algebras, a certified stable
  equivalence, and an exact mismatch in their nonprojective-simple counts.
- **Resource and authority limits.** This campaign does not authorize paper
  editing or expansion to the other book problems.
- **Return conditions.** Return on exact resolution, an owner dependency, a
  precise obstruction, or clearly diminishing expected value.

## Conventions

- Modules are finitely generated left modules.
- `underline(mod A)` is the quotient of `mod A` by the ideal of maps factoring
  through projectives.
- A stable equivalence is a `k`-linear equivalence
  `underline(mod A) ~= underline(mod B)`; no lift, exactness, or Morita-type
  hypothesis is assumed.
- Write `s_np(A)` for the number of isomorphism classes of nonprojective simple
  left `A`-modules. This is unchanged by deleting semisimple direct factors.
- The word *rank* in the campaign title means `s_np(A)`, not the rank of the
  ordinary or stable Grothendieck group.

## Current theory map

The [joint moments](notes/2026-12-29-184818-joint-euler-moments-from-flags-of-partial-sections.md) of the section construction lead
to a [reciprocity of Hall series](notes/2026-12-29-184818-the-hall-series-of-the-two-opposite-section-constructions.md) in arbitrarily large
generic augmentations. For each stable class the remaining freedom
is a [table of projective multiplicities](notes/2026-12-29-184818-pairing-the-two-projective-multiplicities-at-a-fixed-stable-module.md). At the zero
module the iterated sums in the two orders are the two desired
counts. Exchanging them still requires a proof specific to that
case (Claims 118–120, proved/agent).

For ordinary path algebras [Euler products with Hom weights](notes/2026-12-29-182701-finite-euler-products-for-finitely-presented-modules-over-path-algebras.md)
reduce to finite Möbius calculations. The [partial section version](notes/2026-12-29-182701-euler-products-by-submodules-with-partial-sections.md)
computes the first moments of the paired simple dimensions by ordinary
module flags. In particular, testing a single socle multiplicity gives
an Euler integral supported on one dimension vector. The unbounded
double summation in Claim 92 still needs justification (Claims 116–117,
proved/agent).

The [one-sided relation spaces](notes/2026-12-29-173946-one-sided-relations-and-their-common-kernel-conditions.md) have a common description
by map ideals. On [simultaneous subdivisions](notes/2026-12-29-173946-the-defect-matrix-on-subdivided-algebras.md) the remaining
weights are precisely the kernel of the transpose of the sum of the
two rectangular arrow matrices. A second construction uses
[projective middle terms](notes/2026-12-29-173946-projective-middle-terms-and-two-perfect-cones.md) to realize a common Frobenius
category and two perfect projection cones. A [Hochschild comparison](notes/2026-12-29-173946-two-hochschild-spectral-sequences-for-the-simultaneous-lifts.md)
isolates the two counts on a spectral sequence page, with a differential
still to control (Claims 113–115, proved/agent).

[Mixed maps between simple systems](notes/2026-12-29-170005-determinants-and-spectra-from-mixed-maps-of-simple-systems.md) give equal
determinants for arbitrary choices of subspaces. Using both directions,
the [finite matrix of the two removal rules](notes/2026-12-29-170005-a-finite-matrix-for-the-defect-of-the-two-removal-rules.md) records the
remaining defect at eigenvalue one. Its right nullity minus the
opposite right nullity is exactly the simple-count discrepancy in
the disjoint weakly symmetric setting. The [socle hyperplanes and
Fourier series](notes/2026-12-29-170005-socle-hyperplanes-and-fourier-series-for-simultaneous-splittings.md) describe lifts of projective triples and
reduced diagrams (Claims 110–112, proved/agent).

[Simultaneous splittings](notes/2026-12-29-155418-simultaneous-splittings-and-derived-hom-over-the-deformed-tensor-algebra.md) have two Serre subcategories
and an explicit derived adjoint after enlargement. The mixed
bimodule [splits stably](notes/2026-12-29-155418-normalizing-weakly-symmetric-pairs-and-splitting-the-middle-bimodule.md) as ΩF⊕Ω⁻¹F under the
normalizations there. [Central socle parameters](notes/2026-12-29-155418-central-socle-parameters-for-mixed-extensions.md)
test mixed lifts by a single linear equation for a split
epimorphism with indecomposable target. After enlargement
[all nonzero stable labels](notes/2026-12-29-155418-simple-simultaneous-splittings-by-partial-traces-and-their-stable-labels.md) occur on simples, so
simplicity alone does not identify the two families (Claims
106–109, proved/agent).

[Simultaneous subdivision](notes/2026-12-29-144815-subdivision-of-both-simple-systems-and-a-common-additive-quotient.md) preserves the discrepancy
and makes both lists of simple images consist only of radicals and
socle quotients of indecomposable projectives. The two residual
algebras by the trace ideals are hereditary (Claim 102).
[Closed flags](notes/2026-12-29-144815-closed-flags-for-matrix-coefficients-and-a-mixed-kernel.md) give a uniform congruence for matrix
coefficients. [Monomorphism lists](notes/2026-12-29-144815-smooth-lists-of-monomorphisms-omitting-projective-stalks.md) give an inverse
graded Hom formula. The [radical lift](notes/2026-12-29-144815-lifting-orthogonal-bricks-to-a-trivial-extension-and-failure-of-generation.md) to a graded
trivial extension preserves orthogonality but can lose generation
(Claims 103–105, all proved/agent).

For disjoint systems on weakly symmetric endpoints the
[simultaneous lift](notes/2026-12-29-133642-simultaneous-lifts-of-two-ordinary-endomorphism-algebras.md) has two cofinite ideals with free
tensor layers. Counting their conormal generators gives the two
simple counts. For symmetric endpoints these counts are also
codimensions from [squares of complementary ideals](notes/2026-12-29-133642-complementary-ideals-and-their-squares-in-a-symmetric-corner.md).
The [normalized flag complex](notes/2026-12-29-133642-the-normalized-flag-complex-and-projective-total-matchings.md) is intrinsic under stable
equivalence of Morita type and contracts to the Cartan map. A
projective-total matching counts each system separately but admits
infinite alternating paths when the testers change
(Claims 99–101, proved/agent).

**[Loewy length four and socle quotients](notes/2026-12-29-120703-simple-systems-under-socle-deformations-and-counting-at-loewy-length-four.md)**
([Claim 98](CLAIMS.md#98-positive-gradings-on-socle-quotients-and-loewy-length-four),
proved/agent). Over an algebraically closed field any k-linear additive
stable equivalence preserves the count if the radical of one algebra has
fourth power zero. More generally a nonnegative grading with semisimple
degree-zero part suffices on the basic algebra modulo an ideal in the
left or right socle. At fixed socle quotient and Nakayama permutation
the simple-minded systems of basic selfinjectives without semisimple
blocks agree as sets of modules
([Claim 22](CLAIMS.md#22-simple-systems-over-a-fixed-socle-quotient)).
This allows replacement by a graded lift of a positively graded socle
quotient.

**[One graded source](notes/2026-12-29-112101-nonprojective-simple-counts-from-a-grading-on-one-algebra.md)**
([Claim 97](CLAIMS.md#97-nonprojective-simple-counts-from-a-grading-on-one-algebra),
proved/agent). Over an algebraically closed field, arbitrary k-linear
additive stable equivalences preserve the count when one basic algebra
has a nonnegative grading with semisimple degree-zero part. For
selfinjective sources, or for the Frobenius part of a node-free model,
it suffices that every nonsemisimple basic block have a homogeneous
Frobenius grading of nonzero degree. No grading assumption on the partner
is needed. This includes all trivial extensions and all finite-dimensional
algebras with path-length homogeneous relations.

The target is [`C5`](../auslander-reiten-smalo-book-problems/QUESTIONS.md#c5-simple-nonprojectives-under-stable-equivalence)
and remains open in general. Xi--Zhang, arXiv:2207.10848v5 and its 2026
*Mathematische Annalen* version, survey earlier cases. Li--Xi,
arXiv:2511.19051v2, lines 175--177, report the open status in March 2026.
Their Theorem 1.1(2), lines 211--215, adds
all algebras stably equivalent to a centralizer algebra of one matrix. See the
[current-status check](notes/2026-08-02-102724-current-literature-status.md)
and the [representation-finite/Frobenius-finite audit](notes/2026-08-05-221636-representation-finite-and-frobenius-finite-audit.md).
In the algebraically closed setting, Martinez--Villa's Theorem 3.4 proves the
representation-finite case for arbitrary stable equivalences. Xi--Zhang
extend this to every pair for which one algebra is Frobenius-finite (Claim
`11`): node elimination preserves `s_np` and Frobenius-finiteness, the
node-free Frobenius parts are stably equivalent, and the
representation-finite theorem finishes the reduction. The [valued-mesh argument](notes/2026-12-05-144151-valued-mesh-counts-over-arbitrary-fields.md) gives the same Frobenius-finite conclusion over **every field** (`proved/agent`). Any counterexample must have representation-infinite node-free Frobenius parts on both sides.

Chen–Xing–Zhang, [arXiv:2612.34085v1](notes/2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md),
give [generation tests](CLAIMS.md#94-generation-tests-for-orthogonal-systems)
for selfinjective blocks. Over any field, every finite weakly simple-minded
system of a split selfinjective biserial algebra A generates by extensions
and has size s_np(A). Each member has stable endomorphism ring k.
This gives C5 for every Artin stable
partner ([Claim 95](CLAIMS.md#95-simple-counts-for-split-selfinjective-biserial-algebras),
`proved/literature`). For k-linear stable equivalences of finite-dimensional
algebras, it suffices that the [Frobenius part of one node-free model](notes/2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md#frobenius-parts)
be split biserial. This includes all split biserial sources, even nonselfinjective ones
([Claim 96](CLAIMS.md#96-simple-counts-from-a-split-biserial-frobenius-part),
`proved/agent`).

The [Galois character theorem](notes/2026-12-05-145956-simple-permutation-characters-for-radical-cube-zero-forms.md) gives equality over a perfect field and its algebraic extensions for radical-cube-zero selfinjective sources. It also holds when both [geometric basic algebras are connected Brauer graph algebras](notes/2026-12-05-145956-simple-permutation-characters-for-brauer-graph-forms.md). In a [finite-field group-algebra example](notes/2026-12-05-152944-unequal-simple-counts-for-two-finite-field-forms.md), two factors have three and two simple modules over F₃ and become Morita equivalent over F₉. A Frobenius action on graded indecomposables rules out stable equivalence over F₃. For a [Klein-four skew group construction](notes/2026-12-05-162934-schur-multipliers-and-stable-equivalences-for-skew-group-algebras.md), the Cartan characters exclude commutative complete intersections. A coherent projective action on a stable Morita bimodule would force each involution’s fixed-point algebra, for commutative Frobenius sources, to be a fibre product of two exchanged branches.

[The realization theorem](notes/2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md) constructs a finite-dimensional selfinjective Morita-type partner for every generating simple-minded system over a perfect field. In particular any discrepancy for an arbitrary additive equivalence can be realized by bimodules after replacing a partner. [Claim 39](notes/2026-12-05-163727-prime-field-tests-for-arbitrary-stable-equivalences.md) reduces the whole perfect-field conjecture in characteristic p to the Morita-type case over Fₚ. [A split counterexample](notes/2026-12-05-170511-field-propagation-of-split-counterexamples.md) over an algebraically closed field would give examples over every field of its characteristic, and in characteristic zero over every field of all sufficiently large positive characteristics. [Claim 35](notes/2026-12-05-155322-finite-field-reduction-for-stable-equivalences-of-morita-type.md) controls inseparability for actual bimodules over arbitrary fields. [Claim 37](notes/2026-12-05-161712-specialization-of-stable-equivalences-with-dg-models.md) gives a separate specialization preserving dg comparison data on specified split endpoints.

[Claim 57](notes/2026-12-05-210908-recognizing-stable-module-categories-from-one-sign-of-suspension.md) gives a finite certificate for a counterexample without having to specify either endpoint algebra. It would suffice to exhibit two orthogonal brick families of unequal sizes in a Hom-finite algebraic triangulated category, give unshifted extensions and summands building each from the other, and obtain all desuspensions of the first the same way. No such diagrams are known here. In the other direction [Claim 58](notes/2026-12-05-210908-depth-two-frobenius-extensions-realizing-stable-equivalences.md) reduces arbitrary split stable Morita pairs to two-sided depth-two Frobenius extensions. The rank lost by induction on projective classes equals the rank lost on ordinary module classes. Equality between the rank lost and the rank missing in its target remains open. [Numerical two-cell models](notes/2026-12-05-210908-two-cell-multiplicities-and-bimodule-hom-dimensions-at-unequal-ranks.md) with unequal ranks satisfy all the composition multiplicities and degree-zero bimodule Hom dimension identities for such a symmetric pair.

The mixed maps in two disjoint systems have a [cyclic four-linear form](notes/2026-12-05-213735-the-cyclic-trace-of-a-triple-toda-bracket-of-mixed-simple-maps.md) in a symmetric stable category. The formula compares actual compositions and projective factorizations in the two algebra models. [Two selfinjective corners of one ambient algebra](notes/2026-12-05-213735-selfinjective-corners-of-a-common-singularity-category.md) obtained by singularity-preserving truncations have Morita-equivalent nonsemisimple parts. [Complementary stratifying quotients](notes/2026-12-05-213735-selfinjective-quotients-from-complementary-stratifying-ideals.md) can give two stable models without that identification. An unequal pair from this construction over finite-dimensional smooth diagonal algebras would require nonsymmetric selfinjective quotients.

[Claim 59](notes/2026-12-05-213735-three-step-frobenius-filtrations-and-an-obstruction-to-specializing-a-pair.md) degenerates every split basic Frobenius algebra to a radical-cube-zero Frobenius algebra. The comparison with arbitrary partners cannot be specialized along this family in general, even when the opposite special algebra and the equivalence are free to vary. A [quotient-compatible thickening](notes/2026-12-05-213735-quotient-compatible-bimodules-and-inflated-simple-systems.md) must annihilate the external projective corrections on the surviving vertices.

[Claim 60](notes/2026-12-05-215907-tame-equivariantization-and-joint-stabilizer-multipliers.md) can detect unequal counts after taking equivariant objects even when every individual group element has matching fixed-point counts. The test compares commutators of intertwiners on jointly fixed bricks. In the [simultaneous Mathieu test](../../results/stable-simple-rank/m22_simultaneous_involutions.md) both relevant commutators equal −1 and both equivariant counts are five. A biadjoint stable Morita pair also induces [inverse Witt transfers](notes/2026-12-05-215907-witt-transfer-for-the-singularity-categories-of-enveloping-algebras.md) on the singularity categories of its enveloping algebras. The first nonzero mixed higher composition in two generating systems can have [arbitrarily large arity](notes/2026-12-05-215907-unbounded-first-arity-of-mixed-products-of-generating-systems.md).

[Claim 61](notes/2026-12-05-222712-ordinary-hom-differences-and-the-stable-auslander-reiten-mesh.md) identifies the exact rank of the ordinary Hom-dimension difference on all nonprojective indecomposables with the number of labels simple on exactly one side. Its signed count is still unknown. The common mesh operator recovers the Cartan kernel and cokernel but its Fredholm index vanishes separately in each presentation. For the equivariant route, [tame realization](notes/2026-12-05-222712-tame-equivariant-realization-and-compatible-positive-gradings.md) proves equality of the two equivariant counts in characteristic zero under independent positive gradings. [Stable conjugacy in a pointed tensor category](notes/2026-12-05-222712-stable-conjugacy-of-invertibles-and-simple-counts-under-descent.md) gives a direct counterexample test over finite fields. The known conjugacy instance has further simples which compensate.

[Claim 62](notes/2026-12-12-201609-lifting-stable-equivalences-to-completed-path-algebras.md) reduces the unrestricted problem over an algebraically closed field to counting vertices of two completed path algebras. Their cofinite relation ideals are the two products in a Morita context with pairings injective on tensor products and bimodules finite projective on each side. Both quotients must be selfinjective without semisimple summands. All matched powers of the ideals give singular equivalences. [Claim 71](notes/2026-12-13-053700-recovering-the-partner-from-minimum-ranks.md) recovers the partner directly from the projective cover and injective hull matrices of the simple images. Minimum ranks give its relations by Schur complements. The common category of factorizations has a hereditary quotient for either choice of surviving labels.

[Claim 63](notes/2026-12-12-205018-adding-simple-modules-by-formal-projective-factorizations.md) reverses a corner cut at a Nakayama-stable set of simple labels with vanishing mutual first and second extensions. Adding vertices for a stable semibrick on both sides of a Morita-type equivalence gives matching new simples and preserves the original count difference.

[Claim 64](notes/2026-12-12-212714-mobius-inversion-and-large-projectives-in-the-stable-hall-algebra.md) gives an inverse in the stable Hall algebra over finite fields whose squared norm recovers the chosen simple count. Comparing the two norms by interchanging the Möbius sums can fail even for a syzygy self-equivalence.

[Claim 65](notes/2026-12-12-230917-open-images-on-representation-varieties-and-the-two-ranks.md) realizes the two rank defects of the composition map over ℂ as the first two homotopy groups of one open set of projective-free modules. Their free ranks can both be large. Openness of all multiplicity orbits alone does not force equality.

[Claim 66](notes/2026-12-13-003508-transport-of-presilting-complexes.md) gives a one-sided count test with a three-term presilting complex over a generator endomorphism algebra. Maps through projectives on cohomology give the exact obstruction to preserving presilting. The two-term construction using minimal approximations of the projectives can fail for every choice of auxiliary module even for a syzygy power.

[Claim 67](notes/2026-12-13-011501-matrix-ranks-and-restriction-of-two-layer-simple-systems.md) gives the count when all members of one transported system are killed by the square of the radical. In particular, a generating singleton on a multivertex selfinjective algebra must have at least three Loewy layers at every syzygy. The matrix rank inequality in the proof applies without any layer bound.

[Claim 68](notes/2026-12-13-022640-top-maps-and-rigid-bases-of-the-stable-functor-category.md) identifies a rigid basis in the coherent stable functor category indexed by all indecomposables except the ordinary simples. It comes from a finite-global-dimension quotient keeping top maps. The corresponding subgroup has codimension the simple count. The intrinsic Euler map on the whole group recovers the Cartan kernel and cokernel.

[Claim 69](notes/2026-12-13-025930-two-generator-endomorphism-algebras-as-quotients-of-a-common-selfinjective-algebra.md) realizes the two generator endomorphism algebras of Claim 48 as quotients of a common selfinjective algebra. It lifts the original equivalence while matching every label in one quotient. Mutual annihilation of the two idempotent ideals and finite global dimension of both quotients alone allow unequal corner counts. [Claim 72](notes/2026-12-13-063828-extending-a-stable-equivalence-by-replacing-a-corner.md) lifts a Morita-type equivalence at any Nakayama-stable corner, fixing the whole complementary quotient and preserving the count difference.

[Claim 76](notes/2026-12-20-071020-triangular-tilting-over-completed-path-algebras-and-their-truncations.md) gives a two-term tilting equivalence over the two completed path rings of Claim 62, compatible with arbitrary matched truncations of the specified form. For symmetric algebras with disjoint simple systems, [Claim 77](notes/2026-12-20-071020-transport-of-a-trace-between-two-triangular-algebras.md) realizes the two algebras as ordinary images of derived-corresponding trace maps. Counting mutually orthogonal twists fails because [explicit cones identify some of their classes](notes/2026-12-20-071020-simultaneous-twists-by-an-odd-central-trace.md). [Claim 78](notes/2026-12-20-071020-injective-resolutions-after-replacing-an-unstable-corner.md) realizes the discrepancy as a Serre trace on a two-layer algebra. [Claim 79](notes/2026-12-20-071020-bimodules-for-one-and-three-labels-in-the-lowest-degree.md) gives unequal counts for the lowest-degree product identities. [Claim 80](notes/2026-12-20-071020-projectivity-and-the-count-in-short-graded-lifts.md) prevents the proposed lift and gives a general projectivity test for these graded kernels. [Claim 81](notes/2026-12-20-073316-counting-by-the-width-of-a-relative-cartan-matrix.md) gives the count using relative Euler classes even with singular ordinary Cartan matrices, provided both graded endpoints meet the relative hypotheses. [Claim 82](notes/2026-12-20-073316-trace-cancellation-and-socle-restrictions-for-nilpotent-projective-endomorphisms.md) gives a finite-field character sum on nilpotent endomorphisms of projectives. Joint cancellation restricts the nonprojective summands of the images but still leaves projective summands and two different degree vectors. [Claim 83](notes/2026-12-20-080243-the-joint-jordan-types-of-nilpotent-projective-pairs.md) computes the joint character sum in bounded degrees. The two one-sided specializations telescope independently.

[Claim 84](notes/2026-12-20-080243-an-equivariant-derived-equivalence-of-cuspidal-orders.md) realizes the pair by orders on a cuspidal cubic. A derived equivalence exchanges the coefficient counts at the cusp and at a smooth point, preserving their sum. [Claim 85](notes/2026-12-20-080243-relative-approximations-and-their-exact-grothendieck-group.md) computes the relative Grothendieck group for the family in Claim 74, including the case of nonfaithful images modulo the socle.

[Claim 73](notes/2026-12-20-063210-subdivision-and-the-first-nonzero-extension.md) carries any discrepancy to arbitrarily long strings of even syzygies of ordinary simples. A [second construction](notes/2026-12-20-063210-syzygies-and-cosyzygies-of-one-family-of-simples.md) gives the syzygies and cosyzygies of the same simples. [Claim 75](notes/2026-12-20-063210-removing-the-top-and-socle-of-two-simple-systems.md) gives a criterion for retaining the distinct labels in two-term complexes after removing top and socle. [Claim 74](notes/2026-12-20-063210-inverse-presentation-matrices-and-a-two-term-tilting-complex.md) transfers the discrepancy by tilting to two auxiliary families. When both original families are faithful modulo the socles, both auxiliary families are shorter. Iteration has not been established.

[Claim 70](notes/2026-12-29-112101-nonprojective-simple-counts-from-a-grading-on-one-algebra.md#summands-of-the-diagonal-syzygies)
gives equal tensor traces on each summand of a diagonal syzygy, by
the shifted-unit argument of resolving-pic:150. The graded Cartan
determinant of any split basic finite-global-dimension algebra with
degree-zero vertices is constant even for mixed degrees. Comparing
Serre determinants of [generator endomorphism algebras](notes/2026-12-05-183132-serre-operators-on-generator-endomorphism-algebras.md)
now works without inverting the original Cartan matrices.

The unrestricted conjecture is open. Claim 13 settles arbitrary additive stable equivalences from a selfinjective algebra with radical cube zero or a graded Frobenius algebra with a [hereditary sheaf model](notes/2026-12-05-152944-counting-simple-systems-in-a-hereditary-sheaf-model.md), including trivial extensions of tubular and wild canonical algebras, and Claim 17 covers cyclic repetitive orbit algebras of hereditary quiver type. [Claim 45](notes/2026-12-05-175931-simple-counts-for-smoothable-artinian-gorenstein-algebras.md) proves rank one for every smoothable commutative local Gorenstein algebra, including every Artinian local complete intersection regardless of embedding dimension or characteristic. For any split local Frobenius coefficient algebra U over an algebraically closed field, [every member of a generating system over U⊗k[z]/z²](notes/2026-12-05-190818-graded-stable-bricks-over-a-local-frobenius-algebra-with-a-dual-number-factor.md) is a shift of its simple. A single truncated-polynomial factor in the socle quotient suffices for [every simple-minded system to be a shift of the unique simple](notes/2026-11-19-091312-detecting-the-simple-from-one-truncated-polynomial-factor.md), with arbitrary multiplication in the complementary factor. Claim 22 shows that [the syzygies of a system member](notes/2026-11-19-091312-syzygies-of-open-orbit-modules-across-socle-equivalent-algebras.md), as modules over a fixed socle quotient, are the same on every local Frobenius lift.

[Claim 28](notes/2026-12-05-202902-simple-counts-for-the-exceptional-seven-dimensional-frobenius-algebra.md) gives count one through dimension seven for all nonsemisimple basic local selfinjective sources over an algebraically closed field of characteristic other than seven. The last source is a Jordanian twist of a commutative plane complete intersection. Inducing the inverse simple images over a cyclic extension with inseparable division residue lets one transfer their mixed extension groups back to that complete intersection. In characteristic seven the count holds through dimension six and for commutative sources through seven; [one noncommutative socle quotient](notes/2026-11-19-091312-local-frobenius-sources-of-dimensions-six-and-seven.md) remains. [Formal lifting of Morita-type bimodules](notes/2026-12-05-175931-lifting-both-bimodules-along-an-associative-deformation.md) and [decomposition-map homotopies](notes/2026-12-05-175931-chain-homotopy-of-decomposition-maps.md) preserve the difference in total simple counts along any one-parameter deformation with split special fibers. In the smoothable commutative case the root lattice gives equality and closes the eight-dimensional even-subring case. In characteristic different from two and three this covers all commutative local Gorenstein algebras of length at most thirteen, and length fourteen in embedding dimension at most five. Claim 26 gives a separate class of mixed two-generator algebras in unbounded dimensions. Other rank-one cases include local Hopf and diagonal Nichols algebras, quantum complete intersections, connected graded twists and local coinvariants as specified in the catalog. These results have evidence status `proved/agent`. Independent review, owner review and bibliographic priority are outstanding.

The [finite mesh proof](notes/2026-11-19-074802-finite-mesh-density-and-the-infinite-radical.md) establishes the requested finite-type formula without the classification of representation-finite selfinjective algebras. Each stable irreducible component contributes N/L, where N is its number of vertices and L its radical nilpotency index. Over a finite field the [orders of stable automorphism groups of direct sums](notes/2026-12-05-202902-finite-mesh-counts-from-orders-of-stable-automorphism-groups.md) determine the same finite-type count. A [curve of scalar stable bricks](notes/2026-12-05-202902-curves-of-stable-bricks-and-divergence-of-finite-field-mass.md) forces the unweighted object mass to diverge after a finite extension. In an infinite component the almost-vanishing Serre maps belong to every radical power, so this finite-layer argument cannot recover them.

The central difficulty is that an arbitrary equivalence of stable categories
need not send simple modules to simple modules. The ordinary additive
structure detects every nonprojective indecomposable, so merely counting
indecomposables or taking the split Grothendieck group does not isolate the
finite subset of simple objects. Any successful route must recover
`s_np(A)` from genuinely intrinsic stable-category data, or use the reduction
to selfinjective algebras to add triangulated structure without silently
assuming that the given equivalence is exact.

In the selfinjective core, the image of the source simples is a
simple-minded system. Over a perfect field, equal cardinality for all such systems is now equivalent to the count for additive stable equivalences by Claim 38. Claim `1` gives a precise
descent mechanism: once a triangle autoequivalence moves an image system into
nonempty intersection with the canonical simples, simple-minded-system
reduction removes the common Nakayama-stable subset and passes to a smaller
selfinjective corner. The missing general step is to force such an alignment,
or to find another intrinsic descent datum. [Claim 29](notes/2026-11-19-092159-descent-by-composition-factors.md) gives a descent without a matched simple: when proper Nakayama-stable sets of simples are supported on one another under the equivalence in both directions, the original discrepancy splits between a pair of supported quotients and a pair of complementary corners. The [boundary matching theorem](notes/2026-12-05-162934-matching-boundary-simples-and-interior-corners.md) shows that every nonempty proper compatible support in a connected block actually forces individual simple modules to match. A minimal counterexample must therefore have a strongly connected directed graph of composition factors. The graph always has that property when one side is local.

Claim `2` isolates the rank-one base case. Claim `11` already closes it when
the local selfinjective source is representation-finite, so the live source is
representation-infinite. If such an algebra `A` of dimension `d` is
triangle-stably equivalent to `B`, then `B` has one
block, admits a Nakayama-stable singleton simple-minded system, and has Cartan
Smith form `diag(1^(n-1),d)`. A symmetric source forces `B` to be weakly
symmetric. The remaining base theorem is to show that these circumstances
force `n=1`; the unit Smith factors show why stable `G_0` alone cannot do so.

Claim `3` adds positive integral filtration data. If `t` is the composition
vector of the singleton image and `m` records the lengths of the inverse
images of the target simples, then `I+C_B P=t m^tr` and
`m^tr t=1+dq`. For `n>1`, the image brick has every simple in both top and
socle, all entries of `t,m` are at least two, and `|det P|=q>0`. In the
symmetric Morita-type case the stronger identity
`C_B^(-1)=m m^tr/d-P` fixes the Cartan discriminant form. Arithmetic alone
still admits false candidates, so the next step must use the stable-brick or
Auslander--Reiten structure.

Claim `4` supplies that structure. For a symmetric local source, every
syzygy of the singleton image is again a sincere stable brick, consecutive
syzygies are joined by a unique almost-vanishing morphism, and every
Auslander--Reiten middle term on this orbit has sincere top and socle. Thus a
counterexample requires an entire two-sided sincere AR orbit. The no-node
minimal-exact-sequence theorem preserves these projective-cover sequences but
not the decomposition of their projective middle terms; that is the precise
remaining loss of rank.

Claim `5` sharpens the Morita-type subcase. The projective error bimodule over
the local source is free of a rank `q` satisfying
`q=dim End_B(T)-1>=n` in every multi-simple counterexample. The positive
matrix `P` is the target error-bimodule decomposition matrix, every one of its
entries is positive, and every syzygy of `T` has ordinary endomorphism
dimension at least `n+1`. This rules out the former `n=2,q=1` numerical model,
although a new `n=2,q=2` arithmetic model shows that dimension inequalities
alone still do not finish the base case.

Claim `6` locates the simple count inside ordinary multiplication without a
Morita-type assumption. Every target simple contributes an independent
element to the two-sided socle of `End_B(T_r)` for every syzygy on the sincere
orbit. Thus any one Frobenius endomorphism algebra proves `n=1`; conversely, a
counterexample forces every one of these local endomorphism algebras to be
non-Frobenius with two-sided socle dimension at least `n`. Ambidextrous
adjunction alone gives a Frobenius monad, not automatically a Frobenius
endomorphism algebra, so that last implication cannot be assumed.

Claim `7` couples these endomorphism radicals at adjacent syzygies. The top
vector `a_r` of `T_r` is exactly the socle vector of `T_(r+1)`, and the two
radical dimensions have an exact Hom--Ext balance. A multi-simple
counterexample must satisfy
`a_r^tr(C_B-2I)a_r>=2n` for every strictly positive top vector along the
entire orbit, and its Cartan spectral radius is at least four. At the
boundary value four, all orbit modules have Loewy length two, their
endomorphism radicals are square-zero, the target has fourth radical zero,
and their top vectors obey an exact second-order recurrence.

Claim `8` eliminates that entire boundary. The filtration identity in Claim
`3`, evaluated on a primitive integral Perron vector and combined with the
equality recurrence from Claim `7`, forces every coordinate of that primitive
vector to be even. Thus every multi-simple rank-one counterexample has Cartan
spectral radius strictly greater than four. This is still a necessary
condition rather than the rank-one theorem, but it moves the remaining case
into a genuine growth regime without any Morita-type assumption.

[The projective-summand formula](notes/2026-12-05-144520-composition-vectors-and-ranks-of-maps-through-projectives.md) counts each indecomposable projective in the middle term of an extension by the rank of a map on stable Hom. It gives the composition vector of FX corrected by the dimensions of maps through source projectives for every X and arbitrary Cartan matrices (Claim 31). When the Cartans are nonsingular it also gives an intrinsic rational pairing on ordinary modules modulo projectives.

For a graded symmetric source the [graded projective-map theorem](notes/2026-12-05-150452-graded-projective-maps-cartan-signatures-and-simple-counts.md) recovers a Laurent-unimodular matrix using only the additive equivalence. Its signatures give equal ordinary Cartan signatures in odd symmetrizing degree. The [formal Laurent example](notes/2026-12-05-155322-limits-of-the-graded-cartan-recurrence.md) shows that the projective-map matrix, Cartan cokernel, and forward syzygy recurrence can all satisfy the numerical identities with different simple counts.

In rank one, Claim 9 identifies Claim 10's radical-dimension matrix with the entire filtration matrix. The lengths m of the inverse simple images satisfy Cm=du, where u is the composition vector of the image of the local simple and d is the source dimension. These identities hold at every syzygy shift for additive stable equivalences. The nonzero alternating defect in the old arithmetic model is excluded.

A basic local counterexample has dimension at least eight, except in characteristic seven where a noncommutative source can still have dimension seven. A commutative one in characteristic different from two and three has length at least fourteen.

[Claim 86](notes/2026-12-20-103152-a-common-frobenius-category-in-the-completed-context.md) realizes both module categories as quotients of one Frobenius category in the completed context. Its exact Grothendieck group has rank n+m. [Claim 87](notes/2026-12-20-103152-double-centralizer-and-approximation.md) identifies the double centralizer quotient in the setting of Claim 85.

[Claims 88–89](notes/2026-12-20-103152-a-morita-context-over-ordinary-path-algebras.md) give a Morita context over ordinary path algebras with n and m vertices up to Morita equivalence. [Claim 90](notes/2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md) describes the joint parameter spaces of paired simple modules outside the two embedded families.

[Claim 91](notes/2026-12-20-104056-a-convergent-joint-hall-mass-and-a-fourier-identity.md) gives a convergent joint Hall series for this pairing. Its value at one vanishes, so convergence of the logarithm there does not follow. [Claims 92–93](notes/2026-12-20-104056-arbitrary-coefficients-and-complementary-sections.md) relate the canonical sections to arbitrary coefficient algebras acting on QI and PJ, and give a compatible involution by complementary idempotents.

## Durable claims

- [`1`](CLAIMS.md#1-one-step-simple-minded-system-alignment-descent): a
  nonempty canonical-simple overlap reduces the cardinality problem to the
  complementary selfinjective corner (`proved/agent`).
- [`2`](CLAIMS.md#2-constraints-on-the-rank-one-base-case): a target
  triangle-stably equivalent to a local selfinjective algebra satisfies
  one-block, singleton-SMS, Cartan Smith-form, and weak-symmetry constraints
  (`proved/agent`).
- [`3`](CLAIMS.md#3-positive-filtration-matrices-in-rank-one): mutually
  inverse positive filtrations impose integral matrix, determinant, sincerity,
  and symmetric Morita-type discriminant constraints (`proved/agent`).
- [`4`](CLAIMS.md#4-the-sincere-syzygy-and-auslander--reiten-orbit): every
  syzygy and relevant AR middle term in a symmetric-source rank-one
  counterexample must be sincere, with a one-dimensional almost-vanishing
  link between consecutive syzygies (`proved/agent`).
- [`5`](CLAIMS.md#5-morita-type-defect-rank-in-the-local-base-case): in the
  symmetric Morita-type subcase the projective error rank is at least the
  target simple count, its multiplicity matrix is strictly positive, and
  every image syzygy has ordinary endomorphism dimension at least `n+1`
  (`proved/agent`).
- [`6`](CLAIMS.md#6-the-endomorphism-socle-obstruction): the two-sided socle
  of every ordinary endomorphism algebra on the sincere syzygy orbit has
  dimension at least `n`; a Frobenius endomorphism algebra at any orbit point
  proves the target local (`proved/agent`).
- [`7`](CLAIMS.md#7-adjacent-syzygy-endomorphism-balance): consecutive top
  and socle vectors coincide across syzygy, and adjacent endomorphism-radical
  dimensions obey an exact Cartan/Hom balance forcing
  `a_r^tr(C_B-2I)a_r>=2n` and Cartan spectral radius at least four in every
  multi-simple counterexample, with a rigid Loewy-length-two recurrence at
  equality
  (`proved/agent`).
- [`8`](CLAIMS.md#8-strict-cartan-spectral-gap-in-rank-one): the filtration
  identity makes the radius-four recurrence arithmetically impossible, so
  every multi-simple rank-one counterexample has Cartan spectral radius
  strictly greater than four (`proved/agent`).
- [`9`](CLAIMS.md#9-cartan-identities-along-a-rank-one-equivalence): for any additive stable equivalence from a node-free local symmetric algebra, the Cartan-dual lengths equal the inverse-image lengths and the radical Hom dimensions give all filtration multiplicities (`proved/agent`).
- [`10`](CLAIMS.md#10-projective-map-balance-for-the-inverse-simple-minded-system):
  stable orthogonality makes the radical of the inverse-system endomorphism
  algebra its projective-map ideal, whose positive block-dimension matrices
  obey an exact adjacent balance with constant antisymmetric part
  (`proved/agent`).
- [`11`](CLAIMS.md#11-frobenius-finite-positive-boundary-and-selfinjective-reduction):
  arbitrary stable equivalences preserve `s_np` when one algebra is
  Frobenius-finite over an algebraically closed field; node removal and
  Frobenius parts give the exact selfinjective reduction
  (`proved/literature`).
- Claims 12–28 in [the catalog](CLAIMS.md) cover the finite mesh formula, graded and orbit counts, short modules, bilateral descent, the local source theorems and deformations.
- [Claim 29](CLAIMS.md#29-descent-by-composition-factors-in-both-directions) gives descent for compatible sets of composition factors. [Claim 30](CLAIMS.md#30-relations-beyond-meshes-and-suspensions) shows that meshes and suspension relations can miss infinitely many independent exact relations even for an algebra with one simple.

[Independent geometric gradings](notes/2026-12-05-183351-permutation-characters-under-independent-positive-gradings.md) suffice over every field for a Morita-type pair if one is a homogeneous positive-degree Frobenius grading with finite-global-dimension zero part and the other has semisimple zero part. A counterexample over ℂ would give one between [weakly symmetric algebras over ℚ](notes/2026-12-05-183132-weakly-symmetric-rational-algebras-from-a-characteristic-zero-discrepancy.md) and over all sufficiently large prime fields. A source with finite outer Nakayama order would give [symmetric examples](notes/2026-12-05-190453-symmetric-counterexample-reductions-from-nakayama-classes-and-graded-twists.md) in that reduction. Independently, [generator endomorphism algebras](notes/2026-12-05-183132-serre-operators-on-generator-endomorphism-algebras.md) reduce the question to pairs of finite global dimension and dominant dimension at least two. Their Serre class operators can lose length-one blocks at eigenvalue one.

For every selfinjective U over a perfect field and N≥2, [Claim 52](notes/2026-12-05-192129-simple-minded-collections-from-truncated-polynomial-extensions.md) proves the count for every additive stable partner of U⊗k[z]/zᴺ, including after algebraic extensions. In the bounded derived category of triangular matrices over U, N−1 normalized translates of the system give a simple-minded collection. For every symmetric U over an algebraically closed field [the cyclic monodromy argument](notes/2026-12-05-192129-cyclic-monodromy-and-matrix-block-idempotents.md) gives the count for U⊗T with any nontrivial Artinian local complete intersection T, by a [smoothing with full symmetric monodromy](notes/2026-12-05-192129-symmetric-monodromy-for-smoothings-of-local-complete-intersections.md). Some cubic algebras retain a [nonzero radical in every order lift after every tensor product](notes/2026-12-05-192129-nonprojective-generic-simples-in-all-lifts-of-cubic-tensor-products.md). [Short symmetric algebras](notes/2026-12-05-192129-mixed-characteristic-transfer-for-short-symmetric-algebras.md) have mixed-characteristic lifts preserving all radical layers and any count discrepancy. In particular the singleton criterion for fourth radical power zero includes characteristic two.

[Claim 53](notes/2026-12-05-192129-simple-systems-under-a-cyclic-cover-and-clifford-forms.md) computes the entire set of possible simple-system sizes in a cyclic cover from the smaller cover of degree gcd(h,c), when the graded Nakayama automorphism belongs to the identity component and c is the Frobenius degree. The [Koszul-target theorem](notes/2026-12-05-192129-the-serre-orbit-test-for-frobenius-sources-over-perfect-fields.md) now applies to nonsymmetric graded Frobenius sources and gives equivariant counts over perfect fields.

[Claim 54](notes/2026-12-05-193505-upper-semicontinuity-of-the-least-stable-simple-count.md) reduces the unrestricted algebraically closed conjecture in each dimension to a lower bound at finitely many geometric generic Frobenius algebras. The existence of a partner with fewer simples is open in families with fixed split quotient. For the converse transfer from infinitely many prime characteristics to characteristic zero only the dimension of the larger-count basic source needs a bound; no initial size bound on the partner or the bimodules is needed.

[Claim 55](notes/2026-12-05-200753-fixed-generic-simples-and-truncations-of-symmetric-families.md) gives a one-sided lower bound whenever a Galois element moves every geometric generic simple of a lifted source. For a [minimal larger-count symmetric source](notes/2026-12-05-200753-separating-short-radical-directions-in-a-symmetric-algebra.md) with every vertex projective of Loewy length at least three, the short radical directions at each diagonal vertex have dimension at most one, and a nonzero one forces a count difference of just one.

[Claim 56](notes/2026-12-05-202902-modular-cyclic-crossed-products-with-semisimple-vertex-quotient.md) shows that a characteristic-zero counterexample would already give a discrepancy for two symmetric algebras over Fₚ(t) for every sufficiently large p. It uses an ordinary stable equivalence on the crossed algebras; the original split endpoints require no Nakayama grading or finite-outer-order assumption.

## Current opportunities

- For a selfinjective counterexample over an algebraically closed field,
  a discrepant block must have total socle degree zero for every integer
  grading. A discrepancy-preserving construction giving a nonzero degree
  on this block would suffice. The [specialization obstruction](notes/2026-12-05-213735-three-step-frobenius-filtrations-and-an-obstruction-to-specializing-a-pair.md)
  limits direct passage to an associated graded algebra.

- In the [augmented section construction](notes/2026-12-20-103152-augmenting-exterior-multiplicities-by-congruences.md) over ℂ, restrict the joint table of paired simples to projective vectors in the two exterior matrix images. The iterated Euler sums are −n and −m by the [ordinary quiver calculation](notes/2026-12-20-103152-ordinary-quivers-for-section-algebras.md). The table can have infinite support. Justifying the exchange of sums in this class remains open.

- Claim 72 preserves the discrepancy under replacement of a Nakayama-stable corner. A one-sided count bound for a suitable enlargement of each ordered pair would therefore suffice. The construction itself gives no such bound. Claim 67 handles systems killed by the square of the radical, and the unrestricted count remains open.
- In a minimal counterexample, every equivalence mixes the Nakayama orbits of the simple modules into a strongly connected graph as in Claim 29. Find a restriction on this strongly connected case that can distinguish unequal simple counts. The rank-one case already requires such a restriction in unbounded dimension.
- In the remaining dimension-seven case in characteristic seven, the socle quotient has y²=h x³ and yx−xy=δ x³ with hδ≠0. Its automorphisms act unipotently on the top of the radical, so it has no nontrivial integer grading. The two normal hypersurface proofs use hypotheses that fail in this case. See the [Jordan quotient and its automorphisms](notes/2026-11-19-091312-local-frobenius-sources-of-dimensions-six-and-seven.md).
- For an ungraded selfinjective algebra, a common object satisfying the finite-semibrick condition of Claim 15 would reduce the discrepancy on both sides. Its existence is unresolved.
- On a connected split symmetric algebra, [the universal-extension test](notes/2026-12-05-170511-universal-extensions-and-singleton-generation.md) decides for any specified stable brick whether it gives a local partner. The general difficulty is to construct such a brick or to exclude all candidates. [Claim 43](notes/2026-12-05-173110-graded-frobenius-algebras-with-a-transitive-simple-system.md) excludes a transitive geometric generating system of the wrong permutation character for a nonnegatively graded Frobenius algebra with homogeneous positive Frobenius degree and finite-global-dimension degree-zero part. The [geometric grading may be unmarked](notes/2026-12-05-183132-transitive-simple-systems-for-unmarked-frobenius-gradings.md); the transitivity conclusion concerns every algebra automorphism group. For a nonsplit counterexample [geometric Galois descent](notes/2026-12-05-170511-galois-descent-and-cyclic-actions-on-generating-stable-bricks.md) requires only a difference in orbit counts on a generating system.
- Prove the remaining representation-infinite rank-one base theorem: a
  one-block selfinjective target carrying the singleton image system in Claim
  `2` must itself have one simple module. The next local target is the full
  inverse-image simple-minded system
  `{X_(r,i)}` over the local source. Claim 9 equates the two matrices formerly compared here. The remaining issue is whether the resulting positive matrix of maps through the local projective can be realized by an orthogonal generating family of size greater than one. The [positive Cartan monoid](notes/2026-12-05-154556-the-positive-cartan-monoid-from-cones.md) gives a geometric target: show that some positive multiple of an individual inverse simple is a degeneration of a free module. The regular-orbit boundary can already be reducible when there is one simple.
- Prove an alignment theorem: after a triangle autoequivalence, every
  Nakayama-stable image-of-simples system meets the canonical simple system;
  Claim `1` would then give an induction.
- Weaken literal overlap to an intrinsic partial system whose
  bi-perpendicular reduction is still a stable module category of a smaller
  selfinjective algebra.
- Determine whether reconstruction of an image system supplies an invariant
  that compares its degree-zero semisimple rank with the target's canonical
  system without assuming an exact bimodule lift.
- Use stable Auslander--Reiten components to test alignment in
  representation-infinite selfinjective classes before attempting a general
  proof.

## Corrections and durable obstructions

A [seven-dimensional quantum deformation](notes/2026-12-05-200753-a-quantum-deformation-of-the-exceptional-seven-dimensional-algebra.md) has explicit [integral twisted-character indices](notes/2026-12-05-202902-integral-twisted-character-lattices-for-a-quantum-deformation.md) and [relative stable-center torsion](notes/2026-12-05-202902-stable-center-torsion-and-integral-symmetry-of-frobenius-orders.md). The corresponding decomposition-matrix constraints also occur on [Frobenius orders without a stable equivalence](notes/2026-12-05-200753-virtual-projectives-in-frobenius-orders.md), whose centers have a different specialization. A Frobenius order in equal characteristic zero with connected split basic special fiber, unipotent special Nakayama automorphism, symmetric generic fiber and center commuting with reduction is symmetric.


A [general cyclic cubic tensor](notes/2026-12-05-200753-generic-cyclic-tensors-and-three-changes-of-generators.md) in at least four variables has trivial projective stabilizer under independent changes in its three inputs. For three variables, [elliptic Sklyanin duals](notes/2026-12-05-200753-negative-hochschild-classes-of-elliptic-exterior-algebras.md) retain their local radical filtration under associative deformation even on a dense locus of finite-order parameters. On a graded stable partner, [nonzero Hochschild classes of zero-product arrow cycles](notes/2026-12-05-200753-hochschild-weights-of-loops-and-zero-product-cycles.md) bound their average arrow weight from below.


Restriction from the dual-number extension produces exactly [the derived-liftable simple systems](notes/2026-12-05-193505-derived-liftable-systems-and-restriction-from-dual-numbers.md); the Suzuki-block example excludes a lift with the same stable labels in general. A [triangular gluing with added simple vertices](notes/2026-12-05-193505-simple-minded-collections-in-the-triangular-gluing-of-stable-generators.md) admitting a bounded-derived lift with perfect complement forces a canonical simple overlap for a symmetric source. Modular cyclic wreath products [detect any original discrepancy in their stable Grothendieck groups](notes/2026-12-05-193505-wreath-product-cartans-and-balancing-projective-corrections.md). The [quotient admitting a cyclic tensor-power transfer](notes/2026-12-05-193505-cyclic-tensor-powers-modulo-induced-and-relatively-projective-modules.md) has, on ordinary Grothendieck groups, just the original mod-p stable quotient. In the [derived cyclic quotient](notes/2026-12-05-193537-diagonal-morphisms-in-the-derived-cyclic-tate-quotient.md) the diagonal morphisms are the original Tate extension groups tensored with cyclic Tate cohomology, with Frobenius twist. Its ordinary Grothendieck group after the full thick projective correction is exactly the original stable Grothendieck group modulo p. A cubic wreath product can have [connected nonsemisimple generic fiber in every order lift](notes/2026-12-05-193505-connected-geometric-generic-fibers-of-cubic-wreath-products.md).


[Freely varying top-to-socle extensions](notes/2026-12-05-190453-acyclicity-of-freely-varying-extensions-of-a-simple-system.md) of an image system have an acyclic quiver. At length five, [arbitrarily many orthogonal bricks](notes/2026-12-05-190453-orthogonal-bricks-with-generating-classes-over-a-fixed-local-algebra.md) each generate the stable Grothendieck group while none belongs to a generating system; central scalar nullhomotopies still give [uniform restrictions on complete Betti numbers](notes/2026-12-05-190453-exterior-actions-and-adjacent-betti-ranks-of-stable-bricks.md). [Connected symmetric examples](notes/2026-12-05-190453-connected-symmetric-algebras-with-the-central-and-cartan-invariants-of-a-local-algebra.md) match the stable center, Cartan discriminant and signature of any prescribed commutative local symmetric algebra with arbitrarily many additional simples. The [Cartan matrices of higher repetitive and modular Nakayama covers](notes/2026-12-05-190453-cartan-obstructions-for-repetitive-and-modular-nakayama-covers.md) explain why such covers need not transport a hypothetical rank difference.

An additive identification with a [two-periodic triangulated category](notes/2026-12-05-190818-two-periodic-factorizations-and-full-stable-module-categories.md) forces a finite-dimensional selfinjective algebra to be of finite representation type. The [relative twist calculations](notes/2026-12-05-183132-automorphisms-and-simple-images-under-relative-twists.md) give equivariant simple-label bijections for two families of nonderived stable twists. In a [two-vertex periodic twist](notes/2026-12-05-183132-a-periodic-twist-with-equal-simple-image-dimension-vectors.md) the image modules have equal dimension vectors and socles but different graded first layers. A [fixed positive grading](notes/2026-12-05-183132-filtered-equivalences-over-a-fixed-positive-grading.md) and a [local Loewy-three filtration](notes/2026-12-05-183132-square-syzygies-and-local-frobenius-filtrations.md) can both be incompatible with specified genuine Morita-type equivalences.

The [large-module Wakamatsu construction](notes/2026-12-05-173110-compactness-of-the-wakamatsu-functor-on-inflated-simples.md) preserves compactness on inflated simple modules only when its approximation data already give finite good Wakamatsu modules. In the 50 versus 50+r construction the mod-two stable Grothendieck groups distinguish the proposed trivial extensions. The [finite-field Hall counts](notes/2026-12-05-173110-stable-hall-counts-and-projective-classes.md) retain stable middle terms while a syzygy autoequivalence can collapse arbitrarily many independent projective classes.

For tensor constructions over finite fields, [local normalizer characters](notes/2026-12-05-173110-normalizer-characters-of-frobenius-invariant-endotrivial-systems.md) constrain an endotrivial module with a linear Frobenius twist. For the double cover of the Mathieu group M₂₂ the central sectors have seven and five nonprojective simples over F₃. A faithful endotrivial module interchanges the sectors after extension to F₉. [A compatible triality action](notes/2026-12-05-210908-triality-and-simple-overlap-in-the-mathieu-tensor-equivalences.md) on the four marked Mathieu equivalences fixes all five geometric simples in each full-defect block. [A simple-socle test](notes/2026-12-05-210908-cyclic-actions-on-endotrivial-systems-and-green-correspondents.md) also detects cyclic permutation actions on endotrivial systems and Green correspondents. Over F₃ the [descended image systems](../../results/stable-simple-rank/m22_frobenius.md) have exactly their target block counts. [Positive Hopf gradings](notes/2026-12-05-173110-tensor-simple-systems-for-graded-hopf-algebras-and-group-schemes.md) give equality of the permutation characters on every Galois-stable tensor translate.

An arbitrary stable equivalence between selfinjective algebras is only assumed
additive and `k`-linear. It must not be treated as a triangle equivalence unless
that compatibility is separately proved.

Over an algebraically closed field the finite stable AR translation quiver
determines every stable Hom dimension and the radical nilpotency index. This
does not identify a preferred set of simple vertices: even for
`k[x]/(x^ell)`, syzygy moves the simple to a nonsimple indecomposable. The
finite-type counting problem is the cardinality of an admissible boundary
configuration, not recognition of its individual vertices.

The stable Grothendieck group is `coker(C_A)` and cannot recover the number of
simples: the two-simple selfinjective Nakayama algebra with radical cube zero
and the one-simple algebra `k[x]/(x^3)` both have stable Grothendieck group
`Z/3`. This comparison does not assert that the two algebras are stably
equivalent.

Rickard--Rouquier reconstruction recovers an associated graded source algebra
from a chosen image system under stronger liftability hypotheses. It does not
compare the size of that system with the canonical target simples.

The [nonzero alternating-defect model](notes/2026-08-02-114350-nonzero-filtration-defect-model.md) satisfies earlier dimension inequalities but violates Cm=du. It cannot come from a stable equivalence.
