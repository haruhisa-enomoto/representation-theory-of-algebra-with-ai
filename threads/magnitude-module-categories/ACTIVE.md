# Active state: Børve--Horiatakis--Kalck Conjecture A

> Historical snapshot as of 2026-10-07. This file is no longer active state:
> read [LEDGER.md](LEDGER.md) for current direction and [CLAIMS.md](CLAIMS.md)
> for current claims. Claim numbers below refer to the catalog before
> 2026-10-07; [the curation note](notes/2026-10-07-075347-claim-catalog-curation.md)
> maps them to current entries.

Updated: 2026-10-01T22:07:40+09:00 by Claude Opus 5.5 (Claude Code)

## Manuscript submitted (2026-10-01)

The owner submitted the manuscript to arXiv on 2026-09-30 (status `on hold`
on 2026-10-01) and froze it: no further manuscript edits without new owner
direction. Latest revision: blob `a4c2b5b7` (commit e327fbcf1). The
literature notes below are historical context for that version.

## Literature replacements (2026-09-29)

The [citation handoff](notes/2026-09-29-204935-literature-replacements-in-magnitude-proof.md)
checks the writer's audit against working TeX blob
`124ecd70b1018162988d56f065e8b63c122e0e5d`. Hoshino §1, Lemmas 2–3 can
replace the relative almost split proof; Gordon–Green Theorem 3.5 and Lemma
3.6 replace the graded almost split construction, retaining the final
nonprojectivity argument. The general poset equality criteria can be cited
to RV. The two-chain and quotient calculations admit the qualified
shortenings described in the handoff. These are recommendations, not live
manuscript changes or an independent proof audit.

The second citation audit
adds Brenner's alternative RV-inequality proof, Iyama's finite
rejective-quotient specialization, and precise smash-product and Beilinson
construction references. Gordon–Green also shortens Theorem 5.4's
irreducible-space comparison; the note treats its projective case. Keep
the bounded-error interval count and compensation proofs. Further
exact-category and functor-support sources provide optional context,
not replacements for those arguments. Claim statuses are unchanged.

The current TeX has six sections and Appendix A only; the general poset
theorem is introductory Theorem B. Theorem A retains its RV-independent
route. The actual source is newer than `WRITING-STATE.md`; the citation
handoff identifies it precisely. Writer-owned manuscript changes and
`CITATION-AUDIT.md` remain uncommitted and were not altered here.

## Earlier dependency check (2026-09-26)

The [RV dependency audit](notes/2026-09-26-114704-ringel-vossieck-dependency-audit.md)
finds an RV-independent proof of directed deletion and the main conjecture
through Appendix A, while the broader poset Theorem 4.5 and general Lemma 4.3
retain external RV inputs. The September 22 generalization introduced that
additional scope. Full internal proofs for arbitrary finite-type poset
categories have not been supplied. No live paper edit or new proof attack
was undertaken in this check.

The source checked on September 26 is identified in the audit and
writing state.
It then had six main sections and Appendices A–B. The owner was reading after
stopping the review loop; the functorial interpretation subsection was
deleted on September 25.

## Current investigation: general theory inside the proof (2026-09-22)

The owner requested the general statements and hypotheses hidden by the
simplification, together with extensions and their specialization to the
conjecture. The [self-contained account](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md)
gives the proof map, classical scope checks, proofs of Claims 129–131 and
the generalized deletion identity in Claim 11. Its extensions remain
proved/agent without independent audit. It separates categorical counting,
idempotent restriction, hammock positivity, general graded interval counts,
and the formal packing principle from the directed Ext compensation and
biserial classification used for the target theorem.

The owner prefers Serre subcategories to an idempotent presentation. The
[recollement account](notes/2026-09-22-184134-serre-quotients-and-recollement-picture.md)
identifies the two comparisons through the additive and Serre quotients,
and proves the descended adjunctions and bimorphism localization in every
abelian recollement (Claim 129). This does not resolve the separate open
recollement superadditivity problem of Claim 114.

The [compensation theorem](notes/2026-09-22-190818-ar-comparison-by-separated-extension-supports.md)
(Claim 132) removes boundary multiplicity and binary Ext dimensions from
the proof of c≥r. The general hypothesis is disjoint supports of the two
extension functors on the Serre subcategory; the proof assigns distinct
new arrows to changed almost split sequences. A general boundary exact
sequence detects those changes. The directed one-simple case satisfies the
hypothesis. The earlier dimension-based proof remains valid; the live
manuscript now uses the general support proof.

The [functor-category formulation](notes/2026-09-22-193550-functorial-heads-socles-and-ar-comparison.md)
(Claim 133) gives canonical semisimple head and socle defects of lengths
c and r. It also identifies these counts with changes of functor Ext in
degrees one and two. This account remains available in the research notes;
its manuscript subsection was subsequently deleted by owner direction.
The separate positivity hypothesis remains that of Claim 132.

The owner-requested writer handoff
now consolidates the general statements, proof outlines, notation, source
precedence, and replacements by current manuscript label. It distinguishes
main arguments from explanatory remarks and preserves the direct appendix.
The brief supplied the September 22 revision; later owner-directed changes
are recorded in the current writing state. Mathematical evidence statuses
remain unchanged.

The general-theory investigation subsequently supplied an owner-authorized
paper revision and separate exposition reviews. Their current state is
recorded above and in the ledger. The earlier simplification and separate
theory records below retain their historical mathematical content.

## Earlier proof simplification and writing state (2026-09-19–20)

The owner requested simplification of the conjecture proof only. The separate
theory directions recorded below are outside this investigation and retain
their prior status. No new exact campaign is inferred. The owner subsequently
authorized a fresh manuscript from the audited assembly, now drafted as a
24-page PDF, with the old sources
archived unchanged. The approved revision has six sections and restores Iyama's
quotient tau-category theorem, retaining the explicit poset construction. The
abstract, introduction and body have been checked for reading from the beginning.
The SE-B revision supplies precise references, local justifications
and a shorter complete D4 decomposition proof. The explicit quotient formulas,
counting steps and filtration decomposition added after FR-N remain. Figure 1
retains its formulas, references and notation key. The introduction revision
streamlines the introduction and links its first special biserial mention to
Definition 5.11 in Section 5; technical details remain in the body. The theorem
revision states the main theorem for general algebras in two parts, places the
known implication before the conjecture, and moves the Morita reduction to the
final proof. The disclosure now follows the Cartan paper's style and introductory
placement; the already matching author block is retained. The latest revision
puts Figure 1 in one outer frame, with directed deletion above and the two
implication chains below; its notation is A and B=A/AeA.
See the [writing handoff](notes/2026-09-20-083349-framed-proof-diagram.md).
SE-B is invalid as a clean independent gate because its direction disclosed
drafting history; its editorial advice was assessed and used. No subagent review
or manual print-spacing adjustment was made. Independent exposition regression
remains pending with the owner's separate reader.

The owner requested consolidation, now available as the standalone
[SIMPLIFIED-PROOF.md](SIMPLIFIED-PROOF.md). Its main argument includes all
steps of directed deletion and of the finite graded global reduction; the
literature inputs have exact statements and locators. The provenance appendix
links the separate simplification notes.

The directed order is boundary multiplicity, height and arrow count, direct
poset realization, intrinsic equality, relative almost split sequences, Ext
compensation, and deletion. The general order is standard-form grading,
classification of graded indecomposables, interval counts with bounded
error, separated interval copies, and transfer of the nonprojective
middle-summand bound through one finite interval. The
[latest shortening](notes/2026-09-19-204804-bounded-interval-count-and-one-sided-equality.md)
checks the one-sided criterion on SW pp. 172--173 and removes the dual
injectivity argument and boundary stabilization. The simplified proof itself
needs neither the general
quotient/realization imports nor a local mesh presentation; the manuscript now
cites Iyama for the quotient structure to preserve its conceptual attribution.
The standard-form and biseriality
imports remain; the global construction still unfolds degrees.

Status: proved/agent. The separate [mathematical audit](notes/2026-09-19-211636-mathematical-audit-of-simplified-proof.md)
checked all assembled replacements and the sensitive imports, finding no
substantive gap. No theorem status is upgraded to owner-checked or formal.
The live manuscript now integrates this assembly. F1 and Lean sources are
unchanged. No new research direction was pursued.

The [all-orbit averaging and Ringel--Vossieck alternatives](notes/2026-09-19-182152-all-orbit-average-and-hammock-import.md)
remain separate from this assembly. A completely cover-independent proof
has not been obtained.

## Separate theory state: Serre localization and splitting (2026-09-12)

The owner selected this route. Claims 127–128 and the
[new note](notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md)
give the intrinsic localization at bimorphisms, the adjunction identity
chi(F)-chi(mod B)=sum_M(1-r(M))c(M), and transport of left tau-sequences.
Here r(M) counts summands of qM and c(M)=1-m^+(M)+[tau^+M nonzero].
If r=1 everywhere, equality of magnitudes is proved. At a nonlocal object,
the left sequence localizes to a split sequence; at a local object it gives
the local left sequence plus redundant summands. Right sequences ending
at an object whose localization decomposes also become split.

The sharp open question is whether the defect is positive whenever an
indecomposable splits. This holds in all 1,948 specified GF(2) cases,
including the new cyclic loop-path examples. A proof would make the minimum
criterion: B special biserial and q preserves indecomposables. Only its
sufficiency is proved generally. Pointwise and tau-orbit sign arguments
fail; the quantitative guess defect>=max r-1 also fails in the cyclic
finite-field sample. Use the new defect formula rather than the older
Schur-complement formula as the starting point. The source/sink transport
may support a compensation argument, but none has been completed.

## Current focus: the ambient-simple bound for finite tau-categories (2026-09-12)

The owner prefers categorical realization and requested serious investigation
of Claim 124: chi(F)>=b for a finite faithful hereditary torsionfree class,
where b counts ambient simples in F; equivalently use the dual torsion class.
The [new note](notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md)
proves chi(F)=b for every Nakayama ambient algebra (Claim 125) and chi(F)>=1
when F is directed and b=1 (Claim 126). Both remain proved/agent.

The next precise route is chi(F)>=chi(mod(e Lambda e)), where e selects the
allowed simples. The corner is representation-finite because its module
category embeds fully faithfully in F. Its magnitude therefore satisfies
the original module theorem. Section 5 gives the exact Schur-complement
defect and the unresolved sign. A second route is an increase of at least
one when restoring an ambient simple. Both comparisons passed 1,718 distinct
specified GF(2) algebra/class pairs. The A3 example in Section 6 proves that
F1's ordinary-Hom identification in AR duality cannot simply be reused:
relative Ext-injectives change the quotient. No general bound or equality
criterion has been proved. The Nakayama ambient theorem is distinct from
Claim 123's monomial endomorphism-algebra theorem. Thinness alone remains
refuted as an equality criterion. F1, manuscript, and Lean remain unchanged.

## Current exploration: finite tau-categories (2026-09-12)

The owner redirected exploration to general finite tau-categories. Claims
121–122 and the [proof note](notes/2026-09-12-190320-magnitude-of-finite-tau-categories.md)
give the strict formula and negative torsionfree examples, AR reconstruction
without strictness, and an existence theorem chi=N-a/2 for finite triangulated
categories with AR triangles. The next structural question is magnitude
existence and the correction to the mesh formula for non-strict categories
with boundary, especially those obtained from extriangulated stable/costable
categories. Positivity for torsion classes in representation-finite ambient
algebras remains a separate question. Earlier support/homology directions
below are retained findings, not the current assignment. F1 and the manuscript
remain unchanged; no subagent or new exact campaign was launched.

## Exploration beyond the proof (2026-09-12)

The owner authorized further mathematical phenomena and theory in this thread.
The [current checkpoint](notes/2026-09-12-181432-positive-excess-support-and-stability.md) proves support coefficient formulas
and directed stability, and records coefficient positivity and a quadratic
nonthin-count bound as open conjectures. The
[nonstandard family](notes/2026-09-12-181432-global-excess-nonstandard-family.md) has excess 2(m-1) supported only on its
full m-vertex set; every proper vertex quotient is a string algebra.
Claims 94 and 117–119 give the current assertions. The finite calculations
and software/field scopes are in the
[computation record](../../results/magnitude-module-categories/support-excess.md).
No new exact campaign or subagent was launched. F1 and the manuscript remain
unchanged; the owner separately arranges the manuscript reviewer.

