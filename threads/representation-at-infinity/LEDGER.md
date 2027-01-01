# Representation theory at infinity

Status: active
Active mode: theory-development program
Last updated: 2027-01-01T10:48:31+09:00 by Codex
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
* [66 · Growth in tame type](CLAIMS.md#growth-in-tame-type)
* [67 · Ordinary singularity comparison for tensor constructions](CLAIMS.md#ordinary-singularity-comparison-for-tensor-constructions)
* [68 · Maximal rates of translation on tame algebras](CLAIMS.md#maximal-rates-of-translation-on-tame-algebras)
* [69–100 · Ordinary singularity categories and finitistic dimensions](CLAIMS.md#ordinary-singularity-categories-and-finitistic-dimensions)
* [101–104 · Generation and cogeneration](CLAIMS.md#generation-and-cogeneration)
* [105–110 · Undecidability of finite global dimension](CLAIMS.md#undecidability-of-finite-global-dimension)
* [111–115 · Undecidability in homology and resolutions](CLAIMS.md#undecidability-in-homology-and-resolutions)
* [116–119 · Endomorphism algebras and perpendicular categories](CLAIMS.md#endomorphism-algebras-and-perpendicular-categories)
* [120–122 · Reversible syzygies and derived equivalence](CLAIMS.md#reversible-syzygies-and-derived-equivalence)
* [123–125 · Tilting distances and dualities](CLAIMS.md#tilting-distances-and-dualities)
* [126–127 · Exact structures and the theory of modules](CLAIMS.md#exact-structures-and-the-theory-of-modules)
* [128–131 · Rigidity and tilting finiteness](CLAIMS.md#rigidity-and-tilting-finiteness)
* [132–134 · Approximations and prescribed generators](CLAIMS.md#approximations-and-prescribed-generators)
* [135–137 · Commutative rings and cohomology](CLAIMS.md#commutative-rings-and-cohomology)
* [138–140 · Stable equivalence and symmetric algebras](CLAIMS.md#stable-equivalence-and-symmetric-algebras)
* [141–142 · Serre orbits on a directed algebra](CLAIMS.md#serre-orbits-on-a-directed-algebra)
* [143–145 · Self-extensions and dominant dimension](CLAIMS.md#self-extensions-and-dominant-dimension)
* [146–147 · Exceptional dimensions and presilting in a thick subcategory](CLAIMS.md#exceptional-dimensions-and-presilting-in-a-thick-subcategory)
* [148–150 · Derived equivalence in finite global dimension](CLAIMS.md#derived-equivalence-in-finite-global-dimension)
* [151–152 · The entire exceptional set](CLAIMS.md#the-entire-exceptional-set)
* [153–155 · Hochschild quotients and operators](CLAIMS.md#hochschild-quotients-and-operators)
* [156–157 · Endomorphism algebras in special biserial type](CLAIMS.md#endomorphism-algebras-in-special-biserial-type)
* [158–159 · Equivalence as ordinary categories](CLAIMS.md#equivalence-as-ordinary-categories)

### Undecidability of finite global dimension

[Two stack operations](notes/2027-01-01-082716-two-stack-symbols-by-derived-tensors-over-one-algebra-of-global-dimension-two.md) yield
[finite global dimension exactly on halting](notes/2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md)
for ordinary integral tables, simultaneously over every field.
The test stays undecidable at Loewy length eight with Hochschild
homology concentrated in degree zero and graded Cartan determinant
one. Nonhalting gives a Han counterexample over every field.
The maximal finite global dimension in each exact algebra
dimension eventually exceeds every computable bound (Claims
105–106, proved/agent by singularity). [State compression](notes/2027-01-01-083036-encoding-all-states-on-a-fixed-number-of-vertices.md)
and an [exterior line](notes/2027-01-01-090046-undecidability-on-thirty-six-simples-with-graded-cartan-inverse-of-degree-at-most-fifteen.md)
give this dichotomy on 36 simples with graded inverse of degree
at most 15. Both little and both big finitistic dimensions
are infinite in the negative case (107, proved/agent).

[A fixed sparse quiver](notes/2027-01-01-090515-a-universal-fixed-quiver-for-corners-resolutions-and-singularity-categories.md) realizes
all algebras on a prescribed number of simples as corners,
preserving minimal resolutions and singularity categories
(108, proved/agent by /root).

[Homogeneous relations on one such quiver](notes/2027-01-01-091000-undecidability-within-homogeneous-relations-on-one-sparse-quiver.md)
suffice for the dichotomy of 107. Even [singular equivalence
to one fixed algebra](notes/2027-01-01-091110-a-singularity-category-invisible-to-pointwise-finite-cohomological-functors.md)
is undecidable with both inputs of infinite global dimension
and the same nonzero stable Gorenstein-projective category
(109–110, proved/agent by /root).

### Undecidability in homology and resolutions

[Iterated summand choices](notes/2027-01-01-084439-infinite-choices-of-indecomposable-syzygy-summands-realize-every-effective-closed-mass-problem.md) can
all be noncomputable. [Positive Hochschild homology](notes/2027-01-01-085222-prescribing-the-nonvanishing-of-positive-hochschild-homology.md)
can detect precisely a prescribed enumerable set of primes.
[Betti root limits](notes/2027-01-01-090354-every-possible-interval-of-betti-root-limits-on-one-algebra.md) of a simple
can be noncomputable. Even on [one Koszul algebra with
radical cube zero](notes/2027-01-01-090828-a-fixed-three-simple-koszul-algebra-that-reads-arbitrary-enumerations-in-its-betti-numbers.md) rationality
of the Poincaré series of a brick is undecidable
(111–115, proved/agent by singularity).

### Endomorphism algebras and perpendicular categories

[Endomorphism global dimension](notes/2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md)
of generator-cogenerators is decidable precisely on the
Dynkin and Euclidean side for acyclic quivers, likewise for
[separated quivers](notes/2027-01-01-091035-the-decision-dichotomy-at-radical-square-zero-and-a-finitistic-bound-for-split-extensions.md) at radical
square zero (116–117, corners). At global dimension two
already [two semistability conditions](notes/2027-01-01-091341-undecidable-intersections-of-two-tau-perpendicular-wide-subcategories.md)
give undecidability, as does [maximality of a rigid
semibrick](notes/2027-01-01-091341-maximality-of-a-rigid-semibrick-is-undecidable.md) (118–119, iyama).
All are proved/agent.

### Reversible syzygies and derived equivalence

Syzygy on Gorenstein-projectives can implement a reversible counter.
On a single algebra this makes periodicity undecidable. An additional
projective then makes [membership of one derived equivalence class](notes/2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md)
undecidable for connected split basic algebras over any field, with
no computable bound on the width needed for tilting complexes.

### Tilting distances and dualities

Every computably enumerable equivalence relation occurs as derived
equivalence. Thus infinitely many inequivalent algebras can agree on
[all computable derived invariants](notes/2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md)
with decidable equality. In the same construction tilting-mutation
distances are exact syzygy distances. Even deciding whether the
derived category admits a duality is impossible.

### Exact structures and the theory of modules

Even with every Auslander–Reiten sequence retained, one short exact
sequence can generate an [exact structure with undecidable membership](notes/2027-01-01-094314-undecidable-exact-structures-containing-every-auslander-reiten-sequence.md).
The proof works directly over the three-arrow Kronecker algebra. The
[finite control result](../ringel-combinatorial-survey/CLAIMS.md#24-finite-control-for-every-wild-algebra)
extends this to every wild algebra over an algebraically closed field.

### Rigidity and tilting finiteness

For three vertices and global dimension two, rigidity of some nonzero
module on a fixed ray is undecidable. For ordinary algebras even
eight two-term tiltings leave tilting-discreteness undecidable. Within
tilting-discrete algebras, [finiteness of classical tiltings and the
number of Morita classes in a derived class](notes/2027-01-01-094507-finiteness-of-classical-tilting-modules-and-of-the-derived-equivalence-class.md)
can encode halting, in characteristic zero in fixed dimension.

### Approximations and prescribed generators

[Approximating the dual regular](notes/2027-01-01-091402-right-approximations-of-one-fixed-module-by-modules-of-finite-relative-projective-dimension.md)
by finite-pd modules is undecidable. For acyclic, radical-square-zero
and self-injective radical-cube-zero algebras, completion of arbitrary
finite lists to endomorphism global dimension at most three has the
Dynkin and Euclidean boundary. Completion with this bound holds
for [all algebras of derived tubular type](notes/2027-01-01-100507-prescribing-summands-for-all-module-hearts-of-derived-tubular-type.md)
over algebraically closed fields.

### Commutative rings and cohomology

For B=k[x,y]/(x,y)² a [fixed cyclic source over B⊗B](notes/2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md)
violates Auslander's vanishing condition in every characteristic,
even against linear modules. Over this ring of length nine and a
Gorenstein one of length eighteen, rationality of Betti series is
undecidable. The construction also reaches cubic potentials.

### Stable equivalence and symmetric algebras

On a fixed symmetric algebra, [membership in a single Auslander–Reiten
component](notes/2027-01-01-095117-undecidable-periodicity-and-auslander-reiten-components-over-a-fixed-symmetric-algebra.md) can be undecidable. Between
symmetric trivial extensions even [additive stable equivalence to one
fixed algebra](notes/2027-01-01-100204-additive-stable-equivalence-to-a-fixed-symmetric-algebra-is-undecidable.md) is undecidable. In the
reduction a positive answer already gives a derived equivalence.

### Serre orbits on a directed algebra

On a fixed algebra with acyclic quiver a [triangular
construction](notes/2027-01-01-101250-a-fixed-directed-algebra-whose-serre-functor-runs-every-reversible-computation.md)
makes fractional Calabi–Yau periodicity undecidable for presilting
complexes. Orbits of all k-linear derived autoequivalences already
realize every computably enumerable equivalence relation.
See Claims 141–142 (proved/agent).

### Self-extensions and dominant dimension

On one [symmetric algebra](notes/2027-01-01-100306-undecidable-self-orthogonality-for-rigid-bricks-over-one-symmetric-algebra.md)
rigid bricks have undecidable self-orthogonality. A single new
vertex gives the same answer to the dominant dimension and
Tachikawa tests in Claim 145. Claim 143 concerns Ext between
linear modules over a commutative Gorenstein ring of length 36.

### Exceptional dimensions and presilting in a thick subcategory

[Projecting classes on one hereditary tree](notes/2027-01-01-101209-hereditary-exceptional-classes-and-orthogonal-projections.md)
already gives an undecidable membership test. In finite global
dimension even a semisimple vertex quotient can have [undecidable
existence of a nonzero presilting complex supported on those vertices](notes/2027-01-01-101209-presilting-and-exceptional-objects-in-the-thick-closure-of-a-rigid-semibrick.md).

### Derived equivalence in finite global dimension

Even among **quasi-hereditary algebras** with bounded global
dimension and the same fixed directed quotient by one heredity
ideal, [derived equivalence to a fixed algebra](notes/2027-01-01-103204-derived-equivalence-is-undecidable-even-for-quasi-hereditary-algebras-with-one-fixed-directed-quotient.md)
is undecidable. [Serre orbits in two degrees](notes/2027-01-01-102556-reversible-computations-by-serre-orbits-in-two-cohomological-degrees.md)
give the positive instances. A [recognition theorem](notes/2027-01-01-102915-recognizing-a-new-exceptional-object-up-to-serre-powers.md)
using two internal weights excludes unintended equivalences. See
Claims 148–150 (proved/agent).

### The entire exceptional set

[Exceptional objects up to shift](notes/2027-01-01-103252-the-whole-exceptional-set-on-one-algebra-and-undecidable-presilting-classes.md)
can have as their labels an arbitrary computably enumerable set,
read from K₀. On one fixed algebra even the **whole class**
test for presilting objects is undecidable. On varying algebras
this holds also for class zero.

### Hochschild quotients and operators

[Finite generation modulo nilpotents and detection of a period](notes/2027-01-01-102151-the-three-hochschild-quotients-and-detection-of-a-period-are-undecidable.md)
are undecidable even for symmetric algebras. Torsion for [one
degree-two Hochschild class](notes/2027-01-01-103036-one-hochschild-operator-and-one-two-dimensional-generator-over-a-fixed-symmetric-local-algebra.md)
is undecidable on a fixed symmetric local algebra, and amounts to
membership in one thick subcategory there.

### Endomorphism algebras in special biserial type

[All prescribed summands](notes/2027-01-01-102108-prescribing-every-summand-in-an-auslander-generator-over-a-special-biserial-algebra.md)
can be accommodated at bound three. For arbitrary sums of strings
there is even a [uniform description of third syzygies](notes/2027-01-01-102951-third-syzygies-over-endomorphism-algebras-of-sums-of-strings-and-selected-band-families.md).

### Equivalence as ordinary categories

The derived constructions, including the quasi-hereditary
one, work even if both the triangles and k-linearity
are forgotten. See [recovery of tilting](notes/2027-01-01-104701-what-an-equivalence-of-the-underlying-categories-of-perfect-complexes-forces.md). For
symmetric algebras the same holds simultaneously for
the stable categories [with both inputs varying](notes/2027-01-01-104820-universal-equivalence-relations-for-stable-categories-as-ordinary-categories.md).

### Generation on a fixed algebra

[One fixed integral table](notes/2027-01-01-081521-one-three-vertex-algebra-for-every-enumerable-closed-set-generation-test.md) on
three vertices realizes every enumerable union of closed
sets as generation locus of a family of modules, in all
characteristics. Over every finite field the maximal finite
generation time at dimension ≤N eventually dominates every
total computable function (Claim 103, proved/agent by /root).

On a single three-vertex algebra of global dimension two,
[classical generation by weak generators](notes/2027-01-01-080339-prescribing-classical-generation-admissibility-and-smoothness-over-a-fixed-algebra.md)
of bounded dimension is undecidable. The strong generators
have unbounded generation times. The [dg extension](notes/2027-01-01-080519-undecidable-cogeneration-and-generation-by-the-dual-of-the-regular-dg-module.md)
transfers this to cogeneration by the regular dg module
and localizing generation by its dual on both sides
(Claims 101–102, proved/agent by singularity).

The same universality holds for [ordinary modules of pd≤1
on grids and tensor squares of stars](notes/2027-01-01-081752-undecidable-generation-by-modules-on-grids-and-by-vector-bundles-on-products-of-projective-spaces.md),
including Boolean lattices. On (ℙⁿ)⁴ and (ℙ¹)ⁿ for n large
one can use globally generated vector bundles. Finite
generation times at bounded rank are unbounded over
every infinite field (Claim 104, proved/agent by /root).

### Tame algebras

[Counting kernels of epimorphisms](notes/2027-01-01-005426-kernel-bounds-and-linear-resolutions-over-tame-self-injective-algebras.md) bounds the change
of a coherent test under translation by the dimension of the
endomorphism action it sees. A growing eigenprofile would force
quadratic action on every stable test of positive size. In the
self-injective case the argument gives uniform linear bounds in both
directions for resolutions and translates. This proves the conclusion
of Rickard's wildness criterion and the self-injective case of
[Butler's question](../fd-atlas-problem-resolution/status/FDA23-061.md).
In general [the maximal exponential rate](notes/2027-01-01-011515-measuring-all-translate-growth-on-the-injectives.md) above one is an
actual limit on the sum of indecomposable injectives, and in reverse
on the sum of the projectives. Polynomial growth on those sums
is also sufficient for uniform polynomial bounds.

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
* [Infinite little and big finitistic dimensions first occur at
  derived dimensions three and two](notes/2027-01-01-050938-the-first-possible-derived-dimensions-for-infinite-finitistic-dimensions.md) respectively.
  At derived dimension at most two, [the little dimensions are finite](notes/2027-01-01-050314-finite-projective-dimension-of-summands-of-two-layer-extensions.md)
  and [Auslander–Reiten holds](notes/2027-01-01-050901-the-auslander-reiten-conjecture-for-summands-of-two-layer-syzygies.md) on both sides.
  [Left–right symmetry of Ω-extension dimension](notes/2027-01-01-052646-the-eventual-extension-dimension-of-syzygies-is-left-right-symmetric.md)
  gives both conclusions on both sides as soon as high syzygies
  on **one** side are summands of two-layer extensions from a
  fixed finite module. For the earlier finitistic criterion
  and an issue with summands in the preprint see the
  [literature comparison](notes/2027-01-01-053004-two-layer-summands-and-the-omega-extension-dimension-in-the-literature.md).
  [The opposite little finitistic dimension is finite](notes/2027-01-01-054539-two-layer-comparison-without-linearity-over-the-fields.md)
  even for the target of a triangle functor with thickly
  generating image from the ordinary singularity category on
  either side. No linearity or common ground field is needed.
  For k-linear functors [no large drop in size is possible](notes/2027-01-01-054723-a-uniform-lower-bound-on-all-high-syzygies-under-two-layer-comparison.md)
  between successive high syzygies on the opposite side, even
  [assuming two layers only on an ideal of maps](notes/2027-01-01-054925-two-layers-are-needed-only-for-maps-that-vanish-in-the-singularity-category.md).
* [Stable adjoints require no shift](notes/2027-01-01-055313-half-exact-functors-give-stable-adjoints-with-no-syzygy-shift.md).
  A homological functor finite at the image of the semisimple
  quotient is represented in all nonpositive shifts of modules
  by the Tor groups of one finite module.
* [Countable acyclic projective complexes](notes/2027-01-01-055719-countable-acyclic-complexes-from-the-ordinary-opposite-singularity-category.md)
  modulo square-zero phantoms and all the Hom dimensions
  are recovered from the ordinary opposite singularity
  category. It also detects [unbounded finite dimensions
  with arbitrary projective coresolutions](notes/2027-01-01-055842-finite-modules-with-infinite-projective-coresolutions-of-arbitrary-size.md).
  [This ninth test](notes/2027-01-01-060431-arbitrary-projective-predecessors-and-the-nine-tests-for-unbounded-resolutions.md) is strictly between
  compatible finite predecessors and infinite little
  finitistic dimension. It is [Π⁰₃-complete](notes/2027-01-01-060722-the-complexity-and-cost-of-finite-initial-segments-of-arbitrary-acyclic-complexes.md)
  over each finite field even with the eight older tests fixed.
* [Finite certificates for the big finitistic dimension](notes/2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md)
  give a uniform comparison of successive high syzygies also
  for arbitrary modules. Finiteness is Σ⁰₁-complete on
  prime-field tables in each characteristic, even with bounded
  little dimension and zero opposite big dimension. Already
  [two simples and radical cube zero](notes/2027-01-01-063144-the-big-finitistic-dimension-is-undecidable-on-two-simples-with-radical-cube-zero.md)
  suffice, with [little left dimension one](notes/2027-01-01-074717-undecidable-big-dimension-with-every-positive-finite-module-pd-equal-to-one.md) and both
  right dimensions zero. No computable function of input
  length bounds the finite values.
  [One fixed integral table](notes/2027-01-01-063409-fixed-multiplication-tables-with-prescribed-jumps-of-the-big-finitistic-dimension.md) can realize
  any computably enumerable set of primes where the dimension
  becomes finite. More generally the [finite-big loci](notes/2027-01-01-064259-exactly-the-finite-big-loci-with-radical-cube-zero-and-no-finite-pd-simple.md)
  for split graded families with J³=0 as in Claim 92 and no
  simple left module of finite pd are exactly the computably
  enumerable unions of closed sets.
* [Undecidability at radical cube zero](notes/2027-01-01-062035-projective-dimension-three-is-undecidable-with-radical-cube-zero.md)
  persists even with both left finitistic dimensions in {2,3}.
  [Attainment of two](notes/2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md) on three
  simples is already undecidable for each dimension even
  when both are bounded by two. Attainment of three is
  Σ⁰₁-complete for the little dimension
  and Π⁰₁-complete for the big dimension on these examples.
  [One unit of uncertainty suffices](notes/2027-01-01-062358-computing-both-finitistic-dimensions-within-one-when-the-radical-cube-vanishes.md)
  for both suprema at radical cube zero.
* At radical cube zero [little dimension over the primes](notes/2027-01-01-074202-the-possible-little-finitistic-dimensions-in-all-characteristics-at-radical-cube-zero.md)
  has a complete classification. Away from finitely many primes
  it takes the characteristic-zero value m or, if m>0, also
  m+1 on a computably enumerable set. [Adjacent finite thresholds](notes/2027-01-01-074434-exact-independent-finite-thresholds-with-radical-cube-zero.md)
  in families can be prescribed independently on the two
  sides subject to Claim 99 (Claim 100, proved/agent).
* [Both infinite-dimension loci](notes/2027-01-01-064729-prescribing-both-infinite-finitistic-dimension-loci-over-every-field.md)
  can now be prescribed together on one integral polynomial
  table, including any Π⁰₂ set of primes of infinite little
  dimension. Both dimensions are unchanged under every field
  extension. [Open families with radical cube zero](notes/2027-01-01-065416-infinite-big-dimension-on-open-families-and-a-sharp-finite-bound-with-loops.md)
  have infinite big dimension and attain little dimension
  2n−1 for every number n≥2 of simples.
* [All four finitistic dimensions](notes/2027-01-01-073200-independent-exact-specialization-of-all-four-finitistic-dimensions.md) in integral polynomial
  families admit an exact classification by enumeration tests
  on the two sides independently, including zero (Claim 99).
  Connected algebras with radical sixth power zero suffice.
* [Finite global dimension at radical cube zero](notes/2027-01-01-070056-quadratic-global-dimension-when-the-radical-cube-vanishes.md)
  can already be quadratic in the number of simples
  (Claim 96, proved/agent). This holds in vector-space dimension too
  [over every field at once](notes/2027-01-01-070243-finite-global-dimension-quadratic-in-algebra-dimension-over-every-field-at-once.md).
  [Iteration](notes/2027-01-01-070913-no-polynomial-bound-on-finite-global-dimension-in-terms-of-algebra-dimension.md) rules out all polynomial
  bounds, with exponent L−1 attainable at each Loewy length L.
  [Exponential growth](notes/2027-01-01-071407-exponential-finite-global-dimension-with-radical-fourth-power-zero.md) is possible at
  radical fourth power zero over infinite fields. In general
  [no fixed tower of exponentials bounds finite global dimension](notes/2027-01-01-071604-finite-global-dimension-beyond-every-fixed-tower-of-exponentials.md),
  even without parallel arrows over a fixed field. Derived
  tensors test paths through products of projective lines
  (Claims 97–98, proved/agent).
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
  radical cube zero see 39. For the [controlled tensor
  constructions](notes/2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md) the ordinary right singularity category
  already compares all finite left resolutions and determines all
  eight original tests in 47 within the family. Even with the same answers and
  radius one there is an infinite family with no triangle functors
  generating the targets as thick categories between distinct members.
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
  finite resolutions too. This gives the [implications among nine
  unboundedness tests](CLAIMS.md#47-complete-implications-among-nine-tests-of-unbounded-resolutions), the possible growth laws and
  [universal dynamics](CLAIMS.md#50-universal-dynamics-on-finite-projective-resolutions). A hereditary quotient by a
  square-zero ideal forces finite little dimensions on both sides.
  A [16-dimensional example](notes/2027-01-01-012459-a-sixteen-dimensional-algebra-with-little-one-and-infinite-big-dimension.md) over every field has two
  simples, radical fourth power zero and both little dimensions one.
  The right big dimension is one and the left big dimension infinite,
  witnessed by a countable chain of actual syzygy predecessors.
  [Finite windows](notes/2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md) transfer finiteness of the little
  dimension to targets of ordinary singular functors in this setting.
  The same targets satisfy a [uniform lower bound on high syzygies](notes/2027-01-01-013500-a-lower-bound-on-every-high-syzygy-from-ordinary-singularity-data.md).
  The example has [two isolated positive left rates](notes/2027-01-01-014040-two-isolated-syzygy-rates-and-a-uniform-estimate-for-every-resolution.md),
  (3±√5)/2, and just the larger one on the right.
  [A representation-finite quotient by I⊆J with J²I=JIJ=0](notes/2027-01-01-014707-ordinary-singular-functors-when-a-quotient-has-finite-representation-type.md)
  suffices for uniform comparison of entire resolutions using ordinary
  singular functors, including J⁴=0 when A/J² has finite type.
  More generally [cut a right projective generator into a submodule
  and its quotient](notes/2027-01-01-032025-ordinary-singular-functors-and-a-projective-generator-cut-in-two.md). Finite type of either
  submodules or quotients of sums of the two pieces with the simples
  suffices, in particular for a representation-finite quotient by
  any square-zero ideal.
  A [multiplication test](notes/2027-01-01-022137-an-ordinary-comparison-in-loewy-length-four-from-the-multiplication-table.md)
  also handles split basic algebras with J⁴=0 and no quadratic relations,
  including wild A/J².
  For an [ordinary functor with thickly generating image from
  representation dimension at most three](notes/2027-01-01-023950-ordinary-singular-functors-from-algebras-of-representation-dimension-at-most-three.md)
  the target has finite little left finitistic dimension, using
  right singularity categories. In this case [the entire opposite
  resolutions compare](notes/2027-01-01-050039-entire-opposite-resolutions-under-ordinary-singular-functors-from-representation-dimension-at-most-three.md) with uniform constants.
  [Finite tests on singular triangles](notes/2027-01-01-052310-finite-tests-on-singular-triangles-for-comparison-of-entire-opposite-resolutions.md) suffice even without
  finite global dimension of the endomorphism ring.
  The finiteness conclusion extends to [corners of finite
  global dimension hosts](notes/2027-01-01-025853-a-three-step-test-away-from-an-idempotent.md) when the left simples
  killed by the idempotent have projective dimension at most three.
  An [alternative criterion](notes/2027-01-01-033807-a-corner-test-using-one-syzygy-and-selected-right-simples.md) tests a single induced syzygy
  and certain right simples even if the host has infinite global dimension.
  [Signed finite resolutions](notes/2027-01-01-030116-signed-finite-resolutions-forced-by-a-terminal-homological-functor.md) give a necessary
  condition on an arbitrary source if the target has infinite little
  left finitistic dimension.
  [Generalized inverses and endomorphism algebras](notes/2027-01-01-035235-a-comparison-from-the-endomorphisms-of-the-sum-of-the-simples-in-the-ordinary-singularity-category.md)
  which are increasing countable unions of finite-dimensional
  separable algebras give another intrinsic sufficient condition
  for comparison of full resolutions and transfer of finiteness.
  [This local separability condition](notes/2027-01-01-035755-local-separability-in-the-singularity-category-is-left-right-symmetric-and-forces-finite-syzygy-type.md)
  is left-right symmetric and forces finite syzygy type on both sides.
  [Finite syzygy type](notes/2027-01-01-043730-syzygy-finiteness-under-fully-faithful-additive-functors-with-no-linearity-hypothesis.md) on the defining side is already
  intrinsic to the abstract category over a fixed field, even after
  tensoring the algebra with a finite acyclic quiver. It passes to
  algebras whose singularity categories embed fully faithfully and
  additively in any idempotent-completed Verdier quotient.
  For these algebras one recovers the [rank face and integral windows](notes/2027-01-01-042359-ranks-and-integral-windows-from-the-ordinary-quotient-of-a-syzygy-finite-algebra.md)
  from any ordinary triangulated quotient by a thick subcategory
  containing the perfects.
  For syzygy-finite sources, [stable lifts and their adjoints](notes/2027-01-01-040903-stable-lifts-adjoints-and-two-sided-comparison-for-ordinary-singular-equivalences-of-syzygy-finite-algebras.md)
  compare all syzygies on both sides for [additive equivalences with shift](notes/2027-01-01-043902-additive-equivalences-with-shift-and-two-sided-estimates-over-possibly-twisted-field-actions.md).
  [The six-vertex line](notes/2027-01-01-044320-six-vertices-detect-a-common-syzygy-splitting-every-stable-map.md) tests when tensoring with
  every Dynkin quiver gives a syzygy-finite algebra. Syzygy-finiteness
  after [tensoring with any acyclic quiver](notes/2027-01-01-041544-syzygy-finiteness-after-tensoring-with-a-quiver-and-triangle-equivalence-on-the-opposite-side.md) is invariant too.
  For the arrow this extra hypothesis gives triangle equivalence
  on the opposite side.
  Over arbitrary algebras the maximal syzygy rate is intrinsic to the
  ordinary singularity category. When the image of the injective
  cogenerator is marked up to shift and additive closure, the category
  [detects arbitrarily large grade](notes/2027-01-01-021514-arbitrarily-large-grade-from-the-ordinary-singularity-category-with-its-injective-object.md)
  of nonzero finite right modules, which forces infinite little left
  finitistic dimension.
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
