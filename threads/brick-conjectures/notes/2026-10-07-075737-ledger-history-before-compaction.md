# Ledger history before the 2026-10-07 compaction

Date: 2026-10-07T07:57:37+09:00
Agent: claude (refactor helper)
Type: historical handoff; no new mathematical evidence

This note preserves the former `LEDGER.md` (1,399 lines) of this thread,
removed when the ledger was compacted at the owner's request. The text
below is verbatim except that headings are demoted two levels and relative
links are rewritten for this directory. It is not current authorization or
current state. Read [LEDGER.md](../LEDGER.md) and [CLAIMS.md](../CLAIMS.md)
for the present.

Claim numbers below are the catalog numbers before 2026-10-07. The
[catalog curation note](2026-10-07-075737-claim-catalog-curation.md) maps
them to current numbers; the finite-size, rigid-brick, generic-brick and
stable-family claims moved to
[brick-semibrick-bicompact](../../brick-semibrick-bicompact/CLAIMS.md).

## Former LEDGER.md (verbatim)

### Thread: conjectures around bricks

Status: active; resumed by the owner September 28
Active mode: full-resolution proof-or-counterexample campaign
Last updated: 2026-10-04T20:11:02+09:00 by Codex (brick no-gap pause cleanup)
Claim catalog: [CLAIMS.md](../CLAIMS.md)
Conjecture and status map: [STATUS.md](../STATUS.md)
Mousavand source inventory: [conjectures and open problems](../MOUSAVAND-QUESTIONS.md)
Source guide: [SOURCES.md](../SOURCES.md)
Active state: [broader brick campaign](../CAMPAIGN.md); [shared union record](../../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md)
Enomoto question-list crosswalk: [Enomoto questions](../../enomoto-questions/LEDGER.md)

#### Paper attribution — 1 October 2026

Mousavand–Paquette’s E-infinite theorem remains the restricted literature result already recorded in Claim 53. Nasr-Isfahani’s current v3 leaves the general semibrick conjecture open; the v1 claimed resolution must not be reimported.

