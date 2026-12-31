# Thread: Extension- and summand-closed subcategories

Status: active
Active mode: theory-development program, question-driven variant (pilot)
Last updated: 2026-12-31T19:17:40+09:00 by Codex (top criterion for the Jordan–Hölder counting converse)
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Research question list: RESEARCH-QUESTIONS.md

## Paper attribution — 1 October 2026

Recent exact-dg and canonical-quotient papers provide related classification and recognition statements under explicit enhancement or orthogonality hypotheses. They do not resolve unrestricted extriangulated realization.

Statement and version comparisons: [dg](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#dg). Proofs were not audited in this update.

## Owner direction

Owner direction (2 December 2026, after the repository-wide topic discussion):
“Good, attack ` 3. Does counting simples force Jordan–Hölder in an exact category?` in general case. Be ambitious: you can settle this. So proceed.”

Interpretation (agent): pursue the simple-count implication with a finite
progenerator over any field and in arbitrary representation type. A general
proof or a counterexample with both counts and filtrations established
would settle the question.

Owner direction (8 November 2026, following the discussion of the combinatorial
balanced-diamond question): "Okay good. Begin campaign of completely settling
this question. set goal by yourself and begin!"

Interpretation (agent): pursue a full-resolution campaign on the unlabelled
finite-string JHP criterion, over every field and with arbitrary monomial
relations. A full proof or a certified JHP counterexample with a diamond
completes the target; a balanced diamond by itself does not. The stronger
no-balanced-opposed-diamond assertion is an allowed route. The
[campaign mandate](notes/2026-11-08-202858-unlabelled-jhp-campaign-mandate.md)
records scope and completion conditions. Manuscript editing and independent
audits remain outside this authorization.

Campaign outcome: [unique directed runs exclude every balanced opposed-cut
diamond](notes/2026-11-08-204456-unique-directed-runs-and-unlabelled-jhp.md),
settling the exact criterion and the stronger local assertion at proved/agent.

On 16 October 2026 the owner requested a genuinely simple criterion for
relative projectives in the full finite-string scope, comparable to the
arrow-cut criterion for intrinsic simples. Maximality was only an example,
not a prescribed approach. Absence of nontrivial elementary extensions
ending at the candidate does not meet the requested structural simplicity.
This is a directed investigation, without manuscript editing or independent
audit; a more elaborate computable reformulation is intermediate progress.
The owner then explicitly approved eliminating the auxiliary construction,
requiring a condition depending only on string combinatorics and ideally
simpler than absence of short exact sequences. Claim 40 supplies such a
word-only condition at proved/agent; aesthetic refinement is not asserted
complete or made into a further assignment.

On 16 October 2026 the owner approved investigating whether opposed-cut
diamonds can be balanced, toward removing label comparisons from the JHP
criterion. This is a directed follow-up within the full finite-string scope;
no manuscript edit or independent audit was requested.

Later on 15 October 2026 the owner approved a directed investigation toward
a more structural and aesthetically clearer JHP criterion for general
representation-finite string algebras. Use the simple/projective count as
guidance, and seek configurations of cuts and overlaps that explain failure,
beyond chosen factor vectors and tests on every elementary relation. Retain
the full all-field scope and covering-free proofs. Type-A or Nakayama examples
may illustrate general mechanisms, but are not separate research allocations.
No manuscript editing or independent audit is requested.

On 15 October 2026 the owner set the next full-scope goal: covering-free
proofs of the elementary integral K₀ presentation, the resulting
Jordan–Hölder and unique-composition-length tests, and the cone classification.
The owner explicitly approved replacing the lifted-cone formulation by a
construction directly from string occurrences, preserving the order embedding
and correspondence of intrinsic simples with extreme rays. Work over every
field and every representation-finite string algebra, with arbitrary monomial
relations and repeated occurrences. No hidden covering dependency or circular
use of the old results is allowed. Record full proofs and dependency accounts
at proved/agent, run structural checks and commit. Independent audits remain
deferred; manuscript editing and the general monoid-presentation problem are
not added to this goal. Continue on credible in-scope routes; return only on
completion, an owner dependency, or a precise obstruction with no worthwhile
continuation. This direction supersedes the previous goal's exclusion of
K₀, Jordan–Hölder and cone work.

On 15 October 2026 the owner resumed the covering-free closure goal and asked
for other routes after the overlap-pivot attack stalled. Keep the full target
and constraints below; the obstruction to that attack is not a conclusion that
all routes are blocked. The resumed investigation is developing numerical
separation rather than repeating the same pivot probes.

After completion of the simplicity proof on 14 October 2026, the owner
confirmed the next goal: a simpler covering-free proof of the local
extension-closure theorem (claim 13). For every representation-finite string
algebra over every field, with arbitrary monomial relations and repeated
arrows, closure under admissible arrow joins and both middles of admissible
overlaps must imply closure under all short exact sequences. Include necessity
and the consequence that iteration computes extension-and-summand closure.
Do not use coverings, hidden covering dependencies, or a result circularly
depending on the existing local closure theorem. Supporting numerical methods,
AR theory, graph maps, literature and targeted computations are allowed;
no particular route is prescribed. Partial families or finite checks do not
complete the goal. JHP, group/monoid presentations, simple-family recognition,
cone geometry, mutation, infinite type, non-string special biserial algebras,
and manuscript editing remain outside this goal. Record a full proof and
covering-free dependency account at proved/agent, run structural checks and
commit; independent mathematical audits remain deferred. Continue while a
worthwhile in-scope route remains; otherwise return with the precise gap,
without treating partial progress as completion.

Earlier on 14 October 2026 the owner confirmed a full-scope goal specifically for
**simple iff no allowed arrow cut**, over every field and every representation-
finite string algebra, with arbitrary monomial relations and repeated arrows.
The requested proof must avoid coverings, including hidden covering-dependent
lemmas, and should be simpler. Extension-closure classification, Jordan–Hölder,
simple-family recognition, mutation and the monoid presentation are not targets
or completion requirements of this goal. No manuscript editing is authorized.
Completion requires a coherent full-scope proof and a covering-free dependency
account, recorded at proved/agent under the standing deferral of independent
audits. Continue while worthwhile in-scope steps remain; return to the owner
if a scope change is needed or a precise obstruction leaves no worthwhile route.

On 10 October 2026 the owner excluded Nakayama- and type-A-specific
research and relative anti-exchange from further allocation. Preserve their
existing results as background, but pursue general structural questions.
This supersedes earlier permission to select those specializations as
research targets. The current run is about one hour, followed by a
self-contained report: define the mathematical objects and criteria and
explain the results, rather than repeating internal research shorthand.


On 9 October 2026 the owner made algebraically closed fields the main case
for this program: record field effects without developing them. Work in
roughly three-question batches with one commit per question. Assess routes
for their contribution to general theory; in particular reassess orthogonal
cover labels given their absence from 357 of 384 preserved D₂ covers.
Questions may be retired to open directions raised by the work, including
mutation of the extension lattice.

On 9 October 2026 the owner started a question-driven pilot of the
theory-development program for this thread (`docs/RESEARCH-MODES.md`).
Territory: extension-closed subcategories over representation-finite
algebras. The agent chooses its next question from `RESEARCH-QUESTIONS.md` without
asking per question. The exclusions and conventions below remain in force,
including the rejection of standardness as a hypothesis and the shelved
local-overlap monoid route.

On 6 October 2026 the owner requested research on the lattice of
extension-closed subcategories: classification by modules and intrinsic
simples, mutations, convex geometry, cover relations, functorial finiteness
of all such subcategories, and finiteness of the lattice itself. String
algebras are the toy playground for general structural questions. The
owner reiterated that every subcategory is summand-closed. This is a
directed investigation, not a new standalone full-resolution campaign
or manuscript assignment. The intrinsic-simple/JHP theorem remains
established at its recorded evidence level. The earlier instruction
to shelve the conditional local-overlap monoid route remains in force.

The owner then sharpened the simple-family question: seek an intrinsic
criterion comparable to cofinally closed monobricks, using information
about indecomposables and morphisms rather than first computing Filt S
or an extension closure. The formal conditions that Filt S is
summand-closed and S is filtration-irredundant are expressly insufficient
as an answer; even the latter still presupposes filtration recognition.
The existing string partition/completion criterion remains a valid
result but does not meet this stronger recognition objective. Ambient
indecomposable or brick information is allowed, as in the owner's
cofinal-closedness criterion; do not silently restrict the question to
pairwise data internal to S. The earlier singleton comparison using
isomorphic endomorphism rings does not obstruct this intended criterion.
The later general Artin-algebra characterization is recorded in Claim 45.
Claim 21 now supplies an input-only recognition criterion for finite-type
strings, and claim 25 supplies its stronger ordinary-dimension-cone
specialization for linear Nakayama algebras.

On 2 October 2026 the owner redirected the campaign to determining when
Jordan–Hölder holds and classifying intrinsic simple objects by string
combinatorics. This supersedes the earlier goal of presenting Grothendieck
monoids by generators and relations; that unresolved problem is background,
not a prerequisite or a completion requirement for the new campaign.

The new target is a direct, necessary-and-sufficient string-combinatorial
description of intrinsic simples and Jordan–Hölder for full additive,
summand- and extension-closed C⊆mod A, where A is a representation-finite
string algebra over any field, with the inherited exact structure. The
initial precise conjecture is that intrinsic simples are exactly the
selected strings admitting no arrow cut with both pieces selected. If
true, the established group-level additivity theorem makes compatibility
of recursive cuts with elementary extension relations a complete JHP test.
If false, an exact counterexample must identify the missing operation and
guide a corrected criterion. Proving the forest case again, giving only
a sufficient test, or restating the general K₀ criterion does not complete
the full target. Type-A and other structural specializations are permitted
applications, not substitutes for it. Supporting literature, scratch work,
and in-thread theory development are authorized; manuscript work, unrelated
target selection, and independent audits are not. No resource budget was
imposed. Return on resolution, an owner-dependent scope decision, or a
precise obstruction with no worthwhile in-scope continuation.

On 2 October 2026 the owner requested a bounded investigation of direct
string-combinatorial extension-closure tests for representation-finite
string, gentle, and special biserial algebras, and the relevant literature
(especially Chan–Demonet). This does not start a full-resolution campaign.

On 15 September 2026 the owner requested a dedicated thread and transfer of
claims from the Enomoto-question investigation. This thread owns the existing
investigation of extension- and direct-summand-closed subcategories, begun
with ENO-011, and its finite triangulated and embedded extriangulated variants.
The owner seeks explicit combinatorial objects and discrete recognition
procedures from finite AR data, with particular interest in Iyama's
τ-category, mesh and ladder calculations. The immediate working setting is
module categories; the broader finite extriangulated question remains in
scope. This transfer does not start a full-resolution campaign or authorize
manuscript work.

The owner then explicitly authorized a structural attack and excluded further
general-purpose algorithms for solving the weight inequalities as progress.
The target is categorical or AR-combinatorial structure of implications and
closure; the prior weight criterion may be used to check proposed results.

The owner subsequently requested all actual extension middle terms of a
prescribed pair of indecomposables, explicitly from the AR quiver alone,
and recommended Iyama's relationship paper (TAU4) for further τ-calculus.

On 16 September the owner explicitly rejected standardness as a hypothesis
for this target. Continue with arbitrary representation-finite module
categories and AR data; the mesh-category algorithm is an auxiliary special
case, not a resolution of the requested problem. The established closure
classification already has this unrestricted Artin scope. Failure of a
mesh-equivalence proof is not evidence that the desired invariant cannot be
recovered by other τ-category calculations.

The owner then explicitly redirected the work away from further
algebra-specific checks: study the general AR-only middle-term problem
for representation-finite algebras over an algebraically closed field.
The standardness exclusion remains in force. New work should establish
general categorical mechanisms and their completeness or exact obstructions,
rather than extend the benchmark families.

The owner subsequently moved the current focus from prescribed extension
middles to cokernel-extension-closed (CE) subcategories, first requesting
a catch-up on the heavily developed parallel CE theory and whether CE
supports can be determined and enumerated from the AR quiver. Keep this
AR reconstruction question here and retain general CE theory in
ce-ke-t-structures. The prescribed-middle problem remains open but is
not the current attack; the parallel CE realization program is unchanged.

The owner then requested a simpler combination of operators, analogous
to torsion Hom-perpendiculars and the torsion-in-wide description of ICE,
avoiding the separate general extension-closure test.
The owner next selected mutation from the projective generator as
the desired enumeration direction; its AR-only local steps are now explicit.

## Conventions

Subcategories are full, additive, isomorphism-closed and closed under direct
summands. A support is a set of indecomposable isomorphism classes; add S is
the associated subcategory. Extension closure means closure under middle
terms of short exact sequences, triangles or conflations in the specified
ambient structure. Closure below includes additive and summand closure.

The module theorem applies to representation-finite Artin algebras and finite
left modules, retaining both valuations in the marked AR translation graph.
The embedded extriangulated theorem concerns a full extension- and
summand-closed subcategory of a Hom-finite k-linear Krull–Schmidt triangulated
category, with finitely many indecomposables in the subcategory. Its input
includes actual AR conflations. Intrinsic τ-projective marks and
extriangulated projective marks are distinct. The triangulated
double-orthogonal claim retains its recorded algebraically closed field
hypothesis. No general realization assertion for abstract graphs is made.

## Current theory map

- [Claim 41](CLAIMS.md#41-jordanhölder-is-equivalent-to-the-projectivesimple-count-in-every-finite-type-exact-category) proves JHP iff the simple and indecomposable-projective counts agree for every Hom-finite Krull–Schmidt exact k-category of finite type, over any field, without a cotilting hypothesis.
- [Claim 42](CLAIMS.md#42-an-infinite-type-frobenius-category-has-jhp-with-two-simples-and-one-projective) shows that a progenerator does not suffice in infinite type: an explicit Frobenius subcategory of mod k[x,y]/(x²,y²) has JHP, two simples and one indecomposable projective, in characteristic zero.
- [Claim 47](notes/2026-12-31-191725-ordinary-tops-of-two-factor-extensions-and-the-counting-converse.md) gives a finite sufficient test by ordinary tops of nonsplit two-factor extensions under surjectivity on top endomorphisms, automatic in the split case.
- Equality of counts implies JHP for [nonsingular Cartan matrices](CLAIMS.md#43-nonsingular-cartan-matrix-makes-equality-of-counts-imply-jordanhölder-in-arbitrary-type) and [radical-cube-zero algebras](CLAIMS.md#44-first-syzygies-detect-jordanhölder-under-equality-of-counts). In the open general case any failure on a first syzygy requires a dependence among the [intrinsic simples annihilated by the left annihilator of J²](notes/2026-12-02-214718-which-simple-factors-can-disappear-from-a-syzygy-top.md).

The current theory includes the following structural package; evidence
levels and audit scope are recorded in the catalog:

- [Claim 40](CLAIMS.md#40-peaks-and-valleys-in-common-matches-recognize-relative-projectives) recognizes relative projectives by counting peaks and designated valleys in compatible maximal common matches of endpoint-completed strings with intrinsic simples.
- [Claim 45](notes/2026-12-31-190538-recognizing-intrinsic-simple-families-by-lifting.md) recognizes intrinsic simple families over Artin algebras using maps from the inputs and lifting against their projective presentations, including [Claim 34’s three-factor obstruction](CLAIMS.md#34-binary-input-extensions-do-not-suffice-for-simple-family-recognition).

- [Claim 33](CLAIMS.md#33-three-interval-return-configurations-characterize-relative-linear-nakayama-anti-exchange) characterizes relative anti-exchange by two return configurations in linear Nakayama subcategories; this area is now excluded from further allocation by the owner.
- [Claim 32](CLAIMS.md#32-linear-nakayama-covers-have-a-unique-least-added-interval) gives linear Nakayama covers a least added interval and an order ideal of endpoint choices; full rectangularity remains open, while hereditary blocks share an endpoint.
- [Claim 31](CLAIMS.md#31-relative-anti-exchange-permits-decomposable-binary-middles) refutes the relative binary-middle converse inside a proper A₃ exact subcategory.
- [Claim 30](CLAIMS.md#30-anti-exchange-classifies-radical-square-zero-nakayama-algebras-in-the-main-case) characterizes algebraically closed finite-type anti-exchange by radical-square-zero Nakayama factors.
- [Claim 29](CLAIMS.md#29-interval-simple-generators-support-mutation-without-full-support-reconstruction) computes linear Nakayama mutation on simple generators by crossing repairs and transitive reduction.

- [Claim 46](notes/2026-12-31-190802-mutating-simple-generators-by-the-lifting-tests-they-remove.md) determines covers and updates intrinsic simples from the old simple generators and ambient morphism data. [Claim 28](CLAIMS.md#28-completed-implication-graphs-enumerate-every-upper-cover) retains the AR-only support method and [D₄ symmetry obstructs an equivariant single-simple choice](notes/2026-10-09-230158-simple-exchange-and-symmetric-cover-labels.md).
- [Claim 27](CLAIMS.md#27-sufficient-conditions-for-numerical-simplicity-recognition) gives numerical simplicity under cancellation, unique length or for [all finite-type strings](notes/2026-12-31-191238-lifting-admissible-subobjects-through-a-degeneration.md). A general false positive in the main case must lose maps at every proper admissible cut of a nonsimple degeneration.
- [Claim 26](CLAIMS.md#26-indecomposable-endpoints-detect-intrinsic-nonsimplicity)
  reduces nonsimplicity of an indecomposable X to an exact sequence with
  middle exactly X and two nonzero indecomposable endpoints in the category.
  This holds over every Artin algebra, without representation finiteness.
  In finite type it gives a finite ambient triple table for testing simples;
  construction of that table from AR data remains open.
  Its ambient specialization C=mod A is explicitly in Ringel's Gabriel–Roiter survey; the [source check](notes/2026-11-08-202337-ringel-indecomposable-endpoints-precedent.md) distinguishes this published precedent from the relative theorem.
- [Full Hom cones](notes/2026-10-09-220055-hom-cones-and-exact-additivity.md)
  cannot replace the lifted dimension cones in claim 21: the full Hom
  columns are independent, so extremality is automatic for every support,
  and cone membership recovers only the original additive support. The
  note gives the exact Hom-coordinate form of the mesh-weight cone and
  identifies failure of exact additivity as the obstruction.
- [Orthogonal labels miss every cover above the injectives](notes/2026-10-09-224809-orthogonal-labels-do-not-cover-general-mutation.md); their open uniqueness question is retired from the general mutation route.
- [Claim 25](CLAIMS.md#25-dimension-cones-give-intrinsic-recognition-for-linear-nakayama-algebras)
  gives a direct simple-family criterion for every quotient of a linearly
  oriented A_n path algebra over any field. Form the dimension cone of
  the proposed family: its members must span extreme rays, and each
  crossing input pair with valid union must have that union in the family
  and its intersection vector in the cone. Checks on input pairs propagate
  to all concatenations, so no filtration or extension closure is computed
  first. For bound A_n with any orientation, the cone determines an
  extension-closed subcategory and its extreme rays identify the intrinsic
  simples. Ordinary dimension vectors do not support this assertion for
  general strings, as the four-simple gentle example already shows.
- [Claim 21](CLAIMS.md#21-input-overlaps-and-extreme-rays-recognize-finite-string-simple-families)
  now recognizes proposed simple families B in every finite-type string
  algebra using only substring-occurrence graphs on the input words and
  on overlap middles of input pairs. No overlap checks on a completed
  support are required: cutting an endpoint reduces every longer overlap
  to these checks. Direct occurrence cones now give a covering-free order
  embedding, with intrinsic simples corresponding to extreme-ray classes
  labelled by the same string; the earlier lifted-cone model is retained.
  This strengthens the earlier
  completion-based criterion to meet the intrinsic-recognition objective
  in the finite-type string setting; it is not a general Hom-theoretic
  characterization for arbitrary Artin algebras.
- [Claim 22](CLAIMS.md#22-cover-additions-and-the-obstructions-to-simple-exchange-and-convexity); [One cover can insert and remove m simples for every m, even with a unique length-two shortest label](notes/2026-10-09-232347-covers-insert-and-remove-arbitrarily-many-simples.md). It
  describes upper covers by minimal closures after adjoining one object.
  A cover always has a generating upper intrinsic simple, but that label
  need not be unique, even in finite-type gentle algebras. A type-A
  cover can replace arbitrarily many old intrinsic simples by one new
  simple. Anti-exchange and join semidistributivity fail already in A₃;
  meet semidistributivity fails in A₂. The A₃ lattice is not graded.
  A strictly length-increasing binary extension basis is a sufficient
  positive condition for convex geometry. Its proposed converse is
  [false in Artin scope](notes/2026-10-09-223739-anti-exchange-with-a-decomposable-middle.md):
  a five-dimensional real hereditary algebra has anti-exchange closure
  despite a nonsplit binary middle X⊕X. Scalar extension to ℂ gives
  an inward A₃ algebra where anti-exchange fails. The algebraically
  closed-field converse is now settled by claim 30.
- [Claim 23](CLAIMS.md#23-a-local-string-algebra-has-a-boolean-interval-with-no-nonzero-functorially-finite-members)
  gives a sharp infinite-type boundary. For
  A=k⟨x,y⟩/(x²,xy,yx,y²), let E consist of modules free over
  k[x]/(x²). The whole interval [0,E] is the power-set lattice on
  monic irreducible polynomials in k[t], over every field. Each nonzero
  member is neither contravariantly nor covariantly finite. Its atoms
  are generated by one intrinsic simple and are compact in the full
  lattice. Hence τ-tilting finiteness, finite simple data and compactness
  do not give the desired finiteness properties in general strings.
- [Claim 24](CLAIMS.md#24-gentle-extension-lattice-finiteness-is-exactly-representation-finiteness)
  settles the gentle finiteness question as a direct literature
  corollary: representation-finiteness, finiteness of the extension
  lattice, universal functorial finiteness, and τ-tilting finiteness
  are equivalent, over any field.

The [classification and cover note](notes/2026-10-06-230434-simple-families-covers-and-lattice-obstructions.md)
also records the complete algebraic lattice structure and distinguishes
filtration generation from extension-and-summand generation. The
[finiteness note](notes/2026-10-06-230434-finiteness-and-a-boolean-band-interval.md)
checks the Plamondon and Demonet–Iyama–Jasso inputs and explains why
the IE/ICE finiteness theorems do not extend formally to plain extension
closure. No new computation, implementation or novelty claim is made.

[Claim 20](CLAIMS.md#20-arrow-cuts-classify-all-finite-type-string-simples-and-jordanhölder)
resolves the intrinsic-simple/JHP campaign at its full requested scope:
for every representation-finite string algebra over any field and every
additive summand- and extension-closed C, intrinsic simples are exactly
selected strings with no allowed arrow cut. Repeated arrows are included.
JHP now has two unlabelled structural obstructions: a simple-pair overlap or
any diamond in a word occurrence graph; equivalently, the number of
intrinsic simples must equal the number of relative projectives. The earlier
factor-vector criterion and its unique-length variant remain available.
The [unique-directed-run proof](notes/2026-11-08-204456-unique-directed-runs-and-unlabelled-jhp.md) rules out balanced opposed-cut diamonds in full finite-string scope, so label comparison is unnecessary.

The full package now has covering-free proofs: cut-minimized mesh weights
give simplicity, and relative almost-split sequences give the integral
relations needed for the JHP and length tests. The earlier
[covering-chain proof](notes/2026-10-03-000616-cut-propagation-and-string-simples.md)
remains historical evidence. Status is proved/agent, not independently
audited or owner-checked. The three latest proof-replacement goals are complete;
other questions have their own entries in the research list.

The structural specializations remain useful. In
[type A with every orientation](CLAIMS.md#17-endpoint-graphs-classify-type-a-simples-jordanhölder-and-unique-length),
JHP means the endpoint graph of uncut intervals is a forest; unique
length means it has an integer rank function increasing by one on each
edge. For [torsion and torsion-free classes](CLAIMS.md#19-image-and-kernel-or-cokernel-closure-give-string-simples-and-jordanhölder),
JHP means the number of uncut strings equals the number of quiver vertices
used. Unique length is tested by an integer vertex weight evaluating to
one on each uncut string. Image/kernel and image/cokernel closure also
give the stronger factor-occurrence and submodule-occurrence descriptions
of simples, including in string-only subcategories beyond finite type.
[Claim 18](CLAIMS.md#18-arrow-ranks-give-cut-criteria-for-intrinsic-simples)
now allows an arrow and its inverse to occur once each, retaining its broader
infinite-support scope and its thin-string result even when C contains bands;
the [direct two-occurrence proof](notes/2026-10-14-203527-covering-free-cuts-with-two-arrow-occurrences.md)
also gives covering-free simplicity for every finite-type quadratic string algebra.
The [cut-minimized mesh-weight proof](notes/2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md) now establishes full-scope covering-free arrow-cut simplicity at proved/agent; it uses general finite-type mesh separation and direct string meshes, not the unresolved stronger endpoint-preserving cut extraction.

The [binary chain theorem](CLAIMS.md#15-binary-extensions-generate-extension-order-and-grothendieck-monoid-relations)
and [integral elementary K₀ presentation](CLAIMS.md#16-elementary-presentations-for-string-grothendieck-groups-and-forest-monoids)
are established; relative almost-split sequences now give a covering-free
proof of the integral presentation and the complete JHP/unique-length tests.
The elementary monoid presentation is proved on forests
but remains open for arbitrary representation-finite string algebras;
it is background, outside the completed campaign target. The
[mixed-extension example](notes/2026-10-02-225406-mixed-extension-and-monoid-frontier.md)
still rules out treating every prescribed extension middle as one
elementary move. The stronger intermediate-cut Hom-order statement is
also unproved and is not needed for the new result.

[Claim 13](CLAIMS.md#13-arrow-and-overlap-closure-recognize-finite-string-extension-closure)
settles local recognition for every representation-finite string algebra
over any field, including all representation-finite gentle algebras.
A string support is extension-closed exactly when it contains the middle
of every admissible arrow extension and both middles of every admissible
overlap extension, checking all original relations. Iteration computes
extension-and-summand closure. The
[proof](notes/2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md)
uses finite covers without short cycles, gentle algebras mapping onto the
local forest quotients, and binary detection. It handles linear
combinations of extension classes and arbitrary characteristic.
Claim 13 now has a [full covering-free proof](notes/2026-10-15-183519-covering-free-local-closure-by-lifting-tests.md) at proved/agent: graph-map lifting tests isolate elementary rank-additive components, eliminate negative mesh certificates, and let cut-minimized weights handle every extension and closure iteration.
The earlier covering-based note also refutes the strings-only criterion for non-string special
biserial algebras by an explicit representation-finite example with a
required extra projective-injective middle.

Arrow concatenation alone fails already for two overlapping intervals
in A₃. The [earlier source comparison](notes/2026-10-02-214228-string-closure-local-moves-and-two-summand-test.md)
identifies Chan–Demonet's factor-and-concatenation torsion sets and the
weaker concatenation closure in the biclosed-set literature.
[Claim 14](CLAIMS.md#14-two-summand-graph-map-comparisons-recognize-finite-string-extension-closure)
retains an alternative Hom-table test for representation-finite string
algebras over an algebraically closed field: one- or two-summand Hom-order
candidates suffice, and graph maps compute all Hom dimensions. Given the
indecomposable and Hom tables, constructing those implications takes O(n⁵)
integer comparisons. These results have status proved/agent; no independent
audit, new implementation, or novelty claim is asserted.

[Claim 12](CLAIMS.md#12-ar-data-determine-ce-supports-and-their-downward-cover-enumeration)
answers the CE question by an operator construction over every field,
without standardness or the general extension-closure test. The
[cokernel closure formula](notes/2026-09-16-153852-cokernel-closure-and-ext-projective-fixed-points.md)
is c(M)=Fac_(tors M) M. If p(C) consists of the objects in C with
Ext¹(-,C)=0, then C is CE exactly when C=c(p(C)); the supports
R=p(c(R)) biject with CE supports via c. Ordinary Hom perpendiculars,
costable Hom vanishings and approximation kernels compute these operators.
This is not a formula using only ordinary Hom perpendiculars: taking
a left Hom perpendicular inside an ambient torsion class still gives
an ambient torsion class. The existing CE full-generator cover theorem
also gives an AR-only downward algorithm through the same relative
quotient test. These are proved/agent results, not an implemented
enumerator or a new silting-realization theorem.

The [generator-only mutation algorithm](notes/2026-09-16-171244-ce-mutation-on-full-generators-from-ar-data.md)
starts at the basic projective generator and obtains the full CE Hasse
quiver. At M and V=M/M_i, a minimal right-add V approximation of M_i
tests legality: mutation is allowed unless it is epic with kernel in
tors M. A minimal left-add V approximation a then gives the next full
generator basic(V⊕coker a). The steps need no full category-support
reconstruction or extension-closure test. Both approximation operations
are AR-computable; the completeness input is the existing CE cover theorem.

[Claim 11](CLAIMS.md#11-ar-pullback-lowers-the-defect-and-has-numerical-lifting-criteria)
gives a general descent: pulling a nonsplit extension ending at an
indecomposable V along its AR sequence replaces (E,V) by
(E⊕τV,θV) and subtracts e_V from the defect. The reverse step is exact
when the AR pullback on Ext is surjective, a condition computed from Ext
dimensions and [U:τV], or when the descended defect vanishes at τV.
Every actual extension admits finite AR descent with split-identity
cancellations. General reversibility remains open: the descended middle
must occur inside the image of a particular Ext pullback map, not merely
somewhere in the target Ext space. This incidence condition remains an
obstruction for prescribed middles. The proof uses no standardness hypothesis.

The [irreducible-component reduction](notes/2026-09-16-151522-irreducible-components-of-the-ar-lifting-obstruction.md)
makes this obstruction more explicit. For a fixed descended extension
0→U→M --q→ B→0, its endpoint-automorphism orbit lifts precisely when
the image of Hom(τV,q) in Irr(τV,B) contains an element invertible in
every block of End(B)/rad. The corresponding subspace of End(B) has
codimension δ′(τV). The test uses only the irreducible components of
q, but reconstructing the attainable subspaces from AR data and the
object triple remains open; codimension alone does not settle it.

[Claim 9](CLAIMS.md#9-ar-quotient-flats-determine-defect-supports-and-their-class-counts)
gives a new AR-only construction without standardness: quotient τ-ladders
compute the flat lattice of the factorization subspaces in stable Hom(τ⁻U,V).
Over infinite split fields its flats are exactly the zero sets of extension
defects. Over a finite split field, Möbius inversion counts extension classes
with each zero set and detects which flats occur. A realized flat with a
unique necessary middle candidate certifies that candidate; a local quotient
Hom bound of one gives an explicit sufficient condition for uniqueness.

[Claim 10](CLAIMS.md#10-completion-flats-detect-saturated-extension-defect-ranks)
adds a test of positive ranks. Completing an extension with an injective
envelope or a projective cover gives two further exact sequences. Their
defects are the complements of the original defect in its Ext and stable-Hom
bounds, so their zero sets must pass the flat tests for their new endpoints.
All terms and tests are AR-computable, without standardness or
self-injectivity. A unique surviving candidate in a realized original flat
is certified; general sufficiency of these extra tests is open.

The [complete D₃ graph calculation](../../results/extension-closed-subcategories/ar-completion-flats.md)
decides all 2,304 ordered pairs on the 48-vertex standard/nonstandard graph.
The completion tests resolve all five initially ambiguous flats, each for
nonrigid end terms. All 4,909 flats have unique surviving middles and occur
over F₄, and over any infinite split realization of this graph. A direct
QPA census independently checks all 256 classes of one ambiguous pair in
both forms; the full-pair conclusion uses the AR calculation and the proved
singleton criterion, not an independently enumerated full QPA table.

The [complete D₂ calculation](../../results/extension-closed-subcategories/ar-defect-flats.md)
decides every flat for all 400 pairs on the preserved standard/nonstandard
graph. It reconstructs the full F₂ and F₄ tables, including all 30 F₄
entries missed by approximations, and rejects the earlier 15 extra candidates.
Thus those D₂ cases are settled. The same report gives explicit E₇ extensions
with distinct middles and the same defect support, so support uniqueness is
not automatic. The higher-rank step remains open when the known criteria
do not decide a flat. The E₇ witness itself is covered by the rigid theorem.

[Claims 7–8](CLAIMS.md#7-approximation-defects-give-exact-ar-only-extension-reconstruction)
now give actual extension reconstruction without standardness. In full
Artin scope, if the incoming defect vanishes on the summands of a candidate
middle E, its epimorphism must be a minimal approximation from the complement
of the defect support. The existing AR algorithm reconstructs E and its
kernel exactly; there is a dual construction. Enumerating the additive
supports therefore produces a precisely characterized family of actual
extensions. An [elementary D₄ example over ℂ](notes/2026-09-16-081502-extensions-missed-by-all-approximation-supports.md)
has a genuine middle E with End(E)=ℂ but dim Hom(E,V)=dim Hom(U,E)=2.
It is missed by every support in both approximation constructions, so
enumerating all supports is incomplete even over an algebraically closed field.

Over an algebraically closed field, for rigid end terms U,V, the condition
h_E≤h_U+h_V with equality at U and equal ordinary K₀ class is necessary
and sufficient for 0→U→E→V→0. This is a complete discrete AR-only
algorithm for those pairs, using Bongartz's quotient lemma and finite-type
Hom order. No standardness is assumed, and other indecomposables need not
be rigid.

The [D₂ verification](../../results/extension-closed-subcategories/ar-extension-realization.md)
compares complete ordered extension tables for the standard D(2)' and genuine
nonstandard D(2) forms over F₂ and F₄. At each field all 400 pair tables
agree between the two forms. Approximation reconstruction gives 360 nonsplit
entries: all such entries over F₂, but only 360 of the 390 over F₄. The
remaining 30 demonstrate the approximation method's incompleteness. This is finite
computational evidence, not a general invariance theorem. The
[proof and source audit](notes/2026-09-16-080548-ar-realization-by-approximations-and-rigid-endpoints.md)
also gives necessary quotient-hammock bounds on arbitrary defects.

[Claim 4](CLAIMS.md#4-binary-implications-classify-extension-closed-module-supports)
now gives a binary implication basis for every representation-finite Artin
algebra, with at most n(n+1)/2 grouped rules. The categorical reduction is
stronger in scope: over any Artin algebra, extension closure of an additive
summand-closed subcategory can be checked on extensions with indecomposable
end terms. Its proof minimizes middle-term length and then the endomorphism
length of the sum of the end terms; it does not use mesh weights.

For finite type, [pairs of Hom hammocks](notes/2026-09-15-222757-binary-extension-implications-and-hom-hammocks.md)
construct the basis directly: enumerate nonnegative module multiplicities
below h_U+h_V in Hom order with equality at projective rows. All choices
are bounded by the composition factors of U⊕V. These rules are valid by
the existing Artin Hom-order argument and complete by binary detection.
The construction uses integer ladders and bounded module decompositions,
without solving the weight inequalities. Its forward closures match all
4,240 preserved supports in four finite graphs. The pair-table size is
quadratic; its construction time is not claimed polynomial.

The [actual-middle-term investigation](notes/2026-09-15-224705-actual-extension-middle-terms-from-ar-data.md)
separates that closure table from oriented extensions of a prescribed pair.
Over a fixed finite or algebraically closed field, when the category is the
additive hull of its ordinary split mesh category, composing mesh paths and
testing Hom ranks gives a finite exact middle-term algorithm (claim 5).
Without a fixed field, split Dynkin D₄ has identical marked AR graphs over
F₂ and F₄ but different actual middle-term tables (claim 6). The D₄/F₂
example also shows that the Hom-hammock candidate table can be strictly
larger than the actual extension table. The closure theorem is unaffected.
TAU4's radical, Nakayama-pair and rejection recursions do not by themselves
supply the arbitrary-map rank calculation needed here.

[Claim 1](CLAIMS.md#1-finite-ar-meshes-determine-extension-closed-supports)
settles ENO-011 in full Artin scope at proved/agent. Closed supports are the
zero sets of nonnegative weights satisfying every nonprojective mesh
inequality. Selected signed circuits of the mesh matrix augmented by
negative coordinate columns give a finite implication system that computes
closure in one pass and recovers all minimal forcing premises.

For recognition of an individual support, the
[integer mesh elimination procedure](../enomoto-questions/notes/2026-09-15-214116-integer-mesh-elimination-for-extension-closure.md)
cancels one vertex at a time and returns integer mesh certificates forcing
new vertices. Iteration computes closure. It is a specialization of
Fourier–Motzkin elimination; neither a polynomial bound nor a new local
τ-ladder theorem is asserted. The existing verification covers all 4,240
supports in four previously certified finite AR graphs; this finite scope
is separate from the general agent proof.

[Claim 2](CLAIMS.md#2-ar-mesh-weights-detect-extension-closure-in-finite-embedded-extriangulated-categories)
gives the corresponding mesh-weight criterion for the embedded
extriangulated setting. A valued τ-quiver together with extriangulated
projective marks suffices when the underlying category is a τ-category;
the τ-quiver alone need not specify extension closure.
[Claim 3](CLAIMS.md#3-double-hom-orthogonals-compute-finite-triangulated-extension-closure)
retains the independently useful double Hom-orthogonal description in the
finite triangulated setting. All catalog claims have status proved/agent.

The [cone and implication interpretation](../enomoto-questions/notes/2026-09-15-210144-extension-closure-implications-and-type-a-topologies.md)
uses coordinate faces and signs of nonnegative mesh combinations. Testing
individual AR implications alone need not suffice. The same note records
Mazorchuk's type-A interval criterion as convex topologies on contiguous
blocks of a chosen support for uniformly oriented type-A modules, and the
Ptolemy-diagram model for type-A cluster categories. These geometric models
retain their special hypotheses.

The [τ-calculus comparison](../enomoto-questions/notes/2026-09-15-212603-tau-ladders-hammocks-and-extension-closure.md)
identifies the circuit construction after passing to ladder-computed Hom
hammocks. If a module support contains all projectives, approximation kernels
and costable Hom ladders give a direct extension-closure test; there is a
dual test for supports containing all injectives. Arbitrary supports require
injectivity of approximation-induced Ext¹ maps. A kernel-only test can fail.

## Evidence and implementation

The [claim catalog](CLAIMS.md) links the full proofs and source audits.
Previously cited notes, experiments, result reports and certificates retain
their existing paths. The [ownership handoff](notes/2026-09-15-215427-thread-ownership-migration.md) records
the catalog transfer and renumbering; future extension-closure notes belong
in this thread.

The shared [finite AR library](../../lib/finite_ar_reconstruction.py) provides
`FiniteARGraph.extension_closure_test`, `extension_closure_elimination_test`
and `extension_closure_support`. Its approximation operations remain shared
with the Enomoto investigation. Existing verification reports cover
[mesh weights](../../results/enomoto-questions/eno011-extension-check.md),
[signed circuits](../../results/enomoto-questions/finite-ar-circuit-implications.md)
and [integer elimination](../../results/enomoto-questions/finite-ar-mesh-elimination.md).
Those associated certificates remain under `data/enomoto-questions/`.
The [binary Hom-hammock experiment](../../experiments/extension-closed-subcategories/binary_hammock_implications.py)
and [verification report](../../results/extension-closed-subcategories/binary-hammock-implications.md)
record the new basis, with output
`data/extension-closed-subcategories/binary-hammock-implications.json`.

## Cross-thread ownership

- [Enomoto questions](../enomoto-questions/LEDGER.md) retains the 57-question
  overview and ENO-011 answer mapping, approximation and weak-kernel
  reconstruction, and the unrestricted AR non-determination boundary.
- [OP invariance](../op-invariance/LEDGER.md), claims 32–33, owns the normalized
  Hom, quotient-ladder and finite module reconstruction machinery used here.
- The [triangulated embedding thread](../extriangulated-triangulated-embedding/LEDGER.md)
  studies existence of embeddings; the embedded theorem here assumes one.

## Current opportunities

This thread runs the question-driven pilot: work is chosen from
[`RESEARCH-QUESTIONS.md`](RESEARCH-QUESTIONS.md). The earlier opportunity map, with its open
routes and boundaries, is preserved verbatim in the
[pre-pilot note](notes/2026-10-09-215445-opportunities-before-question-pilot.md)
as background.