The [Hom-reconstruction transfer](notes/2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md)
closes the remaining scope gap for primitive deletion: sigma(A)>=sigma(A/AeA)
holds for every representation-finite A over an algebraically closed field.
All vertex-quotient excesses, and hence mu, agree with those of the standard
form. The positivity conjecture remains open and reduces to standard algebras.
The dimension-two strictness statement remains directed-only.

The [magnitude-homology investigation](notes/2026-09-12-184739-magnitude-homology-and-support-filtration.md)
gives a natural augmented bar complex for ind A and realizes mu_A(T) as the
Euler characteristic of a quotient retaining chains with combined support T
(Claim 120). This does not prove positivity. The meaningful additional
structure lies in support filtrations, induced maps, and Yoneda products;
unfiltered Betti numbers and the scalar mesh-graded magnitude recover AR
counts already available. Hereditary D_4/D_5 support homology is a concrete
possible next calculation, not a newly designated owner priority.

## Proof freeze (2026-09-10)

The owner ended the September 10 proof-simplification phase and requested a
fixed text for an independently arranged mathematical audit. Use
[Frozen research proof, F1](notes/2026-09-10-211227-frozen-research-proof.md) as the audit target.
It remains `proved/agent`. Preserve the frozen text and record any findings
or corrections separately. No auditor was launched by the writing session.
The [audit](notes/2026-09-10-222631-independent-audit-of-frozen-proof-f1.md)
was completed on 2026-09-10: no mathematical error found, nine exposition
and interface remarks recorded, status unchanged.

The replacement manuscript has been revised after FR-B's first-reader FAIL
verdict on the 23-page draft. The current 24-page PDF
implements the owner-approved repairs and retains the periodicity paper as its
style exemplar. Build, structural, and vocabulary checks are complete;
fresh independent exposition review is pending with the owner's manually
launched reviewer. The writer was directed to commit and stop, with no
subagent. See the revision handoff.
No Lean source or frozen proof was changed.

The theory-development program now includes the exploration above. The older
cover-free campaign remains paused; the proof freeze and new work do not resume it.
Current owner direction is in the ledger.

## Program state (2026-09-04)

The cover-free proof campaign is completely paused by owner direction.  The
thread now runs a theory-development program around magnitude itself; see
the ledger section "Theory exploration log (2026-09-04)" and Claims 110
onward.  Active strands: magnitude over arbitrary fields (valued AR count,
hereditary theorem `chi(mod Lambda) = (h-1) chi(Lambda)`, generalized
conjecture) and recollement superadditivity of magnitude.  Everything below
this section describes the paused campaign and is retained unchanged.

## Current cover-free campaign state

The owner approved a new full-resolution campaign on 2026-08-29 whose entire
dependency chain must avoid coverings.  `CAMPAIGN.md` is controlling.  The
existing covering proof and manuscript remain consistency checks, not gap
fillers for this campaign.

The 2026-08-31 contract revision imposes no automatic time hard stop; only the
owner pauses, parks, redirects, or ends the campaign.  Active inequality work
is concentrated on Claim 80's joint two-colour strict leaf-routing cut.
Claim 82's polarized routing is now an optional stronger distribution target,
and the stronger block-union pair `(BR)+(BL)` is a fallback.  The detailed
routes below are instruments for those targets rather than a queue.  Evidence
of diminishing returns prompts an owner checkpoint rather than an automatic
campaign status change.

The live terminal route is Claim 67's arrow-orbit mesh Hall reduction.  Give
each mesh two labelled slots and let every irreducible arrow use every slot
met anywhere along its complete arrow-translation orbit.  Hall reduces
exactly to the subset-curvature inequalities

```text
sum_(X met by T)(2-r_X(T)-p_X(T)+q_X(T)) >= 0
```

for every family `T` of complete arrow orbits.  Partial meshes contribute
nonnegative curvature; the only negative local term is `-1` when all three
arms of a type `00` or `33` mesh are selected.  The exact 748-state corpus
has no matching failure on 60,446 arrows and 4,051 arrow orbits, whereas the
local adjacent-mesh graph fails in 339 states.  Its forced-closure test is
strict at every one of 4,323 three-arm meshes.  The preferred unified target
is therefore: every orbit family fully occupying a three-arm mesh has
positive curvature.  This excludes negative families and makes the full
terminal surplus strict when `E_3>0`.  The proof should control the
zero-curvature partial boundary patterns of a minimal nonpositive family.
In the 182 proper worst closures in the exact census, all 719 partial
boundaries are the same mixed two-mesh hook: one selected arm with upper
mono and lower epi.  No partial three-mesh boundary occurs.  The next sharp
candidate is to prove this boundary reduction intrinsically and then apply
finite-degree propagation across the resulting hook-cut subsystem. See
[`notes/2026-08-31-033643-arrow-orbit-mesh-hall-reduction.md`](notes/2026-08-31-033643-arrow-orbit-mesh-hall-reduction.md).

Claim 68 makes the hook-cut subsystem exact.  Collapse arrow orbits together
through every three-mesh and every nonmixed two-mesh.  A remaining mixed
two-mesh directs an edge from its upper-monic/lower-epic high block to its low
block.  For a union `U` of these branching blocks,

```text
curvature(U)=sum_(C in U) w(C)+2 e_in(U),
w(C)=sum_(three-mesh X in C)(q_X-p_X-1).
```

Thus the universal strict terminal target is now two precise lemmas:

```text
(BR) a minimal nonpositive family can be replaced by a block union;
(BP) every branching block containing a three-mesh has w(C)>0.
```

Both hold diagnostically in the exact corpus: the 182 proper optimum
closures have only high mixed-hook cuts, and all 622 branching blocks are
positive.  Their aggregate profiles equal the earlier 622 tau-block
profiles and their actual mesh partitions agree in all 748 states.  The
universal identification is nevertheless open: it requires excluding a
nonmixed two-mesh strip which joins two separated three-mesh runs, exactly
the no-second-fork obstruction of Claim 61.  See
[`notes/2026-08-31-042827-hook-cut-branching-block-reduction.md`](notes/2026-08-31-042827-hook-cut-branching-block-reduction.md).

Claim 69 gives the first intrinsic rank on these continuations.  Right degree
strictly increases along every distinct-index continuation of a monic
fixed-cokernel strip, and left degree does so dually for epic fixed-kernel
strips.  The only continuation not caught by that comparison is an aligned
same-index turn: type `(1,3)` on the monic side or `(0,2)` on the epic side.
Each such exception has positive block weight `q-p-1=1`.  This does not prove
no-second-fork, since a finite ranked chain may cross several three-meshes,
but it suggests a weaker route to `(BP)`: contract the ranked continuations
and charge every residual monochromatic defect to an aligned positive unit or
an actual AR-boundary exit.  The direct incidence-graph Euler route is closed:
all 622 exact blocks have first Betti number between 2 and 29 despite their
positive weights.  The live target is therefore the degree-ranked
exceptional-core inequality, with the cover-free sectional Coxeter recurrence
as fallback.  See
[`notes/2026-08-31-050956-degree-ranked-continuations-and-block-topology.md`](notes/2026-08-31-050956-degree-ranked-continuations-and-block-topology.md).

Claim 70 closes another tempting shortcut: the raw directed mixed-hook
quotient is not always a DAG.  Two exact incidence-algebra states have a
two-block directed cycle, in each case between a weight-two branching block
and a branching-empty carrier made from one type `00` and one type `22`
two-mesh.  After suppressing branching-empty internal carriers, the 748-state
corpus has no directed edge at all between distinct blocks containing
three-meshes; the same two cases are self-returns to a single positive block.
This suggests the smaller carrier-isolation theorem: an empty-carrier path
cannot join distinct branching blocks, while a self-return forces an aligned
`(0,2)` or `(1,3)` positive unit.  Even that would leave serial
monochromatic defects inside one isolated block unresolved.  See
[`notes/2026-08-31-054611-mixed-hook-carriers-and-raw-cycle-obstruction.md`](notes/2026-08-31-054611-mixed-hook-carriers-and-raw-cycle-obstruction.md).

The refined carrier census closes the simpler alternating-word version of
that target.  The 92 empty carriers incident with mixed hooks realize 20
topology profiles, with incidence first Betti number up to three and several
parallel entrances and exits.  Exactly four are through-carriers: the two
known positive self-returns, one empty-to-empty passage, and one passage from
a weight-six branching block into empty material.  None connects distinct
branching blocks, but this is not a path-topology consequence.  Since
Brenner's direct translate occurs after two arrow-translation steps, a proof
along this route would have to retain complete orbit polarity histories and
would still leave the block-internal serial defects open.  Carrier isolation
is therefore secondary; the primary target returns to Claim 69's
degree-ranked exceptional-core inequality.  See
[`notes/2026-08-31-060853-empty-carrier-topology-and-strategic-pivot.md`](notes/2026-08-31-060853-empty-carrier-topology-and-strategic-pivot.md).

Claim 71 now removes the internal carrier topology entirely once a family is
a union of hook-cut blocks.  If `u,b,f,t` count its met one-meshes, crossing
mixed two-meshes, finite arrow orbits, and met three-meshes, respectively,
then its Hall curvature is exactly

```text
delta=u+b-f-t.
```

For one block the oriented form is

```text
w=u+h_out-f-t-h_in.
```

Thus the strict block-union target is the boundary-leaf inequality
`u+b>=f+t+1`, while `(BP)` is its oriented one-block form.  This is more
precise than the exceptional-core language: finite-orbit demands and one-
mesh anchors are already the Claim 36/Butler--Ringel boundary data, each
three-mesh contributes one further demand, and each actual mixed cut is one
additional boundary leaf.  The old endpoint-only and residual
Butler--Ringel matchings remain false, so the required injection must retain
the full arrow-orbit permutation.  The exact verifier checks the identity on
all 622 blocks; 588 are hook-free and only the two positive self-return
blocks have incoming hooks.  The boundary-leaf inequality itself and `(BR)`
remain open.  See
[`notes/2026-08-31-062958-block-union-boundary-leaf-identity.md`](notes/2026-08-31-062958-block-union-boundary-leaf-identity.md).

Claim 72 proves the first universal local theorem behind the broad anchor
matching.  At a type `33` mesh, each lower monic quotient is the extremum
opposite its canonical one-middle anchor in the complete fixed-cokernel
factor order; dually, the corresponding upper epic kernel inclusion is
extremal at type `00`.  The proof is cover-free: a hypothetical occurrence
beyond the critical quotient yields a nonsplit right almost-split map ending
at the same module with only two indecomposable source summands, contradicting
the given three-middle mesh.  Thus a fixed charge supports at most one
monochromatic critical port.  This explains why broad factor-order anchor
matching survives the disconnected example `incidence_6_42`, but it does not
turn factor-order adjacency into a two-mesh smoothing and therefore does not
prove the old anchor-incidence lemma.  The live task is to combine this new
charge privacy with finite-orbit endpoints and mixed-hook leaves to prove the
broad matching, equivalently Claim 71's boundary-leaf inequality.  See
[`notes/2026-08-31-083807-three-middle-factor-order-extremality.md`](notes/2026-08-31-083807-three-middle-factor-order-extremality.md).

Claim 73 supplies the complementary cover classification.  Consecutive terms
of a fixed-charge factor order are opposite arms of a two-middle mesh unless
the occurrence nearer the canonical anchor is at a three-middle mesh or the
projective/injective AR boundary.  Thus a factor-order augmenting path cannot
jump invisibly through serial material: nonmixed smoothings remain in one
hook-cut block, mixed smoothings cross a recorded hook leaf, and all other
jumps are registered at branching or boundary data.  Together Claims 72--73
give the local skeleton needed for the broad matching.  The open step is the
global capacity statement: orient these chains so that several finite-orbit
and three-mesh demands cannot consume too few anchors and hooks.  See
[`notes/2026-08-31-085608-factor-order-cover-dichotomy.md`](notes/2026-08-31-085608-factor-order-cover-dichotomy.md).

