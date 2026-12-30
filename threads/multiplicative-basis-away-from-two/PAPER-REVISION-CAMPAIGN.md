# Campaign mandate: full manuscript refactoring and delegation

Date: 2026-08-29T09:48:15+09:00
Owner approval: approved in conversation on 2026-08-29
Execution status: completed on 2026-08-29
Completion evidence:
whole-manuscript editorial closure
and [final campaign and layout checkpoint](notes/2026-08-29-132835-campaign-completion-and-introductory-table-rules.md)

## Exact target

Revise the 68-page discussion draft in
`paper/multiplicative-bases-away-from-two/` into a paper-ready,
human-readable proof of the following results over an algebraically closed
field of characteristic different from two:

1. every finite-dimensional representation-finite algebra has a normed
   multiplicative basis;
2. the basis restricts to a basis of every radical power;
3. for a basic algebra, the ray-basis map is an algebra isomorphism;
4. rectangular matrix units give the corresponding result for an arbitrary
   algebra; and
5. in the basic case, the module category is equivalent to the additive mesh
   category of its Auslander--Reiten quiver.

This campaign refactors and delegates the established proof.  It does not
seek a new theorem or a different global proof.

## Audience and paper promise

The intended reader is a representation theorist familiar with
finite-dimensional algebras, quivers with relations, and standard
Auslander--Reiten theory, but not assumed to know ray categories, the BGRS
structure theory, or its specialized vocabulary.

The paper promises a self-contained replacement for the specialized BGRS
normalization and ray-category structure theory in characteristic different
from two.  It may cite standard textbook representation theory and exact
standard tau-category results, and it may delegate a completely bounded
finite exhaustion to a public exact checker.

## Fixed mathematical boundary

- Standard textbook Auslander--Reiten theory at the level of
  Auslander--Reiten--Smaloe or Assem--Simson--Skowronski may be cited.
- BGRS, Bongartz, Bongartz--Gabriel, covering theory, and specialized contour
  or ray-category structure theorems may not be load-bearing black boxes.
- Iyama's radical-layer, associated-graded mesh, and finite-realization
  results may be used only after their exact statements, hypotheses, and
  conventions have been matched to the application.
- The tracked local-obstruction checker may replace the bounded exhaustion in
  Sections 4, 6, and 7.
- The human paper must still prove reduction from an arbitrary contour to a
  certified occurrence, survival of the displayed paths, the nine semantic
  terminal conditions, and the two arbitrary-length bridge arguments.
- Characteristic two, penny-farthing classification, and new Lean
  formalization are outside scope.
- No submission package or external publication action is authorized.

## Main-text and appendix boundary

The main text retains:

- all unbounded reductions;
- every arbitrary-target and quotient-survival argument;
- the reusable Hom-retraction and occurrence-transfer mechanism;
- the nine semantic terminal facts required by the checker;
- the structural reduction to folds, bridges, and diamonds;
- contour-function exactness;
- basis construction and Morita transport; and
- the ray-specific projective corner of the mesh comparison.

The appendix retains only the mathematical interface and reproducibility data
for the complete finite certificate.  The 26-source inventory and machine
implementation belong in the public script rather than in a row-by-row table
in the main text.

The target length is approximately 45--49 pages.  This is a soft budget:
complete human interfaces and readable proofs take precedence over pagination.

## Revision route

The campaign proceeds in the following order.

1. Record the exact dependency and delegation map before deleting prose.
2. Replace the invalid zero-product occurrence in Lemma 4.2.
3. Centralize occurrence transfer, human terminal facts, and finite
   certification in Section 3.
4. Refactor Sections 2--8 around extracted common lemmas and the common
   certificate interface.
5. Delegate standard Morita, radical-layer, mesh, and realization material to
   exact literature results while retaining every ray-specific bridge.
6. Rebuild the abstract, introduction, organization, conventions, dictionary,
   examples, figures, and section transitions after theorem numbering is
   stable.
7. Run all mathematical, computational, vocabulary, compilation, editorial,
   and regression gates.

Each structural stratum ends with a coherent commit.  If compression exposes
a mathematical gap, the campaign stops compressing that argument, records and
repairs the gap in this thread, and integrates only the repaired proof.

## Review policy

At the owner's explicit direction, this campaign omits the continuous
forward-blind-reader stage.  No writer-side audit or previous partial reader
report may be represented as that evidence.

After the integrated refactor, use one fresh skeptical-editor review focused
on necessity, duplication, delegation accuracy, and exact mathematical
referents.  Adjudicate every actionable item and run a fresh bounded
regression on the resulting repair clusters.  These are not substitutes for,
or retrospective claims about, a continuous first-reader review.

## Validation and completion

The campaign finishes only when current evidence establishes all of the
following:

- the repaired Lemma 4.2 source is present and the invalid source is absent;
- every proof block has an explicit human, certificate, literature, extracted,
  or deleted status;
- every certificate invocation supplies its human completeness bridge;
- every imported theorem is stated at the exact strength used with a precise
  locator;
- no deleted argument leaves an orphan reference or unstated dependency;
- the complete local-obstruction checker passes;
- relevant support tests pass;
- the vocabulary reports match the final prose and every flag is adjudicated;
- LaTeX compilation has no undefined references or citations and all changed
  diagrams or tables needing visual inspection have been inspected;
- the skeptical-editor findings and bounded regression are closed at their
  literal scopes; and
- the ledger and writing state describe the exact final revision.

The evidence status of the mathematics remains at most `proved/agent` until
the owner checks it.

## Return conditions

Continue autonomously unless one of the following occurs:

- an exact literature theorem fails to match the needed conventions and
  replacing it would materially change the proof architecture;
- the certificate interface requires a new unproved arbitrary-target theorem;
- a proposed cut would change the theorem package, intended audience, or
  self-containedness contract; or
- a genuine mathematical obstruction remains after reasonable repair.
