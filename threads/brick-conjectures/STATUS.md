# Conjectures around bricks: current status

Date: 2026-09-11T10:08:05+09:00
Agent: /root
Last updated: 2026-12-23T16:16:30+09:00 by Codex (rigid semibricks and strict wildness)

The owner has resumed ordinary directed investigation of general brick
no-gap, without persistent harness goals. The
[October 18 continuation](notes/2026-10-18-084202-brick-finite-special-biserial-accessibility-and-general-descent.md)
proves accessibility for every brick-finite special-biserial algebra over an
algebraically closed field, and for algebras whose central-radical quotient
belongs to that class (Claim 52). The new extension is `proved/agent` and
was accepted by the [subsequent independent audit](notes/2026-10-18-084938-brick-finite-special-biserial-independent-audit.md);
it is not owner-checked. Eleven explicit finite-type presentations also pass
cut-and-deform descent; the unrestricted theorem remains open.

Following the owner's class-specific resumption, the representation-finite
biserial no-gap problem is **proved/agent** by the stronger brick-accessibility
theorem: every nonsimple brick has a brick submodule or quotient of dimension
one less, over every algebraically closed field (Claim 52; formalized in Lean 4 in `brick-accessibility-formalization`, public release `haruhisa-enomoto/brick-accessibility-special-biserial`). The
[new proof](notes/2026-10-17-231924-biserial-brick-accessibility-via-gentle-endpoints.md)
uses faithful gentle quotients (Claim 55), endpoint Hom/Ext identities and
the local-cut criterion. An owner-requested
[independent agent audit](notes/2026-10-18-070943-biserial-brick-accessibility-independent-audit.md)
accepted the proof and its dependencies on October 18; it is not owner-checked.
This audited finite-type theorem is retained as an input to the new extension.