Claim 74 identifies every branching exception in Claim 73.  A
fixed-cokernel continuation away from the anchor past a lower monic
three-mesh port must switch through an upper epic port at the same mesh and
factor through Claim 63's canonical mixed bridge; the dual continuation
switches from an upper epic port through a lower monic one.  Monochromatic
types have no escape port, which recovers Claim 72.  Claims 72--74 now form a
complete local transition package: two-middle smoothing, recorded mixed-hook
crossing, three-middle colour switch, or anchor/AR-boundary termination.  The
live gap is purely global: exclude a deficient closed network of these moves,
or show it has the spare anchor/hook leaf required by `(BL)`.  See
[`notes/2026-08-31-090104-three-middle-factor-order-escape.md`](notes/2026-08-31-090104-three-middle-factor-order-escape.md).

The former rank target was the factor-order depth-transfer lemma `(DT)`:
some actual opposite-colour escape should have depth no greater than the
departing farther occurrence.  It has no failure in the full 748-state
scratch diagnostic, but the stronger one-bridge versions are false and
defect-excess Claim 78 now makes `(DT)` unnecessary for occurrence-walk
acyclicity.  The diagnostic and proposed equality classification remain
route-selection evidence rather than universal claims.  See
[`notes/2026-08-31-091620-factor-order-depth-transfer-target.md`](notes/2026-08-31-091620-factor-order-depth-transfer-target.md).

The stronger one-bridge waist-cut balance `(WCB)` is false.  A hereditary
Dynkin `D6` example has bridge cut depths zero and two, and the proposed
interior waist-edge pairing fails even away from projective/injective
endpoints.  Claim 75 supplies the corrected local theorem: every nonlocal
three-mesh continuation factors through both complementary mixed bridges.
For `W_q=Im Hom(-,q)`, their image subfunctors `H_i,H_k` satisfy
`rad(W_q)=H_i+H_k`, while the farther occurrence waist lies in
`H_i intersection H_k`; the latter containment can be strict.  Hence the
live `(DT)` target is irreducibly two-branch: the minimum of the two actual
escape depths must not exceed the farther departing depth.  Individual
escape bounds, their sum, and full-cut balance are false.  See
[`notes/2026-08-31-100147-two-escape-three-mesh-theorem-and-cut-correction.md`](notes/2026-08-31-100147-two-escape-three-mesh-theorem-and-cut-correction.md).

Claim 76 realizes every fixed-kernel bridge cut intrinsically: occurrences
below the cut embed, in their exact factor order, as cyclic waist subfunctors
of the bridge defect.  At Claim 75's mixed three-mesh, Iyama's first essential
ladder step is the combined map `(a_i,a_k)^T`, and, with
`R=rad(W_q)` and `I=H_i intersection H_k`,

```text
R/I isomorphic to Coker Hom(-,a_i) direct_sum Coker Hom(-,a_k).
```

The farther waist lies in `I`.  Each escape defect contains a strict waist
chain of length its escape depth plus one; it is exactly a uniserial radical
ladder when the escape-to-anchor interval has only two-middle smoothings.
This identifies the two branches as canonical quotient summands and
separates the strict intersection excess.  It does not prove `(DT)`, but
Claim 78 uses the same defect lengths to bypass that stronger comparison.
See
[`notes/2026-08-31-112652-bridge-defect-waists-and-two-branch-ladder.md`](notes/2026-08-31-112652-bridge-defect-waists-and-two-branch-ladder.md).

Claim 77 packages the two bridges still more tightly.  Their kernels are the
two direct summands of one exact fork

```text
0 -> K_i direct_sum K_k -> A -> C -> 0,
```

and the farther quotient splits its pullback.  More importantly, if `D`
denotes functor-defect length, every nonlocal cover satisfies

```text
D(q')-D(q)=1+D(a_i)+D(a_k)+length(I/Im Hom(-,q')).
```

Thus one defect jump pays for both complete escape defects as disjoint
subquotients.  The jump need not have unit length, but Claim 78 normalizes it
by factor depth and turns it into strict switch descent.  See
[`notes/2026-08-31-120202-fork-extension-and-defect-energy-transfer.md`](notes/2026-08-31-120202-fork-extension-and-defect-energy-transfer.md).

Claim 78 defines the common covariant/contravariant defect length `D(v)` of
an occurrence and the normalized excess

```text
g(v)=D(v)-depth(v)-1.
```

Auslander's defect formula makes this one numeric rank valid in both colour
directions.  It is nonnegative, constant across every ordinary two-middle
smoothing, and strictly decreases from the farther term of every nonlocal
cover to either complementary escape.  Therefore the complete directed
occurrence transition graph of Claims 73--75 has no closed alternating walk;
the depth-equality word is eliminated without proving `(DT)`.  The live gap
has moved from local bridge comparison to global capacity: extract the
alternating occurrence walk from a minimal deficient demand--leaf system,
prove that its terminal anchors and hooks are distinct, and obtain the spare
leaf required by `(BL)`.  See
[`notes/2026-08-31-121737-defect-excess-rank-and-switch-acyclicity.md`](notes/2026-08-31-121737-defect-excess-rank-and-switch-acyclicity.md).

Claim 79 supplies the simultaneous capacity missing from that local rank.
Contract ordinary two-middle intervals into fixed-charge strips and join
each nonlocal cover to its two actual escape strips.  Every cover has degree
two and every strip is offered to at most two covers, so Hall selects one
distinct escape strip for every nonlocal cover.  The selected strip graph has
indegree and outdegree at most one; Claim 78's strict switch descent makes it
a disjoint union of directed paths.  This remains true after cutting strips
at the mixed-hook boundary of a block union.  Escape-interval reuse and
closed networks are therefore both removed.  See
[`notes/2026-08-31-124313-injective-escape-strip-selection.md`](notes/2026-08-31-124313-injective-escape-strip-selection.md).

Claim 80 retains both branches.  Alternating the edge colours on each
degree-at-most-two escape component gives two complementary injective escape
selections, hence two defect-ranked path forests.  For one forest, the paths
containing canonical one-mesh occurrences number exactly `2u`.  Give every
finite arrow orbit and every three-mesh two labelled demands, using every
occurrence of a complete orbit, and give one chosen three-mesh two further
reserve demands.  Matching all `2f+2t+2` demands into distinct canonical-leaf
paths proves `u>=f+t+1` and therefore strict terminal surplus directly.  The
exact 748-state verifier has no full-orbit, leaf-path, or strict-reserve
failure, for any reserve-mesh choice.  Universally this strict leaf-routing
matching remains open.  It is now the preferred terminal target because it
bypasses `(BR)` for the full terminal total; proving the stronger block-union
theorem remains optional.  The load-bearing gap is the Hall/min-cut theorem
through complete finite-orbit hook stitching, not another local switch
comparison.  See
[`notes/2026-08-31-133157-two-colour-escape-forests-and-strict-leaf-routing.md`](notes/2026-08-31-133157-two-colour-escape-forests-and-strict-leaf-routing.md).

Claim 81 closes the pointwise-separation strengthening.  In 22 exact-corpus
states, no component flip of the proper escape two-colouring makes the pair
of complementary path labels injective on every finite orbit; fourteen of
those states have no nonlocal cover and no colour choice.  Both forests still
pass every leaf and reserve matching test.  Thus the next step must analyze a
minimal deficient Hall closure or an alternating augmenting system which
allows repeated orbit visits, rather than refining the occurrence label.  See
[`notes/2026-08-31-140835-pair-signature-separation-obstruction.md`](notes/2026-08-31-140835-pair-signature-separation-obstruction.md).

Claim 82 gives a smaller sufficient target.  In either Claim 80 forest, split the
canonical-leaf paths into the `u` monic-anchor paths and the `u` epic-anchor
paths.  Match one copy of every finite orbit and three-mesh, plus one extra
copy of a chosen three-mesh, into one polarity.  This immediately gives
`f+t+1<=u`.  In all 748 exact states the base `f+t` demands match separately
into both polarities, and every one of 4,323 three-meshes supports the extra
copy in at least one polarity.  Eleven meshes fail on exactly one side, so a
fixed-polarity theorem is false even in the diagnostic corpus.  One possible
route is base Hall in both polarities plus exclusion of tight closures on
both sides through the same mesh, but Claim 84 shows that this exclusion is
additional representation-theoretic content not supplied by joint routing.
See
[`notes/2026-08-31-144542-polarized-leaf-routing-reduction.md`](notes/2026-08-31-144542-polarized-leaf-routing-reduction.md).

Claim 83 normalizes the remaining Hall obstructions without further category
theory.  A minimal polarized base failure is connected and is either cyclic
or a demand tree whose resource vertices all have degree two.  Assuming base
Hall, a minimal tight closure through a reserve mesh is either cyclic or a
rooted tree whose unique resource leaf is private to that mesh.  In the exact
one-sided census, all seven non-singleton minimized closures are cyclic and
the only two trees are singleton meshes.  Thus the current mathematical task
is to lift an incidence cycle to Claim 78's directed defect descent while
cancelling finite-orbit hook resets, and to prove opposite-polarity slack for
the rooted-tree boundary case.  See
[`notes/2026-08-31-150229-polarized-hall-closure-dichotomy.md`](notes/2026-08-31-150229-polarized-hall-closure-dichotomy.md).

Claim 84 corrects the strategic priority.  An explicit three-demand system
has base matchings in both polarities and satisfies Claim 80's full joint
two-copy reserve matching, yet has crossed tight rooted closures preventing
Claim 82's reserve on either side.  Thus `(PLR)` is not a consequence of
`(SLR)` plus base Hall.  In the actual one-sided closures, every incidence
cycle contains a strict `g`-drop balanced by a reset at either a finite-orbit
or mesh jump; bare one-colour cycle descent is therefore also insufficient.
For the same tight set, the opposite-polarity slack is two or three, exactly
supporting the joint inequality

```text
|N_m(T)|+|N_e(T)| >= 2|T|+2
```

for mesh-containing `T`.  The preferred task is to express this joint slack
as boundary flux in the two forests and cancel finite-orbit resets in the
sum.  See
[`notes/2026-08-31-151308-polarized-routing-is-not-a-joint-hall-consequence.md`](notes/2026-08-31-151308-polarized-routing-is-not-a-joint-hall-consequence.md).

Claims 85--86 supply the first unconditional anchor-supply theorems for
this joint cut.  Every monochromatic three-mesh spawns three distinct
one-middle meshes through its critical charges (nonsimple by Claim 56,
noninjective/nonprojective because injective submodules and projective
quotients of indecomposables split off), with Claim 72's privacy making
the spawns globally distinct per colour; hence `u >= 3 max(t_00, t_33)`.
Every one-middle mesh is owned by the unique arrow orbit containing its
two arms, so the `2u` canonical leaf paths are partitioned among orbits
and `|N(O)| >= 2 m(O)` holds through private anchors.  Every finite
orbit starts epic at an injective and ends monic at a projective; its
nonsimple end charges spawn further one-meshes, distinct per side by
Claim 33.  Polarity flips along an orbit are classified: epi-to-mono
flips occur only at one-mesh passages, mixed-hook columns, and
nonaligned type-`(1,2)` columns, so an orbit owning no one-mesh must
cross a mixed hook or such a column: the naked orbits are confined to
exactly the recorded hook-reset material.  See
[`notes/2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md`](notes/2026-08-31-200558-one-mesh-spawning-ownership-end-anchors.md).

Claim 87 then pins the boundary occurrences to the same structural
position as the critical ports: a projective-source quotient occurrence
is the unique far extremum of its factor order (Nakayama plus splitting),
and dually on the injective side.  Hence critical and boundary spawn
charges are pairwise distinct and

```text
u >= 3 t_33 + e_mono,          u >= 3 t_00 + e_epi.
```

This also explains Claim 39's failure structurally: boundary occurrences
have the longest anchor chains, so endpoint-only routing is maximally
exposed to nonlocal diversion.  See
[`notes/2026-08-31-201716-boundary-occurrences-are-far-extremal.md`](notes/2026-08-31-201716-boundary-occurrences-are-far-extremal.md).