Statement and version comparisons: [bricks](../../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#bricks). Proofs were not audited in this update.

#### Current owner direction

On October 4 the owner **paused the brick-dimension no-gap campaign** to use tokens elsewhere. The goal is paused and its discovery work stopped. The [pause handoff](2026-10-04-201102-brick-no-gap-paused-handoff.md) preserves the latest constructing-agent memos, the thirteen local attachment candidates, exact incomplete-computation boundaries, and resumption pointers. The full no-gap question remains open; no convincing complete proof route is currently available. This pause concerns the no-gap allocation and does not change other brick allocations.

On October 4 the owner separately authorized a full-resolution campaign on
Mousavand's no-gap question for brick dimensions of basic connected
representation-finite algebras over algebraically closed fields. The
[campaign mandate](../BRICK-NO-GAP-CAMPAIGN.md) records the proof-or-counterexample goal and evidence boundaries. The owner
later explicitly allowed any useful field assumptions, including ℂ, fixed
characteristic and finite fields; results must state their exact field and
brick convention.
This session's target is no-gap; the earlier finite-size allocation below
is not thereby resolved or cancelled.

The no-gap target remains open. Claims [62](../CLAIMS.md#62-restricted-classes-of-bricks-admit-brick-simple-cuts)
and [63](../CLAIMS.md#63-a-local-hom-and-ext-inequality-gives-a-brick-simple-cut)
give brick-accessibility theorems for all simple-top or simple-socle bricks,
as well as all algebras with at most two simple modules and the
Loewy-length-two case, and a local Hom/Ext criterion. The
[maximal-rank refinement](2026-10-04-194450-homological-selection-bounds-for-faithful-bricks.md)
now characterizes generic brick cuts by the pushout or pullback map into
self-Ext. Its conditional rigidity mechanism does not establish general
faithful-brick rigidity.
[Claim 66](../CLAIMS.md#66-faithful-finite-type-brick-quotients-have-cartan-entries-at-most-three)
bounds all Cartan entries of any faithful-brick quotient by three,
and by two when its radical cube is zero.
In a [quotient-minimal gap example](2026-10-04-165628-two-simple-bricks-and-minimal-gap-quotients.md),
all bricks above the gap would be faithful and there would be at least
three simple modules. These restrictions do not yet yield a smaller brick.
The [presentation and faithfulness reductions](2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md)
also force Hom(DA,A)=0 in a quotient-minimal gap example and impose
weighted and quadratic restrictions on every brick above its gap.
[Claim 69](../CLAIMS.md#69-a-finite-type-brick-can-have-no-brick-simple-cut)
now refutes universal brick accessibility even for faithful rigid bricks
over representation-finite radical-cube-zero algebras. Its seven-dimensional
brick has every local cut margin zero and no six-dimensional brick simple
cut, but a different faithful six-dimensional brick exists. That smaller
brick deforms to a nonbrick simple quotient of the original brick. Both
universal weighted positivity and preservation of brickness under faithful
indecomposable simple cuts are therefore false; dimension no-gap remains open.
[Claim 67](../CLAIMS.md#67-finite-ray-category-models-reduce-brick-no-gap-across-characteristics)
reduces the full algebraically closed question to any one characteristic,
and gives finitely many possible faithful-brick quotient models for each
fixed number of simples. It does not bound that number in a counterexample.
[Claim 68](../CLAIMS.md#68-preprojective-quotients-of-types-a-and-d-have-no-gaps)
excludes all quotients of type Aₙ and Dₙ preprojective algebras over every
field, and type E₆ over the algebraic closure of F₅. Each faithful-brick
quotient has a hereditary quotient on the same support. This preserves
annihilator relations, which root heights for Π itself do not alone control.
The covering argument still lacks control of extra endomorphisms after
pushdown. The [radical-cube grading reduction](2026-10-04-183641-radical-cube-grading-and-schurian-obstruction.md)
gives a Schurian degree cover, but even a Schurian finite-type algebra with
a faithful brick need not be representation-directed. The same note gives
an explicit all-field counterexample. [Minimal faithful subfactors](2026-10-04-183334-minimal-faithful-subfactors-over-distributive-algebras.md)
have multiplicity-free top and socle, without a proved brick condition.
[Claim 64](../CLAIMS.md#64-faithful-finite-type-bricks-can-have-infinite-projective-dimension)
shows that faithful finite-type bricks need not have projective dimension
at most one or be τ-rigid, so that proposed shortcut is unavailable.
[Claim 65](../CLAIMS.md#65-split-finite-type-field-transport-preserves-brick-dimensions-but-not-cuts)
identifies finite-field and algebraic-closure brick spectra in split finite
type, while recording that actual brick cuts need not descend.
[Claim 70](../CLAIMS.md#70-graded-companions-preserve-brick-spectra-and-degeneration-orders)
uses the internal structure papers to transfer all brick vectors and the
complete degeneration order to one graded standard companion. The
[deformation criteria](2026-10-04-192317-deforming-simple-cuts-into-bricks.md)
show that a direct sum of two Hom-orthogonal bricks is a degeneration of
a brick exactly when a cross-extension is nonzero. The existing example
realizes this by shifting a summand in the grading cover before extending.
Selecting such a cut remains open. Positive algebra deformation preserves
endomorphism dimensions; a cleaving contradiction would require extracting
primitive-projective ray configurations from failure of replacement.
Neither internal paper supplies that extraction.
These agent arguments are not independently audited or owner-checked.

On October 4 the owner requested the missing Mousavand-related conjectures
and open problems, including sources beyond Brick Lodge, be added to this
thread. The [inventory](../MOUSAVAND-QUESTIONS.md) records their statements,
sources, and existing answers. This expands the recorded question map;
that inventory update did not itself change the finite-size allocation below.

The owner resumed the campaign on September 28 and then redirected it to
conjectures logically connected to brick Brauer--Thrall, with proofs and
certified counterexamples both authorized. The rigid-brick route is set
aside as the primary target. The [current mandate](../NONSTABLE-CAMPAIGN.md#september-28-pivot-to-the-brick-bt-implication-network)
retains the existing target pool and arbitrary-characteristic scope.
The lead's first allocation after this pivot is finite-size semibrick
uniqueness: if the n ordinary simples form the unique n-element
semibrick, must A be brick-finite? Second brick BT implies Enomoto's
infinite-semibrick conjecture, which implies this criterion.
The current tests control brick sizes, extension fibres and bounded-rank
maps. No general Hom-perpendicular descent preserving the hypothesis
has been proved.
Existing quotient and corner reductions are in
[brick-conjectures:17](../CLAIMS.md#17-finite-size-semibrick-uniqueness-descends-to-quotients-and-corners). All full targets remain open.
Independent audits of older agent inputs remain deferred.

#### Finite-size campaign checkpoint

The [quotient-size bound](2026-09-28-222528-brick-finite-quotients-bound-brick-dimensions-and-action-ranks.md)
in [Claim 54](../CLAIMS.md#54-brick-finite-quotients-control-brick-dimensions-and-action-ranks)
shows that a brick M satisfies dim M<=c dim(IM) whenever A/I is
brick-finite and IM is nonzero. In a minimal counterexample, every vertex
dimension and every nonzero algebra-action rank of a faithful brick are
at least a fixed positive fraction of dim M. Infinitely many bricks with
one bounded vertex would give an infinite fixed-dimensional semibrick.
The uniform constant uses [Claim 27](../CLAIMS.md#27-brick-finiteness-in-families-and-uniform-bounds)
and is not numerically explicit.

[Claim 58](../CLAIMS.md#58-corner-endomorphisms-control-deleted-top-and-socle-multiplicities)
adds a quantitative corner comparison: endomorphism dimensions differ
by at most a term controlled by the deleted top and socle multiplicities.
If the corner is representation-finite, a product of local algebras,
or brick-finite with radical square zero, those multiplicities bound
the whole brick. The [radical-square-zero estimate](2026-09-29-073425-quadratic-endomorphism-bounds-for-radical-square-zero.md)
uses the finite Dynkin pieces of the separated quiver and applies to
all modules, including over representation-infinite corners. Under
uniqueness, an unbounded family must therefore grow linearly at the
deleted top or socle as well. Proportional growth remains possible.
The [wide-generator consequence](2026-09-29-040737-simple-top-and-socle-detect-wide-finite-generation.md)
now gives finite intrinsic generators, with explicit dimension bounds,
for semibricks whose deleted top and socle vanish over such a corner.
This is proved/agent, without independent audit or computation.
The [reduction theorem](2026-09-29-045150-central-and-socle-reductions-for-endomorphism-bounds.md)
now preserves and reflects that quadratic estimate under central
nilpotent quotients and projective-injective socle quotients, with
explicit constants. It extends the usable corner classes to algebras
reducing to the classes above by these operations. The estimate for
an arbitrary brick-finite corner remains unproved.

The [extension-fibre proof](2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md)
forces `dim Ext^1(B/N,N)=dim End(B/N)+dim End(N)-1` at every proper
nonzero radical or socle cut under the finite-size hypothesis. Isotypic
cuts give divisibility tests. The [arbitrary-cut extension](2026-09-29-071927-arbitrary-extension-cuts-and-moving-submodules.md)
now identifies the extension excess with the dimension of the
fixed-endpoint submodule locus inside the brick. At a general cut
the excess lies between zero and dim Hom(N,B/N); exceeding that
upper bound constructs an infinite semibrick. Moving submodules
explain why positivity alone does not suffice away from canonical
cuts. All endpoint sizes may still grow together, so these tests
do not bound the bricks. The proof is not independently audited.

The [bounded-rank transfer](2026-09-28-230535-bounded-rank-maps-and-semibricks-modulo-a-finite-module.md)
in [Claim 55](../CLAIMS.md#55-bounded-rank-maps-give-semibricks-modulo-a-finite-module)
shows that infinitely many ordinary bricks orthogonal modulo maps
through a fixed finite module force an infinite ordinary semibrick.
Under uniqueness, finite quotient profiles bound the cardinality of
such a family. Constructing the required ordinary bricks remains open;
division stable endomorphism rings alone do not suffice. The unbudgeted
goal remains active. These proof checkpoints are proved/agent and have
not been independently audited.

The authorized all-wide proof attempt now has a finite-family reduction:
[Four-target Claim 146](../../brick-semibrick-bicompact/CLAIMS.md#146-e-finiteness-bounds-wide-projective-generators-and-makes-their-collection-finite)
bounds the basic projective generators of wide categories with ambient
projective dimension at most one, and gives the dual injective result.
In a smallest all-wide counterexample, one finite exceptional set now
works for all these reductions simultaneously. The remaining proper
wide categories lie beyond both dimension-one conditions. The
[proof](../../brick-semibrick-bicompact/notes/2026-09-28-235628-e-finiteness-bounds-wide-projective-generators.md)
does not establish their finiteness.

[Four-target Claim 147](../../brick-semibrick-bicompact/CLAIMS.md#147-all-wide-approximation-gives-bounded-stable-witnesses-for-every-large-brick)
now extracts a stable submodule R and quotient Q of dimension at most
dim A from every sufficiently large brick under the all-wide hypothesis,
with Ext^1(R,B) and Ext^1(B,Q) nonzero. This uses rigidity of the
intrinsic generators and does not assume rigidity of B. The witness
set is finite; an infinite source family would share one pair R,Q.
The resulting Hom-perpendicular intersection need not be wide, so
descent or a source bound still requires proof. The
[argument](../../brick-semibrick-bicompact/notes/2026-09-29-002322-bounded-stable-witnesses-from-intrinsic-wide-generators.md)
is proved/agent, not independently audited. No full target is resolved.

The [faithful two-witness test](../../brick-semibrick-bicompact/notes/2026-09-29-004603-two-sided-stable-witnesses-do-not-give-wide-descent.md)
strengthens Four-target Claim 89: even with both minimum stable
witnesses, both nonzero Ext groups and the global all-wide property,
the intersection can fail to be wide and can wide-generate mod A.
The existing faithful brick realizes this over a brick-finite algebra.
A successful reduction must therefore use the unbounded infinite
family, which that example does not supply. The new argument is
proved/agent, with exact QPA checks over Q, F_2 and F_3 and no
independent proof audit.

The [bounded-generation argument](2026-09-29-011953-bounded-generation-and-growth-in-brick-chains.md)
in [Claim 56](../CLAIMS.md#56-bounded-generation-controls-brick-chains-and-proper-brick-quotients)
now controls monobrick chains: under the all-wide hypothesis, bounded
successive cokernels force bounded total growth relative to the first
member. The dual holds for epibrick chains. Large bricks also require
large proper brick quotients and submodules. Under finite-size
uniqueness alone, an infinite bounded-step chain instead produces a
finite semibrick with a non-functorially-finite torsion or torsionfree
class. Excluding that semibrick, or producing the required bounded-step
ordinary brick chains under the all-wide hypothesis, remains open.
The proof is proved/agent and has not been independently audited.

The [open-locus theorem](2026-09-29-013801-open-wide-loci-and-bounded-semibrick-extraction.md)
in [Claim 57](../CLAIMS.md#57-open-wide-loci-characterize-brick-discreteness-and-failure-produces-bounded-semibricks)
now shows that failure of open membership for Filt(S) in dimension d
produces an infinite semibrick of bricks of dimension at most d,
preserving any prescribed finite semibrick containing S.
Brick-discreteness is equivalent to open membership in every dimension
for all wide subcategories, and likewise for all torsion or torsionfree
classes. Thus uniqueness forces all these loci to be open. The
complete model of any finite-semibrick category then has no infinite
continuous PI quotient. An arbitrary model can still be infinite and
non-PI, and open membership does not give the missing approximations.
This is proved/agent without independent audit; the full goal is open.

The [finite reflection theorem](../../brick-semibrick-bicompact/notes/2026-09-29-022547-finite-wide-reflections-without-projective-dimension-bounds.md)
strengthens [Four-target Claim 136](../../brick-semibrick-bicompact/CLAIMS.md#136-projective-generators-of-canonical-wide-subcategories-reduce-rank).
A finite intrinsic wide generator gives a finite Hom--Ext reflector,
with a linear dimension bound, without a projective-dimension bound.
Its failure of exactness is measured by the image of the connecting
map from Ext^1 into Ext^2. If the perpendicular is wide, rank drops
by the number of removed simples and canonical torsion-pair transport
applies, even for an infinite-projective-dimension generator.
The [faithful obstruction](../../brick-semibrick-bicompact/notes/2026-09-29-030151-faithful-wide-generators-can-have-nonabelian-perpendiculars.md)
shows that the perpendicular can fail to be abelian even for a faithful
rigid generator over a brick-finite algebra. Its inherited exact
Grothendieck group can still map onto the whole ambient group, so a
finite exact projective generator does not give the required rank drop.
The all-field proof has QPA checks over Q, F_2 and F_3.
A [maximal-semibrick completion](../../brick-semibrick-bicompact/notes/2026-09-29-043006-maximal-semibricks-can-have-nonabelian-perpendiculars.md)
now rules out repairing that reduction by maximality: in characteristics
zero, two and three a maximal rigid three-element semibrick still has
a nonabelian perpendicular, with ambient Grothendieck-group image of
rank four instead of the wide-reduction rank three. Maximality has
an exact finite certificate; no census of bricks is assumed.
Universal extensions of one orthogonal
brick by a fixed finite wide block always terminate, so they do not
provide the missing infinite monobrick chain under the all-wide
hypothesis. This is proved/agent without independent audit. The
general finite-generator and wide-descent steps remain open.

[Claim 59](../CLAIMS.md#59-maximal-semibricks-reduce-the-finite-generator-step-to-wide-intervals)
reduces the generator step under uniqueness to finite maximal
semibricks: finite generation of each of their wide categories is
equivalent to the all-wide approximation condition. Maximality gives
a wide torsion interval and a canonical three-factor filtration of
every module. Its bounded middle factor can fail to be either ambient
adjoint even for the quiver 1 -> 2, so that filtration supplies no
approximation bound. The [new test](2026-09-29-040737-simple-top-and-socle-detect-wide-finite-generation.md)
shows that failure of finite generation produces unbounded modules
with fixed simple intrinsic top and socle and linearly bounded
endomorphism dimension. They have one-dimensional total Hom from
and to the semibrick, but need not be bricks. In a minimal
counterexample with such a category, its maximal semibrick contains
no ordinary simple, by the existing corner theorem. Bounding these
modules under uniqueness remains open, as does the separate all-wide
implication. This is proved/agent without independent audit.

[Claim 60](../CLAIMS.md#60-maximal-semibricks-admit-finite-stability-and-obstruction-certificates)
gives a finite numerical test for a maximal semibrick's left and
right finiteness: its members must be stable for one weight.
Maximality identifies the whole numerical torsion interval, so
Asai's compactness theorem applies without E-finiteness. There is
an explicit bound on an integral weight, or a short signed relation
among the dimension vectors of the semibrick and its proper brick
submodules certifying failure. Under uniqueness, excluding all such
certificates is equivalent to the all-wide approximation condition.
The [proof](2026-09-29-052403-stability-certificates-for-maximal-semibricks.md)
gives an equivalent test. The
[rank-two consequence](2026-09-29-053153-rank-two-uniqueness-forces-stability-and-wide-approximation.md)
now excludes failure in rank at most two: a nonsimple brick failing
its natural stability test would supply a forbidden pair of
Hom-orthogonal nonsimple bricks. Thus uniqueness implies all-wide
approximation in those ranks. The
[relative instability argument](2026-09-29-055805-relative-instability-and-large-semibricks.md)
extends this to an (n-1)-element semibrick whenever one
(n-2)-element subset is both left and right finite. Instability
then supplies an extra orthogonal brick while preserving that
subset. A failing pair in rank three must consist of two
nonsimple bricks whose singletons both fail two-sided finiteness.
Smaller maximal semibricks and simultaneous failure remain open,
as does the separate implication to brick-finiteness. These are
proved/agent without independent audit; the exact goal is active
and unresolved.

[Claim 61](../CLAIMS.md#61-left-finite-semibricks-have-hom-perpendicular-models-in-smaller-algebras)
now models the common Hom-perpendicular of an r-element left
finite semibrick by a torsion class over a finite algebra with
n-r simples. The [construction](2026-09-29-062036-hom-perpendiculars-as-torsion-classes-in-smaller-algebras.md)
preserves every Hom space and gives linear dimension bounds in
both directions. A finite socle test decides maximality and
constructs a maximal completion. Under uniqueness, a nonsimple
member forces every semibrick in the reduced torsion class to
have fewer than n-r elements. If the starting semibrick is also
right finite, the common perpendicular and the reduced torsion
class are now functorially finite, with an
[explicit finite generator](2026-09-29-064428-finite-generators-for-semibrick-perpendicular-models.md)
for the latter. This does not give uniqueness for the whole
smaller algebra or an exact wide reduction. In the resulting
two-simple case with no semibrick pair,
[every brick is stable and left finite](2026-09-29-065540-two-simple-torsion-classes-without-semibrick-pairs.md).
The torsion classes contained in that reduced class form a
chain whose compact members are functorially finite. Excluding
an infinite such chain, and hence proving brick finiteness of
the reduced class, remains open. These results are
proved/agent without independent audit or computation.

#### Preserved rigid-brick checkpoint

[Four-target Claim 126](../../brick-semibrick-bicompact/CLAIMS.md#126-brick-quotients-of-one-copy-detect-tau-rigidity)
now gives stable minimum quotients detecting failure of tau-rigidity.
For ordinarily rigid modules these witnesses are annihilated by the
right socle of A and have dimension bounded independently of the source.
Under cofinite rigidity one finite set therefore detects every failure.
The [proof](../../brick-semibrick-bicompact/notes/2026-09-28-182124-bounded-stable-quotients-detect-failure-of-tau-rigidity.md)
is proved/agent, not independently audited. Finiteness of the source
bricks sharing a fixed witness is still unproved; all full targets remain open.

[Four-target Claim 127](../../brick-semibrick-bicompact/CLAIMS.md#127-universal-quotient-extensions-give-exact-covering-module-tests-and-size-bounds)
adds a faithful stable rigid-source obstruction: extension by its minimum
stable witness removes that witness's Ext but creates a self-extension.
The all-field proof and Q/F_2/F_3 checks are recorded in the
[new example](../../brick-semibrick-bicompact/notes/2026-09-28-191702-faithful-stable-bricks-do-not-repair-universal-extension.md).
Its algebra is E-infinite, so this excludes a local shortcut without
deciding the step under E-finiteness and cofinite rigidity.

#### Audited September 28 literature update

[Mousavand--Paquette, arXiv:2609.31417v1](2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)
passes the main proof audit. [Claim 53](../CLAIMS.md#53-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family)
identifies E-infinitude with existence of an infinite stable brick family
of one dimension vector, in arbitrary characteristic and without tameness.
E-finite is equivalent to stably-discrete; Demonet and stable second brick
BT are therefore equivalent. Both remain open for arbitrary brick-infinite
algebras. [Claim 52](../CLAIMS.md#52-minimum-images-of-maps-to-the-auslander--reiten-translate-are-stable-bricks)
records the reusable minimum-image stability construction.

The theorem removes the E-tameness restriction from the generic-grain
family consequence in Four-target Claim 139 and the rank-three ordinary
rigidity consequence in Four-target Claim 137. These combinations retain
their agent-proof dependencies, without an independent audit of the older
arguments. All eight unrestricted non-stable targets remain open. The
source audit itself did not resume the campaigns; the later owner instruction above does.

#### Earlier campaign checkpoints

On September 24 the owner paused the campaign and requested cleanup.
All eight full targets remained unresolved at that pause, which is now
superseded by the September 28 owner resumption. The last pre-pause checkpoint was `59365ed03`,
at proved/agent status. The
[campaign handoff](../NONSTABLE-CAMPAIGN.md#september-24-pause-and-handoff-historical)
records the stopping point and remaining proof gaps. Earlier activity
statements below describe checkpoints before this pause.

[Four-target Claim 139](../../brick-semibrick-bicompact/CLAIMS.md#139-generic-grains-characterize-failure-of-e-finiteness)
now proves that a generic cogen-rigid pure-injective module supplies an
integral missing g-vector and an infinite semibrick, in arbitrary
characteristic and without a commutative endomorphism-ring assumption.
Its [pp-subgroup extension](../../brick-semibrick-bicompact/notes/2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
shows that an infinite grain with no dense pp-subgroup chain suffices;
thus all infinite grains in a residual E-finite example must have dense
pp chains, and none can be Sigma-pure-injective.
The [audited E-infinite theorem](2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)
now gives infinitely many stable bricks of one fixed dimension from this
bridge without tameness or commutativity. The older tame-Euler-class
result retains its quantitative bound. The [free-division-ring construction](../../brick-semibrick-bicompact/notes/2026-09-24-053738-free-division-rings-produce-generic-grains.md)
now produces a generic grain from every nonrigid integral class, with
endolength at most dim_k nu P_-. This removes E-tameness from the
converse: generic-grain existence is equivalent to failure of E-finiteness
for every A in scope. The grain's endomorphism socle is a generic brick.
Every integral F_gamma also has an endofinite cogen-rigid realization.
Forcing a missing integral class from brick infinitude remains open.
The [scalar-model refinement](../../brick-semibrick-bicompact/notes/2026-09-24-064742-scalar-models-for-extracted-generic-bricks.md)
retains the original free division ring on a subquotient consisting of
copies of the extracted generic brick, with no increase in scalar rank.
That model can be chosen a brick over A tensor_k D^op. This supplies
rational matrices for a specialization test; preservation of brick
structure at finite matrix evaluations is still unproved.
The [scalar-action extension](../../brick-semibrick-bicompact/notes/2026-09-24-060939-centrally-finite-scalar-actions-force-brick-families.md)
gives a bounded brick family if a cogen-rigid N has rank d over a centrally
finite scalar division ring of degree s and is not in Add of a finite
module. Its dimension bound is d s, or d for a commutative field. The
existence of this extra scalar realization remains unproved in general.
The [Euler-functional proof](../../brick-semibrick-bicompact/notes/2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
makes endofinite extraction the remaining step for this route; geometric
specialization is unnecessary for these two conclusions. Ringel's wild
hereditary preprojective boundary has no generic points, so extraction
must use the residual hypotheses or select a different boundary. No full
target is resolved.

[The ordinary-rigidity test](../../brick-semibrick-bicompact/notes/2026-09-24-023802-ordinary-rigidity-and-generic-grain-detection.md)
adds a sufficient condition to Four-target Claim 139: a generic N with
vanishing self-Ext and injective dimension at most one over A/ann N
yields an infinite semibrick and a missing integral weight. Ordinary
rigidity alone fails even for a generic brick with commutative endomorphism
field, as shown by a 15-dimensional example in every characteristic.
Constructing the required module and dimension bound from cofinite
rigidity of finite bricks remains open; this is a method boundary,
not a resolution or a counterexample to a campaign conjecture.

[Four-target Claim 140](../../brick-semibrick-bicompact/CLAIMS.md#140-e-finiteness-makes-sigma-pure-injective-cosilting-modules-finite-up-to-equivalence)
now gives the cotilting consequence: over an E-finite algebra, every
Sigma-pure-injective cosilting module has a finite-dimensional equivalent
and every locally noetherian 1-cotilting heart is a module category over
a finite-dimensional algebra. Infinite targets of minimal cotilting
epimorphisms must fail left noetherianity. The unresolved requirement is
to produce a nonclassical cosilting module with the stated chain condition.
The [countability criterion](../../brick-semibrick-bicompact/notes/2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)
makes countably generated pure-injective inputs sufficient. All infinite
grains under E-finiteness must have uncountable k-dimension. Ordinary
completion has not been shown to preserve the required dimension or
chain condition, so the construction step remains open. The
[Reiten--Ringel obstruction](../../brick-semibrick-bicompact/notes/2026-09-24-041754-locally-maximal-boundaries-fail-the-reiten-ringel-condition.md)
excludes this chain condition for the full cosilting module at a proper
locally maximal boundary. The
[multiplicity bound](../../brick-semibrick-bicompact/notes/2026-09-24-043536-large-simples-force-large-cosilting-covers.md)
also excludes a countably generated C_0 there. Individual grains remain
possible countable inputs; C_0 would need a direct chain-condition
proof, and a full cosilting construction would need another torsion pair.

[Four-target Claim 141](../../brick-semibrick-bicompact/CLAIMS.md#141-e-finiteness-makes-every-universal-localization-finite-and-finitely-determined)
now requires only E-finiteness: every universal localization has a
finite-dimensional target, Morita equivalent to an E-finite Jasso
reduction, and at most n original maps determine it.
[Four-target Claim 145](../../brick-semibrick-bicompact/CLAIMS.md#145-e-finiteness-gives-presilting-generators-and-finite-height-for-two-term-thick-subcategories)
supplies presilting generators for all two-term thick subcategories and
bounds their chain length. This excludes universal-localization models
for a large wide category with zero finite part already under E-finiteness.
It does not cover general Tor_1-vanishing epimorphisms or maps of
infinitely generated projectives. Finiteness of the total collection of
bricks or thick subcategories remains unproved. This is proved/agent;
none of the eight full targets is settled.

The [simple-Artinian reformulation](../../brick-semibrick-bicompact/notes/2026-09-24-030655-generic-bricks-and-simple-artinian-epimorphisms.md)
connects this gap to generic bricks: they correspond to infinite simple
Artinian epimorphism targets, with self-Ext vanishing equivalent to
Tor_1 vanishing. Under the all-wide hypothesis any such map would be
outside universal localization. The source audit gives no way to
exclude that case or to extract the required generic brick. This is
a reformulation and a method boundary; all full targets remain open.

[Four-target Claim 142](../../brick-semibrick-bicompact/CLAIMS.md#142-critical-multiplicities-and-finiteness-of-cosilting-covers)
strengthens finite detection to directly finite approximation rings.
Under the all-wide hypothesis, excluding a proper summand isomorphic
to the minimal approximation C_0 already forces finite-dimensionality
and functorial finiteness. An infinite large simple S instead forces
C_0 isomorphic to C_0 direct-sum N_S, where N_S is its nonzero critical
envelope. This absorption occurs at the locally maximal boundary,
independently of the conjectural hypothesis. The topology bound does
not exclude it. This is proved/agent; all eight full targets remain open.

[The bicompact-heart extension](../../brick-semibrick-bicompact/notes/2026-09-24-014612-finite-decompositions-of-bicompact-heart-injectives.md)
in Four-target Claim 9 gives a finite basic injective cogenerator E
with semilocal endomorphism ring; injective hulls of small heart objects
belong to add E. In the cotilting case E is finendo, and the
[double-centralizer proof](../../brick-semibrick-bicompact/notes/2026-09-24-033450-double-centralizers-in-bicompact-cotilting-hearts.md)
now shows it is faithfully balanced. Hom and Ext^1 from finite modules
are finitely generated over End_A(E). Cotilting over this endomorphism
ring would force E finite, but has not been established. Finite
presentation and transfer to the canonical cover remain open; the
condition on End(C_0) cannot simply be replaced by one on End(E).

[Four-target Claim 144](../../brick-semibrick-bicompact/CLAIMS.md#144-bicompact-cosilting-boundaries-are-constructible-and-contain-no-generic-grains)
now rules out generic grains on every bicompact cosilting boundary.
Its proof makes every rational weak separator rigid and forces a
minimum-rank Asai counterexample to have no nonzero real weak separator.
The boundary has a finite coherent Hom/Ext description. Failure of
functorial finiteness would give a nonzero constructible category
without finite-dimensional or endofinite objects; excluding such a
category under cogen-rigidity remains open. This is proved/agent,
and none of the eight full targets is resolved.

[Four-target Claim 143](../../brick-semibrick-bicompact/CLAIMS.md#143-all-wide-approximation-gives-finite-cosilting-topology-and-a-decomposition-obstruction)
shows that the all-wide hypothesis bounds closed cogen-rigid sets to
at most n topological indistinguishability classes. An infinite grain
must yield either indistinguishable distinct grains or a closed grain
with a superdecomposable product summand. Excluding these two phenomena
proves the all-wide implication, but the conjectural hypothesis has
not yet excluded them. This is a proved/agent restriction and a
conditional positive result; the unrestricted targets remain open.

On September 23 the owner paused this campaign to discuss excessive
concentration on Asai, then resumed it with a positive-proof objective.
Seek a full positive proof of one eligible node; an unexpectedly discovered
certified counterexample may be retained, but deliberate counterexample
hunting is no longer the direction. The goal is active and unresolved.
The first renewed proof allocation is the all-wide approximation question;
the recent single-algebra Asai construction is set aside.

[Claim 50](../CLAIMS.md#50-cofinite-ordinary-rigidity-forces-brick-finiteness-in-rank-two)
now proves ordinary rigid-brick finiteness for algebras with at most two
simple classes, in arbitrary characteristic. With two simples and r
nonrigid bricks, there are at most 2r+4 bricks in total. The
[proof](2026-09-23-161823-cofinite-ordinary-rigidity-in-rank-two.md)
uses the rank-two mutation graph directly and needs no minimality or
faithfulness assumption. This is proved/agent. In higher rank a brick
need not determine the whole torsion class, so the injective counting
step is unavailable; all eight full nodes remain unresolved.

The [higher-rank audit](2026-09-23-165125-rigid-mutations-and-uniform-rank-two-links.md)
gives at most 2r+6 completions of every support tau-rigid pair with
n-2 summands, for an n-simple algebra with r nonrigid bricks.
Rigid mutations have coefficients zero or one under brick-discreteness.
Dimensions decrease along consecutive singleton-positive downward
mutations, but other positive labels can grow. Even a hereditary
three-vertex fork increases every positive weighted sum of their
dimensions. Uniform local finiteness is established; the number of
local reductions and vertices with several labels is not bounded.

The [affine obstruction](2026-09-23-174437-affine-mutation-graphs-with-rigid-labels-and-finite-links.md)
shows that finite rank-two links and rigid canonical labels cannot supply
that global bound: a 15-dimensional algebra has an infinite mutation graph,
six completions at every rank-two link, and ordinary rigidity of every
canonical label. Its infinitely many nonrigid bricks lie outside those
labels. A positive proof must therefore use cofinite rigidity beyond the
functorially finite boundaries. This refutes only the proposed shortcut,
not a campaign conjecture.

[Claim 51](../CLAIMS.md#51-rigid-semibrick-pairs-have-finite-extension-categories-under-brick-discreteness)
now moves beyond canonical labels. In any brick-discrete algebra, two
Hom-orthogonal rigid bricks generate a finite Nakayama extension category
with at most four bricks. More generally, a finite semibrick has a finite
algebra model whenever each strongly connected Ext block is serial.
The [proof](2026-09-23-181704-rigid-semibrick-pairs-have-finite-extension-categories.md)
uses openness of the full-period brick to exclude unbounded uniserial
cycles. These are agent proofs in arbitrary characteristic. Branching
blocks and a global bound on these finite categories remain unresolved.

[Four-target Claim 137](../../brick-semibrick-bicompact/CLAIMS.md#137-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions)
now proves Demonet's conjecture whenever mutation walls with at least
three middle summands span only finitely many hyperplanes. This includes
pairwise g-convex algebras and allows infinitely many exceptional walls
in those directions. Enomoto and the all-wide implication follow too.
Claim 139 now also gives a generic grain and a generic brick without
E-tameness. By Claim 53, brick infinitude under the wall hypothesis now
also gives infinitely many stable nonrigid bricks of one fixed dimension,
without E-tameness. Cofinite ordinary rigidity implies E-finiteness and,
in rank at most three, supplies the finite-hyperplane condition. Thus it
forces brick finiteness throughout rank at most three. These are agent proofs
in arbitrary characteristic. The unrestricted rigidity conjecture
and higher-rank control of nonconvex directions remain open.

[Four-target Claim 138](../../brick-semibrick-bicompact/CLAIMS.md#138-two-sided-brick-approximations-recover-the-intrinsic-local-algebra)
now identifies the Hom space between both finite canonical approximation
modules of a brick with the dual of its intrinsic local algebra. For a
rigid brick it is one-dimensional and kills both endomorphism radicals.
Even faithful approximation modules can have these nonzero annihilators.
This is a general agent-proved identity for the all-wide approach;
it supplies no global finiteness bound or full conjecture resolution.

The first renewed [proof reduction](../../brick-semibrick-bicompact/notes/2026-09-23-155035-wide-intervals-and-generation-with-an-ordinary-simple.md)
identifies wide categories containing an ordinary simple with wide categories
of a proper vertex corner. In a minimum-rank all-wide counterexample only
finitely many wide categories contain an ordinary simple. Hence almost every
brick must wide-generate mod A together with each such simple. Equivalently
each vertex-deleted restriction generates its corner as a wide category;
with at least three vertices those restrictions cannot be bricks. This is
proved/agent and leaves the number of such lifts unbounded.

The [perpendicular reconstruction](../../brick-semibrick-bicompact/notes/2026-09-23-160520-wide-supercategories-are-determined-in-the-perpendicular.md)
extends the finite-interval reduction to each fixed nonzero finite wide
category whose projective generator has ambient projective dimension at
most one, and dually to injective cogenerators. Intersection with a smaller
finite perpendicular model determines every wide supercategory. This is
proved/agent; a finite collection of these intervals covering the remaining
bricks has not been obtained, so the global finiteness step remains open.

The owner explicitly authorized a fresh full-resolution campaign to settle
one of the eight non-stable brick nodes discussed in the conversation,
including questions and the full generic-brick conjecture, with free target
selection and pivots. The [mandate](../NONSTABLE-CAMPAIGN.md) fixes the
algebraically closed, arbitrary-characteristic scope and exact completion
criterion. Stable variants are excluded from target selection. No node is
resolved by this restart. The older Wang and union checkpoints below retain
their provenance; they are not this campaign's selected target.

[Claim 49](../CLAIMS.md#49-vertex-conditions-on-generic-bricks-force-bounded-families)
extends the generic-brick-to-family implication to arbitrary division
endomorphism rings when every top component is entirely top and every
socle component is entirely socle. Their dimensions over that ring may
be arbitrary. The [affine-configuration proof](2026-09-23-013040-affine-configurations-and-generic-boundary-corners.md)
gives an infinite semibrick in a common dimension at most 6 dim_k A,
preserving every Hom vanishing involving an ordinary simple. Boundary
components of dimension one, or generation or cogeneration by one such
component, retain the sharper bound dim_k A. A remaining brick-discrete
generic witness must have radical at a top vertex or a nonsocle part
at a socle vertex, and avoid both single-vertex alternatives.
Infinitely many finite bricks satisfying the same radical and socle
conditions also force a bounded family, through one fixed hereditary
corner. A brick-discrete algebra therefore has only finitely many such
finite bricks.

The same affine constructions strengthen
[Claim 7](../CLAIMS.md#7-extension-configurations-that-force-infinitely-many-nonrigid-bricks):
cofinite ordinary rigidity requires every finite bipartite Ext cut of a
semibrick to be Dynkin. This does not exclude infinite Ext-orthogonal
rigid semibricks. These are agent proofs; all eight full targets and
the campaign goal remain unresolved.

Every generic brick also has a
[finite Hom witness](2026-09-23-061609-finite-hom-witnesses-and-the-weyl-obstruction.md):
restriction between two finite submodules isolates the endomorphism
division ring as a one-dimensional image. Requiring the corresponding
finite image to be one-dimensional and generate its module would give
bounded bricks, but need not give a family. An explicit Weyl generic
brick has such a witness with both finite submodules bricks and only
one finite realization of this condition. This rules out that
specialization step; other finite witnesses and the full conjecture
remain unexcluded.

[Four-target Claim 130](../../brick-semibrick-bicompact/CLAIMS.md#130-open-source-brick-boundary-models-have-finite-graph-coefficients)
now shows that an open source-brick boundary partner has a natural Hom
graph whose entries span a finite-dimensional nilpotent algebra. If those
entries detect all self-extension directions, the complete local model
is finite-dimensional. The [proof](../../brick-semibrick-bicompact/notes/2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
has no characteristic or noetherian restriction.

[Four-target Claim 115](../../brick-semibrick-bicompact/CLAIMS.md#115-canonical-augmentation-models-are-finite-with-matrix-bounds)
therefore excludes every infinite homogeneous augmentation input, in every
relation degree, including any finitely presented nil input. Endpoint
corners and algebras surjecting onto them inherit the exclusion. Both
localized cubic encodings and both singular elliptic encodings of
[Claim 131](../../brick-semibrick-bicompact/CLAIMS.md#131-singular-elliptic-domains-supply-augmentation-inputs-with-nonzero-nilpotent-traces)
are closed on either canonical boundary too, in all dimensions.
Their infinite open wide categories remain valid examples, but there is
no remaining bicompact completion retaining these augmentation bricks.
The singular square-zero matrix with nonzero linear trace does not have
the invariant graph structure forced by openness.

[Four-target Claim 132](../../brick-semibrick-bicompact/CLAIMS.md#132-projective-source-reflections-preserve-bicompact-boundaries)
also closes projective source coinduction and its dual sink induction:
any completion of the extended brick would reflect and restrict to a
completion of the original brick. Free identity prefixes and suffixes
therefore do not evade these exclusions. Open filtered partners are
now allowed in the graph theorem, but a detector for every self-extension
direction is not established in general.

[Four-target Claim 133](../../brick-semibrick-bicompact/CLAIMS.md#133-multiplicity-free-uniserial-canonical-labels-have-trivial-reduced-models)
now proves rigidity for uniserial canonical labels with no repeated
simple factor when their complete local models have no nonzero nilpotents.
The [proof](../../brick-semibrick-bicompact/notes/2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
detects full formal path ratios, then contracts constant arrows through
finite module categories. It applies in arbitrary characteristic and
without an initial source hypothesis. A 71-dimensional nonprojective
elliptic attachment is excluded despite admitting a genuine rigid open
receiving partner. Branching labels, repeated factors and models with
scalar nilpotents are not covered by this new theorem.

[Four-target Claim 134](../../brick-semibrick-bicompact/CLAIMS.md#134-projective-injective-prefixes-preserve-canonical-boundary-exclusions)
closes every projective-injective prefix, including arbitrary finite
incidence prefixes with an entrance and an exit. The
[proof and mixed bypass](../../brick-semibrick-bicompact/notes/2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md)
also distinguish compatible finite labels from a complete torsion pair.
All 64 compact lower classes generated by its distinguished brick B
and a subset of the eligible ordinary simples are excluded over C,
for all upper dimensions. The [proof](../../brick-semibrick-bicompact/notes/2026-09-23-114948-infinite-upper-labels-for-the-branching-bypass.md)
combines path contraction with infinite upper-label families.
[Four-target Claim 135](../../brick-semibrick-bicompact/CLAIMS.md#135-a-finite-generator-test-certifies-upper-canonical-labels)
gives the finite-generator and simple-socle test establishing that
conclusion. A remaining completion with B as a lower label needs
additional labels that are not ordinary simples; no bicompact
counterexample is claimed.
The natural rigid tail-injective companion is also excluded:
[Four-target Claim 136](../../brick-semibrick-bicompact/CLAIMS.md#136-projective-generators-of-canonical-wide-subcategories-reduce-rank)
transports the pair through its finite Hom--Ext perpendicular, where
the transported B lies in an explicit family too large for an open
orbit. The [uniform support refinement](../../brick-semibrick-bicompact/notes/2026-09-23-123823-lower-companions-must-cross-the-bypass-prefix.md)
excludes every tail-supported lower companion and shows that arbitrary
prefix-supported companions alone cannot complete B. A remaining
completion needs a label with support crossing from the prefix to
the tail. The [preprojective crossing family on z->x](../../brick-semibrick-bicompact/notes/2026-09-23-133509-crossing-preprojective-companions-are-excluded.md)
is also excluded: its finite perpendicular has enough free arrows to
contradict openness of the transported B. A companion supported on
{z,x} must consequently have larger z-dimension. That regime and
the bypass support {o,x} still cannot supply all crossing labels:
the [sink-quotient test](../../brick-semibrick-bicompact/notes/2026-09-23-134222-a-completion-needs-a-three-vertex-crossing-label.md)
forces some additional lower label supported on at least three
vertices and meeting both prefix and tail. These larger crossing
labels remain unclassified.

The [first explicit three-vertex supplement](../../brick-semibrick-bicompact/notes/2026-09-23-135518-a-three-vertex-supplement-forces-another-terminal-label.md)
also fails to complete B with only y-zero companions. Its generated
terminal injective quotient forces an embedding forbidden by the
formal path-ratio theorem. A completion retaining it needs a further
lower label meeting both y and the prefix.
The [full old-suffix injective](../../brick-semibrick-bicompact/notes/2026-09-23-143124-opposite-extensions-obstruct-old-injective-completions.md)
also fails alone. If it and B are retained, every other y-zero
label is confined to four middle vertices, and a further positive-y
label is necessary. In particular it cannot be combined with the
(1,6,36) supplement. A simultaneous-deformation obstruction establishes
this without a dimension bound on the y-zero labels. The
[positive-y refinement](../../brick-semibrick-bicompact/notes/2026-09-23-152140-every-old-injective-completion-needs-a-nonsurjective-outgoing-map.md)
requires a further positive-y label with nonsurjective combined
outgoing map X_x->(X_y)^6, without any support, dimension or
kernel bound. Two orbit estimates and a hereditary Euler test
handle surjective maps with arbitrary kernels. Nonsurjective maps
remain open, as does the full conjecture.

The same Claim 136 now gives [reduction by a finite canonical wide category](../../brick-semibrick-bicompact/notes/2026-09-23-130504-removing-finite-canonical-wide-subcategories.md).
If its projective generator has ambient projective dimension at most
one, restriction removes its simple labels, one algebra simple for
each, while preserving and reflecting functorial finiteness. Individual
removed labels may have infinite projective dimension. The upper dual
uses an injective cogenerator. A smallest Asai counterexample has no
such nonempty canonical subcategory, including no lower label of pd<=1
or upper label of id<=1. Existence of a removable subcategory in a
hypothetical counterexample remains unproved.

This closes a construction family, not Asai's full conjecture. General
canonical labels and the other seven eligible nodes remain unresolved;
the full-resolution goal is active and unachieved.

#### Current mathematical checkpoint

The renewed free-choice goal remains active and unachieved: resolve another
previously recorded Auslander, ARS, or brick-related question. All exclusions
and free pivots persist. The current attack returns to Wang's
critical-to-strict conjecture, the previously recorded allocation 48.

[Claim 47](../CLAIMS.md#47-faithful-supports-can-have-infinitely-many-unrealized-critical-pairs)
closes a numerical shortcut: even a faithful old support can have
infinitely many numerical critical and strict pairs but only one
realized pair. The example has a representation-finite base and an
explicit stable brick family on another support. Its matrix fixtures
pass over Q, F2 and F3. This is an obstruction and a positive example
for Wang, not a full resolution. The corresponding AR diagnostic was
stopped once the family proved brick-infiniteness; it produced no census.
No computation is running. Further work must compare visible supports
or pivot, rather than infer realizability from faithfulness and numbers.

[Claim 46](../CLAIMS.md#46-liftable-old-module-extensions-force-strict-pairs)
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
The [proof and obstruction](2026-09-11-200112-liftable-framings-force-strict-pairs.md)
record partial progress, with no new allocation or resolution.

The preceding configuration-space attack, allocation 53, remains open.

[Claim 42](../CLAIMS.md#42-configuration-equality-for-all-nakayama-algebras)
now proves equality of the configuration ideals for every Nakayama
C-algebra, including arbitrary cyclic Kupisch series and boundary scheme
structure. The former local theorem is subsumed.

[Claim 43](../CLAIMS.md#43-projective-injective-socles-localize-configuration-mesh-rings)
identifies the original Laurent mesh ring with a localization of the ring
for the quotient by a nonsimple projective-injective socle. A minimal counterexample to the
full conjecture must be connected, have no projective-injective module,
and have a cyclic two-term AR quiver.

[Claim 44](../CLAIMS.md#44-configuration-equality-for-radical-square-zero-branching-algebras)
also proves full scheme equality for radical-square-zero quivers with at
most one incoming and two outgoing arrows per vertex, and their opposites.
A local fork identity and closure under Jasso reduction handle their
cyclic examples without projective-injective modules. The remaining attack
concerns algebras outside these classes. An exact symbolic probe of a
five-dimensional two-loop core supplied no counterexample. These are
reductions and family closures, not a full resolution.

[Claim 45](../CLAIMS.md#45-node-splitting-isolates-the-simple-configuration-discrepancies)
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
[Claim 41](../CLAIMS.md#41-simultaneous-zero-node-compatibility-can-fail)
shows that A=k(1 ⇄ 0 ⇄ 2)/J² has decompositions respecting either leaf's
zero-node split separately, but none respecting both simultaneously.
The all-field proof and Q/F2/F5 certificate preserve Claim 40's conditional
gluing theorem while ruling out automatic simultaneous compatibility.
Enomoto's original conjecture, allocation 54, remains open; this auxiliary
failure is not counted as a pool resolution.

The earlier D4–D5 Boolean certificate and partial rank-six positive tests
remain in their [checkpoint](2026-09-11-175015-boolean-blocks-and-the-nonreal-wide-polynomial.md).
The latest finite jobs have completed or stopped; no computation is running.
Historical totals remain 56 allocations / 40 resolutions (17 positive,
23 negative), or 55 / 39 with disputed allocation 55 omitted. No new target
or resolution is counted in this continuation.

#### Current three-source campaign

The owner now selects Auslander + ARS + the previously recorded brick-related
pool, with free pivots and every existing exclusion retained. The preceding goal
was achieved by allocation 50 under the [union mandate](../../auslander-reiten-smalo-book-problems/UNION-PROGRAM.md#current-selection-auslander--ars--brick-related).
The preceding cokernel result remains proved/agent, but counting its newly
added question as a resolution of the previously recorded pool was not
adequately justified. The historical 55 / 38 tally below includes that
question; the preceding tally was 54 / 37. Earlier completion statements
below describe prior checkpoints; the preceding goal was completed by allocation 50; the subsequent goal was completed by allocation 56. The latest renewed goal remains active.

#### Owner direction

[Claim 36](../CLAIMS.md#36-cokernel-lifting-from-projective-morphisms-can-fail) proves that the general equality
between ordinary cokernels and the cokernel image of the augmented
projective-morphism construction fails over every field. The
[proof and source audit](2026-09-11-134004-cokernel-lifting-fails-for-a-cyclic-nakayama-algebra.md) record a new
15-dimensional cyclic Nakayama witness, allocation 55 and resolution 38.
Evidence is proved/agent, with exact QPA checks over Q, F2 and F5;
owner checking remains pending. Its eligibility as a resolution of the
previously recorded pool is disputed, and it does not complete the current
goal. The historical 55 / 38 tally included it. Every exclusion persists.
Allocations 53 and 54 remain open; allocation 48 is the current attack.

After the faithfulness resolution, the owner requested another conjecture
and a fresh free goal. For Enomoto's wide-lattice duality question the
owner explicitly requires **τ-tilting finiteness**. This restriction is
specific to that question; the broader pool and free pivots remain.
The unrestricted Kronecker observation is ineligible for this target.

That goal is now achieved by [Claim 33](../CLAIMS.md#33-finite-wide-lattices-need-not-have-realizable-order-duals): a representation-finite
gentle algebra has a wide lattice whose order-dual is not realizable
by any finite-dimensional algebra. The [proof and source audit](2026-09-11-111914-finite-wide-lattices-need-not-have-realizable-duals.md)
record allocation 52 and resolution 37 (16 positive, 21 negative),
at proved/agent status. All exclusions persist. Allocation 50 was still
open at that checkpoint and is now resolved by Claim 38 above.

On September 11 the owner requested the next conjecture and a fresh free
goal. The unbudgeted campaign allowed free target and method selection;
all previous exclusions persist. The preceding Hall-injectivity resolution
is complete at proved/agent status and is excluded from new selection.
The [renewed mandate](../CAMPAIGN.md#renewed-mandate-on-september-11) records
the completion criterion. No new numbered allocation is added by the restart.

On September 10 the owner authorized a full-resolution campaign across
the broader brick pool, explicitly including BT variants and allowing
pivots at any time without a fixed target. The [mandate](../CAMPAIGN.md)
records the goal, exact-scope rules and continuing exclusions. That
unbudgeted goal was achieved by the certified refutation in Claim 24.
FDA23-066 remains unresolved and is no longer this session's attack.
The thread remains active; the proof awaits owner review.

On 2026-09-06 the owner requested a thread collecting conjectures around
bricks, their status, and the current situation across related threads.
The scope includes Mousavand's brick Brauer–Thrall questions and the
Asai and Enomoto finiteness conjectures.

The owner then explicitly added these brick conjectures and questions
to the freely selectable union of FD Atlas, ARS, and homological
implications, and authorized the next attack. The
[common mandate](../../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md)
records the enlarged five-source pool, substantive field restrictions, and eligibility
of questions as well as conjectures.

This thread owns the overview, source crosswalk, literature facts, and
new brick targets with no existing proof owner. Existing proof threads
retain their claims, notes, computations, manuscripts, and owner
directions. On 2026-09-08 the owner resumed the dedicated campaign on Enomoto, Demonet,
Asai, and Angeleri Hügel–Sentieri over algebraically closed fields.

The September 9 owner mandate permits free selection across the five-source
union and explicitly excludes the entire parallel classical pool; see
[UNION-PROGRAM.md](../../auslander-reiten-smalo-book-problems/UNION-PROGRAM.md).
The classical campaign and the dedicated four-conjecture brick campaign
remain separately active and excluded from union allocation.
The allocation counts below describe historical checkpoints; current union
totals belong to the shared mandate.

Following the owner's pivot away from tau-Hochschild special cases, the
campaign refuted Enomoto's Conjecture 4.18 on exact sequences realizing
root sums, recorded in Claim 6.

The owner subsequently explicitly excluded specific problems about bricks
over preprojective algebras, requesting a general question already in the
pool. The fourteenth allocation is ordinary rigid-brick finiteness for all
finite-dimensional algebras over algebraically closed fields. The full pool
remains selectable subject to these exclusions. After the owner's
renewed permission to pivot, the union selected FDA23-050 on infinite
maximal Ext-orthogonal families. The ordinary rigidity question remains
open; its proofs and obstructions remain available here.

The sixteenth selected target was Sentieri's question whether WD and
WCD together characterize local brick-finiteness in arbitrary abelian
length categories. Claims 9–13 establish a chain criterion, prove the
equivalence for several classes of quiver categories, and separate local
brick-finiteness from bounded brick lengths even in a connected
category with radical square zero. The continuation covers arbitrary
radical-square-zero quivers and locally bounded self-injective
radical-cube-zero algebras. The general target remains open. The owner
then requested a pivot. The seventeenth target, the existing finite-type
refinement of Ringel's factorial question, is resolved by
[Ringel claim 23](../../ringel-brick-chain-filtrations/CLAIMS.md#23-tau-tilting-finite-algebras-satisfy-a-multinomial-filtration-bound):
over every field, tau-tilting finiteness implies the stronger bound
`m!/product_i(d_i!)`, where d_i are the simple composition multiplicities.
At that checkpoint the union had thirteen resolutions; later allocations and
totals are recorded in the shared mandate.

At the owner's request, the Ringel strand now has its own
[`ringel-brick-chain-filtrations`](../../ringel-brick-chain-filtrations/LEDGER.md)
thread, owning the transferred proofs and their claim catalog. The existing
paper continues in its writing session. This overview links to that
thread for Ringel/Pavón results and to the paper-conjecture umbrella
for the separate Gorsky–Williams, Barnard–Hanson, and Treffinger results.

On 2026-09-07 the owner added [Auslander questions](../../auslander-questions/LEDGER.md)
as the fifth source, alongside Atlas, ARS, homological implications and bricks.
Its rigidity and composition-factor questions are cross-referenced with this
thread, with tau-rigid and brick hypotheses kept distinct. That checkpoint had
29 allocations and 23 resolutions. [Auslander Claim 3](../../auslander-questions/CLAIMS.md#3-arbitrarily-many-nonprojective-tau-rigid-bricks-can-have-identical-composition-factors)
refutes the local composition-factor question with nonprojective tau-rigid
bricks of projective dimension one over every field. Arbitrarily many such
bricks can share one square-free composition class when the algebra varies.
This does not give an infinite family over one fixed algebra or settle the
general brick-finiteness conjectures.

[Auslander Claim 7](../../auslander-questions/CLAIMS.md#7-global-tau-rigidity-does-not-determine-nonprojective-composition-factors)
now refutes the global composition-factor question AUS-044 over every field:
a doubled-line radical-square-zero algebra has all indecomposables bricks
and tau-rigid, yet two nonprojective noninjective indecomposables with
identical composition factors. The smallest displayed algebra has dimension
ten and 16 indecomposables; the proof gives the n-vertex family for all n≥4.
The class is classical and representation-finite; no brick-finiteness
conjecture is contradicted. Publication novelty remains uncertified.

[Global JHP Claim 3](../../global-jordan-holder/CLAIMS.md#3-artin-finiteness-and-maximal-green-sequences) now closes Gorsky–Williams Conjecture 3.26 for every Artin algebra. The [proof](../../global-jordan-holder/notes/2026-09-08-081541-gorsky-williams-jhp-conjecture-over-artin-algebras.md) removes both the algebraic-closedness assumption and the field-base restriction. Its global JHP premise forces tau-tilting finiteness and a simple socle occurring once in every brick; a relative-simple containment argument replaces uniseriality in the nonsplit case. This strengthens union target eleven, with that checkpoint's 27 distinct resolutions unchanged. It does not resolve the Asai–Enomoto conjectures, whose dedicated campaign resumed on September 8.

#### Conventions

A brick is a nonzero module with division endomorphism ring. Unless a
generic brick is explicitly mentioned, modules are finite-dimensional
over a finite-dimensional algebra. A semibrick is a set of isomorphism
classes of bricks with zero Hom in both directions between distinct
members. Brick-finiteness means finitely many such brick classes in total;
it is equivalent to tau-tilting finiteness.

The geometric brick Brauer–Thrall statements below use an algebraically
closed field. Enomoto's and Asai's original questions allow arbitrary
fields; partial results retain their own field scopes. The source's
module side is retained, with right modules explicit in the Jacobian
claim. Read all-algebra statements on the opposite side by replacing the
algebra with its opposite; do not silently dualize a fixed torsion class.
The shared transport conventions apply.

#### Current theory map

The [configuration-space equality conjecture](2026-09-11-122651-configuration-space-equality-allocation.md)
is allocation 53 and remains open. The source compares its u-equations
with its F̂-equations for every representation-finite C-algebra.
[Claim 35](../CLAIMS.md#35-configuration-u-equations-are-invertible-mesh-relations)
identifies its torus problem with scheme-theoretic uniqueness of invertible mesh solutions
and reduces the full scheme conjecture to the torus problem. This is
equivalent strength, not a resolution. The
[proof and handoff](2026-09-11-125803-configuration-equations-as-invertible-mesh-relations.md)
record the improved finite searches and their remaining scope. No
counterexample or general uniqueness proof is known here. All jobs have
stopped or completed; further repetition of successful fibers has
diminishing expected value. Structural work or a free pivot is next.

[Claim 34](../CLAIMS.md#34-quadratic-string-wide-lattices-of-rank-four-have-symmetric-boolean-decompositions) certifies symmetric Boolean decompositions, and hence the strongly Sperner
property, for the complete 268-case finite gentle rank-four catalog over F5.
This is finite progress, not a resolution of Enomoto's general conjecture.
The [source correction](2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md) identifies
Enomoto–Sakai's projective-finiteness question as already refuted by Claim 5,
and finite torsion Hasse regularity as already proved by Sentieri. These
answers are excluded from new selection and add no resolution.

[Claim 33](../CLAIMS.md#33-finite-wide-lattices-need-not-have-realizable-order-duals) gives a universal obstruction: every lower interval
in a finite wide lattice has symmetric rank counts. A 14-dimensional
representation-finite gentle algebra has an upper interval with counts
(1,8,7,1), excluding every possible dual realizing algebra. The proof
works over every field; QPA certificates pass over Q, F2 and F3.

[Claim 32](../CLAIMS.md#32-torsion-posets-do-not-determine-faithfulness-or-classical-tilting) proves that identical torsion posets can have different faithful
loci, even when all torsion classes are functorially finite. It also
refutes Kase's classical-tilting reconstruction question. The proof is
valid over every field, with QPA checks over Q, F2 and F3.


[Claim 30](../CLAIMS.md#30-wide-embeddings-preserve-and-reflect-semibrick-pair-completion)
proves completion invariant under wide embeddings of tau-tilting finite
module categories. The property therefore descends to vertex-deletion
quotients. [Claim 31](../CLAIMS.md#31-field-independence-and-branching-obstructions-for-semibrick-completion)
transfers the full finite gentle rank-four catalog to every field: 51
connected presentations pass and 129 fail; all 88 disconnected presentations
pass. Its branching obstruction holds in arbitrary rank. Claim 38 now
proves that this four-vertex list is the complete list of minimal
vertex-quotient obstructions in every rank, resolving allocation 50.
No further minimal failures occur in higher rank within the stated
tau-tilting finite gentle family. No computation is running.

[Claim 29](../CLAIMS.md#29-pairwise-completion-fails-for-the-commutative-diamond) completed the preceding goal by answering Hanson–Igusa's
nonmonomial two-path question negatively. The nine-dimensional commutative
diamond is representation finite, but has a three-object semibrick pair
whose two-object subsets all complete while the triple does not. The
[proof and source audit](2026-09-11-100805-commutative-diamond-pairwise-completion.md) gives an all-field argument and distinguishes the earlier
full-rank counterexample on its radical-square-zero quotient. Exact
certificates pass over Q, F2 and F3. This is allocation 49 and resolution
35 (16 positive, 19 negative), at proved/agent status; publication priority
and owner checking are not claimed. No computation is running.

The preceding method studies deformation of brick-finite algebras.
[Claim 27](../CLAIMS.md#27-brick-finiteness-in-families-and-uniform-bounds)
proves openness with fixed primitive idempotents and gives uniform,
nonexplicit bounds on brick lengths and counts in brick-finite algebras
of bounded dimension, simultaneously across characteristics. It also
gives a finite-interval test for brick-infiniteness using individual
bricks. The [proof](2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md)
does not produce a fixed-dimension infinite family or an explicit
numerical bound; no additional pool problem is counted as resolved.
[Claim 28](../CLAIMS.md#28-degeneration-with-the-number-of-simples-fixed)
extends the method to ordinary degenerations between basic algebras
with the same number of simples: a brick-finite special algebra
forces a brick-finite original algebra, with no increase in brick
count. The converse fails in an explicit five-dimensional family.
The [source comparison](2026-09-11-093817-bricks-under-rank-preserving-degeneration.md)
relates this to Wang's informal degeneration prompt without assigning
that prompt an invented completion criterion.

The preceding unresolved allocation 48 is Wang's critical-to-strict
conjecture for one-point extensions, at its full E-visible-finite scope.
[Claim 25](../CLAIMS.md#25-brick-finiteness-for-one-point-extensions-of-local-nakayama-algebras)
settles the local Nakayama base case for every extension module:
brick-finiteness holds exactly for E=0 or one indecomposable of length
at most three; otherwise a stable brick family has total dimension
at most six. The [proof and allocation](2026-09-11-084421-local-nakayama-one-point-extensions.md)
retain all characteristics. This is partial progress on allocation 48,
with no additional resolution from that special case.
[Claim 26](../CLAIMS.md#26-corner-and-quotient-restrictions-in-the-absence-of-strict-pairs)
now restricts every possible counterexample: each simple occurs at most
three times in E, and indecomposable quotients of E have one of five
endomorphism algebras of dimension at most four. The
[proof](2026-09-11-090347-corner-and-quotient-obstructions-for-wang.md)
uses corner transport and explicit two-dimensional framings. General
mixed bricks need not have old part a quotient of E, so their unbounded
multiplicities remain outside this reduction. The fresh goal remains
active and pivots remain authorized.

[Claim 24](../CLAIMS.md#24-hansons-interval-heart-hall-morphism-need-not-be-injective)
refutes Hanson's Hall-injectivity conjecture from the appendix of
arXiv:2508.01040v1. For the four-dimensional algebra with arrows
a:1→2, b:2→1 and relations ab=ba=0, a nontrivial commutator of two
brick interval generators maps to the identity. The
[proof](2026-09-11-000156-hanson-hall-injectivity-counterexample.md)
covers every finite field and every Hall degree; QPA and a finite
permutation certificate check the example over F2 and F3. This achieved
the preceding broader-brick campaign goal at proved/agent status, with union
allocation 47 and resolution 34 (16 positive, 18 negative). The source
audit found no identified prior settlement but has incomplete citation
coverage. The other open questions and exclusions remain in force.

[Claim 17](../CLAIMS.md#17-finite-size-semibrick-uniqueness-descends-to-quotients-and-corners)
records descent of finite-size uniqueness to quotients and corners.
A minimal counterexample under both operations is brick-discrete, with
all but finitely many bricks faithful, open, and having every simple
type in their top or socle. The [corner proof](2026-09-10-215114-corners-and-top-socle-supports.md)
also bounds semibrick cardinality by top–socle support and explains
how stable families and generic bricks lift from a corner. These
restrictions do not imply radical-square-zero structure or a resolution;
the finite-size question remains open.

[Claim 16](../CLAIMS.md#16-brick-continuity-and-commutative-generic-bricks) now characterizes brick continuity
by existence of a generic brick with commutative endomorphisms, or with
endomorphism ring finite-dimensional over its centre. The least
brick-continuous dimension equals the least endolength among commutative
generic bricks. The [proof](2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md) treats every characteristic and
checks the purely inseparable descent explicitly. Claim 49 adds the
vertex conditions above without any restriction on the centre.
The general reverse implication remains open when the division ring is
infinite over its centre and none of Claim 49's vertex conditions holds.
A Weyl-division-ring example shows that the finite-centre hypothesis
itself is not automatic.
The full generic-brick conjecture remains unresolved.

[Claim 7](../CLAIMS.md#7-extension-configurations-that-force-infinitely-many-nonrigid-bricks)
now constructs a fixed-dimensional nonrigid semibrick family and a generic
brick from any non-Dynkin finite bipartite Ext configuration. A rigid-brick
counterexample must therefore have every such cut Dynkin. The stronger
parameter count for cycles remains valid. Its
[proof](2026-09-10-203735-ext-cycles-generic-bricks-and-stability.md)
also gives an explicit Kronecker family stable for no weight, while the
ambient algebra has a different stable family.
[Claim 18](../CLAIMS.md#18-stability-transport-for-bipartite-extension-families)
now gives an exact stability test when the constituent bricks share a
stability weight. Independent dimension vectors permit weight transport;
the [proof](2026-09-10-213829-stability-transport-for-bipartite-extensions.md)
also detects the earlier failure from proportional dimension vectors.
Neither common initial stability nor numerical feasibility has been
established for arbitrary brick families. No full target is resolved.

[Claim 20](../CLAIMS.md#20-stable-families-from-brick-finite-annihilator-quotients)
now gives a stable family whenever a minimal brick-infinite algebra
has infinitely many unfaithful bricks. Thus a counterexample to
stable second brick BT has a minimal brick-infinite quotient with
almost all bricks faithful. This does not reduce CKW itself to such
quotients: a minimal brick-infinite quotient need not retain brick
continuity. The [proof](2026-09-10-223204-stability-from-brick-finite-annihilator-quotients.md)
also gives stability from brick-finite annihilator quotients and a
finite choice of weights in fixed dimension.

| Topic | Present position | Where to read next |
|---|---|---|
| First brick Brauer–Thrall | Theorem: brick dimensions are unbounded in brick-infinite algebras | [Claim 1](../CLAIMS.md#1-first-brick-brauer-thrall) |
| Pointwise torsion-part and brick-chain finiteness | Proved over every Artin algebra, including mixed characteristic and arbitrary residue fields | [Ringel claim 1](../../ringel-brick-chain-filtrations/CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) and [full-scope proof](../../ringel-brick-chain-filtrations/notes/2026-09-06-235604-torsion-part-finiteness-over-artin-bases.md) |
| Torsion-simple modules over Artinian rings | Classified for arbitrary cardinalities, more generally over semiprimary rings: precisely one simple-subquotient type | [Ringel claim 25](../../ringel-brick-chain-filtrations/CLAIMS.md#25-torsion-simple-modules-over-semiprimary-rings) |
| Sentieri's infinite-rank WD/WCD question | Open in general; proved for acyclic quivers, paths with monomial relations, arbitrary radical-square-zero quivers, and locally bounded self-injective radical-cube-zero algebras | [Claims 9–13](../CLAIMS.md#9-wide-generation-is-equivalent-to-termination-of-brick-chains) and [latest proof](2026-09-06-201700-wide-generation-radical-square-and-socle-reductions.md) |
| Second brick Brauer–Thrall and its stable/generic forms | Open in general; several substantial classes are settled | [Status and distinctions](../STATUS.md#brick-brauer-thrall-and-neighboring-questions) |
| Enomoto's infinite-semibrick conjecture | Open; the dedicated four-target campaign is active | [Current boundary](../STATUS.md#enomoto-and-asai-current-boundaries) |
| Asai's bicompact-torsion conjecture | Open in general; proved/agent for every tame algebra over an algebraically closed field, in arbitrary characteristic | [Campaign Claim 71](../../brick-semibrick-bicompact/CLAIMS.md#71-asais-conjecture-holds-for-every-tame-algebra) |
| Almost all bricks tau-rigid | Settled positively by Mousavand–Paquette; ordinary rigidity remains open | [Claim 2](../CLAIMS.md#2-almost-all-bricks-tau-rigid-forces-brick-finiteness) |
| Ordinary rigid-brick finiteness | Open; extension restrictions and a finite-complement obstruction constrain counterexamples | [Claim 7](../CLAIMS.md#7-extension-configurations-that-force-infinitely-many-nonrigid-bricks), [Claim 19](../CLAIMS.md#19-wide-subcategories-with-finite-brick-complements) and [remaining gap](2026-09-06-182809-rigid-brick-finiteness-and-extension-configurations.md#the-unresolved-implication) |
| Faithfulness and deformations | A faithful open brick can have obstructed self-extensions even with a faithful tau-rigid cover | [Claim 8](../CLAIMS.md#8-a-faithful-open-brick-can-have-obstructed-self-extensions-and-a-faithful-tau-rigid-cover) |
| Ext-orthogonal rigid semibricks | Finiteness fails over one 21-dimensional algebra of global dimension two in characteristic zero | [Claim 4](../CLAIMS.md#4-an-infinite-ext-orthogonal-rigid-semibrick-in-global-dimension-two) |
| Wide and torsion consequences | Infinite semisimple wide category, unbounded finite functorially finite ranks, and noncompact torsion closures | [Claim 5](../CLAIMS.md#5-wide-and-torsion-subcategories-generated-by-the-infinite-rigid-semibrick) |
| Uniform labels in homogeneous categories | Finiteness fails even for a functorially finite rank-one wide category with a projective generator and intrinsic Loewy length two | [Ringel claim 19](../../ringel-brick-chain-filtrations/CLAIMS.md#19-a-homogeneous-wide-category-can-expose-every-ambient-brick) |
| Preprojective root sums and exact sequences | Enomoto's Conjecture 4.18 fails already in type A3 over every field | [Claim 6](../CLAIMS.md#6-enomotos-root-sum-exact-sequence-conjecture-fails-in-type-a3) |
| Filtrations, semibrick pairs, and torsion labels | A mixture of scoped proofs, refutations, and open refinements | [Related results](../STATUS.md#related-results-and-open-questions) |

Over an algebraically closed field, the checked implications are:

```text
stable second brick BT ──> second brick BT ──> Enomoto
           │                       │
           v                       v
        Demonet ──> Enomoto    ordinary rigid-brick finiteness

second brick BT <──> fixed-dimension semibrick form
generic-brick three-way equivalence ──> second brick BT
```

The stable statement combines second brick BT with the stable-brick
conjecture. Demonet's statement asks for an integral non-rigid g-vector;
mere failure of completeness over the reals is already known. The arrow
from Demonet to Enomoto is Asai's theorem and does not assume his full
bicompactness conjecture. See [the source guide](../SOURCES.md) for exact
statements and locators.

Two distinctions organize the unresolved work. Unbounded brick dimensions
do not supply infinitely many bricks of one fixed dimension. An infinite
semibrick need not have bounded dimensions. Asai's problem instead asks
whether finite generation on both sides of a torsion pair forces
functorial finiteness. The existing campaign connects these problems
through canonical brick labels and wide subcategories, without resolving
the general conjectures.

The union campaign proves Gorsky–Williams Conjecture 3.26 for every Artin algebra. The global JHP premise forces tau-tilting finiteness and a simple socle occurring once in every brick; relative-simple submodule containment then makes equal brick sets determine square-equivalence of maximal green sequences. Uniseriality is also proved over split fields, but is unnecessary in the Artin argument. See [global-jordan-holder:3](../../global-jordan-holder/CLAIMS.md#3-artin-finiteness-and-maximal-green-sequences). The general brick BT and Asai conjectures are unaffected.

#### Thread ownership and current work

| Owning thread or artifact | Role | Recorded activity |
|---|---|---|
| [brick-semibrick-bicompact](../../brick-semibrick-bicompact/LEDGER.md) | Enomoto and Asai proofs, reductions, counterexample searches, and computations | Resumed by the owner on 2026-09-08 for four conjectures; all remain open |
| [ringel-brick-chain-filtrations](../../ringel-brick-chain-filtrations/LEDGER.md) | Ringel/Pavón filtration results, bounds, and categorical applications | Owns the transferred Ringel/Pavón proofs and current claim catalog |
| [paper-conjecture-resolutions](../../paper-conjecture-resolutions/LEDGER.md) | Barnard–Hanson, Treffinger, Gorsky–Williams, and the settled-conjecture registry | Selection umbrella; no target currently allocated |
| brick-chain-filtrations manuscript | Current exposition of filtration finiteness, bounds, and Kronecker growth | Manuscript and review state are separate from proof status |
| brick-chain-filtration-finiteness-paper-review | Review of the earlier short manuscript | Complete; its verdict does not cover every later manuscript revision |
| [g-fan-classification](../../g-fan-classification/LEDGER.md) | Adjacent classification of convex finite g-fans | Convex rank-four campaign resolved at proved/agent status; Demonet's missing-rational-ray conjecture remains open |
| [large-indecomposable-modules](../../large-indecomposable-modules/LEDGER.md) | Arbitrarily large indecomposables with controlled endomorphism radical | The theorem does not assert that those modules are bricks |

The FD Atlas [degeneration result](../../fd-atlas-problem-resolution/CLAIMS.md)
also supplies a useful boundary example: its wild commutative local
special fiber has only one finite-dimensional brick. Thus wildness,
representation-infinitude, and brick-infinitude must remain distinct.

#### Durable claims

The twenty-fourth union allocation answers Pavón's separate question
about torsion-simplicity of infinitely generated modules.
[Ringel claim 25](../../ringel-brick-chain-filtrations/CLAIMS.md#25-torsion-simple-modules-over-semiprimary-rings)
proves the full Artinian-ring converse and its semiprimary extension.
The [proof and source audit](../../ringel-brick-chain-filtrations/notes/2026-09-07-090917-torsion-simple-modules-over-semiprimary-rings.md)
has an authoring-agent check only. That checkpoint's union total was nineteen
resolutions, twelve positive and seven negative. This does not assert
finiteness of torsion parts for arbitrary infinite modules.

The twenty-first union allocation resolves Pavón's torsion-part question
in full Artin-algebra scope. [Ringel claim 1](../../ringel-brick-chain-filtrations/CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels)
now also closes the Artin-base boundary of Ringel's filtration and label
questions. Its [proof](../../ringel-brick-chain-filtrations/notes/2026-09-06-235604-torsion-part-finiteness-over-artin-bases.md)
has an authoring-agent audit; the earlier independent field audit does
not cover this extension. For global dimension at most two it also makes
Pavón's HRS derived-equivalence locus a finite union of intervals in
full Artin scope. That checkpoint was the seventeenth resolution;
manuscript scope is unaffected.

[CLAIMS.md](../CLAIMS.md) records three checked literature inputs not
previously given their own claim coordinates here: first brick BT,
Mousavand–Paquette's tau-rigid-brick finiteness theorem, and the stable
brick BT theorem for non-degenerate Jacobi-finite quivers with potential.
Claim 4 is a new `proved/agent` counterexample to Mousavand–Paquette's
Ext-orthogonal rigid-semibrick finiteness question. Its
[proof](2026-09-06-112707-infinite-ext-orthogonal-rigid-semibrick.md)
constructs the algebra and all modules explicitly, proves preservation
of ambient first extensions, and calculates the nonzero higher
extensions. It resolves the ninth target of the union campaign. The
algebra also has infinitely many nonrigid bricks, so ordinary
rigid-brick finiteness and the general brick BT conjectures remain open.
The other mathematical claims remain in their owning catalogs, linked
from [STATUS.md](../STATUS.md).

The owner's follow-up on wide subcategories and torsion classes is
answered by [Claim 5](../CLAIMS.md#5-wide-and-torsion-subcategories-generated-by-the-infinite-rigid-semibrick).
The [proof](2026-09-06-124145-wide-and-torsion-consequences.md)
identifies a Boolean interval of semisimple wide subcategories, proves
noncompactness of every infinite-index torsion closure, and calculates
the rank-one image of the infinite-rank Grothendieck group. The
associated torsion order embedding does not preserve meets. These
infinite-index torsion classes already fail an Asai hypothesis;
compactness of finite-index closures alone gives no bicompactness
verdict. No additional conjecture is counted as resolved.

The next union attack resolves the locally formulated uniform homogeneous-label
question negatively. [Ringel claim 19](../../ringel-brick-chain-filtrations/CLAIMS.md#19-a-homogeneous-wide-category-can-expose-every-ambient-brick)
and its [proof](../../ringel-brick-chain-filtrations/notes/2026-09-06-132548-homogeneous-categories-with-all-ambient-bricks.md)
give an 11-dimensional algebra and one brick B for which Filt(B) exposes
all ambient bricks, including infinitely many labels among length-four
uniserials. Filt(B) is functorially finite and has intrinsic Loewy length
two and a projective generator. This is the tenth resolved question,
not a refutation of a formally stated Ringel conjecture. Its proof and
computation retain their existing Ringel-strand owner.

The [initial source and ownership audit](2026-09-06-110323-initial-brick-conjecture-map.md)
records the search boundary and the correction of the stale activity
label in the thread index. It is not a fresh proof audit of the inherited
agent results.

[Claim 6](../CLAIMS.md#6-enomotos-root-sum-exact-sequence-conjecture-fails-in-type-a3)
and its [proof](2026-09-06-174726-preprojective-a3-root-sum-counterexample.md)
resolve the thirteenth union target negatively. The neighboring semibrick
decomposition conjecture is unaffected. Exact QPA verification over Q and
F_2 supports the all-field proof. Publication novelty is not certified.

The [literature correction](2026-09-06-183002-existing-factorial-schubert-closure.md)
records the existing closure of Enomoto's factorial-Schubert
Conjecture A.8. It is excluded from open-target selection and does not
increase the campaign resolution count.

[Claim 14](../CLAIMS.md#14-local-brick-length-bounds-characterize-local-brick-finiteness)
now proves that local brick-finiteness is equivalent to locally bounded
brick lengths in every essentially small abelian length category. Its
[proof](2026-09-10-144003-local-brick-lengths-and-ext-neighbourhoods.md) constructs forbidden chains from infinite Ext stars.
Under WD and WCD, the Ext adjacency graph is locally finite and only
finitely many bricks of bounded length contain a fixed simple. A remaining
counterexample must have unbounded brick supports escaping every finite
neighbourhood. This does not supply the needed brick chain or a resolution.
This was progress on existing allocation 16 under the free-pivot mandate;
Sentieri's question remains unresolved. Current totals belong to the shared
union record.

[Claim 15](../CLAIMS.md#15-wide-generation-bounds-bricks-with-few-top-or-socle-types)
strengthens that restriction: under WD and WCD, only finitely many bricks
through a fixed simple can have a bounded number of distinct top types,
or a bounded number of distinct socle types. The [proof](2026-09-10-151225-wide-generation-and-top-socle-supports.md)
first gives a single brick generator for each fixed-top or fixed-socle
class, and then uses their finite support incidence graph. A counterexample
must have unbounded numbers of both top and socle types. Fixed-top and
fixed-socle support bounds alone do not suffice, as the alternating ray
shows. A [further proof](2026-09-10-152642-simple-support-detectors-and-relative-ext-vanishing.md)
shows that these generators detect occurrence of the corresponding simple
by Hom, and split extensions against objects omitting that simple in the
indicated directions. They need not be projective or injective in the
whole category. The unrestricted question remains open.

#### Current opportunities

- Sentieri's general converse is equivalent to extracting an infinite
  monobrick or epibrick chain from infinitely many bricks containing a
  fixed simple. [Claims 12 and 13](../CLAIMS.md#12-radical-square-zero-quivers-satisfy-sentieris-equivalence)
  close the radical-square-zero and locally bounded self-injective
  radical-cube-zero cases. For a split bound-quiver counterexample,
  some fixed simple must occur in infinitely many bricks of Loewy
  length at least three. The
  [remaining gap](2026-09-06-201700-wide-generation-radical-square-and-socle-reductions.md#canonical-implications-and-remaining-boundary)
  concerns genuine intermediate Loewy layers, to which the top–socle
  sign assignment does not extend.
  [Claim 9](../CLAIMS.md#9-wide-generation-is-equivalent-to-termination-of-brick-chains)
  now proves descent of WD, WCD and local brick-finiteness to all Serre
  quotients, without projectives or recollement adjoints. The
  [proof](2026-09-10-220400-serre-quotients-and-brick-chains.md)
  also shows that finiteness of every finite-rank Serre subcategory and
  quotient is insufficient: the alternating ray satisfies those tests
  while failing WD and WCD. An arbitrary brick need not remain a brick
  after passage to a Serre quotient.

- Ordinary rigid-brick finiteness remains open. The
  [attack note](2026-09-06-182809-rigid-brick-finiteness-and-extension-configurations.md)
  reduces a hypothetical counterexample to a minimal brick-infinite
  quotient with almost all bricks faithful, and identifies the higher
  projective-dimension obstruction. Claim 7 rules out every non-Dynkin
  bipartite extension configuration. An infinite rigid semibrick alone
  does not finish this argument. The
  [continuation](2026-09-06-185750-faithful-obstructed-brick-and-quotient-family.md)
  rules out inferring a moving brick family directly from a faithful
  brick's nonzero self-Ext: its open orbit can have deformation ring
  k[t]/(t^2), even with a faithful tau-rigid cover. In that example an
  infinite nonrigid family instead appears among its quotients. The
  same deformation obstruction occurs over a 21-dimensional algebra
  of global dimension two, so finite global dimension does not repair
  the local inference. A general
  way to force such quotient families, or to exclude the remaining
  unbounded rigid families, is still missing.
  [Claim 19](../CLAIMS.md#19-wide-subcategories-with-finite-brick-complements)
  rules out an infinite semisimple wide category containing almost all
  ambient bricks: a wide category with a finite brick complement must
  be left and right finite and have at most n simple objects. Each
  Hom-perpendicular of the infinite rigid semibrick contains infinitely
  many bricks, but their nonrigidity is not established by this argument.
  No new resolution is counted.

- Keep new brick Brauer–Thrall papers and their exact hypotheses visible
  beside the Asai–Enomoto status map.

- The two [brick-directed geometry questions](../STATUS.md#geometric-questions-for-brick-directed-algebras)
  offer further eligible directions. A generic brick's semistability
  region contains every region in its component, so component
  uniqueness would imply a common enlargement for two equal-dimension
  bricks over an algebraically closed field. The comparison between
  different components remains unresolved; neither question is yet
  allocated as a numbered target. [Claim 21](../CLAIMS.md#21-brick-directed-quotients-of-two-consecutive-kronecker-quivers)
  closes all relation spaces on two consecutive Kronecker quivers:
  exactly two quotients are brick-directed, and both satisfy component
  uniqueness. Every other relation space has an explicit quotient
  with a brick cycle, so the counterexample search must move outside
  this family.
  The [support and limit argument](2026-09-10-231355-brick-limits-and-two-simple-supports.md)
  closes the common-region question on supports of at most two simple
  types over every field. A counterexample needs at least three types.
  Uniqueness of brick limits over a DVR is also proved, but it does not
  supply the missing comparison between different components.
  The [quotient analysis](2026-09-10-232240-quotients-and-corners-in-brick-geometry.md)
  permits support quotients and removal of ideals annihilating every
  brick. It does not permit unrestricted quotient or corner descent
  of the geometry questions; ordinary self-extensions are not
  preserved even by a central-nilpotent quotient.
  [Claim 22](../CLAIMS.md#22-brick-directed-geometry-in-radical-square-zero-and-under-socle-reductions)
  now closes both questions for brick-directed radical-square-zero
  algebras over algebraically closed fields. The region assertion
  also holds for elementary algebras over arbitrary fields, and for
  pairs of bricks annihilated by the radical square in any elementary
  brick-directed algebra. Removing the socles of projective-injective
  summands preserves the geometry assertions in the brick-directed
  setting. Over an algebraically closed field, a remaining failure
  of common enlargement needs an input brick of Loewy length at least
  three, on a support of at least three simple types.
  [Claim 23](../CLAIMS.md#23-brick-components-on-a-directed-tail) closes
  arbitrary relations on a parallel-arrow head followed by a directed
  tail over algebraically closed fields. Its seven-dimensional
  brick-directed example has infinitely many faithful rigid bricks
  of Loewy length three, but no projective-injective summand or
  nonzero ideal annihilating all bricks. Thus the previous reductions
  are not a classification of the positive cases. The example also
  has infinitely many nonrigid bricks and does not refute rigidity
  finiteness.
- Track the distinction between isolated open brick orbits and genuine
  fixed-dimension families; the former is the main remaining Enomoto
  obstruction in the dedicated campaign.
- Record further links between bicompactness, finite canonical labels,
  wide subcategories, and filtration finiteness when an actual result
  establishes them.
- Continue selecting from the current Auslander + ARS + recorded brick-related
  pool, retaining every exclusion. Before allocating
  a target, consult its owning ledger and the
  [settled-conjecture index](../../paper-conjecture-resolutions/SETTLED-CONJECTURES.md).
  The rigid-semibrick finiteness question and Enomoto's root-sum conjecture
  are excluded as resolved; the formal-conjecture-only index does not list
  questions.

#### Directed investigation of h-log-concavity and gamma positivity

On September 11 the owner authorized a separate attack on these two
properties after discussing the real-rootedness counterexample.
[Claim 48](../CLAIMS.md#48-radical-square-zero-gamma-positivity-and-failure-of-gamma-log-concavity)
proves gamma nonnegativity for every tau-tilting finite radical-square-zero
algebra over an algebraically closed field, including quivers with cycles
and representation-infinite cases. It also proves gamma monotonicity
under arrow and vertex deletion. A twelve-vertex witness rules out
gamma-log-concavity as a general intermediate step; its h-vector remains
strictly log-concave.

The [proof and search checkpoint](2026-09-11-202124-radical-square-zero-gamma-positivity.md)
record no counterexample to either general target. Exact finite screens
pass h-log-concavity for oriented trees through rank 12, specified Dynkin
gluing families, and all cyclic Nakayama brick polynomials in ranks 2–10.
The general h question remains open here even in radical square zero;
a gamma-negative example must lie outside the proved class. All finite
jobs completed. This adds no full-pool allocation or resolution and does
not replace the other session's Wang attack.

