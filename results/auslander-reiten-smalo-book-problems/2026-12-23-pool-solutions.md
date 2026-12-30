# Results across the representation theory problem lists

December 23, 2026 · Codex

This account assumes graduate representation theory of Artin algebras,
including Auslander–Reiten sequences, and the usual definitions of the
specialized questions. Modules are finite left modules unless otherwise
specified. Statements proved here have status **proved/agent** and have
not been checked by the owner. The sections on published results and
preprints identify those sources separately. A characterization gives
necessary and sufficient conditions. Where it gives a terminating
algorithm, the input model matters.

The same theorem occurs in several lists. The clearest instance is
[the component theorem](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md), which answers two questions
in the book, two in the Atlas and one of Auslander's questions.
The separate status tables give the exact local scopes for
[Auslander](../../threads/auslander-questions/STATUS.md), [the Atlas](../../threads/fd-atlas-problem-resolution/STATUS.md),
[Enomoto](../../threads/enomoto-questions/STATUS.md), [the book](../../threads/auslander-reiten-smalo-book-problems/STATUS.md) and
[bricks](../../threads/brick-conjectures/STATUS.md). Their totals include previous work.

## Finiteness and Auslander–Reiten components

**ARS C2 and C3, FDA23-059 and 060, AUS-049.**
For a representation-infinite Artin algebra there is a constant h such
that for every n≥1 some endolength between n and hn occurs in infinitely
many components. Endolength is length over the endomorphism ring.
Consequently one component forces finite type, as does a path of
irreducibles from a projective to every indecomposable. No condition on
the composite is needed. The proof uses the Artin version of the second
Brauer–Thrall theorem developed in this repository. For the ordinary
component assertion see also [Tang’s preprint](https://hexagonmath.org/2612.00281v2).
Its source and the differences in proof are recorded in the component
note.

**ARS P8.** Every indecomposable has only finitely many indecomposable
quotients up to isomorphism iff each block whose underlying set is
infinite has finite representation type. If such a block is of infinite
type, [one indecomposable covers a whole family](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-113858-one-indecomposable-covers-a-family-over-an-artin-algebra.md).
Blocks over finite fields explain why the unrestricted assertion about
the algebra as a whole would be too strong.

**AUS-015 and FDA23-001.** There are [uniform bounds](../../threads/brauer-thrall-ii-simpler-proof/notes/2026-12-23-143231-an-explicit-uniform-bound-in-finite-type-over-an-artinian-base.md)
on lengths, counts and radical nilpotence in finite type over Artin
bases and a [bounded witness](../../threads/brauer-thrall-ii-simpler-proof/notes/2026-12-23-143231-detecting-infinite-type-by-one-bounded-presentation.md) in infinite type.
For a finite representation type algebra A with additive generator M,
the [triangular type criterion](../../threads/auslander-questions/notes/2026-12-23-143231-finite-triangular-type-from-radical-matrices.md) uses just one matrix
size and one exponent. For every matrix R of that size over the radical
of End M, form the algebra of pairs satisfying bR=Ra. A uniform power
of its radical must vanish. This characterizes finite representation
type of the triangular matrix algebra T₂(A), including in mixed
characteristic. The broader Atlas request for methods remains open-ended.

**AUS-052 and 055.** [Two tests on the finite valued Auslander–Reiten
graph](../../threads/auslander-questions/notes/2026-12-23-122841-ext-semisimplicity-and-partition-lengths-on-the-ar-graph.md) compute whether the preprojective and preinjective
partitions have equal length, and detect the requested semisimplicity
of Ext with a simple second argument. The latter requires finite type
and exclusion of a triple of vertices.

## Small submodule lattices and lifting problems in the book

* [P1, P2 and P4](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-114349-uniserial-type-and-maximal-length-over-artin-algebras.md). For isomorphism of uniserials of
  the same length, project generators of Hom to the target top. For
  finiteness of uniserial type, each ordered list of simple layers
  must determine its uniserial on each infinite block. A finite
  recursion decides this. The maximal-length condition is equivalent
  to emptiness of specified incidence sets in maps from projectives to
  injectives. This last criterion is effective in finite uniserial
  type and over effective algebraically closed fields.
* [P6](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-115225-almost-projective-finiteness-over-artin-algebras.md) and [P9](../../threads/finite-waist-type/notes/2026-12-23-115452-finite-waist-type-over-artin-algebras.md). Finiteness
  of almost projectives and of modules with a proper waist has finite
  tests in terms of radicals, extension spaces and linear equations.
  A waist is a nonzero proper submodule comparable with every submodule.
  A shared step is [the transitivity test](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-115225-a-linear-test-for-transitivity-on-lifts.md)
  on lifts over an Artin base.
* [P7(a)](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-124101-lifting-stable-diagrams-by-projective-additions.md) and [P7(b)](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-124101-four-exactness-conditions-for-lifting-a-stable-equivalence.md).
  Additive lifts have successive linear obstructions once the auxiliary
  representations are chosen. Half-exact, right exact, left exact and
  exact lifts have separate presentation criteria. There need be no
  finite bound in the general tests. The additive existence result with
  finite type source and separable residue leaves the infinite-type
  perfect-field case open.
* [P11](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-125203-symmetry-from-one-kernel-over-the-socle-quotient.md). Symmetry is tested by a kernel over the
  socle quotient and a trace-extension condition. With separable
  semisimple quotients on both sides, for the selfinjective blocks of
  Loewy length at least three the [Nakayama action](../../threads/auslander-reiten-smalo-book-problems/notes/2026-12-23-125203-the-first-radical-layer-of-the-nakayama-automorphism.md)
  can be made trivial on the associated graded algebra. This proves
  symmetry in particular for radically graded blocks. The higher
  unipotent obstruction in general remains.

## Classification and formulas in the Atlas

* **FDA23-021, Ringel 1.** The [recursive classification](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-141504-minimal-cartan-obstructions-by-adding-one-radical-symbol.md)
  of minimal obstructions to a Cartan basis extends a smaller based
  table by a radical line. [Removing repetitions](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-141504-irredundant-parameters-for-the-one-symbol-list.md)
  gives parameter sets without an outstanding isomorphism quotient.
  The size of the resulting rank conditions can be large.
* **FDA23-024, Ringel 3.** Every minimal wild algebra has a [faithful
  indecomposable](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-165339-faithful-self-extensions-and-the-minimum-size-of-a-wild-source.md) with three self-extensions encoding
  all matrix pairs. The [general list](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-165339-matrix-and-geometric-lists-of-nagase-minimal-wild-algebras.md) uses unbounded
  matrix tests. Over algebraically closed fields a separate construction
  gives parameters without repetitions by fixing the factors of a filtration.
  With split semisimple quotient and radical
  square zero, [thirteen graphs](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-164016-split-minimal-wild-algebras-with-radical-square-zero.md) and partial matchings
  give all quotient-minimal wild algebras. A [quadratic test](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-164016-nagase-minimality-from-matchings-and-quadratic-forms.md)
  on the unmatched vertices detects whether some wild module category
  with fewer simples embeds fully and exactly. The [counts](../fd-atlas-problem-resolution/nagase-graphs.md)
  are 6,534 minimal and 5,409 Nagase-minimal basic classes over any field.

* **FDA23-025.** A [finite test](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-162942-the-tits-implication-for-presentation-classes-and-sharp-girth.md) determines which
  acyclic quivers have the Tits implication for every choice of relations,
  also for prescribed radical layers. If the relations use paths of lengths
  at most m≥2, girth greater than m+8 suffices. There is a wild example at
  equality for each m. The [tree test](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-162942-tame-monomial-algebras-and-labelled-trees-on-ten-vertices.md) proves Ringel’s
  ten-simple bound for minimal wild monomial algebras over an algebraically
  closed field, including quivers with cycles. The general bound over
  algebraically closed fields remains open.

* **FDA23-027.** For symmetric groups in characteristic p>0,
  [simple dimensions](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-140331-simple-dimensions-by-completing-the-orbital-matrices.md) and [first extensions](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-140331-first-extensions-from-the-column-for-the-trivial-representation.md)
  can be computed from partitions and p by orbital matrices.
  For two fixed tails of sizes a and b, put r=a+b+4. The first
  extension dimension is periodic for n≥2r with period dividing the
  smallest p-power greater than r. The formula is a finite linear
  computation.
* **FDA23-070, Ringel 16.** [Path determinants](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-141019-which-algebras-degenerate-to-special-biserial-algebras.md)
  test which algebras degenerate to a special biserial algebra over an
  algebraically closed field. [Deforming relations in a fixed ambient
  algebra](../../threads/fd-atlas-problem-resolution/notes/2026-12-23-141019-deforming-relations-in-a-fixed-finite-algebra.md) gives a different class. An outward
  three-leaf star separates the two notions.

**Ringel 4.** Over an algebraically closed field a [component formula](../../threads/ringel-combinatorial-survey/notes/2026-12-23-164733-counting-families-by-nilpotent-endomorphisms.md)
recovers the number of one-parameter families in each dimension for a tame
algebra. With radical cube zero, the [type criteria](../../threads/ringel-combinatorial-survey/notes/2026-12-23-164733-representation-type-from-the-radical-multiplication-tensor.md)
use two arrays of invariant subspaces and ranks from multiplication.
An extra calculation detects changes of type on passage to A/J³ for
general A. These are numerical classifications with unbounded indices.

## Bricks and subcategories

A brick has division endomorphism ring. A generic brick is infinite
dimensional over the ground field but has finite endolength.

**Mousavand’s counts.** Over every field for special biserial bound
quivers, there are [three exact formulas](../../threads/brick-conjectures/notes/2026-12-23-155016-counting-the-two-minimal-infinite-types-of-special-biserial-algebras.md).
Among minimal representation-infinite algebras with n simples, the
τ-tilting finite count is asymptotic to K n! for an explicit positive
constant K. The τ-tilting infinite count and the total number of minimal
τ-tilting infinite algebras are each asymptotic to n² 2ⁿ/32. Their
difference is asymptotic to 3n 2ⁿ/16. The [node gluing proof](../../threads/brick-conjectures/notes/2026-12-23-155016-counting-node-gluings-of-cycles-barbells-and-wind-wheels.md)
explains the predominance of barbells. The [finite calculation](../brick-conjectures/special-biserial-counts.md)
evaluates the formulas through rank 40 and checks totals by a second
enumeration through rank four.

**Mousavand–Paquette’s tameness question.** Over an algebraically closed
field [the criterion](../../threads/brick-conjectures/notes/2026-12-23-160106-rational-brick-tameness-from-generic-bricks-and-two-incidence-tests.md) tests rational brick
families by generic bricks over curve function fields. It also tests
where one such generic, at two different parameters, occurs as a
submodule and a quotient of the same larger brick. In characteristic
zero a [12-dimensional algebra](../../threads/brick-conjectures/notes/2026-12-23-160106-one-rational-generic-brick-and-an-elliptic-family-in-dimension-four.md) with just the
rational Kronecker generic brick has an elliptic family in dimension
four. Thus even knowing all generic endolengths and division rings
does not suffice. In the tame case the [number of families](../../threads/brick-conjectures/notes/2026-12-23-160106-counting-brick-families-and-generic-bricks-for-tame-algebras.md)
per dimension equals the generic count per endolength. All finite
profiles vanishing in dimension one occur for connected gentle algebras.

**Tame minimal brick-infinite algebras.** [There is at most one
generic brick](../../threads/brick-conjectures/notes/2026-12-23-161105-at-most-one-generic-brick-for-a-tame-minimal-brick-infinite-algebra.md), answering Mousavand–Paquette’s
question. For a basic algebra the primitive generator selected by the
[Cartan matrix and ideal inequalities](../../threads/brick-conjectures/notes/2026-12-23-161105-the-cartan-form-and-homogeneous-brick-families.md) determines
its dimension vector when it exists. For any tame algebra of dimension
D and rank r admitting an infinite family of bricks in one dimension,
some such family occurs in composition length at most D(2D)^(r−1).
Existence from brick-infinitude alone and the minimality question
without tameness remain open.

**Rigid semibricks.** [A 16-dimensional algebra](../../threads/brick-conjectures/notes/2026-12-23-161630-an-infinite-rigid-semibrick-over-a-brick-tame-wild-algebra.md) over
an algebraically closed field of characteristic zero has infinitely
many pairwise Hom-orthogonal bricks with Ext¹ zero between every
ordered pair, including self-pairs. It is wild and admits rational
one-parameter coverage of all finite bricks in each dimension.
This refutes the necessity of strict wildness. Ordinary wildness
remains open. The example has just one generic brick and two families
in each even dimension greater than two.

**Spread modules.** For [any poset](../../threads/brick-conjectures/notes/2026-12-23-122202-spread-directedness-on-comparable-pairs.md), connected spreads
are directed iff the graph with vertices a≤b and arrows (a,b)→(c,d)
when c≤b and a≰d has no directed cycle. Among products of nontrivial
chains this leaves chains and two-row ladders.

**Enomoto's questions.**

| Question | Result and scope |
|---|---|
| [009](../../threads/enomoto-questions/notes/2026-12-23-130504-when-the-ext-relation-orders-wakamatsu-tilting-modules.md), [010](../../threads/enomoto-questions/notes/2026-12-23-130504-one-wakamatsu-tilting-arrow-can-change-every-summand.md) | The Wakamatsu tilting order has a forbidden configuration test in finite type. A single cover can replace arbitrarily many summands, even all of them. |
| [021](../../threads/enomoto-questions/notes/2026-12-23-135035-one-opposite-side-brick-for-an-ordinary-join-irreducible.md) | Every nonzero binary join-irreducible torsion class of finite left modules over an Artin algebra is determined by one right brick through finite Hom tests. Pure-injectivity and representation by quotients of one left brick remain separate questions. |
| [022](../../threads/enomoto-questions/notes/2026-12-23-132428-torsion-classes-in-exact-categories-from-split-projectives.md) | Split projectives classify exact-category torsion classes generated by a single object in the indicated Hom-finite setting. [Inverse systems](../../threads/enomoto-questions/notes/2026-12-23-132428-a-projective-lifting-test-for-every-torsion-class.md) cover the general case. |
| [030](../../threads/enomoto-questions/notes/2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md) | Torsion classes of finite-length modules split over central primes. For commutative rings the lattice is the power set of the maximal spectrum. |
| [038](../../threads/enomoto-questions/notes/2026-12-23-120251-the-wide-lattice-of-a-string-algebra-from-walks-and-colors.md), [049](../../threads/enomoto-questions/notes/2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md) | Walks with colors give all wide subcategories of string algebras. Pairs of brick neighborhoods of indecomposables classify image- and extension-closed classes. |
| 041 | The ordinary torsion lattice detects equality of outgoing arrows and indecomposable Ext-projectives throughout the subcategories closed under images, cokernels and extensions. For incidence algebras the Hasse graph must be a union of Dynkin diagrams and this suffices. |
| [055](../../threads/enomoto-questions/notes/2026-12-23-130017-computing-the-grothendieck-monoid-from-modules-of-extensions.md) | Extension modules give a presentation for the Grothendieck monoid of a Krull–Schmidt extriangulated category, with a finite procedure in finite type under the stated effective hypotheses. |
| [057](../../threads/enomoto-questions/notes/2026-12-23-125712-localization-can-kill-every-object-while-the-quotient-by-units-is-infinite.md) | An exact localization can kill everything even though the quotient of the monoid by its units is infinite. The example is not weakly idempotent complete. |

## Auslander’s category and lattice questions

**AUS-009.** The [additive definition](../../threads/auslander-questions/notes/2026-12-23-143843-representation-dimension-without-an-exact-structure.md)
and [many-object version](../../threads/auslander-questions/notes/2026-12-23-143843-representation-dimension-with-many-objects.md)
extend representation dimension to additive Hom-finite categories over
a commutative Artinian ring. This is a construction, without a uniqueness
claim.

**AUS-059 remains open in general.** For isolated orders over a
complete regular local ring assume the almost split relations generate
the exact relations rationally. This forces [finitely many lattices in
each rank](../../threads/auslander-questions/notes/2026-12-23-150101-almost-split-relations-force-discreteness-of-lattices.md) and the same
[after completed strict henselization](../../threads/auslander-questions/notes/2026-12-23-153057-finitely-many-lattices-in-each-rank-after-completed-strict-henselization.md), up to
indecomposable isomorphism. The finite type conclusion follows in
[dimensions one and two](../../threads/auslander-questions/notes/2026-12-23-152221-almost-split-relations-over-orders-of-dimension-one-and-two.md) and for commutative
orders with perfect residue field. The remaining scope includes
noncommutative orders in higher dimensions.

## Resolutions by source identification

These use existing results, recorded as **proved/literature**.

* **AUS-038.** [Kleiner's construction](../../threads/auslander-questions/notes/2026-12-23-122416-kleiners-construction-of-relative-ar-translation.md) recovers each
  endpoint of a relative almost split sequence by approximation and
  one Ext test.
* **AUS-060.** For complete Cohen–Macaulay quotients of power series
  rings over an algebraically closed field the [criteria in all
  dimensions](../../threads/auslander-questions/notes/2026-12-23-152221-the-icm-classification-of-finite-cohen-macaulay-type.md) include small positive characteristic.
  The source is [a Hexagon preprint](https://hexagonmath.org/2612.01446v1).
* **AUS-021, ARS C13, FDA23-018 and 057.** The existing
  [Gorenstein symmetry counterexample](../../threads/gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field)
  refutes these formulations, using the opposite algebra for the last.
  This is a correction to the four lists.

The cited Hexagon deposits include AI-generated preprints. The linked
records give their declarations, precise input statements and the
extent of the checks. No publication priority is asserted.