A complete port-collision census over all 6,234 three-middle meshes of
both corpora finds exactly two meshes whose six ports fail to lie on six
distinct forest paths, both in the `s5` layer through the sibling-escape
mechanism at mixed meshes (same-charge same-polarity ports whose
intra-mesh nonlocal cover's escape bundles the far sibling with the
escape port).  Same-charge lower monic and upper epic sibling ports are
proved to lie in distinct strips, and Claim 72 excludes the mechanism at
monochromatic meshes entirely.  Mesh degree loss is therefore
leak-driven: 272 meshes lose one port and 4 lose two ports to nonleaf
boundary sinks, which are exactly the simple-charge orders whose near
extremum is not a one-mesh anchor.  The open quantitative question is
the leak bound, not collision control.  See
[`notes/2026-08-31-205600-mesh-port-collision-census.md`](notes/2026-08-31-205600-mesh-port-collision-census.md).

Claim 88 closes the forest's global geometry.  Occurring charges are
never projective (surjections onto projectives split) nor injective, so
with Claim 87 the AR-boundary alternative of Claim 73's cover
trichotomy is vacuous: every cover is a two-middle smoothing or is
three-mesh-registered with both Claim 75 escapes.  Hence forest sinks
are exactly the near-extremum strips, components biject with occurring
charges, one-mesh anchors lie only in sinks, and a component is leaf
iff its sink charge's attached mesh is one-middle.  Every nonleaf
component sinks at a simple end of a monochromatic mesh (type `(0,0)`
mono side, all-monic epi side, by Claim 33); mixed meshes absorb no
leaks.  The `--leak-probe` census over the full 748-state corpus and
the seven-point stratum finds zero violations, with nonleaf components
confined to the incidence families and every other family exactly
`2u`-component all-leaf.  The leak question is now: how many components
can one monochromatic simple charge absorb, and why at most two ports
of any single mesh leak.  See
[`notes/2026-08-31-211138-forest-sink-leak-classification.md`](notes/2026-08-31-211138-forest-sink-leak-classification.md).

Claim 89 reduces the per-mesh leak bound to a single open local lemma,
arm-charge anchoredness `(NS)`: lower-arm cokernels and upper-arm
kernels of three-middle meshes always have one-middle attached meshes.
Granting `(NS)`, nonleaf components are isolated single-strip vertices
whose unique three-middle contact is the extremal occurrence at an
upper monic or lower epic arm, and a type-`(p,q)` mesh loses at most
`p + (3-q) = 2 - s` ports — surplus-zero meshes keep the four leaf
ports the joint cut needs.  The exact anatomy is verified with zero
failures on all 459 incidence algebras and holds vacuously elsewhere.
Toward `(NS)`: lower-arm quotients never factor through projectives
(new unconditional pairing lemma), and the all-lift case forces heavy
rigidity (`B_1 + B_2` a summand of the monochromatic mesh middles).
The case collapse leaves exactly one live configuration: the all-lift
case is vacuous (an irreducible map cannot factor through two
non-split maps), so `(NS)` holds wherever the mesh end has length
other than two, and only the doubly monochromatic three-mesh stack
around a length-two module survives — `q` irreducible, both order
minima pinned, `alpha(tau C) = 3` propagating.  Its exclusion is a
global stable-quiver problem (injective/projective middle degree gaps
and folded periodic components); it passes every local consistency
check.  A micro-probe confirms every lower-arm
cokernel mesh in incidence 5+6 is one-middle (963 of 963).  See
[`notes/2026-08-31-222539-per-mesh-leak-bound-reduction.md`](notes/2026-08-31-222539-per-mesh-leak-bound-reduction.md).

The endgame is now mapped as five exact sub-lemmas: (L1) the stack
exclusion completing the leak formula, (L2) the degree-four bound,
(L3) collision control, (L4) naked-orbit routing through hook
material, and (L5) the joint Hall assembly along Claim 71's
block-union identity.  Claim 90's single-leak-per-polarity theorem
was REFUTED the same evening it was proved: four meshes in the
evidence base (two in incidence 6, two in the seven-point stratum,
types `(0,1)` and `(2,3)`) carry two same-polarity leaks with
distinct simple charges, which live in different factor orders and
are never comparable.  A second wave withdrew more: leaking quotients
are never irreducible in scope (0 of 224 in the seven-point stratum),
the proofs rested on a false dichotomy applied to non-almost-split
arm sequences, and with them the whole (NS) case collapse is
withdrawn — (NS) is open at every configuration again, the length-two
stack only the surviving computational candidate.
The replacement is Claim 91: cross-column monicity (a monic upper arm
forces both opposite-column lower arms monic; only eight mesh types
exist, surplus is at least `-1`) and sibling rigidity (same-charge
monic lower siblings force all uppers epic).  The rebuilt audit gives
every mesh four leaf ports except three exact residues: (A) a third
same-polarity leak at a `(3,3)`/`(0,0)` mesh, (B) three or more
adjacent sibling covers at a `(0,3)` mesh, (C) long-range collisions
— all unobserved in scope.

The night ended with the foundation audit closed positively and the
open set converging.  The into-cokernel dichotomy is a theorem
(pullback proof), so Claims 72/74/75 and the lift/factor enumeration
are sound; only the two crossover-form proofs stay withdrawn.  An
`(NS)` failure now has exactly two branches: `q` irreducible (the
stack shape), or `q` factoring through every arm of the charge mesh
individually — and then through the mesh diagonal `tau C -> C`, with
`Ext^1(C, X) != 0`; the refutation must be lower-arm-specific since
real leaks realize this branch on the upper side.  Simple-charge
meshes are automatically monochromatic, so "unanchored simple" just
means AR in-degree at least two.  Residue (A) and the `(L4)` residue
are one object, the BOUNDARY LEAK: a projective with indecomposable
radical whose top has in-degree at least two and occurs exactly once
(ten in scope, all conforming to the anchoredness law: never two at
one mesh, 819 of 819 negative-surplus meshes).  `(L4)` is proved for
orbits with nonsimple end charges.  Sharpest open set: prove the
anchoredness law (at most two boundary leaks per negative mesh
suffices), refute the `(NS)` factoring branch at lower arms, close
`(B)`/`(C)` (both empty in scope), and assemble `(L5)`.  All five are computationally verified across the full
evidence base; each is stated precisely in
[`notes/2026-08-31-231648-jh-endgame-map.md`](notes/2026-08-31-231648-jh-endgame-map.md).

The equality strand's one-step lift is now a THEOREM, cover-free
and unconditional (Claim 92): after Butler--Ringel closes the
noninjective case, the last candidate violator of the BHK one-step
criterion — the new projective again projective-injective with two
branch quotients — is impossible.  Shared branch-top vertices give a
projective-line family of pairwise non-isomorphic same-dimension
quotients (the socle-shift lemma makes End U act by scalars on socle
sections), contradicting representation-finiteness over any field;
distinct tops put two live compositions into the socle arrow,
breaking special biseriality of the rejected quotient.  Two model
algebras verify the anatomy exactly (26/26 predictions).  Special
biseriality thus descends through every rejection step; the equality
half of Conjecture A reduces to the terminal algebra, where terminal
equality must force a string algebra — part of the terminal program
itself.  See
[`notes/2026-09-01-015426-tower-exclusion-unconditional.md`](notes/2026-09-01-015426-tower-exclusion-unconditional.md).

Residue (A) is reduced to one local lemma (Claim 93).  A complete
census of radical-equality columns (projective middles whose upper
arm is the radical inclusion) at all `(3,3)`/`(0,0)` meshes across
every stratum shows a perfect dichotomy: meshes with two or more
radeq columns (435 of them, 1016 columns) always have every radeq
top anchored by a one-mesh with monic upper — automatically a second
occurrence, killing the leak singleton — while all ten leak meshes
have exactly one radeq column, the leak itself.  The open Lemma L
(two radeq columns force twice-occurring radeq charges) would give
at most ONE leak per negative-surplus mesh.  Proved platform: middle
images intersect pairwise trivially, the third-column quotient
`Y = X/B_3` is indecomposable with two nonsplit simple-cokernel
sequences, and `Ext^1(gamma, P') /= 0` yields a nonzero map
`P' -> tau(gamma)`.  See
[`notes/2026-09-01-022601-radeq-dichotomy-residue-A.md`](notes/2026-09-01-022601-radeq-dichotomy-residue-A.md).

Later the same night: `(L4)` sharpened to the thin-orbit law (a
boundary-leak orbit is a tau-corridor whose interior meshes are all
one-meshes; reduced to an out-degree recursion with both side
conditions verified in scope), and residue (B) reduced by order
totality to the no-triple-sibling Lemma B' with a proved platform
(intersection identity `K_l ~ B_i ∩ B_j`, sibling strictness
verified on the two s5 witnesses, local-end vacuity, doubled
top-multiplicity; extended the next morning by Claim 95's
direct-sum identities `X/(B_i ∩ B_j) ~ C_i + C_j` and
`T/(K_i + K_j) ~ C_l`, the Case I/II dichotomy that rigidifies the
triple configuration, and Claim 96's clearance of the twist-3
danger stratum — `(D_4, s, 3)` crowns are sibling-free with
`chi = 6s` and exact census laws for s = 1..4).  Before dawn the
Case analysis closed further: Case II with both charges simple is
IMPOSSIBLE (Claim 98's quiver rigidity — no parallel arrows, no
double loops — against the forced `dim Ext^1(C, D) >= 2`), the
nonsimple branch reduces to a branching tau-corridor between `D`
and `tau C` (the `(L4)` object), and the new anchoring census
(Claim 97: all 417 lower charges of all 139 in-scope `(0,3)`
meshes have one-middle meshes) supplies the common-W platform.
Two shortcut routes to Claim 97's simple half were refuted with
witnesses (projective-target exclusivity; boundary-pair).
Sharpest open lemmas, in rough order of reach: Claim 97's simple
half, Lemma B' Case I and the corridor branch, Lemma L
(multi-radeq second occurrences, reduced to `alpha(top) = 1`),
the thin-orbit side conditions, the `(NS)` lower-arm branch,
`(L5)` assembly, and the terminal-equality base — the last now
the ONLY thing between the equality half and Conjecture A's
equality statement, since the one-step lift is a theorem (Claim
92).

The dawn run of 2026-09-01 rebuilt residue (A) from scratch
without Lemma L (Claims 100-104).  The slot identity
`alpha(tau^- P) = 1 + slots(P)` makes each slot-free radeq column's
sequence `0 -> P -> X -> tau^- P -> 0` almost split; two slot-free
radeq columns with an injective translate are impossible (socle and
envelope arguments; audited with zero forbidden pairs on 151
algebras), and the surviving case-(gamma) pairs carry a shared thin
LADDER with the K0 identity
`[tau^-k P] - [tau^-k P'] = (-1)^k([gamma] - [gamma'])`.  Top
capture anchors both tops at any dimension-1 ladder level (26/26
thin pairs), the cross-SES theorem stitches the third column
through both lines, ladders die synchronized in one of two typed
ends — (D1) rung-injective, or (D2) whose death mesh's kernels ARE
`{gamma, gamma'}` and whose boundary injectives `I(gamma),
I(gamma')` share their socle-quotient, a self-dual double-radeq
configuration over the opposite algebra — and the cover of every
radeq top routes through a sibling translate (Claim 104, 84/84,
stack branch empty, slots absorbed by cover uniqueness).  Residue
(A) is now: (H1) slot-freeness along the leak lines (= corridor
condition 1, verified 8/8) plus the never-dim-1 exclusion at the
two death ends.  The incomparability lemma (Claim 101) also hands
Lemma B' the pairwise hyperplane property with no sibling
hypothesis.

The never-dim-1 exclusion is now CLOSED under (H1) (2026-09-02,
Claim 105): Lemma A (injective middle forces a simple end, so (D1)
deaths are captures), Theorem B (death-socle rule from the K0
identity and Cartan symmetry), and Theorem C (the additive function
`dim Hom(gamma, -)` compared along the two lines forces `gamma` onto
the ladder, `alpha(gamma) = 1`).  Residue (A) is (H1) plus the two
scope checks named in the note; the branched census (29/29 columns
still anchored) makes an (H1)-free proof the next target.  See
[`notes/2026-09-02-083356-radeq-top-capture-theorem.md`](notes/2026-09-02-083356-radeq-top-capture-theorem.md).

