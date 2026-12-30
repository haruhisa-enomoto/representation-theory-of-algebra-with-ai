# Representation theory at infinity

Status: active
Active mode: theory-development program
Last updated: 2026-12-26T15:43:21+09:00 by OpenAI Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Reading guide: [What survives at infinity in a module category?](READING-GUIDE.md)
Construction guide: [Building a counterexample by deciding what syzygy should do](REALIZATION.md)
Second guide: [What if one resolution accounts for every counterexample?](ONE-ORBIT.md)
Third guide: [Can we decide in advance which modules will be counterexamples?](CHOOSING-EXCEPTIONS.md)

## Owner direction

Owner direction (2026-12-20, after a cross-thread discussion of possible new theories)

> Good! Make thread about rep theory at infinity, and explore freely math! Enjoy math, happy mathing!

Interpretation (agent): develop the representation theory of limits of
finite modules, including translation, the categories these limits
detect and the information lost by normalization.

Owner direction (2026-12-20, resuming after the discussion of GSC and ARC)

> Okayy good, continue for theory building. I especially categorical route, but feel free

Interpretation (agent): give particular attention to the categories
seen at a limit and the information in the passage to that limit.

Owner direction (2026-12-24, on constructing counterexamples)

> Okay but it seems that your claim is "suppose we have counterexamples. Then we can analyze it via our theory and it says something interesting to our theory". I want opposite: "We have some interesting theory. By applying it, we can obtain or construct counterexamples naturally".

> Good, explore that direction

Interpretation (agent): seek input in representation theory whose
dynamics produce the homological failures. In particular ask when
moving forward, recovering the previous term and losing the first
term suffice.

Owner direction (2026-12-25, on the meaning of a family of inputs)

> By family I mean "abstruct clean input which there are lots in the wild", not artificial engineering to make our previous example work in some specific generality, like previous our S^1 * S^1 = S^3 <- PS^3's input "self-inj graded algebra with A_0 = k" (which seems natural).

Interpretation (agent): seek familiar classes of objects for which the
construction is uniform and the required dynamics follow from the input.

Owner direction (2026-12-25, on simplifying the construction)

> Do not hunt for "smaller algebra realization", hunt for "conceptually simpler algebra construction or realization" of course. Engineered 100-dim counterexample is much worse than conceptually clean natural 1k-dim counterexample.

Owner direction (2026-12-26, scope of ARC research)

> Good. Then move natural things about ARC arguments (claims especially) to auslander-reiten-counterexamples thread from rep-at-infinity thread (because I suspect most of recent work in rep-at-infinity is not so related to your theory of rep-at-infinity), then in ARC counterexample thread, try hard to meet my standard for ARC refutation at least for char 0 or infinite multiplicative order element case.

Interpretation (agent): the [ARC thread](../auslander-reiten-counterexample/LEDGER.md)
owns the construction and analysis of ARC witnesses. The dynamics
of resolutions, including the shared input of a shift with no predecessor,
remain here.

## Current theory map

Two questions organize this thread. Which features of modules survive
when we measure Hom spaces relative to dimension? Conversely, can we
choose how modules should change under translation or syzygy and then
construct an algebra that makes them change that way?

