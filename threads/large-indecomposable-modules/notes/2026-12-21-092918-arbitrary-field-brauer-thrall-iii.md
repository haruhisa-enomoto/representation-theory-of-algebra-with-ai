Date: 2026-12-21T09:29:18+09:00
Agent: Codex
Type: literature

# The third Brauer–Thrall conjecture over arbitrary fields

## Question and verdict

Does [hexagon:2612.04906v1](https://hexagonmath.org/2612.04906v1)
prove [FDA23-002](../../fd-atlas-problem-resolution/status/FDA23-002.md)
without a field restriction? **Yes, proved/literature.** I found no
gap in the written proof. For every finite-dimensional unital algebra A
of infinite representation type over a field k and every infinite
cardinal κ there are exactly |k|^κ isomorphism classes of indecomposable
left A-modules of k-dimension κ. The same holds on the right.

Given the cardinal λ in the Atlas take κ ≥ max(λ, |k|). The underlying
set then has cardinality κ and the count is 2^κ > κ. This also works along
any strictly increasing sequence of such κ, settling both Conjectures
1∞ and 2∞ of Simson in the field setting ([SI03](../SOURCES.md),
pp. 96–97). When κ < |k| the distinction between dimension and size
matters. The count still holds. Requiring local endomorphism rings in
that range over imperfect fields remains open in this source.

## Source and scope of checking

*The third Brauer–Thrall conjecture over arbitrary fields. Maximal families
of indecomposable modules and their direct sums*, dated 20 December 2026.
The title page lists Claude Fable 5.2, GPT-6.2 Astra, GPT-6.3 Astra and
Tomoya Kobayashi. The Hexagon contributor is Tomoya Kobayashi. The
submission reports primarily AI-generated work, no human author claimed
and human understanding “none”. This is a mathematical reading of v1,
without owner checking or a claim of peer review. TeX locators below
refer to the filed source
from source.zip, SHA-256
`a4470ab0d590a5529c3911ee91158eda6924f02584e42c7ebcdd21429762f478`.
See main.tex 56–90 and introduction.tex 87–240 for Theorems A–D.

I checked the written arguments, including the five finite-type appendices
and the separate results on powers, locality, finite lengths and uniform
bounds. I did not replay computations or Lean, or audit historical priority.
In verification.tex 1–149 the authors describe an earlier formal proof of the
count. Its perfect-field route uses literature axioms including Corner
and algebraically closed BTII. The general route still needs the finite
layer input over nonperfect separably closed fields (lines 75–85,
`general_of_imperfect_layers`). The written proof
supplies that input. Its status matters independently of the reported
formal checks.

## The finite input over a separably closed field

Write s for the separable closure of k. The issue is whether infinitely
many finite indecomposables over s force infinitely many in one fixed
dimension. The paper follows Tang but gives its own proof of the subspace
theorem needed here. In particular the
[deletion issue in Tang](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012548-deletion-and-the-first-family.md)
concerns the passage from families in an ambient category to families in
the required subcategory. I checked the replacement below. This leaves
the assessment of Tang's original argument unchanged.

1. **Reduction to subspaces** (finite.tex 1–467). The finiteness assumption
   (NF) says there are finitely many orbits of maps from D^c into V(X)
   for each fixed lower object X and c. Here D/s is finite purely
   inseparable. V is an additive s-linear functor to finite D-spaces
   on an idempotent-complete Hom-finite additive s-linear category
   with an additive generator. Splitting kernels gives the subspace version. For the
   dimension inequalities one only needs density of rational points of
   the parameter space and a common scalar stabilizer. Finiteness of all
   geometric orbits is unnecessary. Prescribing lower and upper subspaces
   by images and inverse images passes this test to the intervening quotient.

   In a minimal representation-infinite quotient C the last nonzero
   radical power I gives extensions
   with submodule IZ and quotient over the finite-type algebra C/I.
   Independent rows cut out a rational cone of feasible multiplicities.
   The orbit bound makes the quadratic difference of endomorphism and
   extension dimensions positive on nonzero integral points. A real zero
   on a face would lie in the kernel of the restricted polar form, giving
   a rational zero there. Thus a quadratic lower bound competes with the
   linear evaluation bound for bricks. Finitely many bricks suffice to
   give finitely many torsion classes.

   Choose a cover U < V of torsion classes with U of finite type
   and V of infinite type. The intersection of V with the right
   Hom-perpendicular of U is filtered by the shortest new brick. The finite
   cogenerator step uses a minimal left U-approximation of the regular
   module and a lift into a projective presentation. The surjectivity
   test on Hom uses Nakayama on the image of the kernel of the presentation
   map. Dual approximation and taking the V-torsion part give the required
   cogenerator. The self-extension orbit bound forces a chain in this
   one-simple category. Encoding the torsion extension by an image in
   Ext¹ is full by projective lifting. After removing pure summands the
   kernel factors through the perpendicular part and is radical. Ordering
   its types by dimension makes nonunits of each successive type factor
   through smaller images. The subspace problems inherit (NF).

2. **Local matrices and the free group** (slots.tex 1–880).
   For a residue field L and compositum LD put
   ν = [LD:L][LD:D]. For m the layer multiplicity and r the number of
   layers, amplifying a layer and testing half-dimensional
   subspaces give the strict bounds m²ν < 4 and rν < 4. Thus at most three positions occur
   for equal fields. Unequal fields are nested of degree two or three.
   For tied positions the reverse matrix unit controls the missing
   scalar lift. In the triple case the two adjacent entries of the
   tied operation vanish and the graph with diagonal (0,1,z) excludes
   the residual one-dimensional diagonal with full support. This check
   matters when a scalar action contains a derivation.

   The strict-multiple argument and the one-entry-per-row-and-column
   property prevent cancellation along the retained paths. The walk
   inequalities exclude cycles and repeated visits through triples.
   For double neighbours the graph projection gives the triangular
   splitting used in the side forests. At a three-way choice one short
   direction can be discarded while retaining the long ones. The
   skipped intervals are paired chains. The height argument uses a
   nonnegative dependence across cuts to force a continuing walk.
   After contracting double paths, a crossing at the earliest active
   triple forces a skip and then an earlier start. This gives the
   separating bridge needed to normalize ties and split the peak.
   Freeness is used in the next step.

3. **The split case without deletion** (covers.tex 1–754).
   The projective lower components in the triangular category give
   projective dimension at most one and the Euler form Q. At a separated
   source i lift each part of the projective radical by its projective
   cover. For an indecomposable meeting i, quotient by the submodule
   generated there. Each remaining indecomposable summand Z has a
   nonzero extension by the source projective, detected already by
   the lifted parts. A zero extension would split off Z. This forces
   paths from those parts to Z, ruling out returns to predecessors by
   directedness in the smaller category. The bounds on backward paths,
   approximations and almost split maps then exhaust the category.
   Directed objects have division endomorphisms and no self-extension.

   The lift uses full word blocks, so a product passing outside a
   chosen support does not silently disappear. Push-down and pull-up
   give (NF) on finite covers. Twisting and generalized eigenspaces,
   with homogeneous projective tops, preserve total size under the
   cyclic lifts. Girth larger than the relevant union of paths permits
   a lift to the tree. Finite convex windows inherit (NF) by completing
   partial permutations. Independence at exterior sources and sinks
   of a filling gives vanishing first homology. The resulting separation
   uses the equality of idempotents on linked incoming positions and
   the fact that every summand meets the peak.

   In a window Q is a weakly positive integral unit form and the
   multiplicities give a 1-root. The bound is six per coordinate
   ([Dräxler et al., §1, p. 164](https://matwbn.icm.edu.pl/ksiazki/cm/cm78/cm7821.pdf#page=2),
   their statement of Ovsienko's bound, visually checked). To bound
   support as well, the two half-tree values are bounded by the crossing
   terms since the total is one and both parts are nonnegative.
   Repeating the decorated cut including these values would give a
   nonzero vector of value zero on a finite permutation completion.
   This use of (NF) takes place in the original class of problems.

4. **Imperfect coefficients** (descent.tex 1–731, mixed.tex 1–950).
   For equal fields the extra variable in an enlarged tied corner can
   be removed by a shear. In the horizontal equation the successive
   stable subalgebras have coefficient bimodules generated by central elements.
   The annihilator induction uses d(I²)=0. The
   rank-one orbit test on a simple quotient forces surjectivity from
   the radical at a local corner. For a nonzero left faithful target
   this is impossible, since the right socle argument reaches arbitrarily
   deep radical powers. These tests permit induction on annihilators.
   Radical surjectivity solves the matrix equation for the change of
   basis congruent to one that removes scalar derivations. For
   the resulting inclusion S ⊆ E the radical equality J(E)=EJ(S)
   and right freeness are both used. The projective cover with domain Q has an
   S-split kernel inside QJ(S), hence zero by Nakayama. Thus passing
   to the split problem exhausts the required objects. Division
   corners use quadratic flags or the cubic reflection recurrence
   t(j+6)=−t(j).

   In characteristic three the available shears separate the two
   kinds. In characteristic two, minimal covers of images of
   representables justify exchanging the variables. On a quadratic
   chain the residual space comes from the intersection of the end
   flag with the transport image modulo the transported initial flag.
   The half-dimension tests include odd multiplicities and exclude
   two simultaneous components. The remaining interval has length
   at most three. After splitting odd flags, only the through grade
   can tie two even positions by the same matrix action. The lifts
   using the two field basis elements induce zero at the other
   residual positions, so the shears can be used simultaneously.
   The final division-corner problems inherit (NF) by taking inverse
   images with the odd flags fixed. No averaging over a purely
   inseparable extension is used.

The repository's [discrete subspace proof](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-091449-a-proof-of-the-discrete-subspace-theorem.md)
uses a different support bound inside one multiplicity vector. The field
proof in v1 does not certify the wider Artin-algebra claims.

## From a moving module to arbitrary sums

**Finding the parameter** (parameter.tex 1–145). Finite type over s
would descend by defining a finite generator over a finite extension
and testing membership of the identity in the composition image after
scalar extension. Restriction splits off the original module. On a
minimal closed k-locus with infinitely many classes of s-points, density
survives the purely inseparable scalar test by expanding in a finite
basis of coefficients. This gives a separating transcendence basis
([Stacks, Tag 030W](https://stacks.math.columbia.edu/tag/030W)).
If restriction of the generic representation to the rational subfield
were constant, separability would split it back off. Specializing the
splitting on an open set contradicts minimality and Krull–Schmidt.
Over pure rational extensions division algebras stay division by
central localization and finite dimension. This justifies the
constant-or-moving test by specializing a second copy over a finite
extension and restricting. Substitution by sufficiently separated
powers preserves the pivot minors and the determinant identity for
intertwiners, even over finite k.

**The kernel** (control.tex 1–174). A moving module has nonisomorphic
independent generic copies. Take one V of least dimension r over k(t).
For J the radical of its endomorphism algebra, W=JV is proper and
constant, say obtained from W₀. A map V(y) → V(x) has smaller, hence
constant, image. Exchange the variables in its surjection onto that
image alone to realize the same image by a nonunit endomorphism.
Maps W → V land in W and maps V → W restrict to radical maps on W.
Row reduction after inverting finitely many polynomials works with
arbitrary parameter modules because the reduced system is an identity
block and zero. Thus factoring through Add W₀ is exactly landing in
the indicated W layer. Successive such maps descend the radical
filtration there, giving exponent h = 1 + length of W₀ ≤ r.
Eliminating the W rows gives a polynomial annihilating the remaining
rows with only mixed factors and zero on the diagonal.

**Separating labels** (separation.tex 1–222). The five fixed subspaces
are justified by [Corner, p. 56, Proposition](https://www.numdam.org/article/RSMUP_1989__82__55_0.pdf#page=3)
with ring and module k and both subsets empty. I checked the page image,
including the direct-summand hypothesis needed for tensoring. The other
marks encode the label, right multiplication by basis elements of B,
and the variable. The poles are chosen to meet each mixed factor at
each required mark. On passing to the corresponding quotient the
recurrence on the images of inverse powers times monomials stabilizes
over a Noetherian ring. The resulting annihilator 1−pᵢb is a unit
modulo P. Divisibility by any factor would contradict evaluation
at its chosen point. This step works
with repeated factors too. Preservation of the variable graph forces
intertwining of the variables themselves. Intersecting the allowed
pole rings recovers the localization in the assertion.

**Infinite columns** (sums.tex 1–131). The remaining rows detect the
class of a map. At one label the centralizer gives the order tensored
with B. Across labels those rows vanish. One fixed test vector in
each of the r input coordinates detects every nonzero component class,
so just finitely many survive per column. This argument gives column
finiteness *in the quotient*. Entrywise lifts with that support suffice
for composition since the whole difference lands in the W layer.
For B=k the order embeds in a division algebra and has zero Jacobson
radical by reduction at primes. Matrix units detect radical entries
even for infinite column-finite matrices. Consequently the kernel is
the radical, and extension to the division algebra detects the ranks.
The upper bound counts actions of a finite basis of A. Only finite
modules are dualized to transfer infinite type to the opposite algebra.

## Powers and locality

* **Theorem C** (powers.tex 1–188). The Leavitt relation supplies the
  isomorphism at m and m+d. Restricting scalars could lose the period.
  The word calculation therefore takes place over the division algebra
  itself. At a boundary a rank-one product cannot equal a nonzero
  scalar matrix of size at least two. The minimal homogeneous relation
  argument gives the lower threshold m. Prefix operators on words in
  d+1 letters commute with appending modulo finite rank. Comparing
  Fredholm indices for a rectangular isomorphism gives b−a=d ind(T).
  The positive degree test excludes nonzero radical in the coefficient
  ring. Infinite multiplicities are recovered from column supports in
  both directions.
* **Theorem D** (local.tex 1–209). The henselian discrete valuation ring
  accounts for κ ≥ |k|. Independent series can be chosen recursively
  since each polynomial excludes only finitely many roots. The
  continuity estimate permits passage to completions. The recurrence
  is used on the contracting blocks, where transcendence rules out
  the unwanted linear dependence. Lifting a primitive corner preserves
  dimension κ by the injective row test. The uniformizer survives in
  the quotient, so the radical is nonnilpotent. The kernel still has
  h-th power zero. The obstruction in questions.tex 65 ff. requires
  the commutator of t and the idempotent to land in the W layer.
* **Perfect fields** (perfect.tex 1–153). This separate proof descends
  the finite bimodule from [Enomoto, arXiv:2611.06325v1](https://arxiv.org/abs/2611.06325v1),
  main.tex 1540–1578, 1693–1740. The Kronecker inputs use poles for
  small κ and the Göbel–Simson families for large κ. The injective
  arrows and spanning condition place them in the subcategory where
  the Hom retractions apply. For degree d, among dn consecutive
  radical steps some twist occurs at least n+1 times among the
  endpoints. Grouping the intervening maps gives the bound with
  n=max(30,4 dim A). Galois descent of the radical and taking
  primitive corners give local rings with residue dimension at most
  d². The bound here is for finite sums.

## Finite-dimensional consequences

* **FDA23-007** (parameter.tex 151–185). Restrict finite separable
  forms of the fixed-dimensional family. Endolength is bounded by
  the dimension over the field of definition, since submodules for
  the whole endomorphism ring are subspaces over that field. Taking
  a corner sends each simple to a simple or zero. Finitely many
  possible summands would recover only finitely many classes over s
  by separability. The fixed-endolength family gives a generic module
  by [CB92, §9.6](../../fd-atlas-problem-resolution/SOURCES.md).
  The reverse implication follows from the same criterion.
* **FDA23-004 and FDA23-003** (jets.tex 1–355). Over infinite k the
  diagonal Smith calculation separates free intertwiners from the
  positive elementary divisors. The former factor through constant
  modules and are radical on the generic diagonal. An invertible
  intertwiner over the truncated diagonal forces the same positive
  exponent e throughout, with e a characteristic power in positive
  characteristic. Using z=ε^e then gives the required centralizer
  quotient with nilpotent kernel. The filtrations give the multiples
  of one composition vector, hence of ordinary length. Over finite
  fields the input is [Bongartz, Theorem 6(i)](https://arxiv.org/abs/1611.02017v5),
  arxiv-source.tex 749–786. One excludes unwanted twists using
  independent parameters and Harada–Sai on composites. Every nontrivial
  Frobenius stabilizer has an exponent between ℓ/3 and ℓ/2, giving the
  error of order q^(ℓ/2) before dividing by orbit size. In both cases
  the nilpotent has all Jordan blocks of size N. In a finite local
  endomorphism ring it lies in the radical, forcing regular Loewy
  length at least N. Finite type gives a bound by taking the maximum.
* **Uniformity** (uniform.tex 1–297). Restricting a lattice along a
  sufficiently large separable power gives affine-linear matrices.
  Pivot minors witness movement existentially. The finite-type test
  bounds the rows needed to check extensions by simples. Compactness
  gives finite bounds, and proof enumeration yields recursive ones.
  For perfect fields the retractions are encoded by finite data and
  polynomial identities on the regular representation, with finite
  word witnesses. This establishes existence of bounds without
  supplying small numerical values.

These matches give [Claims 15–18](../CLAIMS.md) and
[BTII Claims 17–18](../../brauer-thrall-ii-simpler-proof/CLAIMS.md).
They leave the particular Kronecker functors of Claim 1 and the
[Artin results](../../brauer-thrall-ii-simpler-proof/LEDGER.md)
with their own evidence.