(H1) is REMOVED (Claim 106, 09:23): one-arrow anchoring (`E` embeds
in `I(top rad P_x)`, so `alpha(S_x) <= out-degree(x)`) plus the
shared-radical quiver argument (Gabriel) prove Lemma L outright.
Residue (A) is now Lemma Y: at a `(3,3)` mesh, unanchored simple
upper cokernel => projective middle.  See
[`notes/2026-09-02-092335-shared-radical-anchoring-theorem.md`](notes/2026-09-02-092335-shared-radical-anchoring-theorem.md).

Claim 107 (chain top transfer, radeq leak isolation): a `(3,3)` mesh
cannot carry a radeq leak plus a second leak (chain hypothesis holds
118/118 in scope).  Residue (A) = three leaks with all middles
nonprojective, excluded by Lemma Y' (open, exact in scope: 76/76 and
6/6).  `(3,3)` meshes are pullbacks of the cosyzygy sequence of `A`.
See [`notes/2026-09-02-102241-three-mesh-chain-transfer-and-radeq-isolation.md`](notes/2026-09-02-102241-three-mesh-chain-transfer-and-radeq-isolation.md).

Claim 108 (three-leak exclusion): under (H-thin) and (H-local)
`|top A| <= n_x + 1` — both exact in scope — three leaks at a `(3,3)`
mesh give a four-cycle or hexagon in the separated quiver.  Residue
(A) = (H-thin) + (H-local) at unanchored `(3,3)` columns.  Sharpest
target: prove `|top(tau X)| <= 2` at a `(3,3)` mesh with a simple
cokernel (exact in scope).  See [`notes/2026-09-02-103833-three-leak-exclusion-under-local-top.md`](notes/2026-09-02-103833-three-leak-exclusion-under-local-top.md).
Addendum: residue (A) also follows from `top X = (+) S_{x_i}` at
the three-leak mesh, or from `omega >= 3` for the target overlap; a
radical slot at `A` is impossible there.  Exact laws over 143
`(3,3)` meshes: `|top A| = 1` except at radeq-leak meshes (`= 2`),
`|top X| = |soc A| + 2`, `n_x <= 2`.  See
[`notes/2026-09-02-104806-three-leak-overlap-forms-and-start-term-laws.md`](notes/2026-09-02-104806-three-leak-overlap-forms-and-start-term-laws.md).
Claim 109 (ladder form): with chains of length one and no injective
co-slots at `A` or the radicals, `tau A` maps onto each radical and
the target overlap forces a cycle; residue (A) is closed under
either Claim 108's or Claim 109's hypotheses.  Open: chains of
length at least two at a three-leak mesh.  See
[`notes/2026-09-02-110601-three-leak-exclusion-ladder-form.md`](notes/2026-09-02-110601-three-leak-exclusion-ladder-form.md).

The exact evidence base is enlarged and sharpened.  A new closed
stratum of all 328 positive-definite connected seven-point incidence
algebras passes every strict leaf-routing, reserve, spawn, ownership,
and end-anchor test, and on both corpora the exact minimum joint Hall
slack, computed by maximum-flow closure over all demand subsets, is at
least `2` for every mesh-containing subset (met with equality in 33 of
748 and 6 of 328 states) and at least `0` for flat subsets.  Every
joint-tight closure observed has the ownership balance
`|N(T)| = 2 sum m(O)`; the joint cut localizes on such closures to the
block-union surplus statement.  A tempting flip-conservation shortcut is
closed: the defect excess `g` is usually but not always preserved at
polarity flips (rare `±2`/`±3` jumps occur at mixed-hook and most
three-mesh flip columns in the exact corpora), so no exact
flip-invariance lemma is available.  See
[`notes/2026-08-31-200841-seven-point-incidence-stress-stratum.md`](notes/2026-08-31-200841-seven-point-incidence-stress-stratum.md).

Claim 58's alternating-component Hall reduction remains the finer
two-colour realization behind this target.  Pair Claim 57's mono and epi
paths at their common one-mesh sources, at the
two ends of every finite arrow-translation orbit, and once at each
nonmonochromatic three-mesh.  The resulting degree-one/two multigraph has
exactly

```text
R=sum_(X nonmonochromatic)(q_X-p_X-1)
```

open components.  Join each `33` or `00` demand to every open component
containing one of its three selected passages.  A left-saturating matching
proves terminal nonnegativity.

Claim 59 now gives the intrinsic sectional lift.  Assem--Simson--Skowroński's
no-multiple-arrows theorem makes every almost-split middle term squarefree.
Thus an opposed passage through `X` lifts to

```text
B_i -> X -> tau^(-1)B_j,       B_i!=B_j,
```

and the selected mono and epi paths are genuine sectional paths in the
original finite AR quiver.  The local matchings can be coordinated so that
the ordinary unmatched switch at every nonmonochromatic three-mesh also has
distinct indices and is sectional.  No unfolding is used.  The only
nonsectional switches left are the same-index turn at a one-mesh source and
the chain of same-index turns encoded by a finite arrow-translation orbit.

The exact Hall target has also narrowed.  It is enough to prove:

```text
(CU) an open component meets at most one distinct 33 and one distinct 00;
(PI) the unique neighbor of a degree-one demand is private.
```

Then every nonisolated demand has degree at least two while every resource
has degree at most two, so Hall follows.  Equivalently, `(CU)` reduces a
minimal failure to a tree whose resource vertices all have degree two, and
`(PI)` excludes its demand leaves.  Both properties hold in the corrected
749-state `GF(2)` diagnostic: the 355 demands have degree profile
`26,155,174` in degrees `1,2,3`; all 26 degree-one demands are private; and
the only three shared resources form `K_(2,3)` between the unique `33` and
`00` demands in `incidence_6_21`.  This is finite evidence, not a universal
proof.  The old two-passage/load-two
shortcut remains false in 18 states.  The strict saturation case needed for
terminal equality remains separate.

The same exact verifier now isolates a sharper individual-path target.  All
519 selected `33` passages lie on monic paths whose only matched three-mesh
passage is that `33`; 513 of those paths reach the projective boundary and
six end at an unmatched type `(0,2)` port.  Dually, the 546 selected `00`
passages lie on otherwise three-mesh-free epic paths; 540 reach the injective
boundary and six end at type `(1,3)`.  This suggests a token-absorption lemma:
the three trajectories created by a monochromatic fork can be routed to the
boundary or absorbed by the first later branching mesh.  It would prove
same-colour uniqueness inside each individual colour path, but not across an
alternating component.

The literature audit locates the remaining split precisely.  Brenner's
length propagation and the no-sectional-bypass theorem act along the
squarefree sectional staircase.  Liu's pre-sectional theory cannot cross a
one-middle same-index turn: pre-sectionality would require two copies of the
hook vertex in the middle term, while the finite-type middle term is
squarefree, and the corresponding two-arrow composition is the one-term
mesh-zero relation.  Thus individual-path absorption and source/boundary
hook stitching are now separate open obligations.  See
[`notes/2026-08-30-232152-monochromatic-path-extremality-and-hook-barrier.md`](notes/2026-08-30-232152-monochromatic-path-extremality-and-hook-barrier.md).

Claim 60 now gives a smaller factor-order target for the individual paths.
At type `33`, Claim 56 makes every incoming cokernel charge nonsimple, so
Claim 31 supplies its canonical one-mesh anchor; the dual holds at type
`00`.  If the marked occurrence and this anchor are joined by only
two-middle fixed-charge smoothings, then that monochromatic mesh is the first
three-mesh on its colour path, and two same-colour marks on one path are
impossible.  This anchor-incidence property holds for all 519 mono and 546
epi marked occurrences in the exact corpus.  The broad fixed-charge interval
shortcut is false: 1,788 mono and 1,818 epi labels split into two or three
two-mesh components.  Thus the live proof target is extremality of the
marked occurrence on its anchor component, not global connectedness of all
charge occurrences.  See
[`notes/2026-08-31-001631-monochromatic-anchor-incidence-target.md`](notes/2026-08-31-001631-monochromatic-anchor-incidence-target.md).

Claim 61 gives a matching-independent outgoing-side formulation.  Every
non-anchor fixed-cokernel monic component is a squarefree two-mesh strip from
an upper three-mesh port to a lower three-mesh port or the projective
boundary.  The exact no-second-fork target is that every finite endpoint has
`p=0`; dually a non-anchor fixed-kernel epic strip should end at the injective
boundary or where `q=3`.  These hypotheses immediately stop a selected path
leaving `33` or `00`, respectively.  The 749-state census has no failure: the
critical profiles are

```text
upper type 33 mono: 513 projective boundary + 6 lower type (0,2),
lower type 00 epi:  540 injective boundary + 6 upper type (1,3).
```

More generally all ten finite non-anchor mono endpoints have `p=0` and all
ten finite non-anchor epi endpoints have `q=3`.  Brenner's unconditional
composition-length fork propagation runs along the strip but does not yet
turn a second endpoint fork into a sectional bypass.  Assuming that a
translated monomorphism remains monic would import ABPRS condition `(A)`, so
that step remains forbidden until proved intrinsically.  See
[`notes/2026-08-31-005559-fixed-charge-no-second-fork-target.md`](notes/2026-08-31-005559-fixed-charge-no-second-fork-target.md).

The direct translation shortcut has now been tested and retired.  Brenner's
1998 theorem classifies an individual epic-to-monic switch: the old kernel and
new cokernel have matched simple top/socle and exactly one is simple, with a
dual statement for a monic-to-epic switch.  It does not prescribe the
translated polarity.  Arbitrary nonsimple fixed-charge components in the
exact corpus can genuinely mix translated mono and epi phases.  Critical
type-`33`/`00` source components are phase-homogeneous in all 749 states, but
both phases occur even among the six finite endpoints of each colour and
simplicity does not select one.  Ringel--Schmidmeier's submodule-category
translation formula and Brenner's later kernel theorem add no endpoint
incompatibility beyond Claims 31 and 33.  A proof of no-second-fork must
therefore control the projective/injective correction and obtain an actual
endpoint-factorization or Hall-core contradiction, rather than infer a global
translation phase.  See
[`notes/2026-08-31-015617-translated-strip-switch-obstruction.md`](notes/2026-08-31-015617-translated-strip-switch-obstruction.md).

Claims 62--63 now remove the apparent aligned type `(1,2)` obstruction.
Exactness of the almost-split sequence forbids an upper monomorphism and a
lower epimorphism at distinct middle-summand indices.  Hence every realizable
type `(1,2)` mesh has complementary upper- and lower-monic index sets, and
Claim 62's abstract aligned exception cannot occur.  Every specified lower
monic or upper epic port at a nonmonochromatic mesh can be left unmatched.

There is also a simultaneous local theorem.  At positive reserve `q-p>=2`,
one prescribed endpoint of each colour can be kept extra while a further
distinct-index pair supplies the ordinary stitch.  At any ordinary stitch,
with unmatched upper epic arm `a_i`, unmatched lower monic arm `b_j`, and
third middle summand `B_k`, exactness gives the canonical nonsplit bridge

```text
0 -> ker(a_i) -> B_k -> coker(b_j) -> 0.
```

The bridge maps factor through the almost-split endpoints, so they are not
irreducible and do not create an AR-quiver shortcut.  The live target is now
global: exclude a deficient alternating Hall tree coupled by reserve-zero
ordinary bridges, same-index one-mesh and finite-orbit hooks, and competing
same-colour requests for one local capacity.  See
[`notes/2026-08-31-022835-cross-polarity-exclusion-and-simultaneous-absorption.md`](notes/2026-08-31-022835-cross-polarity-exclusion-and-simultaneous-absorption.md).

