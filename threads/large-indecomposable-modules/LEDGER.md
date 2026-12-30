# Thread: Large indecomposable modules

Status: complete; published as [`arXiv:2611.06325v1`](https://arxiv.org/abs/2611.06325v1) and [`hexagon:2610.00179v2`](https://hexagonmath.org/2610.00179v2) (Palomar `PALOMAR-2026-11-06-000009`)
Active mode: none
Last updated: 2026-12-21T09:29:18+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Source register: [`SOURCES.md`](SOURCES.md)
Current citation audit: r55, commit b9c1b3887; whole-manuscript coverage, partial because the Fernández-Alonso–Gavito–Pérez-Terrazas journal locator remains access-blocked. Correct two Bongartz Lemma 4 references to Lemma 5 and the BPS domain to finite-dimensional modules; other clarifications are in the report. All new manuscript treatments remain proposed; no paper files changed.
Active state: none
Publication: r74 is [arXiv:2611.06325v1](https://arxiv.org/abs/2611.06325v1) (2026-11-05) and [hexagon:2610.00179v2](https://hexagonmath.org/2610.00179v2); the arXiv source `main.tex` equals r74 byte for byte.
Current formalization audit: r70 and standalone commit 5f9d672.
The full counting corollary is formalized; a separate Lean-checked audit
consequence improves the exponent bound to `max(30, 3 dim_k A + 3)`
([Claim 1](CLAIMS.md#1-large-kronecker-embeddings-and-prescribed-infinite-dimensions)).
The report also gives paper-side simplifications and coverage limits;
no manuscript edits or owner checking are implied.
Current embedding proof: [consolidated proof from finite Hom control](notes/2026-09-22-102825-consolidated-large-embedding-from-finite-control.md), proved/agent; [developing-agent mathematical audit](notes/2026-09-22-102825-audit-of-finite-control-embedding-proof.md) completed; independent audit pending
Current dimension proof: [short proof by permutation covers](notes/2026-09-20-194020-prescribed-dimensions-by-permutation-covers.md), proved/agent; independent audit pending
Earlier frozen mathematical proof: [proof v2](notes/2026-09-12-103822-frozen-mathematical-proof-v2.md); v1 [audit](notes/2026-09-12-101053-audit-of-frozen-proof-v1.md) corrections incorporated; v2 revisions checked by the revising agent

## Owner direction

On 2026-10-09/10 a fresh pair on r37 gave the first continuous-reader PASS
(FR-R37A); revision r38 repairs the remaining local findings (delta passes)
and sets the owner's author block and date. Claim statuses are unchanged.

On 2026-10-09 the owner had a fresh pair run on r36 (both FAIL) and chose
an existence form of Theorem A; revision r37 applies it with the review
repairs, and its regression passes (DR-R37B). Claim statuses are unchanged.

On 2026-10-09 the owner ran the final first-reader and skeptical-editor
pair on r35 (both FAIL), decided the open choices, and authorized revision
followed by delta review only. Revision r36 applies the repairs; its delta
regression passes (DR-R36A, DR-R36B).

On 2026-10-04 the owner authorized implementing every proposal of the
citation audit and a Related work subsection. Revision r35 applies them;
its delta regression passes (DR-R35E). The repairs remain attribution and context; claim statuses are
unchanged. Details are in the manuscript's writing state.

On 2026-10-04 the owner requested a citation audit of the live paper,
under the default of findings and proposed corrections only. The
r34 citation audit
and its completion and correction
now complete the identified source comparisons. The first note's completion
claim was premature. The correction checks the graded-ring precedents,
Simson's arbitrary-module embeddings, and the remaining related-paper leads;
repairs were proposals at that checkpoint; r35 subsequently applied them
as recorded above. Those audits did not edit the manuscript or change proof
status.
The owner clarified that identified relevant papers must be fully compared;
only a precise further question requiring substantial new mathematics may
remain open after comparison, not unfinished source reading.

On 2026-10-03 the owner requested fresh parallel first-reader and
skeptical-editor reviews of r29, then authorized revision. Revisions r30--r32
rebuild the introduction under the concise-introduction direction, delete
Theorem A(3), state Theorem A for every embedding constructed as in Bongartz's
proof with a pointer to Theorem 5.1, which states the exact form (every
Phi F_{B,fin} with F_{B,fin} from Theorem 3.10). This universal form follows
from the existing proof; it is proved/agent and was not separately audited.
Whole-paper reviews of r31 failed; the final r32 repairs pass delta
regression. After fresh reviews of r32 (both FAIL, local findings), r33
repairs them and passes delta regression. On 2026-10-04 fresh full
reviews of r33 (both FAIL, local findings) led to r34; its delta regression
passes after one repair (DR-R34A FAIL on F10, DR-R34B PASS). The owner
directed to stop after this delta review. Details are in the manuscript's
writing state.

Later on 2026-09-29 the owner requested a fresh review of r26 under the
paper-writing harness without writer revision, then authorized revision,
a skeptical-editor review and a further revision. Revision r27 implements
that route; its fresh continuous regression passed. The owner then asked to
commit at every checkpoint and to revise according to that final reader;
revision r28 does so, and r29 renames the headings and removes engineering
vocabulary at the owner's request; both are closed by delta regressions. Mathematical content and
claim status are unchanged.

On 2026-09-29 the owner authorized revision of the TeX using the consolidated
embedding proof, following the paper-writing skill except that no subagent
review should be launched. Revision r26 implements that integration. The
explicit review exception is recorded in the manuscript's writing state;
writer checks are not independent review or owner checking. The September 22
audit-and-consolidation task had deferred manuscript revision; the present
request supplies that authority. No impossibility claim about further
simplification is intended. Independent mathematical audits remain deferred
under the current owner direction in standing research conventions.

Later on 2026-09-20 the owner authorized a similar autonomous
theory-development program for the embedding theorem itself. Retain the
full embedding statement, including reflection for arbitrary decomposable
objects, and seek a shorter proof or a different route. The same
diminishing-return condition applies. This is mathematical research in the
existing thread, without new manuscript-edit authority.

On 2026-09-20 the owner authorized an autonomous theory-development program
to simplify the proof of BT3, preferably retaining existence in every
prescribed infinite dimension. The stronger Kronecker representation-embedding
theorem is not a required target. Methods need not follow Bongartz's route.
Continue while credible further simplifications or alternative routes offer
worthwhile gain, and return when their expected gain becomes small or precise
obstructions prevent further progress. Work in this existing mathematical
thread; this program does not itself authorize manuscript revision.

On 2026-09-13 the owner authorized a fresh manuscript reconstruction around
the large representation embedding, with prescribed infinite dimensions as a
corollary, explicit attribution of the constructions to Bongartz, and citation
of the finite-dimensional and structural results instead of reproving them.
The owner accepted preserving r17b and selectively reusing needed proofs.
The provisional title is Representation embeddings and the third Brauer--Thrall
conjecture. The writer must not launch subagents; independent review remains
assigned to the other agent.

On 2026-09-13 the owner authorized a bounded mathematical attack on extending
Bongartz's specific representation embeddings to arbitrary-dimensional
modules, with proof simplification as the purpose. Record mathematical
results in notes; that mathematical attack itself did not authorize manuscript
edits. The subsequent manuscript reconstruction is authorized above.

Preserve and organize the large-indecomposable theorem for potential
publication. On 2026-09-06 the owner authorized this dedicated thread and
the transfer of its claim, proof, literature assessment, and source
records from [`fd-atlas-problem-resolution`](../fd-atlas-problem-resolution/LEDGER.md).

On 2026-09-09 the owner authorized a bounded attempt to replace the band
case's auxiliary coverings with a direct block-matrix argument, retaining
exact infinite dimension and the uniform radical bound. The resulting proof
is recorded below. The owner subsequently authorized the primitive-band
simplification as pre-paper mathematical work. After the literature shortcut
audit, the owner authorized manuscript revision, vocabulary audit, and prose
repair. The writer must not launch subagents; another agent is assigned the
independent review. After reading the r9 exposition report, the owner approved
an eight-section reorganization with subsections throughout the longer
sections, a three-step matching-components proof, and whole-paper exposition
repairs. Revision r10 implements that design.

On 2026-09-10 the owner authorized a mathematical attack on further proof
simplification and recording the results in notes, explicitly excluding
paper and exposition work from this task.

On 2026-09-11 the owner clarified that further simplification should
shorten the full proof, rather than develop additional special cases,
and authorized the direct two-extension construction for both
distributive branches.

Before TeX revision, the owner requested a frozen standalone Markdown
version of the current full proof for a mathematical auditor. Version v1
and its independent audit remain preserved. On 2026-09-12, after discussing
the audit, the owner authorized revising the frozen proof to prepare for
manuscript integration. Version v2 incorporates the audit corrections. The
owner then explicitly authorized loading both paper skills and integrating
that argument into the TeX manuscript; revision r11 implemented this request.
After the continuous r11 exposition review, the owner accepted the writer’s
assessment and authorized the focused exposition repairs implemented in r12.
After comparing all four completed r12 reviews, the owner emphasized repairing
compression and ambiguous wording and authorized the whole-manuscript exposition
revision drafted as r13. Independent review remains assigned to the other agent.
The owner subsequently found the framing prose of r13 still unreadable and
authorized staged revision, beginning with the abstract and introduction only.
The owner accepted the r14c abstract/introduction, then authorized a proof
overview diagram and merger of Sections 2 and 3 beginning with Kronecker
bricks, revised transitions, and relocation of the common-kernel lemma beside
its use. Revision r15 drafts that bounded structural change. The owner then
authorized a simpler tikzcd introduction figure and fresh local algebra
assumptions in Section 2 only; r16 drafts those changes. After asking the
writer to follow Haruhisa Enomoto's use of explicit numbered parts, the owner authorized
numbered clauses in four Section 2 passages. Revision r17 organizes the walk,
locally bounded and covering definitions and the convexity lemma accordingly.
Later section reorganization remains a subsequent stage. Mathematical arguments and claim
status are unchanged.

This thread owns the theorem and subsequent mathematical and publication
assessment records. The FD Atlas thread retains the frozen
[conjecture](../fd-atlas-problem-resolution/QUESTIONS.md#fda23-002-enough-large-indecomposable-modules)
and its [scope-sensitive status](../fd-atlas-problem-resolution/status/FDA23-002.md).
The [union campaign](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md)
retains its mandate and the seventh-target checkpoint.

## Conventions

- Algebras are finite-dimensional over a field k. The embedding in Claim 1
  assumes k algebraically closed, with no characteristic restriction.
- Modules may have arbitrary vector-space dimension. They are left
  modules unless stated otherwise; applying the theorem to the opposite
  algebra gives the right-module assertion.
- A brick is a nonzero module with endomorphism algebra k. All direct
  sums and vector-space dimensions are algebraic, with the usual axiom
  of choice.
- Proof status and publication novelty are separate. The embedding remains
  `proved/agent`, without owner checking. Manuscript proof audits are preserved
  with the earlier drafts; the current
  writing state
  records integration checks, exposition revisions and review status. Novelty is
  plausible on the recorded search, not certified.

## Current theory map

[Claims 15–18](CLAIMS.md#15-exact-count-over-arbitrary-fields-and-maps-between-arbitrary-sums)
record the [proof audit of hexagon:2612.04906v1](notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md).
Over every field k, in infinite type there are exactly |k|^κ indecomposable
classes of each infinite dimension κ on either side. This resolves
[FDA23-002](../fd-atlas-problem-resolution/status/FDA23-002.md) at
`proved/literature`. The source also controls arbitrary direct sums and
prescribes thresholds and periods for powers. Maximal families with local
endomorphism rings exist over perfect fields or for κ ≥ |k|. The remaining
locality question concerns imperfect fields and κ < |k|. The written
proof supplies the imperfect-field input left conditional in the reported
Lean development. Claim 1 retains its separate embedding statement.

The [consolidated embedding proof](notes/2026-09-22-102825-consolidated-large-embedding-from-finite-control.md)
retains the entire source category, exactness, reflection of all isomorphism
classes, preservation of arbitrary indecomposables, filtered colimits and
infinite dimensions, agreement with the chosen finite Bongartz functor,
and the uniformly nilpotent Hom-ideal refinement. Claim 14 transfers
uniform finite Hom control to arbitrary modules. Claim 13 cancels arbitrary
multiplicities of the finite simple image. The transfer uses finite
presentation and does not require monic target transition maps.

The [mathematical audit](notes/2026-09-22-102825-audit-of-finite-control-embedding-proof.md)
found no mathematical error in the three September 20 proof notes and
rechecked their finite source inputs. This was a new checking pass by the
developing agent, not an independent-agent audit. Consolidation selects
the elementary band argument and one common matrix lemma for both
distributive cases, retaining the sharper largest-fibre exponent. It also
removes the separate arbitrary-dimensional winding-relation check: the
chosen finite functor already takes values in mod B, and its filtered
colimits remain B-modules. The note has about 2,600 words including source
locators and provenance. This is a mathematical dependency reduction, not
a revised PDF page count. Claim statements remain proved/agent.

The [one-relator proof](notes/2026-09-20-210312-large-embedding-by-finite-control-and-one-relator-covers.md)
remains a valid alternative at proved/agent status, with its two additional
group-theoretic inputs. The selected proof does not use them. Earlier
notes remain unchanged. No further concrete deletion survives the audit
without removing a needed argument or adding a new external input;
further simplification remains possible. Independent audit and novelty
assessment remain separate. The consolidated argument is now integrated in
revision r26 of the TeX and PDF; no thread park or closure is inferred.

The [shorter dimension proof](notes/2026-09-20-194020-prescribed-dimensions-by-permutation-covers.md)
realizes every infinite dimension over every algebraically closed field and
retains a uniform nilpotent endomorphism radical. Both distributive branches
use one descent lemma for finite-support bricks. A finite permutation cover
places the band on an actual cycle; a marked source excludes nonidentity
translate isomorphisms. This removes matching components, primitivity and
cycle-symmetry analysis from the dimension proof. Only the finite fully
faithful concealed embedding is extended. The stronger embedding theorem's
arbitrary Hom retractions and simple-summand cancellation are unnecessary.
The finite structural alternatives remain inputs. The new note is about
2,000 words; this is not a revised-manuscript page count. Its descent method
and basic finite-cover idea come from the original September 6 proof, with
a simpler direct permutation construction. Status: proved/agent, checked by
the developing agent; no independent audit or manuscript integration.

The [dimension-program assessment](notes/2026-09-20-194020-proof-simplification-results-and-remaining-obstructions.md)
returns at diminishing expected simplification gain under the owner's stated
condition. It also records [Claim 12's finite-control transfer](notes/2026-09-20-194020-finite-nilpotent-control-extends-to-arbitrary-modules.md):
compatible finite Hom retractions with a uniform nilpotent ideal extend to all
modules, and finite control supplies a uniform bound. A universal finite
control input has not been established. The
[outward affine E₆ obstruction](notes/2026-09-20-194020-socle-reductions-miss-the-outward-affine-e6-algebra.md)
rules out obtaining the whole theorem from socle quivers or radical-square-zero
algebras through corners, quotients and forest contractions. The assessment
also proves that finite-rank constructions over extension fields have bounded
k-dimension when indecomposable. These are limits of specific routes, not a
claim that every further simplification is impossible. The program remains
owner-authorized; no thread park or closure is inferred.

The [earlier large-embedding proof](notes/2026-09-13-101834-bongartz-embeddings-on-arbitrary-modules.md)
remains a proof of Claim 1 at proved/agent status. Bongartz-type constructions extend
to an exact functor from arbitrary Kronecker modules without a simple
injective summand to Mod A, preserving indecomposability and infinite
dimension and reflecting isomorphism classes of all objects. On the
subcategory with neither simple summand, the induced Hom maps admit a
functorial retraction with uniformly nilpotent kernel. Claim 11 replaces
the scalar-diagonal hypothesis by injectivity of endomorphism evaluation
at every support vertex. Both vertex maps detect every endomorphism of a
Kronecker module with neither simple summand. A separate cancellation
argument treats arbitrary multiplicities of the remaining simple.
The proof needs independent mathematical audit. It does not prove a
universal extension theorem for representation embeddings, and it retains
the structural covering/cycle inputs. Section 9 of the note gives the
double-dual counterexample to the unrestricted exact-functor question
without a direct-limit hypothesis. No publication novelty is asserted.
The stronger theorem is integrated into the
active manuscript, currently
revision r55, with its writing state.
The draft uses the consolidated finite-control proof. The finite
constructions are cited from Bongartz; the extension criterion, fixed finite
summand lemma, finite matrix calculation and elementary matching argument are
proved in the paper. The embedding theorem, dimension corollary and uniform
nilpotence refinement retain their full scope. Compilation and exact-revision
vocabulary adjudication are complete. Exposition reviews of r26 (continuous,
FAIL) and of the r27 candidate (editorial, FAIL) were adjudicated in r27, and
a fresh continuous read of r27 returned PASS; its thirteen findings were
addressed in r28 and closed by delta regressions. No mathematical audit was
performed. The r17b manuscript
and the mathematical proof notes remain unchanged.

The [frozen mathematical proof v2](notes/2026-09-12-103822-frozen-mathematical-proof-v2.md)
assembles the complete argument, including all three branches, the direct
disjoint-brick construction, common zero-column transport, dimension and
uniform-exponent checks, and the three external inputs. Together with the large-embedding note above,
it is a mathematical source for the manuscript; its status is proved/agent.
The [independent audit of v1](notes/2026-09-12-101053-audit-of-frozen-proof-v1.md)
found no mathematical error. Version v2 separates E2's structural source
dependencies, proves its all-powers clause and the linearized covering
properties explicitly, and clarifies the two-vertex case, projection
injectivity, and convexity convention. Section 11 records the response to
each finding. The revising agent checked these changes against the sources
and surrounding proof; no independent audit of v2 is asserted. Version v1
and its audit are unchanged. Manuscript revision r11 integrates v2;
independent continuous first-reader review CR-r11 completed on 2026-09-12 with
literal verdict FAIL (14 ranked findings FR-1 to FR-14 mapped to 12 clusters in
the [review batch](../../.research-scratch/large-indecomposable-modules/r11-review-2026-09-12/revision-batch.md)).
The four completed r12 exposition reviews retain their FAIL verdicts. The
owner-approved response was drafted as r13. The owner accepted the r14c
abstract/introduction. Revision r15 merged old Sections 2 and 3 with new
motivating transitions. Revision r16 replaced the overview with tikzcd and
made the reduced-algebra assumptions local in Section 2. The current r17
draft organizes four Section 2 definitions/statements into numbered clauses.
The owner-approved r17b abstract opening explicitly states Simson's
unbounded-cardinality assertion and then the stronger prescribed-dimension
conclusion; the rest of r17 is unchanged.
Fresh independent reviews remain pending. The current
writing state records
all reports, repair decisions and writer validation.

[Claim 1](CLAIMS.md) establishes the algebraically closed case of
Simson's large-indecomposable conjecture. Every infinite cardinal is
realized as the dimension of an indecomposable, with residue
endomorphism algebra k and a nilpotent endomorphism radical whose
exponent is bounded independently of the cardinal.

The [original proof](notes/2026-09-06-095743-large-indecomposables-by-coverings.md) combines Göbel–Simson's large Kronecker
bricks with Bongartz's structural reductions. It proves the necessary
infinite-module transport by socle quotients and coverings, including
a finite cover containing a marked band cycle.

The [minimal Kronecker input](notes/2026-09-10-210148-the-large-kronecker-brick-needs-no-extra-arrow-hypotheses.md)
now needs only the prescribed vertex dimensions and endomorphism algebra k.
Brickness gives zero joint kernel for the socle relation. It also rules
out invertible arrows in infinite dimension, but that fact is needed only
in the more general marked-cycle route. The primitive zero-column route
to the full theorem needs neither a source-marker check nor individual
arrow injectivity or nonvanishing.

[Claim 2](CLAIMS.md) gives a
[finite matching-diagram criterion](notes/2026-09-10-212526-finite-matching-diagrams-and-tree-winding.md)
for direct winding. After deleting zero data, the matching components must
project injectively in both coordinates and the representation must have trivial
isomorphism stabilizer under labelled automorphisms. Both conditions are
automatic for finite trees with arbitrary branching. This extends the
[path-and-cycle theorem](notes/2026-09-10-203150-winding-bricks-after-deleting-zero-maps.md),
whose band application and bound by the largest nonzero support fibre are
retained. A finite diagram made from homogeneous basis morphisms also
satisfies this criterion in the covering case. Thus one finite-quiver
endomorphism argument handles both transports. The structural theorem
supplying the cover remains an input. The
[local-diagonal extension](notes/2026-09-10-221102-winding-preserves-local-endomorphism-algebras.md)
now allows R=End(X) to be local with J(R)^n=0, instead of requiring R=k.
Transport preserves R/J(R) and gives radical exponent mn, where m is the
largest nonzero support fibre. This exponent is sharp. Thus a subsequent
applicable winding can accept a module already carrying nilpotent
endomorphisms; its geometric hypotheses still require verification.
These results are proved/agent, over every field and with arbitrary-dimensional spaces.

For the earlier dimension proof the
[shorter zero-column route](notes/2026-09-11-091518-the-full-proof-needs-only-zero-column-transport.md)
suffices. Torsion-free covering components have zero columns by
finite support; off-diagonal components of the primitive band do so
by one spanning-path argument. A component containing every cycle
position would define a rotation or reflection; local injectivity and
primitivity exclude every non-diagonal possibility. One scalar-diagonal
nilpotence lemma then handles both branches. This selects earlier
proved arguments and compresses the needed geometry; it is not a new
transport theorem. Claim 2's broader local-input and symmetry machinery
is unnecessary in this route. The live manuscript already uses the
primitive band argument, so removal of the source marker is a saving
relative to the generalized notes, not a new manuscript deletion.

[Claim 5](CLAIMS.md) gives a shorter
[top-or-socle criterion](notes/2026-09-10-223627-winding-detected-on-the-top-or-socle.md)
when the winding satisfies a finite-dimensional bound-quiver algebra A.
If each vertex fibre contains at most one nonzero top contribution, or
at most one nonzero socle contribution, the action on that layer replaces
all matching-component and symmetry checks. With (rad A)^L=0, transport
preserves R/J(R) and gives radical exponent nL. The four-armed-star
example satisfies both conditions. Their availability for all diagrams
in the main proof is not established; this is a conditional shortcut,
proved/agent, with the full matching theorem retained.

The [band application](notes/2026-09-10-224131-band-transport-through-sources-or-sinks.md)
makes this shortcut explicit: the marked-source construction has socle
exactly at the cycle sinks, while a marked-sink construction has top
exactly at the cycle sources. Distinct labels on either set therefore
give the filtration proof with exponent L, omitting matching components
and the symmetry argument. A band with one source and one sink always
qualifies, even with repeated intermediate labels. Primitivity alone
does not imply the condition: the note gives a primitive length-six
band with collisions on both sets. That algebra also has a shorter
separated band. The universal band-selection question is now refuted
by [Claim 6](CLAIMS.md): an
[eleven-dimensional monomial special-biserial algebra](notes/2026-09-10-224615-no-band-has-separated-sources-or-sinks.md)
has no band with separated sources or separated sinks. Every band must
cross a connecting zigzag in both directions, repeating an internal
source and an internal sink. The example is distributive and
representation-infinite over every field; its shortest band has length
eight. Thus band selection alone cannot make Claim 5's marked-band
shortcut universal. Other constructions remain possible. These results
are proved/agent and have not been put in the manuscript.

The same zigzag example nevertheless has a
[short construction by identifying invertible arrows](notes/2026-09-10-225155-contract-invertible-arrows-to-a-socle-pair.md).
Identifying the spaces along two arrows gives an eight-dimensional
two-vertex algebra with a seven-dimensional quotient containing a socle
pair. An explicit exact fully faithful functor takes its modules back to
the zigzag algebra. Claim 3 then gives large indecomposables with a
square-zero endomorphism radical, without any band or matching argument.
This does not assert such a contraction for every distributive algebra;
the resulting algebra's finiteness and socle pair are checked in this
example. Claim 6's band-selection obstruction remains valid.

[Claim 7](CLAIMS.md) gives the
[general forest-contraction functor](notes/2026-09-10-230540-forest-contraction-and-loop-ended-paths.md):
delete the contracted arrows from the relations, then duplicate spaces
along each tree. The resulting embedding is exact and fully faithful
on arbitrary modules and preserves infinite dimension. This extends
the socle-pair reduction to every orientation and positive length of a
path joining two square-zero loops, with square-zero endomorphism radical.
It is not a universal reduction: every forest contraction of the
eight-dimensional loop-and-three-arrows example, and every quotient
of such a contraction, remains distributive. Contracting arrows can
also produce an infinite-dimensional algebra or force a component to
vanish; the relation substitution detects both. These are proved/agent
results recorded in notes only.

[Claim 8](CLAIMS.md) gives a separate elementary route for
[radical-square-zero algebras](notes/2026-09-10-232410-two-layer-transport-for-radical-square-zero-algebras.md).
The separated quiver records top and radical at two copies of each
vertex. Combining these layers preserves dimension and gives a split
endomorphism surjection with square-zero kernel consisting exactly of
the maps from top to radical at the same vertex. Every module is
recovered this way, and every infinite separated brick yields a large
indecomposable with square-zero endomorphism radical. The star example
is an immediate application, with no covering argument. This also
characterizes bricks: their two layers must have disjoint vertex
supports and form a separated brick. Existence of suitable separated
bricks remains an input; taking a radical-square-zero quotient does
not establish this for a general representation-infinite algebra.
The construction is classical; the self-contained arbitrary-dimensional
proof and its application are recorded as proved/agent.

[Claim 9](CLAIMS.md) extends the endomorphism mechanism to
[any finite number of radical layers](notes/2026-09-11-083921-transport-through-higher-radical-layers.md).
If the associated graded module has only scalar degree-preserving
endomorphisms, the original module has residue endomorphism algebra k
and endomorphism radical of L-th power zero, where L is its radical
length. For graded modules generated in degree zero over algebras
generated in degree one, forgetting grading gives a split endomorphism
surjection with nilpotent positive-degree kernel. Suitable large graded
modules therefore give a further route without matching arguments.
General filtered modules can have graded endomorphisms that do not lift;
the note gives a three-layer example and large examples in every
length obtained by tensoring the star construction with k[t]/(t^r).
The latter changes the algebra. Construction in a prescribed algebra
and realization of proposed associated graded modules remain separate
requirements. All assertions are proved/agent.

The older [primitive-band proof](notes/2026-09-09-151923-primitive-band-proof-by-zero-columns.md)
and [cycle-index and midpoint proof](notes/2026-09-10-194337-matching-components-by-cycle-indices-and-midpoints.md)
give independent geometric bounds: a matching path has at most r-1 vertices,
and opposite traversals have disjoint images and at most floor(r/2) vertices.
The original direct proof's assertion that a matching path could contain
every cycle vertex was incorrect. These sharper bounds remain valid.
The shorter full-proof route uses only omission of a vertex by each
off-diagonal component; the general local-input winding theorem does
not require these geometric bounds.

[Claim 3](CLAIMS.md) identifies socle-quotient endomorphism algebras as split
nilpotent extensions of Kronecker endomorphism algebras. The
[intrinsic relation proof](notes/2026-09-10-202439-recover-kronecker-relations-without-lifting.md)
now removes endomorphism lifting entirely: multiplication by s,t defines
a canonical map on two copies of the top, whose kernel is the Kronecker
relation. Naturality recovers the quotient endomorphism algebra, and maps
into the radical give the nilpotent kernel. It strengthens the simplification
in the earlier [action-on-the-top proof](notes/2026-09-10-194126-socle-quotients-through-the-action-on-the-top.md)
without changing the construction. The
[corner-radical refinement](notes/2026-09-10-225155-contract-invertible-arrows-to-a-socle-pair.md)
strengthens Claim 3's bound: its endomorphism kernel has ell-th power zero
as soon as (e_y J e_y)^ell=0. Indeed, the module is generated at e_y,
and maps into its radical lower the corner radical filtration there.
The Loewy length of the whole algebra is unnecessary for this bound.

The [elementary corner argument](notes/2026-09-10-203756-non-distributivity-detected-cornerwise.md)
removes the separate structural citation in the non-distributive case.
Taking corners embeds the ideal lattice into the product of the corner
subbimodule lattices; if all corners were uniserial, the ideal lattice
would be distributive. The resulting nonuniserial corner feeds the
[normal-form proof by finite iteration](notes/2026-09-10-202545-socle-normal-form-by-finite-radical-iteration.md),
which avoids a tensor product algebra and Nakayama's lemma. Thus the whole
socle-pair reduction is elementary. Together with Claim 3 and the large
Kronecker input, it gives every infinite dimension over any field for split
basic non-distributive algebras, with radical exponent at most their Loewy
length. This reduction remains proved/agent. This elementary reduction
is now integrated in manuscript revision r11.

The [finite-block push-down proof](notes/2026-09-10-200823-covering-push-down-by-finite-blocks.md)
gives one zero-column nilpotence lemma for the torsion-free covering and primitive-band
cases. It extracts blocks directly from the covering equations, bypassing
the adjunction and graded multiplication calculation. For support S its
radical bound is the largest fibre intersection |S intersect pi^(-1)(a)|,
at most |S|, improving the previous |S|^2 bound.

The [component-unit proof](notes/2026-09-10-201818-component-units-replace-primitive-word-geometry.md)
strengthens that lemma. The latest return-of-an-index argument proves
directly that a partial-permutation endomorphism is invertible or has
mth power zero, removing the intermediate factorial power. It suffices to exclude
invertible off-diagonal components, without finding zero columns. This
recovers the full covering theorem under trivial isomorphism stabilizer,
with the sharper fibre bound and without a setwise-support restriction.
For the band construction, invertible components would induce a symmetry
fixing the marked Kronecker source, hence the identity. The proof works
directly for repeated words and needs only injectivity of matching-component
projections, eliminating the primitive-root and sharp path-bound arguments.
Deleting zero data now extends this same argument to Claim 2's full scope;
no separate sharp geometric proof remains necessary. These notes are
proved/agent and are not integrated into the manuscript.

[Claim 10](CLAIMS.md) now gives a
[direct construction from two bricks with disjoint support](notes/2026-09-11-090545-two-disjoint-bricks-replace-extension-of-functors.md)
for both distributive branches. The tame concealed source supplies a
simple brick and a complementary brick with disjoint vertex supports
and two independent extension classes; the band cycle supplies the
simple at its marked source and the constant representation on the
remaining path. One arrow formula yields a fully faithful exact
Kronecker embedding in arbitrary dimension, with dimension read off
directly. Disjoint support forces morphisms to preserve both parts,
and independence of the two coefficient tuples gives the Kronecker
equations. This removes the finite embedding theorem and its extension
to all modules from the full proof. The
[extension-by-unions lemma](notes/2026-09-10-200943-extend-finite-embeddings-by-unions.md)
remains a valid general result, but is unnecessary in this route.
The [common dimension estimate](notes/2026-09-10-210047-one-dimension-estimate-for-faithful-transport.md)
still supplies Morita dimension preservation. The finite tame concealed
pair, structural covering and common finite-block transport remain
inputs. The new construction and its full-proof application are
proved/agent, recorded in notes only.

[Claim 4](CLAIMS.md) rules out replacing those covering hypotheses by a
full exact Kronecker embedding directly into the original algebra. The
[eight-dimensional obstruction](notes/2026-09-10-211031-a-full-exact-embedding-cannot-replace-covering-transport.md)
is split basic, distributive and representation-infinite over every field.
Its cover contains an explicit finite convex embedding, but its finite
bricks have dimension at most five. A full exact Kronecker embedding
downstairs would contradict that bound. Direct formulas still produce
indecomposables with residue endomorphism algebra k and a nonzero
square-zero radical. Thus the obstruction concerns full faithfulness;
it does not exclude other proofs without coverings. This is proved/agent
and recorded in notes only.

The [Simson corner-shortcut audit](notes/2026-09-09-153512-simson-corner-shortcut-obstruction.md)
proves that induction from a corner preserves exact infinite dimension and
endomorphism algebras, but gives an explicit six-dimensional counterexample
to Simson (2005), Proposition 3.7. Its general special-biserial corner
criterion is false (agent proof, not owner-checked), so Theorem 3.1's Case 4
cannot supply the proposed replacement through that argument. This does not
refute that theorem's conclusion. The independent primitive-band proof
remains the available replacement for the original band coverings.

The [literature and novelty assessment](notes/2026-09-06-102207-large-indecomposables-novelty-audit.md) found no
matching general algebraically closed theorem. Substantial subclasses,
large Kronecker bricks, and graded-ring locality mechanisms are
classical. Iovanov's current v2 retains the conjecture; its old wild-case
claim was removed. The Simson 2003 citation search remained incomplete.

The r34 citation and attribution audit
found no matching prior general extension theorem in the checked sources,
with the same incomplete Simson 2003 citation neighborhood. It identifies
the Hom retractions as k-linear h-separability data (Ardizzoni–Menini),
and proposes credit for Iovanov's extension question, Bongartz's top-recovery
method, Gabriel's covering Hom decomposition, and Crawley-Boevey/Krause
matching methods. It also supplies related-work comparisons and a qualified
replacement for the introduction's Simson special-biserial attribution,
consistent with the existing counterexample record. The later r35 revision
applied those proposals; the current r55 audit is linked at the top of this ledger.

The live manuscript is
`paper/large-indecomposable-modules/main.tex`,
with a PDF.
The writing state
records the r27--r29 review route, validation and vocabulary decisions. It
preserves the earlier FR-R19A, FR-R26A and SE-R27A `FAIL` verdicts and the distinction
between writer revisions and independent closure. The theorem's evidence
status remains proved/agent. Earlier manuscripts and reviews remain under
`paper/legacy/` and in Git history.

## Durable claims

The [claim catalog](CLAIMS.md) contains the large Kronecker embedding and
the full algebraically closed dimension theorem as Claim 1, the
finite matching-diagram winding theorem as Claim 2, the split nilpotent
endomorphism extension for socle quotients as Claim 3, the obstruction to
replacing covering transport by a full exact Kronecker embedding as Claim 4,
transport with separated top or socle contributions as Claim 5, the
obstruction to universally choosing a separated band as Claim 6,
exact fully faithful forest-contraction transport as Claim 7,
two-layer transport for radical-square-zero algebras as Claim 8,
endomorphism transport through higher radical layers as Claim 9, and
direct Kronecker embedding from disjoint bricks as Claim 10, and
transport with injective vertex evaluations as Claim 11, finite nilpotent
control extended to arbitrary module categories as Claim 12, the sharp
nilpotence bound for maps through a fixed finite module as Claim 13, and
the full large Kronecker extension from finite control on C as Claim 14.
Claims 1–14 have status proved/agent. Claims 15–18 above have status proved/literature.

## Current opportunities

- Independently audit the consolidated finite-control proof, especially
  transfer with potentially non-monic target maps, cancellation of
  arbitrary simple multiplicities, and the elementary finite matching
  calculation. The developing-agent audit and manuscript integration are
  complete; independent audit remains deferred under standing research conventions.
- Independently audit the short dimension proof, especially the permutation
  cover, its nonfull cycle with unused arrows set to zero, and the common
  brick-descent argument. Further mathematical simplification currently has
  diminishing expected gain; the assessment identifies the remaining control
  and realization problems. Manuscript integration requires its own scope.
- Independently audit the large-embedding proof, especially vertex detection,
  the uniform nilpotent Hom ideal, maps through copies of the simple image,
  and cancellation for arbitrary modules. Revision r18 integrates the stronger
  theorem and cites the finite construction data; independently check this
  source comparison as part of the audit.
- Seek further reductions in the structural input or common transport
  serving the full proof. The direct disjoint-brick construction now
  handles brick production in both distributive branches.
- Independently check the current simplified proof: cornerwise distributivity and finite radical iteration,
  intrinsic Kronecker relations, the finite matching-diagram criterion with
  its local-diagonal extension and tree case, and the direct disjoint-brick
  construction with its tame concealed and band applications. The
  structural tame concealed covering remains an input.
- Owner-check the theorem and the infinite-module transport; existing agent
  audits do not establish `proved/owner-checked`.
- Complete the unresolved novelty checks and compare the covering lemma with
  broader finite-support graded-ring literature before claiming that lemma
  itself is new.
- Assess the integrated manuscript for potential publication. Revision r28
  addresses the last continuous read and passed delta regression; remaining
  reader notes are listed in the writing state. Publication and novelty
  assessment remain separate.