Brick-finiteness network proofs are owned by
[brick-semibrick-bicompact](../brick-semibrick-bicompact/LEDGER.md) (resolution campaign paused by owner 2026-12-29); Asai and
bicompact-heart proofs by [asai-bicompact](../asai-bicompact/LEDGER.md).
The core E-finite equivalences are published in [`hexagon:2611.01059v1`](https://hexagonmath.org/2611.01059v1) (`e-finite-paper`) and Lean-verified as [`PALOMAR-2026-11-26-000013`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000013&version=1) (`e-finite-characterizations-formalization`).
The fixed-algebra equivalence now covers E-finiteness, endolength
brick-discreteness, generic bricks/grains, finite semibricks, wide/τ-perpendicular
subcategories, Property (H) / equal-class orthogonal bricks / numerical
disjointness, dimension-vector Grothendieck-monoid identification (`DimMon` for
torsion, torsion-free, ICE-, and IKE-closed subcategories), presilting generation
of two-term thick subcategories, and finite-dimensionality of universal
localizations and residually finite-dimensional or simple Artinian ring
epimorphisms over **every field**, plus ordinary brick-discreteness over **every
infinite field** (network Claims 9–11, 14–15 and 20, with independently audited equivalences; `DimMon`
cross-linked via [grothendieck-monoid-cancellation:21](../grothendieck-monoid-cancellation/CLAIMS.md#21-arbitrary-rank-dimmone-finiteness-equivalence-and-arbitrary-field-rank-2-resolution-of-conjecture-h)).
In rank at most two, all of these are unconditionally equivalent to brick-finiteness
over **every field** ([Claim 1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension), audited). The common implication from
brick-infinitude alone in rank at least three remains open. [Claim 9](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
Earlier allocations
retain only their dated scope in their mandate files. This does not change the
separate no-gap direction above.

This is a dated overview of the checked sources and repository records.
Source statuses retain the dated audits linked below. The September 10
generic-brick characterization is a new agent proof, recorded separately in
[brick-semibrick-bicompact:12](../brick-semibrick-bicompact/CLAIMS.md#12-brick-continuity-and-commutative-generic-bricks); the overview does not independently re-audit older proofs.
“Open” records the current source and project position, not a proof that
no unpublished or unlocated solution exists. The survey is selective;
each linked owning record retains the exact evidence and field scope.

## Mousavand conjectures and questions beyond the current allocation

On the November Brick Lodge list, items **1, 2, 4, 5, 6 and 7** are equivalent over every algebraically closed field. Item 3 follows from them. Item 8 concerns wide generation in length categories and is proved in finite rank. The [numbered comparison](MOUSAVAND-QUESTIONS.md#the-eight-brick-lodge-conjectures) identifies the common open implication and the new reverse implication within item 7.

The [October 4 source inventory](MOUSAVAND-QUESTIONS.md) adds precise
statements from the public problem pages, papers, and research statement:

- [stable tameness without brick-tameness](CLAIMS.md#59-stable-tameness-does-not-imply-brick-tameness), refuting four-way coincidence in characteristic zero; no gaps in brick dimensions for
  representation-finite algebras, [strict wildness is not forced by infinite rigid semibricks](notes/2026-12-23-161630-an-infinite-rigid-semibrick-over-a-brick-tame-wild-algebra.md) with ordinary wildness still open,
- dense-orbit brick-finiteness and the full three-condition Hom-orthogonal
  formulation; equality of two of the three geometric component classes;
- [at most one generic brick under tame minimality](notes/2026-12-23-161105-at-most-one-generic-brick-for-a-tame-minimal-brick-infinite-algebra.md), with the wild case open; non-distributivity versus
  infinitely many unfaithful bricks; cardinalities of maximal torsion chains;
- classification of minimal algebras, [all three special biserial counts](notes/2026-12-23-155016-counting-the-two-minimal-infinite-types-of-special-biserial-algebras.md) (Claim 61, proved/agent), generic-brick
  approaches to tameness and domesticity, and [the classification of spread-directed posets](notes/2026-12-23-122202-spread-directedness-on-comparable-pairs.md) by a graph on comparable pairs, proved/agent.

[Claims 62–64](notes/2026-12-23-160106-rational-brick-tameness-from-generic-bricks-and-two-incidence-tests.md) give a generic-brick test for rational brick-tameness, a [12-dimensional counterexample](notes/2026-12-23-160106-one-rational-generic-brick-and-an-elliptic-family-in-dimension-four.md) to using only generic counts and endomorphism rings, and [the precise tame counting formula](notes/2026-12-23-160106-counting-brick-families-and-generic-bricks-for-tame-algebras.md). The counterexample has the Kronecker algebra as a proper quotient. [Claim 66](notes/2026-12-23-161105-at-most-one-generic-brick-for-a-tame-minimal-brick-infinite-algebra.md) answers the tame minimality question affirmatively with a [Cartan criterion](notes/2026-12-23-161105-the-cartan-form-and-homogeneous-brick-families.md) for existence. For arbitrary tame algebras of dimension D and rank r, a fixed-dimensional family, if one exists, can be found in length at most D(2D)^(r−1).

The equivalence proposed for minimal brick-infinite algebras after Theorem 5.4
of Mousavand–Paquette is refuted. The [two-vertex example](notes/2026-11-18-094400-five-unfaithful-bricks-in-a-nondistributive-minimal-brick-infinite-algebra.md)
has a nondistributive two-sided ideal lattice and exactly five unfaithful bricks
over every algebraically closed field (Claim 56, proved/agent).

The inventory preserves the different question scopes and existing results.
In particular, the infinite rigid-semibrick existence question is answered
by Claim 8 at `proved/agent`. [Claim 67](notes/2026-12-23-161630-an-infinite-rigid-semibrick-over-a-brick-tame-wild-algebra.md) gives a wild
but non-strictly-wild example with vanishing Ext¹ for every ordered
pair, one generic brick and two rational brick families in every
even dimension greater than two. The linear endomorphism-bound question is
refuted; the refutation [already follows from the literature](notes/2026-10-04-161608-linear-endomorphism-bound-follows-from-the-literature.md),
and [brick-semibrick-bicompact:64](../brick-semibrick-bicompact/CLAIMS.md#64-positive-euler-minima-and-quadratic-endomorphism-growth-occur-under-brick-infinitude) add an explicit faithful family at `proved/agent`. Neither is added as an
open target. The finite-size campaign priority and all unrestricted brick-BT
statuses remain unchanged.

## September 28 audited literature update

[Claim 5](CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family)
records Mousavand--Paquette's arXiv:2609.31417v1 at proved/literature:
E-infinitude is equivalent to an infinite stable brick family of one
dimension vector, in arbitrary characteristic and without tameness.
Equivalently, E-finite means stably-discrete. Demonet and stable second
brick BT are therefore equivalent, but both remain open in general.
The [audit](notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)
supplies the omitted justifications and identifies the exact dependencies.

Using the existing agent arguments, [brick-semibrick-bicompact:9](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction) now yields
fixed-dimension stable families from generic grains without E-tameness,
and [brick-semibrick-bicompact:5](../brick-semibrick-bicompact/CLAIMS.md#5-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions) proves ordinary rigid-brick finiteness in rank
at most three without E-tameness. These combined consequences remain
proved/agent, with the older proofs not independently reaudited here.
All eight unrestricted targets remain open; the owner has since resumed the campaign.

## Finite-size criterion: size, extension and morphism tests

The owner activated an unbudgeted goal for the finite-size criterion.
[brick-semibrick-bicompact:36](../brick-semibrick-bicompact/CLAIMS.md#36-extension-dimensions-at-a-submodule-of-a-brick)
now includes a numerical consequence: every proper nonzero radical or
socle cut `0 -> N -> B -> B/N -> 0` of a brick must satisfy
`dim Ext^1(B/N,N)=dim End(B/N)+dim End(N)-1` under the uniqueness
hypothesis. Strict inequality produces an infinite semibrick containing
B, with fixed N and B/N. Isotypic cuts give related divisibility tests.
The [proof](notes/2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md)
is proved/agent, not independently audited. Bounding the varying endpoint
modules is still open, so this does not resolve the criterion or brick BT.

[brick-semibrick-bicompact:37](../brick-semibrick-bicompact/CLAIMS.md#37-proportional-action-ranks-above-brick-finite-quotients)
now proves a complementary size bound: if A/I is brick-finite, each
brick M with IM!=0 has dim M<=c dim(IM). A minimal counterexample must
have its large bricks grow at every vertex and in every nonzero
algebra-action rank, each by a fixed positive proportion of dim M.
An infinite set with one bounded vertex component would instead give
brick continuity. The [proof](notes/2026-09-28-222528-brick-finite-quotients-bound-brick-dimensions-and-action-ranks.md)
is proved/agent, without independent audit; uniformity in dim A uses
Claim 6. Proportional growth remains possible, so the goal stays open.

[Bounded-rank and unfaithful-factor maps give finite semibrick partitions](notes/2026-09-28-230535-bounded-rank-maps-and-semibricks-modulo-a-finite-module.md)
adds a morphism criterion: infinitely many ordinary bricks pairwise
Hom-orthogonal modulo maps through one fixed finite module imply an
infinite ordinary semibrick. Under uniqueness, quotient profiles give
a finite bound on the size of any such family. The
[proof](notes/2026-09-28-230535-bounded-rank-maps-and-semibricks-modulo-a-finite-module.md)
is proved/agent, not independently audited. Constructing the required
ordinary bricks remains open; stable endomorphism rings alone do not
meet the hypothesis.

## September 28 campaign checkpoint

[Brick quotients of one copy detect tau-rigidity](../brick-semibrick-bicompact/notes/2026-09-09-132301-brick-quotients-detect-tau-rigidity.md)
now gives stable minimum Ext-witness quotients. For ordinarily rigid
sources these witnesses are uniformly bounded and annihilated by the
right socle of A. Cofinite rigidity therefore gives a finite detecting
set. Bounding the source bricks sharing a witness remains open. This
is proved/agent, not independently audited, and no full target is resolved.

[Universal quotient extensions give exact covering-module tests and size bounds](../brick-semibrick-bicompact/notes/2026-09-09-135351-minimal-witness-monobricks-and-universal-extensions.md)
also has a faithful stable rigid-source example whose universal extension
by a minimum stable witness loses rigidity. Its all-field proof and
QPA checks over Q, F_2 and F_3 exclude that local shortcut. The example
is E-infinite, so the global finiteness question remains open.

## September 11 mathematical checkpoint (historical)

The renewed free-choice goal remains active and unachieved: resolve another
previously recorded Auslander, ARS, or brick-related question. All exclusions
and free pivots persist. The current attack returns to Wang's
critical-to-strict conjecture, the previously recorded allocation 48.

[Claim 23](CLAIMS.md#23-faithful-supports-can-have-infinitely-many-unrealized-critical-pairs)
closes a numerical shortcut: even a faithful old support can have
infinitely many numerical critical and strict pairs but only one
realized pair. The example has a representation-finite base and an
explicit stable brick family on another support. Its matrix fixtures
pass over Q, F2 and F3. This is an obstruction and a positive example
for Wang, not a full resolution. The corresponding AR diagnostic was
stopped once the family proved brick-infiniteness; it produced no census.
No computation is running. Further work must compare visible supports
or pivot, rather than infer realizability from faithfulness and numbers.

[Claim 22](CLAIMS.md#22-liftable-old-module-extensions-force-strict-pairs)
now applies to arbitrary E: a nonzero extension between old summands
forces a strict pair whenever the framing lifts through that extension.
A proper old-module degeneration also forces a strict pair when its
Hom_B(E,−) dimension is constant. These strengthen the projective-E
result and give relative extension restrictions in the general case.
A six-dimensional brick-finite algebra shows that an old degeneration
alone is insufficient: its framing cannot lift across the Hom-dimension
jump. The missing finiteness bound for realized critical pairs remains
unproved. Critical bricks need not be ordinarily rigid, and the general
relative bound is not an ordinary self-extension bound.
The [proof and obstruction](notes/2026-09-11-200112-liftable-framings-force-strict-pairs.md)
record partial progress, with no new allocation or resolution.

The preceding configuration-space attack, allocation 53, remains open.

[Claim 37](CLAIMS.md#37-configuration-equality-for-all-nakayama-algebras)
now proves equality of the configuration ideals for every Nakayama
C-algebra, including arbitrary cyclic Kupisch series and boundary scheme
structure. The former local theorem is subsumed.

[Claim 38](CLAIMS.md#38-projective-injective-socles-localize-configuration-mesh-rings)
identifies the original Laurent mesh ring with a localization of the ring
for the quotient by a nonsimple projective-injective socle. A minimal counterexample to the
full conjecture must be connected, have no projective-injective module,
and have a cyclic two-term AR quiver.

[Claim 39](CLAIMS.md#39-configuration-equality-for-radical-square-zero-branching-algebras)
also proves full scheme equality for radical-square-zero quivers with at
most one incoming and two outgoing arrows per vertex, and their opposites.
A local fork identity and closure under Jasso reduction handle their
cyclic examples without projective-injective modules. The remaining attack
concerns algebras outside these classes. An exact symbolic probe of a
five-dimensional two-loop core supplied no counterexample. These are
reductions and family closures, not a full resolution.

[Claim 40](CLAIMS.md#40-node-splitting-isolates-the-simple-configuration-discrepancies)
now identifies the precise node-splitting obstruction. For every
representation-finite radical-square-zero algebra, its Laurent
F-polynomial kernel is generated by the simple discrepancies
`t_(S_i)−1−y_i`. Their vanishing remains unproved in general. Exact
rational mesh inputs for separated types A6 and E6 agree with the
splitting presentation. An exploratory E6 unit-parameter calculation
returned a single reduced expected point; the A6 symbolic system remains
undecided after reduction to five variables. These diagnostics add no
full resolution or promoted finite computational claim.

The Boolean induction route now has a precise obstruction:
[Claim 34](CLAIMS.md#34-simultaneous-zero-node-compatibility-can-fail)
shows that A=k(1 ⇄ 0 ⇄ 2)/J² has decompositions respecting either leaf's
zero-node split separately, but none respecting both simultaneously.
The all-field proof and Q/F2/F5 certificate preserve Claim 33's conditional
gluing theorem while ruling out automatic simultaneous compatibility.
Enomoto's original conjecture, allocation 54, remains open; this auxiliary
failure is not counted as a pool resolution.

The earlier D4–D5 Boolean certificate and partial rank-six positive tests
remain in their [checkpoint](notes/2026-09-11-175015-boolean-blocks-and-the-nonreal-wide-polynomial.md).
The latest finite jobs have completed or stopped; no computation is running.
Historical totals remain 56 allocations / 40 resolutions (17 positive,
23 negative), or 55 / 39 with disputed allocation 55 omitted. No new target
or resolution is counted in this continuation.

## Earlier three-source campaign (historical)

The owner now selects Auslander + ARS + the previously recorded brick-related
pool, with free pivots and every existing exclusion retained. The preceding goal
was achieved by allocation 50 under the [union mandate](../auslander-reiten-smalo-book-problems/UNION-PROGRAM.md#current-selection-auslander--ars--brick-related).
The preceding cokernel result remains proved/agent, but counting its newly
added question as a resolution of the previously recorded pool was not
adequately justified. The historical 55 / 38 tally below includes that
question; the preceding tally was 54 / 37. Earlier completion statements
below describe prior checkpoints; the preceding goal was completed by allocation 50; the subsequent goal was completed by allocation 56. The latest renewed goal remains active.

## Historical allocation 55: eligibility disputed

The counterexample remains **proved/agent**, but it does not certify
completion of the current recorded-pool goal. [Claim 43](CLAIMS.md#43-cokernel-lifting-from-projective-morphisms-can-fail)
refutes Hafezi–Nasr-Isfahani–Wei's general cokernel equality question.
The [proof](notes/2026-09-11-134004-cokernel-lifting-fails-for-a-cyclic-nakayama-algebra.md) works over every field;
QPA checks pass over Q, F2 and F5. This is allocation 55 and resolution 38.
The historical tally at that checkpoint was 55 allocations and 38
resolutions (16 positive, 22 negative), including disputed allocation 55.
The proof is not yet owner-checked. No computation is running.

Allocation 54, symmetric Boolean decomposition for τ-tilting finite wide
lattices, remains open. Claim 31 certifies the complete finite gentle
rank-four catalog over F5. Allocation 53, configuration-space equality
over C, also remains open; Claim 36 is an equivalent-strength reduction.

## Existing answers excluded from new selection

The [source crosswalk](notes/2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md) records two
answers that do not count as fresh resolutions:

- Enomoto–Sakai's IE-closed Ext-projective-finiteness question is already
  refuted by Claim 9. Its semisimple wide category has enough Ext-projectives
  but infinitely many indecomposable ones. This also supplies the wide
  example requested on Enomoto's public question page.
- The finite torsion Hasse graph of any essentially small abelian length
  category is regular, by Sentieri, arXiv:2607.15991v1, lines 391–393 and
  708–735. Evidence: proved/literature. The infinite-rank WD/WCD converse
  remains open.

## Wide-lattice dual realization

**Refuted, proved/agent, with τ-tilting finiteness required by the owner.**
[Claim 30](CLAIMS.md#30-finite-wide-lattices-need-not-have-realizable-order-duals) gives a representation-finite gentle algebra over every
field for which no finite-dimensional algebra realizes the order-dual
of its wide lattice. The obstruction is an upper interval with rank counts
(1,8,7,1), whereas every lower interval in a finite wide lattice is
rank-symmetric. The [proof and source audit](notes/2026-09-11-111914-finite-wide-lattices-need-not-have-realizable-duals.md) and QPA certificate establish
allocation 52 and resolution 37 (16 positive, 21 negative). That preceding
free-choice goal was achieved. The unrestricted Kronecker case is not counted.

## Torsion-poset reconstruction

**Refuted, proved/agent.** The abstract torsion-class poset cannot
determine its faithful elements, even when every torsion class is
functorially finite. [Claim 29](CLAIMS.md#29-torsion-posets-do-not-determine-faithfulness-or-classical-tilting) gives algebras of dimensions three and four over every field
with identical pentagons but two and one faithful classes. It also
answers Kase's classical-tilting reconstruction question negatively.
The functorial-finiteness-only question is separate. Source, scope and
priority limits are in the [proof](notes/2026-09-11-105630-torsion-posets-do-not-detect-faithfulness.md). This is allocation 51
and resolution 36; the free-choice goal is achieved. The gentle
classification, allocation 50, was subsequently resolved by Claim 28.

## Brick Brauer-Thrall and neighboring questions

In this section A is finite-dimensional over an algebraically closed
field k, unless stated otherwise. Bricks are counted up to isomorphism.
Rigid means Ext^1_A(B,B)=0; tau-rigid means Hom_A(B,tau B)=0.
A weight theta is integral, and theta-stability uses
theta(dim B)=0 and theta(dim U)<0 for every nonzero proper submodule U.

| Question or theorem | Exact content | Current status and evidence |
|---|---|---|
| First brick Brauer–Thrall | Brick-infinite A has bricks of unbounded dimension. | **proved/literature**, [Claim 1](CLAIMS.md#1-first-brick-brauer-thrall). This is a theorem, not an open target. |
| Schroll–Treffinger's second τ-Brauer–Thrall over an unrestricted field | A τ-tilting infinite algebra has infinitely many bricks of one ordinary composition length. | **refuted** over every finite field. [Conjecture 2 in the versioned source](SOURCES.md#schroll-and-treffinger-on-ordinary-composition-length), [brick-semibrick-bicompact:21](../brick-semibrick-bicompact/CLAIMS.md#21-ordinary-length-in-the-second-tau-brauer-thrall-conjecture-over-finite-fields) |
| Second brick Brauer–Thrall, originating with Mousavand | Brick-infinite A has infinitely many bricks of some one dimension d. Equivalently, finiteness in each dimension forces finiteness in total. | **open** in general; **proved/agent for algebras with two simples over every infinite field** (and endolength brick-discreteness over every field), [brick-semibrick-bicompact:1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension) (audited); **proved/literature for E-infinite algebras**, [Claim 5](CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family). Any counterexample must be E-finite. [MP-ORTH](SOURCES.md#mp-orth), `Conj: 2ndbBT`; also called brick BT II′ or second tau-Brauer–Thrall. |
| Strong semibrick formulation | Brick-infinite A has an infinite semibrick whose members all have one common dimension. | **equivalent in strength** to second brick BT, not another resolved problem; [MP-ORTH](SOURCES.md#mp-orth), lines 580–607. |
| Finite-size semibrick question | If A has n simple classes and the simples are its unique n-element semibrick, must A be brick-finite? | **open** in general; **proved/agent for two simples over every field**, [brick-semibrick-bicompact:1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension) (audited). [MP-ORTH](SOURCES.md#mp-orth), lines 227–241. [brick-semibrick-bicompact:36](../brick-semibrick-bicompact/CLAIMS.md#36-extension-dimensions-at-a-submodule-of-a-brick) reduces any counterexample to one minimal under quotients and corners, with almost all bricks faithful, open, and having every simple type in their top or socle. |
| Stable-brick conjecture, Chindriș–Kinser–Weyman formulation | An infinite fixed-vector family of bricks gives an infinite family of one vector stable at one integral weight. | **proved/agent** over every infinite field (and in endolength form over every field), independently audited ([Claim 9](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction), [Claim 10](../brick-semibrick-bicompact/CLAIMS.md#10-endolength-and-scalar-extension)); not owner-checked. An equal-class zero-Hom pair yields a stable dependent semibrick of subquotients and a missing integral weight. The output vector is existential. In characteristic zero this proves the original Multiplicity Free Conjecture. [Proof and primary sources](../brick-semibrick-bicompact/notes/2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md). |
| Stable second brick BT, also stable BT II′ | Brick-infinite A has infinitely many theta-stable modules of one dimension for some single weight theta. | **open** in general; **proved/literature for E-infinite algebras** and now equivalent to Demonet by Claim 5. **Proved/agent for two simples over every infinite field** (and fixed-endolength stable discreteness over every field), [brick-semibrick-bicompact:1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension) (audited). Combines second brick BT with the stable-brick assertion. The non-degenerate Jacobian case is [Claim 3](CLAIMS.md#3-stable-brick-brauer-thrall-for-non-degenerate-jacobian-algebras). [Stable families from brick-finite annihilator quotients](notes/2026-09-10-223204-stability-from-brick-finite-annihilator-quotients.md) proves the case of minimal brick-infinite algebras with infinitely many unfaithful bricks, in arbitrary characteristic. |
| Wang's critical-to-strict conjecture for one-point extensions | If B is brick-finite and E-visible finite, must brick-infinite B[E] have a realized strict admissible pair, hence a fixed-dimension brick family? | **open** in full scope; allocation 48. [Claim 20](CLAIMS.md#20-brick-finiteness-for-one-point-extensions-of-local-nakayama-algebras) classifies all local Nakayama bases. [Claim 21](CLAIMS.md#21-corner-and-quotient-restrictions-in-the-absence-of-strict-pairs) bounds simple multiplicities in E by three and restricts its indecomposable quotient endomorphism algebras to five possibilities. [Claim 22](CLAIMS.md#22-liftable-old-module-extensions-force-strict-pairs) gives framing-compatible extension and constant-Hom degeneration tests for arbitrary E. These do not bound all realized critical pairs; [Claim 23](CLAIMS.md#23-faithful-supports-can-have-infinitely-many-unrealized-critical-pairs) shows faithfulness does not make numerical critical or strict pairs realizable. [Source and exact definitions](SOURCES.md#wang-one-point). |
| Mousavand–Paquette generic-brick conjecture | Brick-infinitude, an infinite fixed-vector brick family and existence of a generic brick are conjectured equivalent. | **Open** from brick-infinitude alone. Over every field, existence of a generic brick (or generic grain) is equivalent to E-infinitude (**proved/agent**, audited, [Claim 9](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)), and over every infinite field to an infinite fixed-vector brick family. An ordinary fixed-vector family over kbar supplies a commutative curve-function-field generic brick. [Stable-family theorem](../brick-semibrick-bicompact/notes/2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md), [commutative generic brick](../brick-semibrick-bicompact/CLAIMS.md#12-brick-continuity-and-commutative-generic-bricks), [source of the conjecture](SOURCES.md#mp-generic). |
| Demonet's integral-g-vector conjecture | Brick-infinite A has a lattice point of K_0(proj A) outside the support of its tau-tilting fan. Equivalently, it has an integral non-rigid g-vector. | **open** in general; **proved/agent for algebras with two simples over every field**, [brick-semibrick-bicompact:1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension) (audited); equivalent to stable second brick BT by [Claim 5](CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family). [ASAI](SOURCES.md#asai) proves that it implies Enomoto. Failure of completeness over the reals is already known and is weaker. |
| Ordinary rigid-brick finiteness | If all but finitely many bricks are rigid, is A brick-finite? | **open** in general; second brick BT would imply it. **proved/agent** for at most two simples by [Quantitative rigidity bounds and the failure of local mutation finiteness](notes/2026-09-23-161823-cofinite-ordinary-rigidity-in-rank-two.md), with at most 2r+4 bricks when there are two simples and r nonrigid bricks; also for all algebras with at most three simples by [brick-semibrick-bicompact:5](../brick-semibrick-bicompact/CLAIMS.md#5-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions). [brick-semibrick-bicompact:34](../brick-semibrick-bicompact/CLAIMS.md#34-extension-configurations-that-force-infinitely-many-nonrigid-bricks) supplies extension restrictions in arbitrary rank. Cofinite ordinary rigidity forces E-finiteness by Claim 5; this implication is proved/literature. The full conjecture is [MP-TAU](SOURCES.md#mp-tau), lines 439–441. |
| Tau-rigid-brick finiteness | If all but finitely many bricks are tau-rigid, is A brick-finite? | **proved/literature**, [Claim 2](CLAIMS.md#2-almost-all-bricks-tau-rigid-forces-brick-finiteness). This does not settle the ordinary rigidity version. |
| Auslander–Reiten's local composition-factor question | Is a nonprojective tau-rigid indecomposable determined among indecomposables by its composition factors? | **refuted by an agent proof**, [auslander-questions:3](../auslander-questions/CLAIMS.md#3-arbitrarily-many-nonprojective-tau-rigid-bricks-can-have-identical-composition-factors). Over every field, even nonprojective tau-rigid bricks of projective dimension one can have identical composition factors. Arbitrarily many are possible over varying algebras; this is not an infinite family over a fixed algebra. |
| Auslander–Reiten's global composition-factor question | If every indecomposable nonprojective X has Hom(X,τX)=0, are nonprojective indecomposables determined among themselves by composition factors? | **refuted by an agent proof**, [auslander-questions:7](../auslander-questions/CLAIMS.md#7-global-tau-rigidity-does-not-determine-nonprojective-composition-factors). Over every field the doubled four-vertex line modulo all paths of length two has 16 indecomposables, all bricks and tau-rigid, but two nonprojective noninjective modules share composition factors. The all-field proof extends to every doubled line with n≥4 vertices. |
| Ext-orthogonal rigid semibricks | Must every semibrick S satisfying Ext^1_A(X,Y)=0 for all X,Y in S be finite? What size bounds hold? | **refuted by an agent proof**, [Claim 8](CLAIMS.md#8-an-infinite-ext-orthogonal-rigid-semibrick-in-global-dimension-two). One 21-dimensional algebra of global dimension two over any algebraically closed characteristic-zero field has an infinite such semibrick. Even for this fixed algebra, the finite cardinalities are unbounded. The source question is [MP-TAU](SOURCES.md#mp-tau), lines 485–488. |

[brick-semibrick-bicompact:9](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction)
now proves that failure of E-finiteness is equivalent to existence of a
generic grain, and implies existence of a generic brick. Together with
Claim 5 it also gives an infinite stable semibrick of one dimension
vector from any generic grain, without a tameness hypothesis. The
[free-division-ring construction](../brick-semibrick-bicompact/notes/2026-09-24-053738-free-division-rings-produce-generic-grains.md)
works in arbitrary characteristic without E-tameness and bounds the
endolength by dim_k nu P_- of any given nonrigid class. This adds the
unrestricted implication from a missing integral g-vector to a generic
brick. It does not obtain such a vector from brick infinitude or settle
the full generic-brick equivalence. Evidence: proved/agent.

The [scalar-model refinement](../brick-semibrick-bicompact/notes/2026-09-24-064742-scalar-models-for-extracted-generic-bricks.md)
retains the original free division ring on a subquotient made of copies
of the extracted generic brick, of no greater scalar rank. The model
is a brick over A tensor_k D^op with rational-matrix entries; finite
[matrix specialization](../brick-semibrick-bicompact/notes/2026-11-18-075148-matrix-specializations-of-generic-bricks.md) yields an infinite fixed-dimensional semibrick by taking images of endomorphisms of the evaluated modules. Brickness of the evaluations themselves remains open.
Evidence: proved/agent.

[Bicompact cosilting boundaries are constructible and contain no generic grains](../brick-semibrick-bicompact/notes/2026-09-24-072327-bicompact-boundaries-have-no-generic-grains.md)
proves that bicompact cosilting boundaries contain no generic grains:
their rational weak separators are always rigid. The separate
[every-field proof of Asai](../asai-bicompact/LEDGER.md) rules out a
non-functorially-finite bicompact pair at `proved/agent` level.

[brick-semibrick-bicompact:15](../brick-semibrick-bicompact/CLAIMS.md#15-height-of-the-two-term-thick-subcategories)
shows that E-finiteness gives presilting generators for all thick
subcategories of two-term projective complexes and bounds their chain
length by the number of simples. Consequently
[brick-semibrick-bicompact:14](../brick-semibrick-bicompact/CLAIMS.md#14-universal-localizations)
now makes every universal localization finite-dimensional under
E-finiteness alone, with at most n original maps determining it.
The [proof](../brick-semibrick-bicompact/notes/2026-09-24-074857-e-finiteness-controls-two-term-thick-subcategories-and-localizations.md)
does not show that there are finitely many such subcategories or
localizations, and does not treat maps of infinitely generated
projectives. Demonet remains open. Evidence: proved/agent.

The [scalar-action criterion](../brick-semibrick-bicompact/notes/2026-09-24-060939-centrally-finite-scalar-actions-force-brick-families.md)
also gives a bounded brick family from a cogen-rigid module of finite
rank d over a centrally finite scalar division ring of degree s, provided
it is not in Add of a finite module. The bound is d s, or d for a
commutative field. Existence of such a realization remains unproved
from brick infinitude. Evidence: proved/agent.

[Vertex conditions on generic bricks force bounded families](notes/2026-09-23-003700-vertex-conditions-on-generic-bricks.md)
also proves the generic-brick-to-family implication without restricting
the endomorphism division ring when the components at top types are
entirely top and those at socle types entirely socle. Their dimensions
over that ring may be arbitrary. The resulting semibrick has a common
dimension at most six times the dimension of the basic algebra and
preserves all ordinary-simple Hom vanishings. Boundary components of
dimension one, or generation or cogeneration by one such component,
retain the smaller bound dim_k A. The unrestricted implication and
the full three-way conjecture remain open.
The same bound 6 dim_k A follows if infinitely many finite bricks
satisfy those radical and socle conditions; this version does not
assume a generic brick in advance.

[brick-semibrick-bicompact:34](../brick-semibrick-bicompact/CLAIMS.md#34-extension-configurations-that-force-infinitely-many-nonrigid-bricks)
now excludes every non-Dynkin finite bipartite Ext configuration under
cofinite ordinary rigidity. Explicit affine families prove this in every
characteristic. Infinite Ext-orthogonal rigid semibricks remain possible,
so this restriction does not settle ordinary rigid-brick finiteness.

[Claim 6](CLAIMS.md#6-brick-finiteness-in-families-and-uniform-bounds)
proves openness of brick-finiteness in families with fixed primitive
idempotents, finite variation of the finite g-fans in bounded algebra
dimension, and uniform nonexplicit bounds on lengths and numbers of
bricks in brick-finite algebras. It also gives a nonexplicit finite
interval of lengths detecting brick-infiniteness by a single brick.
The source's explicit numerical-family question at [MP-GENERIC](SOURCES.md#mp-generic),
lines 1295–1297, is not answered: the [proof](notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md)
only equates a nonexplicit uniform family bound with second brick BT.
[Claim 7](CLAIMS.md#7-degeneration-with-the-number-of-simples-fixed)
proves preservation of brick-infiniteness under degeneration between
basic algebras with the same number of simples. The reverse implication
fails already in dimension five. This is a theorem about algebra
degenerations, distinct from the brick BT family assertions.

[Stability transport for bipartite extension families](notes/2026-09-10-213829-stability-transport-for-bipartite-extensions.md)
gives a stability criterion for bipartite extension families whose
constituent bricks share a stability weight. Independent dimension
vectors permit transport; proportional vectors explain the recorded
failure of transport for the prescribed constituents. The [stable
subquotient proof](../brick-semibrick-bicompact/notes/2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md) supplies an existential stable family
from any fixed-vector infinite family of ordinary bricks.

The rigid-semibrick counterexample has further consequences at
`proved/agent`: [Claim 9](CLAIMS.md#9-wide-and-torsion-subcategories-generated-by-the-infinite-rigid-semibrick)
gives an infinite semisimple wide category, finite functorially finite
semisimple wide subcategories of every rank over that fixed algebra,
and a Boolean interval of wide subcategories. Infinite subsets of
the constructed bricks generate distinct noncompact torsion classes.
The latter fail the compactness hypothesis of Asai's conjecture;
the torsion order embedding is not a Boolean lattice embedding.

For the ordinary rigidity target, [Faithful open bricks can have obstructed self-extensions and large radical maps on their tau-rigid covers](../brick-semibrick-bicompact/notes/2026-10-26-040600-fixed-projective-cut-quotients-and-large-radical-maps.md)
proves that a faithful brick may be the unique brick of its dimension
vector and have an open orbit while its deformation ring is k[t]/(t^2).
This remains possible when it is the quotient associated to a faithful
tau-rigid module. The example has infinitely many nonrigid brick quotients,
so it obstructs a local deformation argument and does not refute the
general conjecture. The same claim gives a faithful open brick with
this deformation ring over an algebra of global dimension two.

Selected positive classes for second brick BT are biserial algebras
([MP-GENERIC](SOURCES.md#mp-generic)), the generalized-standard-component
cases recorded in [brick-semibrick-bicompact:29](../brick-semibrick-bicompact/CLAIMS.md#29-fixed-dimensions-and-infinite-semibricks),
algebras of defined Krull–Gabriel dimension
([SCHLEGEL](SOURCES.md#schlegel)), and Jacobian algebras of non-degenerate
Jacobi-finite quivers with potential ([HY-JACOBIAN](SOURCES.md#hy-jacobian)).
The Jacobian theorem proves the stronger stable version. These are
subclass closures, with no general all-tame or all-algebra closure asserted.

## Enomoto and Asai: current boundaries

These original targets allow finite-dimensional algebras over arbitrary
fields. A brick then has a division endomorphism ring, which need not be
the ground field. The [brick-finiteness network](../brick-semibrick-bicompact/LEDGER.md)
owns Enomoto, Demonet and the all-wide implication. The
[Asai thread](../asai-bicompact/LEDGER.md) owns bicompactness.

**Enomoto.** If A is brick-infinite, mod A contains an infinite semibrick.
Equivalently, if every semibrick is a finite set, then A is brick-finite.
This is Conjecture 5.12 in the original *Monobrick* source; see
[ENOMOTO](SOURCES.md#enomoto). The quantifier is finiteness of each
semibrick, not a common bound on their cardinalities.

Nasr-Isfahani's v1 claimed a proof, v2 was withdrawn, and v3 expressly
leaves the conjecture open. The valid v3 results separate ordinary covers
in the torsion lattice from covers in the kappa order; the transfer
needed for the earlier proof is missing. See
[the owning correction](../brick-semibrick-bicompact/notes/2026-08-10-103543-withdrawn-proof-and-transfer-gap.md)
and [NASR-ISFAHANI](SOURCES.md#nasr-isfahani).

**Asai.** Write T(M) for the smallest torsion class containing M and
F(N) for the smallest torsion-free class containing N. A torsion class
T is bicompact if T=T(M) and T^perp=F(N) for finite modules M,N.
Bicompactness is equivalent to functorial finiteness
for **every Artin algebra**. The [categorical proof](../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md)
uses filtrations by images and HRS tilting in both directions.
The [earlier proof over fields](../asai-bicompact/notes/2026-12-14-110529-asai-bicompactness-over-every-field.md)
uses module Grassmannians and [Asai's numerical criterion](SOURCES.md#asai).
The Artin-algebra proof (Theorems A–D) is formally verified in Lean 4 and audited in `asai-bicompact-formalization` (public release `f1676b5`, Palomar submission `ga1w29npc4wu` verifying; `proved/agent`, not owner-checked); the earlier field-specific geometric proof remains unaudited `proved/agent`.
See [asai-bicompact:1](../asai-bicompact/CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation)
and [uniform finite detection](../asai-bicompact/CLAIMS.md#4-uniform-finite-detection-over-the-starting-field).
The earlier [all-tame case](../brick-semibrick-bicompact/notes/2026-09-09-032455-asai-for-all-tame-algebras.md)
and [finite-field argument](../brick-semibrick-bicompact/notes/2026-11-11-001234-finite-field-asai-by-matrix-evaluation.md)
remain separate proofs. The one-sided
[semistable endpoint conditions](../asai-bicompact/CLAIMS.md#6-semistable-cocompact-and-compact-endpoint-conditions-hold-over-every-field)
also hold over every field.

**Scope for Enomoto.** The general Asai theorem leaves Enomoto's
question open. The biserial row includes gentle and Brauer graph
algebras over algebraically closed fields. No all-tame conclusion for
Enomoto is asserted here.

| Scope | Enomoto | Evidence |
|---|---|---|
| Hereditary | proved/literature over algebraically closed k | [Literature map](SOURCES.md) |
| Biserial over algebraically closed k | proved/literature | [brick-semibrick-bicompact:29](../brick-semibrick-bicompact/CLAIMS.md#29-fixed-dimensions-and-infinite-semibricks) |
| Radical square zero | proved/agent over algebraically closed k | [brick-semibrick-bicompact:30](../brick-semibrick-bicompact/CLAIMS.md#30-defined-krullgabriel-dimension-and-radical-square-zero) |
| Self-injective, radical cube zero | proved/agent over algebraically closed k | [brick-semibrick-bicompact:33](../brick-semibrick-bicompact/CLAIMS.md#33-self-injective-socle-reduction) |
| Two-point radical cube zero, algebraically closed k | proved/agent | [brick-semibrick-bicompact:1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension) |
| Piecewise hereditary | proved/agent over algebraically closed k. Representation-infinitude already gives a fixed-vector family stable at a common weight. | [brick-semibrick-bicompact:50](../brick-semibrick-bicompact/CLAIMS.md#50-piecewise-hereditary-algebras-and-forms) |
| Endomorphism algebras of hereditary silting complexes and their wide module subcategories | proved/agent over algebraically closed k by a bounded common-weight stable brick family in infinite representation type. | [brick-semibrick-bicompact:51](../brick-semibrick-bicompact/CLAIMS.md#51-hereditary-derived-endomorphism-algebras), [brick-semibrick-bicompact:52](../brick-semibrick-bicompact/CLAIMS.md#52-wide-subcategories-in-hereditary-derived-hearts) |
| Defined Krull–Gabriel dimension, algebraically closed k | proved/agent corollary of checked literature | [brick-semibrick-bicompact:30](../brick-semibrick-bicompact/CLAIMS.md#30-defined-krullgabriel-dimension-and-radical-square-zero) |

The inherited Enomoto reduction isolates minimal brick-infinite algebras
with only finitely many bricks in each dimension, open brick orbits in
unbounded dimensions, and only finitely many tau-rigid or unfaithful
bricks. Asai's non-open-brick extension theorem explains why a genuine
moving brick family gives an exit. Local faithfulness and rigidity
conditions alone have already failed to force that exit. See
[brick-semibrick-bicompact:31](../brick-semibrick-bicompact/CLAIMS.md#31-minimal-counterexamples-to-enomoto)
and [Faithful singular minimum-rank contractions occur over brick-finite algebras](../brick-semibrick-bicompact/notes/2026-09-05-122539-brick-finite-singular-contraction.md).

These agent results are inherited at their recorded status. Creating
this overview does not constitute an independent or owner proof check.

## Related results and open questions

**Sentieri's infinite-rank question (open).** Is an
abelian length category WD and WCD if and only if it is locally
brick-finite? Here WD means every torsion class has a wide generator,
WCD is the torsion-free dual, and local brick-finiteness means only
finitely many bricks contain any one fixed simple as a composition
factor. The source is the final Question in
[arXiv:2607.15991v1](https://arxiv.org/abs/2607.15991v1), TeX lines
901–903; see [SENTIERI-WIDE](SOURCES.md#sentieri-wide).

The general converse remains **open**. [Claims 10–14](CLAIMS.md#10-wide-generation-is-equivalent-to-termination-of-brick-chains)
give an exact obstruction by infinite monobrick or epibrick chains and
prove the equivalence for finite-total-dimension representations of
arbitrary acyclic quivers over algebraically closed fields, and of
paths with arbitrary orientations and monomial relations over every
field. The continuation also covers arbitrary radical-square-zero
quivers and locally bounded self-injective radical-cube-zero algebras
over algebraically closed fields. For the former, every sign choice
must retain only finite Dynkin components; for the latter, the socle
quotient supplies the reduction. In the unbound acyclic case, the exact
classification is a
disjoint union of finite Dynkin components. A connected radical-square-zero
example is locally brick-finite but has unbounded brick lengths.
These are `proved/agent` results. They leave the general question open
and did not count as a union resolution.

[Claim 15](CLAIMS.md#15-local-brick-length-bounds-characterize-local-brick-finiteness)
now proves, in arbitrary essentially small abelian length categories,
that local brick-finiteness is equivalent to locally bounded brick lengths.
Under WD and WCD, each simple has finitely many Ext neighbours and belongs
to only finitely many bricks of bounded length. Any remaining counterexample
must have unbounded supports escaping every finite Ext neighbourhood.
This does not prove the full WD/WCD implication. The September 10 source
and citation check retains v1 with zero citations in both provider records.

[Claim 16](CLAIMS.md#16-wide-generation-bounds-bricks-with-few-top-or-socle-types)
further forces unbounded numbers of both distinct top and distinct socle
types in any infinite brick family through one simple under WD and WCD.
It proves the conjecture when these numbers have a local bound on at least
one side for each brick. The unrestricted target is unchanged.

[Claim 10](CLAIMS.md#10-wide-generation-is-equivalent-to-termination-of-brick-chains)
also gives descent of WD, WCD and local brick-finiteness to arbitrary
Serre quotients. Its [proof](notes/2026-09-10-220400-serre-quotients-and-brick-chains.md)
explains why finite-rank Serre subcategories and quotients together do
not settle Sentieri's question. This is a reduction, not a resolution.

The owner excludes preprojective-brick-specific problems from future target
selection. Existing results and source corrections remain in this overview.

Enomoto's factorial-Schubert Conjecture A.8 is already settled in
literature: Li–Rietsch–Yang prove its simply-laced restriction and refute
its general assertion in type G2. See [LRY-SCHUBERT](SOURCES.md#lry-schubert)
and the [source correction](notes/2026-09-06-183002-existing-factorial-schubert-closure.md).
This discovery is not a new campaign resolution.

Enomoto's preprojective-algebra root-sum exact-sequence conjecture,
Conjecture 4.18 in [ENOMOTO-BRUHAT](SOURCES.md#enomoto-bruhat), is
**refuted by an agent proof over every field** in
[Claim 41](CLAIMS.md#41-enomotos-root-sum-exact-sequence-conjecture-fails-in-type-a3).
For a brick sequence B_1,...,B_l, the condition
dim B_m=dim B_i+dim B_j with i<m<j does not guarantee an exact sequence
0→B_i→B_m→B_j→0. The counterexample is in type A3. The neighboring
Conjecture 4.19 allowing a different semibrick pair is unaffected; its
source reports type A, type D and E6 proofs, leaving the other exceptional
types outside that reported scope. This result is separate from Enomoto's
infinite-semibrick conjecture in the dedicated campaign.

The [Ringel thread](../ringel-brick-chain-filtrations/LEDGER.md) owns the
filtration and Pavón results below; the [paper-conjecture umbrella](../paper-conjecture-resolutions/LEDGER.md)
owns the separate Barnard–Hanson, Treffinger, and Gorsky–Williams results.

| Topic | Current result | Exact remaining boundary |
|---|---|---|
| Ringel: finiteness of brick-chain filtrations of one module | **proved/agent for every Artin algebra**, including finiteness of all occurring brick labels; [Ringel claim 1](../ringel-brick-chain-filtrations/CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) and [full Artin-base proof](../ringel-brick-chain-filtrations/notes/2026-09-06-235604-torsion-part-finiteness-over-artin-bases.md). | The numerical bound `2^((dim_k M)^2)` and the earlier independent audit retain their field scope. Pointwise finiteness does not mean A is brick-finite. |
| Pavón: finitely many torsion parts of a fixed module | **proved/agent for every Artin algebra** by the same [Claim 1](../ringel-brick-chain-filtrations/CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels). This also gives a finite union of intervals detecting HRS derived equivalence when global dimension is at most two. | The full Artin-base proof has an authoring-agent audit only. It does not establish Asai's bicompactness conjecture or finiteness of the torsion lattice. |
| Pavón: homogeneous transfinite filtrations imply torsion-simplicity over Artinian rings | **proved/agent in full scope**, and more generally for every semiprimary ring: [Ringel claim 25](../ringel-brick-chain-filtrations/CLAIMS.md#25-torsion-simple-modules-over-semiprimary-rings). A nonzero module of arbitrary cardinality is torsion-simple exactly when all its simple subquotients are isomorphic. | This answers the question after Proposition 3.6 in [PAVON-TORSION-SIMPLE](SOURCES.md#pavon-torsion-simple); it does not bound torsion parts of arbitrary infinite modules. |
| Ringel: can a length-m module have more than m! brick-chain filtrations? | **Yes in general, proved/agent** over C, already for bricks of a fixed three-arrow Kronecker algebra; [claim 18](../ringel-brick-chain-filtrations/CLAIMS.md#18-generic-kronecker-filtration-counts-and-failure-of-the-factorial-bound). | **No for tau-tilting-finite algebras, proved/agent** over every field: [claim 23](../ringel-brick-chain-filtrations/CLAIMS.md#23-tau-tilting-finite-algebras-satisfy-a-multinomial-filtration-bound) gives the stronger bound `m!/product_i(d_i!)` for simple multiplicities d_i, including every representation-finite algebra. This resolves the locally formulated finite-type refinement. |
| Hanson–Igusa: pairwise completion for all tau-tilting finite gentle algebras, including loops and two-cycles | **proved/agent**, allocation 50, resolution 39: [Claim 28](CLAIMS.md#28-four-vertex-classification-of-gentle-pairwise-completion) gives the exact forbidden-four-vertex criterion over every field and in arbitrary rank. | [Full proof and finite inputs](notes/2026-09-11-154526-four-vertex-classification-of-gentle-completion.md); owner checking pending. |
| Hanson–Igusa: pairwise completion for the nonmonomial two-path algebras | **refuted** over every field; [Claim 24](CLAIMS.md#24-pairwise-completion-fails-for-the-commutative-diamond), [source](SOURCES.md#hanson-igusa-two-path). | The commutative diamond has a triple whose pairs all complete but which does not complete simultaneously. This differs from the older wide-rank counterexample on its radical-square-zero quotient. |
| Hanson: injectivity of the interval-heart Hall morphism over finite fields | **refuted**, with an agent proof over every finite field and QPA/group certificates over F2 and F3; [Claim 42](CLAIMS.md#42-hansons-interval-heart-hall-morphism-need-not-be-injective), [source](SOURCES.md#hanson-hall-injectivity). | The four-dimensional two-cycle algebra has a nontrivial commutator in the kernel. The source's heart-controlled-generator theorem and the earlier 0-Hall existence result remain intact. |
| Barnard–Hanson: semibrick-pair completion detected by rank of wide closure | **refuted**, with an all-field agent proof and recorded finite certificates; [claim 13](../paper-conjecture-resolutions/CLAIMS.md#13-barnard--hansons-full-rank-semibrick-pair-conjecture-is-false). | A full-rank arbitrary semibrick pair is different from the canonical bicompact pair in Asai's problem. |
| Treffinger Conjecture 3.19: incoming/outgoing semibricks determine a bounded torsion class | **proved/agent** for every Artin algebra and every length bound; the incoming semibrick alone suffices; [claim 34](../paper-conjecture-resolutions/CLAIMS.md#34-incoming-semibricks-determine-bounded-torsion-classes). | This is a theorem about the bounded lattice tors_l A; it does not resolve global brick finiteness. |
| Gorsky–Williams: equal brick sets determine maximal-green-sequence equivalence under JHP | **proved/agent for every Artin algebra**, by [Claim 3](../global-jordan-holder/CLAIMS.md#3-artin-finiteness-and-maximal-green-sequences): the premise forces tau-tilting finiteness and a simple socle occurring once in each brick. Uniseriality additionally holds over split fields; the Artin proof uses relative-simple submodule containment. | Keep separate from their order-comparison conjecture, which was refuted. |
| Uniform ambient brick finiteness for homogeneous categories Filt(B) | **False, proved/agent.** [Claim 19](../ringel-brick-chain-filtrations/CLAIMS.md#19-a-homogeneous-wide-category-can-expose-every-ambient-brick) gives a functorially finite rank-one wide category of intrinsic Loewy length two exposing every ambient brick, over an 11-dimensional algebra. | The [finite-test equivalence](../ringel-brick-chain-filtrations/CLAIMS.md#17-uniform-ambient-brick-finiteness-is-equivalent-to-a-finite-test-for-a-category) remains valid. Uniform finiteness is automatic for brick-finite ambient algebras; classifying the other positive embeddings remains open. |

## Geometric questions for brick-directed algebras

[AIMP-BRICK-SPLITTING](SOURCES.md#aimp-brick-splitting) asks two further
questions, both unresolved in this campaign:

- Must each dimension vector have at most one brick component over
  a brick-directed algebra over an algebraically closed field?
- For two bricks X,Y of the same dimension class over a brick-directed
  algebra, is there a brick Z of that class whose semistability region
  contains both of theirs? This question retains the source's
  arbitrary-field scope.

The [partial proof](notes/2026-09-10-224353-brick-components-and-maximal-semistability-regions.md)
shows that over an algebraically closed field a generic brick in a
component has a semistability region containing those of all modules
in that component. Thus component uniqueness would imply the second
assertion over that field. Different components remain the obstruction.
No full resolution is claimed; forward-citation coverage is incomplete.

[Claim 17](CLAIMS.md#17-brick-directed-quotients-of-two-consecutive-kronecker-quivers)
classifies every relation space on the quiver 1⇒2⇒3 over algebraically
closed fields: only the radical-square-zero quotient and one
nondegenerate-pairing quotient are brick-directed. Both satisfy the
two geometric assertions. The other quotients have an explicit brick
cycle; they cannot be counterexamples to the questions.

The [support and limit argument](notes/2026-09-10-231355-brick-limits-and-two-simple-supports.md)
proves the common-region question whenever the shared class uses at
most two simple types, over every field: one of the two original
bricks already supplies the larger region. It also proves uniqueness
of brick special fibres for generically isomorphic families over a
DVR whose residue algebra is brick-directed. This does not compare
different components; an explicit three-vertex example has two
separate brick orbits with incomparable regions. That example has a
brick cycle and is not a counterexample to either source question.

The [quotient and corner analysis](notes/2026-09-10-232240-quotients-and-corners-in-brick-geometry.md)
proves that both geometric assertions descend to vertex-deletion
quotients and are invariant under ideals annihilating every brick.
Arbitrary quotient descent of the assertions is false without using
brick-directedness, and intermediate extension can send equal corner
dimension vectors to different ambient vectors. These restrictions
prevent importing the minimal-quotient and corner reductions from
the finiteness questions. No general comparison of components follows.

[Claim 18](CLAIMS.md#18-brick-directed-geometry-in-radical-square-zero-and-under-socle-reductions)
proves both questions for brick-directed radical-square-zero algebras
over algebraically closed fields. Bricks involving at least three
simple types are finite in number and uniquely determined by their
dimension vectors; the infinite families are supported on Kronecker
pairs. The region theorem also holds for elementary radical-square-zero
algebras over every field, and for any pair of radical-square-annihilated
bricks over an elementary brick-directed algebra. Quotienting by the
socles of projective-injective summands is another valid reduction for
both questions within the brick-directed setting. These are class
closures and reductions, not full resolutions of the source questions.

[Claim 19](CLAIMS.md#19-brick-components-on-a-directed-tail) proves both
geometric assertions over algebraically closed fields for arbitrary
admissible relations on m parallel arrows followed by a directed
tail, without needing brick-directedness. The proof puts all bricks
in a fixed dimension involving the initial vertex in one irreducible
open set. A seven-dimensional brick-directed example in this class
has faithful rigid bricks of dimensions (n,n+1,1), for every n>=1,
and Loewy length three. It is unchanged by the reductions of Claim 18,
so those reductions do not exhaust the positive cases. Its separate
Kronecker family is nonrigid; ordinary rigid-brick finiteness is unaffected.

## Scope and evidence guards

- Second brick BT asks for infinitely many bricks in **one** dimension.
  The literal requirement of infinitely many such dimensions is false
  already for the two-arrow Kronecker algebra; [MP-SURVEY](SOURCES.md#mp-survey)
  explains this distinction.
- The geometric fixed-dimension conjectures assume algebraic closure. Over
  a finite field every ordinary dimension supports finitely many modules.
  Over any field a missing integral g-vector gives Enomoto's infinite
  semibrick with common stability weight and common endolength. Over infinite
  fields the ordinary composition multiplicities can also be fixed.
  [brick-semibrick-bicompact:22](../brick-semibrick-bicompact/CLAIMS.md#22-stable-families-at-fixed-endolength)
- Generic bricks are infinite-dimensional and endofinite. Arbitrarily
  large indecomposables, or endomorphism rings with residue field k and
  nonzero radical, do not establish their existence.
- Open orbit does not imply Ext^1-rigidity; rigidity and tau-rigidity
  are also distinct.
- Activity status and mathematical status are separate: a parked proof
  campaign can have many valid partial results while its target is open.