Claim 64 now packages the complete local network.  The opposed matchings and
ordinary pair can be chosen so that their complementary third indices are
distinct.  Thus the three middle summands at a nonmonochromatic mesh split
into same-colour passage tokens, one ordinary mixed-bridge token, and exactly
`q-p-1` reserve summands; a monochromatic mesh uses all three as passage
tokens.  Summing the associated exact sequences over all paths gives the
global state sum

```text
boundary charges + extra endpoint charges
 + 2 ordinary third summands + reserve summands
 = one-mesh middle summands + all three-mesh middle summands
```

in `K_0(A)`, with literal multiplicities.  This realizes the alternating
graph algebraically but does not yet imply its unweighted Hall inequality.

The remaining connector is genuinely different.  An ordinary bridge
`0->K->B->V->0` induces a nonzero stable map `tau^(-1)K->V`, and the two
normalized labels at a one-mesh source agree.  Claim 65 refutes the analogous
boundary orientation over the campaign's field scope: a terminal
representation-directed six-point incidence algebra has two finite boundary
orbits pairing modules of disjoint support in opposite orders, so Hom is zero
both ways.  A hereditary `D5` example has paired simples in opposite orders
which are orthogonal in every Ext degree.  Exact incidence examples also
refute sourcewise complementarity
of boundary and ordinary endpoints.  The live target is therefore a
boundary-permutation-aware exact-network theorem: a deficient Hall tree must
yield an impossible pre-sectional/no-hook configuration while the full
finite-orbit intervals and their permutation are retained.  See
[`notes/2026-08-31-024804-middle-summand-state-sum-and-boundary-hom-obstruction.md`](notes/2026-08-31-024804-middle-summand-state-sum-and-boundary-hom-obstruction.md).

Claim 66 closes the broad Auslander-regular shortcut.  For the classical
Auslander algebra `Gamma=End_A(M)` and the sum `S` of its simples, the target
is exactly

```text
dim Ext^1_Gamma(S,S) <= 2 dim Ext^2_Gamma(S,S).
```

The two dimensions are the total AR-arrow and nonprojective-mesh counts.  A
four-vertex commutative-diamond algebra from the recent survey is already
right diagonal Auslander-regular but has Ext dimensions `(4,1)`, so the
display fails there.  Hence diagonality, perfect simples, the grade/AR
permutation, endpoint multiplicity one, and Coxeter--Bruhat triangularity do
not imply the sign.  Any Auslander-algebra proof must use the extra classical
condition `domdim>=2` in a way that controls first Ext; in the Koszul case this
is the same middle-layer Hall inequality in the dual translation algebra.
The most direct multiplication-rank implementation is already false: in
terminal hereditary `D5`, three projective-boundary arrows share one adjacent
mesh, so even two local copies of every mesh slot give structural rank `27`
for `28` arrows, despite the strict global bound `28<30`.
See
[`notes/2026-08-31-031117-auslander-ext-reformulation-and-regular-counterexample.md`](notes/2026-08-31-031117-auslander-ext-reformulation-and-regular-counterexample.md).

Claim 67 gives the required nonlocal replacement.  For a family `T` of
complete arrow-translation orbits, its exact doubled-mesh Hall slack is

```text
sum_(X met by T)(2-r_X(T)-p_X(T)+q_X(T)).
```

This recovers the full terminal surplus when all orbits are selected and is
nonnegative termwise except at fully selected monochromatic three-meshes.
Thus a hypothetical Hall failure contains a connected negative-curvature
orbit family whose partial boundary meshes all have too little positive
curvature to discharge its monochromatic branch points.  This retains the
entire boundary permutation and eliminates the separate incidence-forest
obligation in Claim 53.  The universal exclusion is open; the exact
748-state graph saturates all 60,446 arrows, and every forced closure around
a three-mesh has positive slack.  All proper optimal closures cut only along
the mixed two-mesh hook just described.

Claim 68 then gives the exact conditional finish for those closures.  A
union of hook-cut branching blocks has curvature equal to the sum of its
block weights plus twice its inward mixed-hook cuts.  The 622 exact blocks
are all positive.  The live proof work is therefore `(BR)` boundary reduction
and `(BP)` one-block positivity, not another global matching construction.

The earlier tau-orbit branch-balance route is built on Claims 30 and 45 and
remains a secondary consistency route.
Drozd--Kirichenko rejection preserves the magnitude surplus and removes every
nonsimple projective--injective; Krause then bounds every remaining mesh by
three middle summands.  If `p_X` and `q_X` count the mono arms on the `tau X`
and `X` sides of a terminal mesh, respectively, then

```text
chi(A-mod)-rank(A)
  =E_1-ell-E_3
  =sum_(alpha(X)=3)(q_X-p_X-1).
```

For the eight allowed three-arm types, define

```text
M=n_01+n_02+n_03-n_23-n_33,
E=n_03+n_13+n_23-n_00-n_01.
```

The terminal surplus is exactly `M+E`.  The current theorem target is that on
every finite tau-orbit, ordered injective-to-projective, every prefix has
nonnegative `M`-balance and every suffix has nonnegative `E`-balance.  The
three-arm meshes should form one consecutive block and every nonempty block
should have strictly positive combined surplus.  This would prove the
terminal inequality and strictness whenever `E_3>0`, without a Hall graph.

Claim 45 verifies this in 748 exact `GF(2)` terminal states: 4,836 tau-orbits,
49 cyclic orbits, and 622 maximal three-arm blocks.  The enlarged scope adds
all 472 orientations of hereditary `D4,...,D8,E6,E7,E8`.  No orbit has two
blocks, and every nonempty block has surplus at least one.  For consecutive
block types `(p_i,q_i)`, every transport gap `d_i=q_i-p_(i+1)` is nonnegative,
and every initial gap word in a linearly cut block satisfies
`d_1+...+d_r>=r-1`.  More strongly, every contiguous gap word has at most
one unit of deficit.  Every linearly cut block has `p_1<=1`, `q_L>=2`, and
`q_L-p_1>=2`; when the endpoint difference is two, its total gap is at least
`L-1`.  These interval and endpoint statements imply strict block surplus by
telescoping.  Liu's cover-free
five-arrow length comparison gives the adjacent projective/injective boundary
obstruction.  Brenner's elementary no-hook composition-length argument is the
candidate mechanism excluding a second block.  Adjacent type monotonicity is
false, even without boundary middle terms; the proof must control a whole
branching block.  The likely implementations are a sectional-turn branching
forest or a direct proof of the transport parenthesis inequality.  Bautista's
sectional `D4` reflection recurrence is auxiliary but cannot prove the sign by
itself: its projective correction cone admits arbitrarily repeated synthetic
`(2,3)` transitions.  See
[`notes/2026-08-30-123833-tau-orbit-branch-balance.md`](notes/2026-08-30-123833-tau-orbit-branch-balance.md).

Claim 46 gives a valid conditional telescoping reduction using a binary
phase on triples.  Claim 47 verified one fixed 25-state phase table throughout
the exact 748-state corpus.  Claim 49 now shows that this table is not
universal.  For the radical-square-zero algebra of the bidirected three-star,
whose separated quiver is `D4 disjoint union D4`, the unique block has

```text
types (03,33,00,03),
gaps  (0,3,0).
```

Every interval inequality holds, but the table assigns phase zero to both
overlapping triples and incorrectly demands that the final zero gap be at
least one.  The middle gap `3` has discharged the deficit created by the
first zero, information which a phase inferred only from the latest triple
forgets.  The universal target is therefore again the full interval theorem,
now in its intrinsic reserve form: a zero stores one deficit unit and a later
gap at least two discharges it.  The representation-theoretic task is to show
that each stored zero is discharged before another zero.  By Claim 50 this is
equivalent to excluding a gap factor `0,1,...,1,0`, not to excluding a fixed
finite list of four-mesh shifts.

Claim 48 proves the first local hypothesis universally, including the
projective/injective boundary cases.  Liu's five-arrow contradiction and the
multiplicity-aware length-one case of Brenner's no-hook propagation show
that a continuing monic arm cannot reverse to an epic arm.  For one gap the
remaining boundary count has the exact form

```text
d=a+b-c,
```

where `a,b>=0`, `c` is the number of monic upper arms ending in injective
middle terms, and `c<=1`.  If `c=1`, the local type and the paired projective
middle term rule out `d<0`.  At equality `d=0`, in fact `a=b=c=0`; a second
fork-propagation argument removes every projective/injective middle
occurrence.  Hence all three arms at a zero gap continue under translation
with their mono/epi orientations unchanged.  This boundary-free persistence
is now the input for a whole-block no-hook/reserve argument.

The hereditary stress test and transport refinement are recorded in
[`notes/2026-08-30-131919-tau-transport-stress-test.md`](notes/2026-08-30-131919-tau-transport-stress-test.md).
The sharper interval and endpoint reduction is recorded in
[`notes/2026-08-30-135631-interval-transport-and-endpoint-strictness.md`](notes/2026-08-30-135631-interval-transport-and-endpoint-strictness.md).
The fixed local phase reduction is recorded in
[`notes/2026-08-30-142051-three-mesh-phase-potential.md`](notes/2026-08-30-142051-three-mesh-phase-potential.md).
Boundary-safe adjacent transport is proved in
[`notes/2026-08-30-144721-boundary-safe-adjacent-transport.md`](notes/2026-08-30-144721-boundary-safe-adjacent-transport.md).
The fixed-phase obstruction and reserve correction are recorded in
[`notes/2026-08-30-154339-fixed-phase-obstruction.md`](notes/2026-08-30-154339-fixed-phase-obstruction.md).

Claim 51 also rules out the natural attempt to recover the reserve from one
mesh's composition lengths.  Two hereditary `D5` orientations contain the
same complete unordered signature

```text
((p,q),length(tau X),length(X),middle lengths)
  =((0,2),7,5,(3,3,6)),
```

but place it on opposite sides of a zero gap.  Any binary telescoping phase
must assign it both zero and one.  Thus neither a fixed type table nor a
single-mesh length profile carries the missing state.  The active proof route
must retain global sectional ancestry or fixed-charge strand order; Brenner's
length no-hook lemma is a propagation input inside that construction, not a
stand-alone local phase.  See
[`notes/2026-08-30-162335-length-signature-phase-obstruction.md`](notes/2026-08-30-162335-length-signature-phase-obstruction.md).

Claim 52 sharpens the global target in the exact 748-state corpus.  Only six
blocks contain at least two zero gaps: three have `(0,3,0)` and three have
`(0,2,2,0)`.  Thus every intervening gap between consecutive zeros is at
least two in that scope.  The next universal target is the stronger
unit-loss irreversibility statement: after boundary-free zero persistence,
once a gap of one occurs, the same block cannot return to gap zero.  This is
not yet proved, but it aligns directly with a global sectional-ancestry
construction and avoids asking a local phase to remember history.  See
[`notes/2026-08-30-164132-multi-zero-gap-rigidity.md`](notes/2026-08-30-164132-multi-zero-gap-rigidity.md).

Claim 53 now supplies a second global formulation suited to the same no-hook
mechanism.  Glue Claim 30's monic strands at their three-arm endpoints, and do
the same independently for epic strands.  For component counts `C_m,C_e`,
cycle ranks `h_m,h_e`, and monochromatic counts `n_00,n_33`, direct Euler
counting gives

```text
M=C_m-h_m-ell+n_33,
E=C_e-h_e-ell+n_00,
chi(A-mod)-rank(A)
 =C_m+C_e-h_m-h_e-2ell+n_00+n_33.
```

All 6,347 monic and 6,326 epic components in the exact 748-state scope are
trees, as are the six components of each colour in Claim 49's
bidirected-three-star.  This is finite evidence only.  A cover-free proof via
this route has two separate obligations: convert an incidence cycle into a
forbidden pre-sectional crown, and then prove the residual global boundary
capacity `C_m+C_e+n_00+n_33>=2ell`.  The second step cannot be replaced by
componentwise positivity; the bidirected-three-star already has a negative
monic tree at its `33` mesh, compensated by other components.  See
[`notes/2026-08-30-173202-bicoloured-incidence-euler-reduction.md`](notes/2026-08-30-173202-bicoloured-incidence-euler-reduction.md).