The [reading guide](READING-GUIDE.md) starts with normalized Hom.
For constructing an algebra from a prescribed operation start with
[deleting a point on a circle](REALIZATION.md#3-two-ways-of-walking-around-a-circle).
The results below have status proved/agent. The catalog gives the
hypotheses and links to the proofs.

* [1–7 · Translation and regular components](CLAIMS.md#translation-and-regular-components)
* [8–15 · Faces and categories of tests](CLAIMS.md#faces-and-categories-of-tests)
* [16–19 · Approximations and homological functors](CLAIMS.md#approximations-and-homological-functors)
* [20–28 · Syzygy growth and ranks on both sides](CLAIMS.md#syzygy-growth-and-ranks-on-both-sides)
* [29–39 · Derived profiles and singularity categories](CLAIMS.md#derived-profiles-and-singularity-categories)
* [40–43 · Positive self-embeddings](CLAIMS.md#positive-self-embeddings)
* [44–51 · Realizing operations by syzygy](CLAIMS.md#realizing-operations-by-syzygy)
* [52–56 · Dynamics and homological counterexamples](CLAIMS.md#dynamics-and-homological-counterexamples)
* [57–64 · Prescribing the exceptions](CLAIMS.md#prescribing-the-exceptions)
* [65 · Finite windows for tensor operations](CLAIMS.md#finite-windows-for-tensor-operations)

### What the limit remembers

For a finite left module X≠0 over a finite-dimensional k-algebra A,
measure dim Hom(M,X)/dim X for every finite M. The boundary ∂ consists
of pointwise limits along indecomposables escaping every finite list
of isoclasses. The dimensions need not grow. At a limit h, quotienting
the finitely presented covariant functors by the tests of normalized
size zero gives an abelian category D_h.

* [Translation](CLAIMS.md#1-translation-and-rates-at-infinity) acts on ∂ by a homeomorphism. Its change
  of size records exponential growth. For connected acyclic quivers
  over algebraically closed fields the boundary is empty in Dynkin
  type and a point in Euclidean type. In wild type there are two
  fixed points. [Long regular modules](CLAIMS.md#5-the-segment-of-long-regular-modules-and-endomorphism-density) approach their
  segment. The interior has an arrow category of tests. Below the
  leading size, [regular components](CLAIMS.md#7-the-categories-below-the-leading-size-on-regular-components) still carry extension
  data. The possible quasi-lengths are understood on the
  [faces built from translated embeddings](CLAIMS.md#9-quasi-lengths-on-faces-generated-by-translated-embeddings).
* [Full exact embeddings](CLAIMS.md#8-faces-from-full-exact-embeddings) give faces preserving D_h.
  Every negative-square stable ray contains copies of all
  finite-dimensional profile spaces. [Additive quotients](CLAIMS.md#10-transport-through-additive-quotients)
  preserve filtrations by the descending tests. The whole category
  can change even along one orbit. [Module faces in derived ranks](CLAIMS.md#29-the-ordinary-module-face-in-derived-ranks)
  allow comparisons across derived equivalences.
* [Iterating a positive self-embedding](CLAIMS.md#40-splitting-at-the-limit-of-a-positive-self-embedding) gives a single
  extreme point whose category has no indecomposables. Its rank
  completion is controlled by the continuous factor. Before completion
  one can retain prescribed extensions. A [pure-injective fixed
  module](CLAIMS.md#43-a-superdecomposable-fixed-module) detects exactly the zero tests.

### Approximation, syzygy and singularity categories

* For a thick class containing projectives and injectives,
  [maps in a Verdier quotient](CLAIMS.md#16-approximation-sizes-from-a-verdier-quotient) measure the failure of
  finite approximation. Stable Hom at limits detects this under the
  support hypotheses of 17. [An example of dimension 20](notes/2026-12-24-005218-a-failure-of-approximation-invisible-to-all-normalized-hom-profiles.md)
  explains the limitation without them.
* Use outgoing Hom for syzygy, retaining the whole closed cone,
  including finite profiles. The [positive eigenvalues](CLAIMS.md#20-syzygy-spectrum-and-derived-equivalence)
  measure growth. Restriction to finite projective dimension gives
  an interval which can be empty even when the little finitistic
  dimension is infinite. A [single acyclic complex](CLAIMS.md#22-from-compatible-sizes-to-an-acyclic-projective-complex)
  realizes a two-sided orbit. For a worked example in characteristic
  zero see the [description of all finite-pd orbits in dimension
  336](notes/2026-12-24-020716-every-two-sided-orbit-of-finite-pd-profiles-in-dimension-336.md).
* [Ranks on derived arrows](CLAIMS.md#23-a-common-cone-for-left-and-right-syzygy) put both sides in the same
  cone. Vanishing on perfects and on bounded injectives recovers
  the two syzygy dynamics. [Four levels of total acyclicity](CLAIMS.md#24-four-tests-for-total-acyclicity)
  distinguish exact solutions from approximate ones. The enhanced
  quotient determines the rank face and the costs of exact windows.
* [Duality of the enhanced singularity categories](CLAIMS.md#33-duality-of-enhanced-singularity-categories-over-every-field)
  works over arbitrary fields. A [comparison for families](CLAIMS.md#34-families-finitistic-dimension-and-hom-finiteness)
  detects both finitistic dimensions and Hom-finiteness.
  [Uniform comparisons of resolutions](CLAIMS.md#35-uniform-bounds-for-resolutions-from-one-singularity-category) hold on both
  sides given an enhanced equivalence on one side, or an ordinary
  equivalence on one Hom-finite side. For the special case of
  radical cube zero see 39.
  In a [triangular diagram](notes/2026-12-25-175954-what-is-lost-on-collapsing-a-branch-of-the-cylinder.md)
  whose blocks have finite projective dimension on the input
  side, all projective multiplicities past a common cutoff
  come from the diagonal. In particular no such assembly
  of single twisted complexes over algebras of finite global
  dimension can violate ARC. Removing arrows factoring through
  vector spaces gives an enhanced singular equivalence under
  the conditions of 35.
  For [diagrams of local systems and quivers of exact functors](../auslander-reiten-counterexample/CLAIMS.md#diagrams-and-extensions)
  see the ARC thread.

### How dynamics produce counterexamples

* [Tensor operations on finite windows](notes/2026-12-26-104633-finite-windows-for-tensor-operations-and-their-cones.md)
  give an ordinary square-zero extension. Lowering symmetric powers
  in characteristic zero gives finite pd growing by three at each step.
  Scaling a point on the line gives a fixed two-dimensional source whose
  nonzero Ext degrees move arbitrarily far out and supplies the circle
  used in the ARC construction.
* [One syzygy](CLAIMS.md#45-one-tensor-operation-per-syzygy-and-control-of-all-finite-resolutions) realizes a tensor operation finite
  projective on the right. Deleting one state produces infinite
  little finitistic dimension with two simples. Three suffice with
  radical fourth power zero. The construction controls the other
  finite resolutions too. This gives the [implications among eight
  unboundedness tests](CLAIMS.md#47-complete-implications-among-eight-tests-of-unbounded-resolutions), the possible growth laws and
  [universal dynamics](CLAIMS.md#50-universal-dynamics-on-finite-projective-resolutions). A hereditary quotient by a
  square-zero ideal forces finite little dimensions on both sides.
* [An exact symmetry can be realized by syzygies](CLAIMS.md#54-realizing-an-exact-symmetry-by-syzygies).
  For a hereditary category use [one twisted differential](../auslander-reiten-counterexample/ORDINARY-ARC.md#one-twisted-differential).
  From the first syzygy the symmetry acts on homology. A Bongartz
  completion lets us put the differential on a corner.
  For modules of projective dimension at most s≥1, one can use
  [s successive sinks](notes/2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md)
  and a square-zero ideal. Every s+1 syzygies perform the symmetry.
  The self-Ext and Tor tests read the two directions of the orbit.
  One can specify the algebra by [periodic complexes](../auslander-reiten-counterexample/ORDINARY-ARC.md#reading-the-algebra-as-a-complex).
  For finite global dimension the twisted periodic derived category
  is its entire singularity category. In the hereditary case
  two syzygies suffice.
  [One sink and one square-zero ideal](../auslander-reiten-counterexample/ORDINARY-ARC.md#what-two-syzygies-can-do-on-a-whole-hereditary-category)
  suffice even when the symmetry exists only inside an
  extension-closed subcategory. The same construction describes
  every second syzygy. The algebra satisfies ARC. For Kronecker
  an infinite-order projective transformation gives precisely
  the failure of generalized ARC.
  For **any acyclic quiver with any exact k-linear symmetry**,
  use [the finite list of full cycles](notes/2026-12-25-201844-which-hereditary-symmetries-give-counterexamples-a-finite-list-of-cycles.md).
  Count fixed indecomposable classes over finite fields and
  apply reflections in any order. The test reduces to
  infinite projective order on a cycle whose distinct
  translates are separated. A success always gives a
  witness with just lines and zeros over k, hence ordinary
  ARC failure over a further algebra. For a specified
  module [one comparison](../auslander-reiten-counterexample/ORDINARY-ARC.md#one-comparison-can-suffice)
  suffices for unipotent motion in characteristic zero.
  [Inside the hereditary derived category](notes/2026-12-25-202448-which-returned-orbits-can-occur-inside-a-hereditary-category.md)
  any orbit in the [return test](CLAIMS.md#53-returned-orbits-inside-a-hereditary-category) has periodic classes. With an
  infinite-order unit a full cycle is necessary and
  sufficient for some autoequivalence to work. For
  a tensor functor whose left adjoint need only return
  the specified iterates, a full Euclidean subquiver is
  necessary and sufficient. For [a given tensor operation](notes/2026-12-25-205836-every-successful-hereditary-orbit-eventually-moves-kronecker-parameters.md)
  every success eventually moves through Kronecker families.
  After splitting and ignoring shifts one turn acts by a
  fractional linear transformation of infinite order,
  including on arbitrary Jordan blocks. A scalar point
  over k always suffices. Over a field algebraic over a
  finite field neither type of operation works, even
  allowing arbitrary self-extensions of the input.
  For a [differential on a subposet](notes/2026-12-25-165959-a-cycle-in-a-poset-detects-generalized-arc-for-a-twisted-differential.md)
  a closed walk of infinite-order transport is necessary and
  sufficient. A shortest one gives the two-term hereditary
  calculation even on a poset with higher cohomology. On an
  alternating cycle the generalized failures are precisely the
  nonzero local systems in homology when transport has infinite
  order.
* Over every field one can [move forward and lose the first term](CLAIMS.md#52-a-forward-shift-with-a-missing-predecessor).
  [Going backwards](notes/2026-12-26-124439-how-a-missing-predecessor-gives-unbounded-finite-projective-dimensions.md)
  on the same input gives unbounded finite projective dimensions
  and a fixed source with arbitrarily late first and last Ext.
  For the projective-line example, stopping at the first term
  requires two more tests and fixing a scalar arrow in each of
  two coordinates.
  The two orders of reading a cycle work over every field.
  The [ARC constructions from localization](../auslander-reiten-counterexample/CLAIMS.md#infinite-grade-from-representation-theory)
  include [every acyclic quiver of non-Dynkin type](REALIZATION.md#any-acyclic-quiver-of-non-dynkin-type).
* [Infinite grade](../auslander-reiten-counterexample/CLAIMS.md#78-ordinary-realization-and-the-transfer-from-infinite-grade) means that the derived regular dual
  vanishes. Any nonzero proper complex of infinite grade over a
  proper connective dg algebra yields an ordinary algebra with an
  injective simple of infinite grade. This gives failures of
  Auslander–Reiten and both Nakayama tests. A [missed object](CLAIMS.md#55-a-missed-object-and-gorenstein-asymmetry)
  can also give unequal regular injective dimensions.

### Which modules see these failures?

* [One orbit](ONE-ORBIT.md) explains how the only indecomposable
  nonprojective witnesses on a symmetric algebra can be shifts of
  one simple. [Choosing the exceptions](CHOOSING-EXCEPTIONS.md)
  develops the passage to an entire prescribed category.
  [Selection by projective maps](CLAIMS.md#60-selecting-by-an-enumerable-list-of-projective-maps) and [proper connective
  dg input](CLAIMS.md#61-any-proper-connective-dg-algebra-as-the-input-to-both-constructions) lead to independent choices of homological
  conditions and to exact decision complexity.
* See the ARC thread for [change of field](../auslander-reiten-counterexample/CHANGING-FIELDS.md),
  [geometric failure loci](../auslander-reiten-counterexample/MOVING-THE-TABLE.md) and the
  [joint classification](../auslander-reiten-counterexample/CLAIMS.md#92-joint-failure-loci-over-all-field-valued-points).

## Points of contact

[Elek's rank spectrum](https://arxiv.org/abs/1512.03959v2) supplies the
finite-field rank viewpoint. The [Auslander functor quotient for
limiting τ-rigid directions](../brick-semibrick-bicompact/notes/2026-11-28-123022-auslander-functors-at-a-limit-of-tau-rigid-modules.md)
and the [preprojective calculation](../brick-semibrick-bicompact/notes/2026-11-27-063452-coherent-ranks-and-nonrealizable-limits-of-endofinite-wild-kronecker-bricks.md)
are earlier internal examples. See also [large torsion fibers](../large-torsion-fibers/LEDGER.md)
and the [rank from a self-embedding](../gorenstein-symmetry-counterexample/notes/2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md).
The latter concerns an exact embedding. Translation in the [periodic
Gorenstein-projective example](../gorenstein-symmetry-counterexample/notes/2026-12-16-124905-periodic-syzygies-with-exponentially-growing-auslander-reiten-translates.md)
is relative. Neither identification with ordinary τ is assumed.

## Current opportunities

* Can one recover the rank face in 27 from the triangulated quotient
  without retaining the dg structure?
* Do the uniform comparisons of 35 survive ordinary triangle
  equivalence when the singularity categories have infinite Hom
  spaces? Which costs in 28 are ordinary invariants?
* What replaces the extension quiver calculation for categories of
  filtrations with relations?
* What determines the rank over the Laurent polynomial ring of
  the degree-one extensions? Which patterns of eventual dimensions
  occur when all the components are retained?
* Outside the faces with independent data, is every boundary
  point a quasi-simple limit? Must occurrence at quasi-length l
  imply occurrence at all divisors of l?
* For which algebras is the size change a ratio of values of a positive
  continuous function at successive points? This would bound all
  iterated size changes at infinity. The [orbit-growth question](../fd-atlas-problem-resolution/status/FDA23-061.md)
  concerns actual orbits and is still separate.
* What is the image of the extension obstruction for a general
  additive quotient? Which nonperfect indecomposables can
  be approximated by perfect ones beyond radical square zero?
* Which intermediate growth rates can occur for coherent tests along
  indecomposables? The two ends of a tube provide a model for retaining
  lower-order information.