The boundary step now has an exact two-fold Hall formulation.  Use all monic
and epic components and one capacity-one correction for each type `00` or
`33` mesh.  Give each finite arrow-translation orbit two labelled demands,
adjacent to the colour components and monochromatic corrections it meets.
A left-saturating matching proves the boundary capacity.  In the 748-state
scope all 8,056 demands match into the 13,024 available resources; the
bidirected-three-star matches all 12 of its demands into 14 resources.  This
is finite evidence, not a universal Hall theorem.  A minimal Hall failure and
an incidence cycle are now two versions of the same remaining crown problem:
the missing proof must retain colour and convert the alternating object into
an oriented pre-sectional configuration to which Liu--Brenner no-hook
propagation applies.

Claim 54 makes the Hall-to-crown step exact.  An inclusion-minimal deficient
set of the labelled demands has deficiency one and no private resource.  Its
induced bipartite graph is connected and has cycle rank at least two, because
every finite arrow orbit meets distinct epic and monic endpoint components;
deleting any one labelled demand leaves a perfect matching.  Assuming the
two incidence graphs are forests, their unique component paths lift a cycle
basis canonically to a matched, coupled family of coloured crowns made from
theta-orbit intervals and fixed-charge strands.  This is narrower than an
arbitrary crown, which can occur without Hall failure.  The remaining gap is
the orientation lemma: opposite-arm smoothings and same-level turns in this
bicyclic core must be converted to a pre-sectional or direct finite-degree
contradiction without unfolding the AR quiver.

Claim 55 removes the remaining graph-theoretic ambiguity from that capacity
step.  Every finite orbit has a canonical epic resource at its injective end
and a canonical monic resource at its projective end.  For a set `T` of
orbits, let `kappa(T)` count repeated endpoint incidences inside those
components, beyond the first in each component, and let `X(T)` be all other
components and `00/33` correction tokens met by `T`.  Then two-fold Hall is
exactly `|X(T)|>=kappa(T)` for every `T`.  Under incidence acyclicity,
`kappa(T)` counts the joining steps in the minimal endpoint-spanning
subtrees.  The live proof target is therefore a no-exit lemma assigning each
such joining step a distinct interior resource; a deficient core is one in
which this assignment runs out.

Claim 56 supplies the first intrinsic orientation inside that no-exit
problem.  At a three-arm mesh, if an upper monic charge `U_i` and an
opposite lower monic charge `V_j` occur, with third middle term `B_k`, then
`0->B_k->V_j->U_i->0` is nonsplit.  Dually, opposite epic charges satisfy
`0->L_j->K_i->B_k->0`.  Fixed-charge strands preserve the charge, so a
monochromatic closed walk cannot take every opposite turn in the resulting
strict charge-length direction.  The only genuinely unoriented local turns
left are upper--upper, lower--lower, and upper--lower on the same arm; these
must now be eliminated or made to produce distinct exits using the deficient
core, rather than treated by an uncoloured cycle argument.

Claim 57 removes those turns from a chosen global path decomposition.  At
every three-arm mesh, the upper monic ports can be matched injectively to
distinct-index lower monic ports, and the lower epic ports can be matched
injectively to distinct-index upper epic ports.  Both matchings leave exactly
`q_X-p_X` ports unmatched.  Splicing the fixed-charge strands through these
opposed ports produces two families of finite directed paths: charge length
is constant on a strand and strictly decreases at every three-arm splice by
Claim 56.  The monic paths run from the `E_1` one-arm meshes to the `ell`
projective ends and the unmatched lower monic ports; the epic paths run from
the same one-arm meshes to the `ell` injective ends and the unmatched upper
epic ports.  Thus both path families realize

```text
E_1=ell+sum_(alpha(X)=3)(q_X-p_X).
```

This makes the remaining compensation obstruction exact: the first unmatched
port at a nonmonochromatic mesh is ordinary termination capacity, only the
further `q_X-p_X-1` ports are positive reserve, and a monochromatic mesh has
no unmatched port.  The live no-exit lemma must inject monochromatic meshes
into these extra path ends.  Local same-index hooks are now avoidable by
choice; any failure is necessarily a global coupling of the opposed paths
with finite arrow-translation orbits.

Claim 58 pairs those two path families into an alternating multigraph and
identifies its open components exactly with the positive reserve.  The live
matching problem now uses monochromatic meshes as demands and the open
components met by their selected passages as resources.  The corrected
finite graph always matches, but private exits and the proposed uniform
degree/load-two count both fail.  The exact correction and witnesses are in
[`notes/2026-08-30-210914-alternating-mark-verifier-correction.md`](notes/2026-08-30-210914-alternating-mark-verifier-correction.md).

The terminal theorem will not finish the campaign: equality must still be
lifted through the rejected four-middle meshes.

Claim 31 anchors every nonsimple kernel/cokernel charge at a unique one-arm
mesh and totally orders the occurrences of a fixed charge by factorization.
Claim 32 proves that every two-arm smoothing joins consecutive elements of
that order; the canonical one-arm occurrence is an order extremum.

Claim 33 now determines where every charge can be normalized. A mono
cokernel is supported either at a one-arm mesh or at a monochromatic all-epi
two-/three-arm mesh; a shifted epi kernel is supported either at a one-arm
mesh or at a monochromatic all-mono two-/three-arm mesh. The non-one-arm
case is exactly the simple projective/injective-factorized exception of
Claim 31. Separately, the projective-end arrows have `ell` distinct
cokernel labels and the injective-start arrows have `ell` distinct shifted-
kernel labels. Claim 34 identifies their equality exactly: an injective-side
label `C` occurs if and only if `Tr C` is a projective-side label over the
opposite algebra. Claim 35 refutes that invariance in the terminal setting:
for `B=Pi(A4)/soc(Pi(A4))` over `C`, there are 36 indecomposables, no
projective--injectives, and the two four-element boundary sets are disjoint.
Thus boundary-set equality and the proposed common-label normalization are
removed from the route.

Claim 36 gives the exact replacement. Every finite arrow-translation orbit
canonically pairs its injective-end label in `B_I` with its projective-end
label in `B_P`; both projections are bijections, although the paired modules
need not be isomorphic.

Claim 37 refutes the signed two-colour route.  Over any algebraically closed
field, the incidence algebra of

```text
e<u1<t,  e<u2<t,  v<t
```

is representation-finite and has no projective--injective indecomposable,
but its projective-boundary label `S_e` has `alpha(S_e)=2`.  Thus
`B_P union B_I` need not consist of one-arm labels.  Exact uncapped QPA runs
over seven finite fields have

```text
(E_1,E_2,E_3,ell)=(8,2,3,4),
```

so the terminal target holds with surplus one while the unnecessary signed
strengthening fails numerically: `3E_3=9>8=2(E_1-ell)`.  One three-arm mesh
also has only two usable signed pairs.  Boundary normalization, local
three-pair supply, and the signed strengthening are therefore removed from
the active route.  See
[`notes/2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md`](notes/2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md).

Claim 38 gives a sharp sufficient target.  Form a bipartite graph whose
right vertices are the one-arm labels.  Its left vertices are the `ell`
finite arrow-translation orbits and the `E_3` three-arm meshes.  A boundary
orbit is adjacent to the one-arm labels available at either of its two ends;
a three-arm mesh is adjacent to the one-arm labels on all three incoming
arrows and their translated outgoing partners.  A left-saturating matching
gives exactly

```text
ell+E_3<=E_1.
```

Claim 39 refutes the universal endpoint-only Hall condition.  The incidence
algebra of the six-point poset with Hasse arrows

```text
0->1, 0->2, 1->3, 1->5, 2->3, 2->4
```

is representation-directed over every field and terminal, with
`(E_1,E_2,E_3,ell)=(13,12,4,5)`.  One finite arrow orbit has two endpoint
labels of degree two and hence no one-arm neighbour.  The endpoint-only graph
has nine demands but matching size eight, although the terminal surplus is
four.

The earlier Hall repair moves exactly one mesh inward.  If a boundary endpoint
label `L` is not one-arm, replace it by the one-arm normalized labels on the
incoming and translated outgoing arms of the support mesh ending at `L`,
whose existence is supplied by Claim 33.  In the six-point witness the two
exceptional endpoint meshes supply four candidates and restore a matching of
size nine.  This exceptional-support expanded graph has a left-saturating
matching in all 75 earlier corpus states, both previous boundary examples,
and all 131 positive-definite incidence algebras of connected unlabelled
posets on five or six vertices.  Its exact open theorem is Hall's inequality
for every mixed set of expanded orbit and three-arm demands.  In the 131
incidence states every exceptional endpoint resolves completely in one step,
and every subset containing a three-arm demand has strict Hall slack at least
one; the 75-state corpus likewise has no tight mixed subset.  As a fallback,
the target is the one-step resolution lemma together with this strict
mixed Hall inequality.  It would force positive terminal surplus whenever
`E_3>0`, settling the terminal equality case at the same time.  Claims 31--32
must control overlap between their factor-order strands; Claim 33 alone gives
only the existence of the support meshes.  See
[`notes/2026-08-30-073929-exceptional-boundary-hall-obstruction-and-support-expansion.md`](notes/2026-08-30-073929-exceptional-boundary-hall-obstruction-and-support-expansion.md).

Claims 42--44 give the cleaner form of this fallback.  The projective
boundary demands are the disjoint Butler--Ringel blocks attached to the
indecomposable summands of the projective radicals.  Universal mixed Hall is
equivalent to `|N(T)|>=|T|+b(T)` for every set `T` of three-arm meshes, with
an additional unit for strictness.  It has no failure in the 133 durable
incidence/boundary runs and the earlier 145 scratch regressions.  Reserving
all Butler--Ringel labels before matching the meshes is false, so any proof
must allow compensation between label components.

Claims 22--29 remain a second cover-free route.  They close thin one-socle
factors and put every thick factor on a canonical Auslander-regular
grade-dual slice, but the resulting virtual Euler class has mixed signs and
Claim 29 refutes cyclewise positivity.  The recent Auslander-regular papers
give endpoint multiplicity one, the grade permutation, and Bruhat recurrence;
they do not control irreducibility or indecomposability of the first syzygy
inclusion, and Claim 35 shows that they cannot force the two boundary colours
to agree. They do not currently supply either the mixed two-sided Hall
inequality or the thick-factor Euler sign.

## Prior manuscript and audit state

## Open exposition and audit items

Six exposition questions were put to the owner and answered on 2026-08-28; five
are applied and recorded in
`notes/2026-08-28-145753-owner-exposition-decisions.md`.
Three items remain open:

1. Renaming the eight counting symbols of Section 6.1, decided by the owner but
   held until the audit below, because it rewrites the displays that audit must
   compare.
2. A mathematical audit of the 2026-08-26 simplification `5bab1259`.  That
   commit introduced `lem:crossing-meshes` together with the one false
   statement cycle 11 found; the pre-simplification text had the correct
   `B`-endpoint formulation.  Every other mathematical audit in this thread is
   dated 08-21 to 08-23, before that commit, and the 08-27 audit was scoped to
   the cycle-11 findings rather than to the proof.  The five blocks the
   simplification produced have never been audited as mathematics.
3. One full continuous read of the whole manuscript before submission.

## Exact target and owner direction

For every representation-finite bound path algebra `Lambda=kQ/I` of rank
`n` over an algebraically closed field, prove

```text
chi(Lambda-mod)>=n,
```

with equality exactly for special biserial `Lambda`.

Claim 21 records a full proof at `proved/agent` status. Covering is allowed.
The active presentation standard is a short, complete proof whose directed
primitive-deletion argument avoids finite-hammock theory and von Höhne as a
load-bearing dependency, using Iyama's tau-category methods where appropriate.

The owner restarted the mathematical proof-simplification campaign on
2026-08-26. Every proof component remains eligible even if already formalized.
The owner later authorized a substantial whole-paper revision and iterative
reader/editor regression.  The Lean formalizations remain untouched and out of
scope.

Manuscript exposition through cycle 8 (rounds 7--10, editorials 4--7) is
recorded in
`notes/2026-08-26-122948-manuscript-vocabulary-sweep-round10.md`; it changed
no proof component and no claim status.

Cycle 11, the owner-requested full revision, is recorded in
`notes/2026-08-27-214338-whole-paper-revision-cycle11.md`.
Two complete forward-blind continuous reads and one editorial pass; the second
read returned about a third of the first read's flags on the same reading path.
It also changed no proof component and no claim status.

The cycle-11 manuscript defects are repaired.  The crossing-mesh statement now
uses the correct multiplicity-preserving assignment to the mesh at the
`B`-endpoint; it no longer claims that the whole mesh has only one crossing
arrow.  The finite-control proof constructs
`A_x subset T_x subset W_x`, and the fixed set `U_3(y)` contains that witness
at every intermediate deletion stage.  The push-down induction and the two
missing source interfaces are explicit.  The mathematical audit is
`notes/2026-08-27-224753-independent-cycle11-mathematical-audit.md`,
the pre-paper construction is
[`notes/2026-08-28-095203-constructed-finite-deletion-control.md`](notes/2026-08-28-095203-constructed-finite-deletion-control.md),
and the integrated paper checkpoint is
`notes/2026-08-28-113546-whole-paper-mathematical-repair.md`.
The `A_4` counterexample remains reproducible with
`experiments/magnitude-module-categories/crossing_mesh_counterexample.py`.

The owner-approved paper design keeps the short
Ringel--Vossieck/von-Höhne proof of the weak boundary lemma in the main text
and gives a logically independent proof in Appendix A.

## Standing mathematical result

The durable proof route remains complete:

1. Iyama's minimal realization and the incidence structure of the
   tau-projective boundary identify the primitive factor with a category of
   poset subspaces and give nonnegative intrinsic excess.
2. Block mesh-matrix cancellation gives
   `deletion cost = intrinsic excess + new arrows - new meshes`.
3. Hoshino's torsion radical and one `Ext^1` connecting map inject new meshes
   into new arrows.
4. A finite-local covering average transfers directed deletion monotonicity to
   standard representation-finite algebras.
5. Standard-form induction proves the inequality, and thin lifted
   composition factors give the special-biserial equality case.

A new direct-count refactor removes the Schur complement and inverse Hom
matrix from item 2's scalar deletion identity, and localizes items 1--3 to a
single deletion in a locally representation-finite directed category.  The
covering average may therefore use local density changes directly, without
introducing a finite convex algebra around every summand.  The proof and
exact dependency reduction are recorded in
[`notes/2026-08-26-104221-direct-count-and-local-directed-deletion.md`](notes/2026-08-26-104221-direct-count-and-local-directed-deletion.md).

The equality transfer is now projective-local.  Multiplicity-free
indecomposables make every finite convex subcategory of the universal cover
biserial.  Exact covering pushdown preserves radicals and uniserial modules,
so it sends the two-branch radical decomposition of each lifted projective to
the corresponding projective of the standard form.  Biseriality and then
`beta<=2` pass to the standard form; the common AR quiver passes `beta<=2` to
the original algebra.  This removes the separate finite convex window,
factorization package, and projectivity witnesses formerly chosen for every
lifted almost-split mesh.  See
[`notes/2026-08-26-105655-projective-descent-equality-transfer.md`](notes/2026-08-26-105655-projective-descent-equality-transfer.md).

The directed core has also been pruned to the exact one-way local curvature
statement used by the global proof.  Its intrinsic term needs only
`epsilon>=0` and `epsilon=0 => thinness`; the reverse implication and its
support-growth argument are stronger than Conjecture A requires.  The
remaining boundary mechanism cannot discard either Hoshino minimality or
the preserved plus/minus label: these respectively ensure that the detected
summand survives minimalization and that the two arrow families are
disjoint.  The compact package and the ruled-out false positivity shortcuts
are recorded in
[`notes/2026-08-26-111029-minimal-local-curvature-package.md`](notes/2026-08-26-111029-minimal-local-curvature-package.md).

The restarted simplification campaign is now assembled and audited.  The
present shortest complete proof is
[`notes/2026-08-26-112321-simplified-complete-proof.md`](notes/2026-08-26-112321-simplified-complete-proof.md).
It has five blocks: the AR count, local directed curvature, the finite
covering average, standard-form induction, and equality/converse.  Its local
block is exactly `Delta=epsilon+c-r`, `epsilon>=0` with zero forcing
thinness, and `c>=r`; its equality block descends projective radical
decompositions rather than individual AR meshes.  The final audit found no
further strict deletion supported by the evidence: the remaining poset,
boundary, and covering mechanisms supply three distinct signs/control steps,
and the recorded shorter replacements fail or reduce to an indefinite form.
This conclusion does not claim that a fundamentally new proof route is
impossible.

The zero-end boundary input is proved in
[`notes/2026-08-23-135659-hammock-free-zero-end-boundary.md`](notes/2026-08-23-135659-hammock-free-zero-end-boundary.md).
After restricting to the support of an almost-split middle term `Y`, the proof
uses a sincere indecomposable directing module for Ringel's weak-positivity
results, but it uses the sincerity of the whole `Y` to choose middle summands
forming the required nondegenerate injective and projective cycles. Thus the
underlying Claim 21 dependency chain remains independent of von Höhne,
Ringel--Vossieck, and finite-hammock theory.

## Current manuscript state

The owner-authorized whole-paper repair is complete.  The live manuscript
implements the five-block simplified proof, the corrected crossing-mesh
assignment, the constructed finite witness, exact finite-cover average,
projective-local equality descent, and the full special-biserial converse.  Its
SHA-256 is
`c0bf0f297fa9b24c1d9b54302c0c669424dc626e69f71ea6f057aa26f1b3b919`;
it compiles without warnings to 31 pages.  A fresh whole-paper continuous read
and skeptical-editor pass were adjudicated, and every resulting local repair
passed bounded delta regression.  The vocabulary report was fully
adjudicated, and the `A_3`, `D_4`, and `A_4` computational regressions pass.
The full checkpoint is
`notes/2026-08-28-113546-whole-paper-mathematical-repair.md`.

The main-body boundary lemma retains the short Ringel--Vossieck corollary
attributed there to von Höhne.  Appendix A supplies the independent zero-end
proof with the correct role separation: the sincere indecomposable `W`
supplies Ringel's weak-positivity inputs, while sincerity of the whole middle
term `Y` supplies summands for the two nondegenerate cycles.

The cycle-6 exposition revision is complete. Four independent readers ran
under `read-research-paper`: a forward-blind continuous read of the whole
manuscript at source object `e5695acd` in fourteen segments (120 entries), a
skeptical editorial pass at `a4cfcc2b` (30 findings), and three bounded delta
regressions on the repairs. Round 1 failed two clusters and both were fixed;
rounds 2 and 3 passed everything. The manuscript is 1,725 lines and 19 pages,
compiles with no warnings, and its vocabulary report is adjudicated with no
form newly flagged. The run record is
`.research-scratch/magnitude-conjecture/cycle6-20260823/`.

The reader also found eight load-bearing steps asserted rather than shown.
Four were repaired on the writer side. Four were handed to the proof side,
including an objection to the justification of the equality case of
`prop:euler-excess`; they were recorded in
`notes/2026-08-23-200229-manuscript-compressed-steps-handoff.md`.
A proof audit resolved all four without changing the TeX; the exact arguments
and source locators are recorded in
[`notes/2026-08-23-204219-compressed-steps-proof-audit-response.md`](notes/2026-08-23-204219-compressed-steps-proof-audit-response.md).
The writer has since expanded all four in the manuscript from that note: the
upward-closed line supports in the equality case, the dual markers and
`Z'=DZ^vee`, Ringel's definition of weak positivity with the observation that
`u+p(i)` is positive, and the left-exact sequence with its direct-summand
step. Item 1 of the handoff note carries a withdrawal and correction.

One repair went beyond exposition. The manuscript stated Iyama's co-Artinian
condition on the rejective subcategory. Iyama states it on the quotient: `C'`
is co-Artinian in `C` when `C/[C']` is Artinian, in Section 1(2) of
tau-categories II. The definition now matches the source and carries that
locator, and it is applied to the concrete pair by observing that
representation-finiteness of `A` makes the factor category `Q` Artinian. The
hypothesis check for Theorem 6.1 of that paper is unchanged; only its
statement in the manuscript was wrong.

## Evidence-status guard

- Claim 21 remains `proved/agent` because the durable independent route is
  correct and the manuscript theorem is also supported by the exact literature
  result.
- The prior independent zero-end audit applies to the correct durable note. It
  did not certify the later manuscript transcription.
- A fresh proof-focused audit now certifies that the corrected Appendix A uses
  genuine injective and projective cycles and that its Coxeter conclusion is
  unchanged. A fresh delta reader also passed the repaired paragraph.
- Ringel--Vossieck/von Höhne remains the source of the deliberately retained
  short main-body proof, but is not load-bearing for the manuscript as a whole
  because Appendix A gives the independent proof.
- The cycle-6 exposition review is not a proof audit and does not change any
  claim status. The subsequent proof audit refutes its proposed cross-relation
  obstruction and reconstructs the other three compressed steps. No
  mathematical gap remains from this handoff.

## Next check surface

No known mathematical or exposition repair remains open in the live
manuscript.  Any later change should preserve the Nakayama-pair order
`(tau-injective, tau-projective)`, the two sincerity inputs in Appendix A, the
constructed-witness scope, and the quotient meaning of covering deletion.  The
Lean formalizations remain a separate work surface.


## Cycle 8 exposition review, 2026-08-24 to 2026-08-26

Whole-paper revision of `paper/magnitude-conjecture/main.tex`, owner-authorized
for re-organization and mathematical changes. Working state, segment files and
all review reports live under
`.research-scratch/magnitude-conjecture/cycle8-20260824/`, which is gitignored;
this section is the durable record.

Passes run: continuous forward-blind reads r7, r8, r9 (16, 17 and 17 segments;
189, 186 and 192 journal entries), each followed by a skeptical-editor pass
(editorial 4, 5, 6). Every pass ran in a fresh isolated context on a frozen,
hash-verified reading copy.

Continuous flag totals: r7 30, r8 23, r9 51. The r9 rise is reader calibration,
not regression: segments untouched between r8 and r9 rose too, and r9's leading
findings are long-standing defects earlier passes missed. Flag counts are not
comparable across reader instances, and mid-run trend readings from them are
unreliable --- an error made and corrected inside this cycle.

Editorial verdicts: necessity passed in all three; referential precision failed
in all three and was repaired each time. Editorial 6 (final): necessity PASS,
precision FAIL on 18 findings, all 16 objective ones repaired, 2 left as owner
questions.

Substantive defects found and fixed, none of which change any proof:
- *biserial* was never defined although the last step of the main theorem runs
  through three imported results joined by that word.
- `H_C` was never defined for a category, only `H_A` for an algebra, while the
  unit-equation proof depends on which index is the row.
- A *new arrow occurrence* was defined as a difference of two counts, so no
  individual occurrence existed to be selected or injected --- which is what all
  of the new-arrow section does with them. Now fixed by choosing an injection of
  the ambient occurrences into the relative ones.
- The tree induction asserted that deleting and attaching leaves yields a tree,
  with nothing excluding a vertex that loses every neighbour; the base case was
  also unargued. Both now proved.
- The averaging factor `nu` rested on a covering `A_0 -> Abar` with group
  `G/Gamma` that was never constructed.
- Two misquotations of Iyama (Remark 6.3.3 hypothesis placement, and a
  statement/proof mismatch in the descent lemma) were found and corrected in
  earlier cycle-8 rounds.

Two citation gaps are deliberately left open rather than filled with an
unverifiable locator: the finite global dimension of the Auslander algebra, and
Auslander--Reiten duality. Both are stated so that their evidence status is
visible; supplying real locators needs new bibliography entries and is an owner
decision.

Open owner questions carried out of this cycle: the Organization block's
placement relative to the route paragraphs; whether to add a non-degenerate
example with `d_X > 1`; whether Section 2 may reprove an imported result given
the stated detail boundary; whether Section 4's heading should announce that it
owns the definition of *standard*; and the author line.

Evidence status is unchanged. This cycle was exposition review, not a proof
audit, and no claim status moved.
