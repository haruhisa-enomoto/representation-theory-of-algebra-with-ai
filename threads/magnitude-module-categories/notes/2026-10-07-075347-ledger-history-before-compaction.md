# Ledger history preserved during compaction

Date: 2026-10-07T07:53:47+09:00
Agent: claude (refactor helper)
Type: historical record; no new mathematical evidence

This is the complete former `LEDGER.md` (2,894 lines, last updated
2026-10-02T20:04:48+09:00 by Codex), copied verbatim when the ledger was
compacted on the owner's request to refactor oversized thread records. It
preserves the dated owner-direction diary, campaign narratives, theory
exploration log, superseded route lists, and the former correction list.
It is not current authorization. Read [LEDGER.md](../LEDGER.md) for current
owner direction and [CLAIMS.md](../CLAIMS.md) for current claims.

Claim numbers below are historical (the catalog before 2026-10-07). The
[claim-catalog curation note](2026-10-07-075347-claim-catalog-curation.md)
maps every former number to its current entry or records its removal.
Relative links below were written for the thread root; from this note, prefix
`../` to resolve them.

---

# Thread: magnitude of module categories

Status: active
Active mode: none for Dynkin extrema; owner set this direction aside; manuscript remains frozen
Last updated: 2026-10-02T20:04:48+09:00 by Codex (Astra, high)
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: [`ACTIVE.md`](ACTIVE.md)
Campaign contract: [`CAMPAIGN.md`](CAMPAIGN.md)

## Owner pivot: set aside Dynkin magnitude (2026-10-02)

The owner said the Dynkin direction looked insufficiently promising and
requested different work. Set aside the whole current extremum direction,
including the pendant-arm move, upper bound and equality classification.
Preserve Claims 134--135, their certificates, and the D4 correction; do not
deepen them unless the owner returns to the topic. The prior proposed
continuation below is historical and is not an active allocation.

## Dynkin-derived extrema: current state (2026-10-02)

The owner selected the Dynkin-derived case and requested continual repository
synchronization. Type A is known: chi=n for every representative.
[The current proof and constructions](notes/2026-10-02-192228-d4-extremum-and-nonhereditary-d5-e6-equality.md)
establish, over any algebraically closed field:

- D4: chi is 4 or 5, with chi=5 exactly for hereditary representatives
  (Claim 134; agent proof with a complete finite covering certificate).
- D5 and E6: explicit nonhereditary algebras of global dimension two
  attain the hereditary values 7 and 11 (Claim 135); these are not yet
  proved to be global maxima in those classes.
- D5: an explicit global-dimension-three representative has chi=5.

The general upper bound for D_n (n>=5) and E6/E7/E8 remains unresolved
here, as does its equality classification. Both hereditary-value examples
replace a length-two projective on a pendant arm by a quotient of its
predecessor and lose one indecomposable and two AR arrows. The previously proposed
continuation was to test preservation for that local operation; it is now
set aside with the rest of the Dynkin direction.

The old inference of nonhereditary value-5 D4 single tilts was incorrect.
[Exact reconciliation and coverage clarification](notes/2026-10-02-194042-focused-d4-coverage-and-old-scan-correction.md)
match all 20 old records: 17 have (chi,gldim)=(5,1), and three have (4,2). Searching for a
global-dimension-three D4 representative is ruled out by the covering check.
The all-characteristic result uses the directed hereditary Euler-form
argument, not a bare extrapolation from GF(5).
[Initial discovery](notes/2026-10-02-182207-hereditary-magnitude-as-a-derived-upper-bound.md);
[known type-A case and scope check](notes/2026-10-02-183230-derived-magnitude-formula-check-and-decision.md).
No manuscript change or independent audit.

## Large-magnitude follow-up (2026-10-02)

The owner asked whether magnitude maximizers are global-dimension minimizers
and what upper bounds are known.
[The sourced response and symbolic witnesses](notes/2026-10-02-184922-large-magnitude-and-minimal-global-dimension.md)
refute the assertion that EVERY minimizer maximizes, including a
finite-global-dimension class with no hereditary representative (disconnected
products, global dimension 2, magnitudes 6 and 7).
The weak existence assertion over representation-finite representatives
remains unresolved; a connected affine E6 example separates that minimum
from the minimum over all representatives.
Known bounds include chi<=N-ell<=N, fixed-rank unboundedness, and the
self-injective normalized bound chi/n<=25/4 with equality exactly at
stable tree type E8, an elementary corollary of BHK's formula.
No new campaign, claim-status change, or manuscript edit.

## Owner direction

### 2026-10-02: investigate Dynkin-derived magnitude extrema

The owner asked to investigate the Dynkin case, including the structure
selected by large magnitude, and explicitly authorized keeping existing
notes, ledgers, claims, indexes and scripts synchronized. The selected
question concerns connected finite-dimensional algebras derived equivalent
to a Dynkin path algebra, including iterated tilts. The frozen-manuscript
restriction remains in place; this is mathematical research and repository
recording, not publication authority.


### 2026-10-01: arXiv submission; manuscript frozen

The owner submitted the manuscript
to arXiv on 2026-09-30; on 2026-10-01 its status was `on hold`. Owner
direction: do not modify the manuscript further. The latest revision is TeX
blob `a4c2b5b788a0f607285e6d14edbd2e4830c7021a` (commit e327fbcf1, 33
pages); the owner has not confirmed that it is byte-identical to the
submitted file. Its last independent checks were editorial review SE-Q (PASS)
and delta reviews up to DR-D (PASS); two small introduction wording fixes
made after DR-D were not independently reviewed. See the
writing state. No claim
status changed.

### 2026-09-29: delegate classical arguments to precise literature

The owner requested reading the writer's citation audit against the revised
TeX and considering literature replacements. The
[source-based handoff](notes/2026-09-29-204935-literature-replacements-in-magnitude-proof.md)
checks the working TeX blob `124ecd70b1018162988d56f065e8b63c122e0e5d`.
Hoshino's §1, Lemmas 2–3 directly supplies Proposition 3.8, including
minimality, so its proof can be replaced by a short Serre specialization
without RV. Gordon–Green supplies the graded almost split sequences in
Proposition 6.5, while the final argument preserving nonprojective middle
summands must remain. The handoff also evaluates the poset and quotient
replacements and the main attribution corrections. These are recommendations;
no live manuscript edits or new independent mathematical audits were made.

At the owner's request, a [second citation audit](notes/2026-09-29-212602-second-citation-audit.md)
searched for omissions. It identifies Brenner's 1993 combinatorial proof of
the RV inequality, Iyama's finite rejective-quotient strictness theorem,
and exact smash-product and Beilinson precedents for the interval algebra.
It also gives a source-based replacement of Theorem 5.4's graded
irreducible-space calculation using Gordon–Green, including the projective
case. The interval counting and compensation arguments still need their
own proofs; no exact published replacements were found in the checked
sources. Optional exact-category and functor-hammock references are
distinguished from proof dependencies. No claim status changed.

The current source has six sections and Appendix A only, and calls the
general poset result Theorem B. It explicitly distinguishes the RV-independent
Theorem A route from that broader RV-dependent result. The writer's current
TeX, PDF, vocabulary reports, and citation audit remain their uncommitted work.
Claim 129's almost split restriction has the precise Hoshino source; its
combined package and Claim 130's interval deductions remain proved/agent.

### 2026-09-26: check the remaining Ringel–Vossieck dependencies

The owner asked whether the generalizations had reintroduced external hammock
results despite the intended self-contained argument. The
[dependency audit](notes/2026-09-26-114704-ringel-vossieck-dependency-audit.md)
checks the September 25 manuscript: Appendix A directly proves all RV inputs
needed for directed deletion, including equality, so the main conjecture
retains an RV-independent route. Theorem 4.5 / introductory Theorem C for
arbitrary representation-finite posets, and the general Lemma 4.3, still
import RV results. The September 22 general-poset formulation introduced
this wider dependency; the Serre, compensation, and interval generalizations
did not. Full RV independence of that broader theorem requires additional
poset structural proofs, which the existing module-setting appendix does
not supply. This is a dependency check, not a new proof campaign or paper edit.

The exposition state checked then was the September 25 six-section, 32-page manuscript
with Appendices A–B; the owner is reading after stopping the review loop.
The functorial interpretation subsection was deleted by owner direction.
The writing state records
those later decisions; the September 22 proof map and brief are provenance
for the generalized arguments, not exact descriptions of every current section.
No mathematical evidence status changed in this audit.

### 2026-09-22: expose and extend the general theory behind the proof

The owner requested a conceptual account of the current proof, separating
theorem-specific steps from general theory and investigating the actual scope
of its intermediate results. This enlarges the earlier simplification-only
assignment. The owner subsequently authorized the agreed live manuscript
revision, including progressive worked examples and category-indexed
translation notation. Separate open directions are not an unbounded campaign.

The [general-theory account](notes/2026-09-22-180649-general-theory-inside-the-magnitude-proof.md)
maps every major proof step to its hypotheses and explains its specialization.
Claim 129 removes directedness and finite representation type from almost split
restriction along an idempotent quotient. Claim 130 proves the interval
asymptotics and eventual almost split comparison for every nonnegatively
graded representation-finite algebra. Claim 131 gives the standalone poset
magnitude theorem; the paper's intrinsic term is chi(D)−1. Claim 11 now
includes arbitrary idempotents and the additional crossing term outside the
directed primitive case. The note also isolates the general separated-interval
principle and the positive Hom-grading criterion for directedness.

The owner prefers an intrinsic description using Serre subcategories.
The [recollement account](notes/2026-09-22-184134-serre-quotients-and-recollement-picture.md)
expresses the directed step as chi(C)≥chi(S)+chi(C/[S])≥chi(S)+chi(C/S).
Claim 129 now includes the general factorization: in an abelian recollement,
the Serre quotient is the localization of the additive quotient at its
bimorphisms, with both outer adjoints descending. The numerical inequalities
use additional directed one-simple structure; arbitrary recollement
superadditivity remains open as recorded in Claim 114.

The [AR comparison theorem](notes/2026-09-22-190818-ar-comparison-by-separated-extension-supports.md)
now explains c−r through a matching of changed almost split sequences with
newly irreducible arrows. Claim 132 proves c≥r whenever the two extension
functors from and to the excluded simples have disjoint supports on
indecomposables in the Serre subcategory. Directedness with one excluded
simple implies this condition. The proof needs no zero-or-one Ext bounds
or boundary multiplicity one; these were unnecessary for compensation.
The note gives the general exact sequence detecting a changed AR sequence
and represents the extension functors by fixed objects on the Serre side.

The owner also prefers the functor-category explanation. The
[head and socle account](notes/2026-09-22-193550-functorial-heads-socles-and-ar-comparison.md)
identifies c with the new heads of radical Hom functors and r with the
new socles of Ext functors after Serre restriction (Claim 133). Equivalently
they are the increases of Ext¹ and Ext² between retained simple functors,
so c−r is an Euler-form difference in the functor categories. These
identities hold for arbitrary Serre inclusions with finite S; Claim 132
supplies positivity under its additional support condition.

The owner requested a consolidated handoff for a separate paper writer.
The [manuscript revision brief](notes/2026-09-22-210536-conceptual-manuscript-revision-brief.md)
gives the proposed organization, exact general statements and proof sources,
and a replacement map keyed to the current TeX labels. It uses the
equidistribution paper's functor notation, distinguishes the support theorem
from the explanatory head/socle formulas, and separates general graded
interval theory from the positive Hom grading needed for directedness.
The authorized revision is now drafted in the six-section manuscript
and 31-page PDF. It retains the
direct structural appendix and main theorem, introduces the general results
before their applications, and develops the A2, fork A3, linear A3, D4 and
dual-number examples in the body. Current exact source and checks are in
writing state; the
proof map records the new
scope and classical sources. No subagent reviewer was launched; independent
review remains with the owner and their separate reviewer.

Gordon–Green's general gradability and finite-interval results were checked
in their published sources. The new deductions and extensions are proved/agent,
without independent audit or a novelty claim. Strict tau-categories can have
negative magnitude, and an arbitrary algebra grading does not ensure directed
intervals. The note records these limits explicitly. The manuscript now incorporates these results. Frozen proofs, Lean sources
and existing main-theorem evidence statuses are unchanged; the September 21
formalization target does not automatically cover the September 22
generalizations. No computation or data output was produced.

### 2026-09-20: prior five-section revision and retained editorial decisions

The owner approved revising the TeX
and its then 29-page PDF to connect the
magnitude argument explicitly with Ringel–Vossieck's hammock theory while
retaining direct proofs within the paper. The five main sections state the
classical quotient/poset results with precise citations, retain the concrete
poset and functor and the arrow-count calculation, and prove directed deletion
and the general result through graded interval algebras. Appendix A contains
the complete boundary, height, equivalence and equality proofs, plus the full
D4 calculation. The main text retains A3 and an explicit concise D4 example.
The abstract names hammock theory and the appendix; the introduction separates
classical structure from its application to magnitude. Figure 1 retains its
geometry and mathematical implications, with updated references and attribution.

The appendix is preserved. At the owner's request, the height paragraph now
cites Ringel–Vossieck Section 7, pp. 234–235. Quotient identities, new-sequence
calculations, adjunction properties and graded assertions are grouped into
explicit statements and proofs; the deletion identity is part of its theorem.
Standard almost split multiplicity facts have an imported proposition citing
ARS. AR duality now cites Assem–Simson–Skowroński IV.2.13, replacing AIR.
The biserial-to-special result is attributed to Skowroński–Waschbüsch;
Gabriel's left/right observation is acknowledged. Tau-category properties and
boundary notation cite Iyama's original paper. The mathematical arguments are
retained. The owner-approved introductory AI disclosure now distinguishes the
initial GPT-5.6-Sol/Claude Fable 5 proof, GPT-5.6-Sol drafts, and GPT-6-Astra's
current proof and fresh manuscript; the owner confirmed those model identities.
It also acknowledges Claude Opus 5's extensive review of proofs and drafts,
as supplied and approved by the owner.
The main theorem for general algebras has two numbered parts; authorship,
notation, full tau-sequence names and the special-biserial definition pointer
remain. No manual spacing changes or subagent reviews were made.
The prior 39-page source and seven companion files remain byte-for-byte in
legacy/2026-09-19.

The owner approved selective repairs from FR-Q, which reviewed the exact
current predecessor and returned a continuous-reader FAIL without gap flags.
The revision makes the height sums, maps, local proof steps and D4
subspace calculations explicit, clarifies the zero-surplus overview and
appendix relationship, and repairs conventions and references. All 21 findings
are adjudicated; the approved disclosure, abstract, theorem A and figure remain.

Status: revision drafted; independent exposition regression pending with the
owner's separate reader. Writer source, proof-preservation, build, reference,
vocabulary and archive checks are complete. Independent regression of the
new exposition is pending; prior review verdicts and adjudications remain in
writing state and
revision decisions.
The proof map records both
source attribution and direct proofs. No F1, Lean, mathematical evidence-status,
claim catalog or separate theory-direction change; no data output.

### 2026-09-19: simplify the conjecture proof only

The owner requested renewed investigation of simpler proof routes and
replacements for manuscript arguments, including possible removal of covering
techniques. Separate theory-development directions are explicitly out of scope
for this investigation; their existing statuses are unchanged. This is a
directed investigation, not a resumption of the former exact cover-free
campaign or its prescribed leaf-routing strategy. No subagents were launched.

The owner subsequently requested consolidation into a self-contained full
proof. The current entry point is
[SIMPLIFIED-PROOF.md](SIMPLIFIED-PROOF.md). It gives the complete conjecture
argument from explicitly stated classical inputs, with all proof-specific
steps included and the contributing notes linked in its provenance appendix.

Sections 2--9 prove directed primitive deletion: quotient sequences descend
directly from ambient almost split sequences; finite kernels give boundary
multiplicity one; topological induction gives heights and the arrow count;
generated relations give the poset equivalence; commutative squares give its
equality case. Relative almost split sequences and the elementary Ext arrow
bound complete the compensation and deletion identity. The local proof no
longer imports the general quotient or realization theorems and needs no
local mesh presentation or separate purity argument.

Sections 10--12 use the standard form's grading, classify graded
indecomposables as shifts, and count interval surplus up to a uniformly
bounded error. Separated interval copies give the equality reduction, and
almost split sequences in one interval transfer the nonprojective
middle-summand bound. The [latest shortening](notes/2026-09-19-204804-bounded-interval-count-and-one-sided-equality.md)
removes boundary stabilization and the injectivity comparison, using the
published one-sided biseriality criterion on SW pp. 172--173. The earlier
exact counts and two-sided transfer remain valid in their original note.
The standard-form theorem and classical biseriality results remain explicit
imports; the finite intervals are degree unfoldings, so this is not a fully
cover-independent proof.

The [all-orbit alternative](notes/2026-09-19-182152-all-orbit-average-and-hammock-import.md)
and its precise Ringel--Vossieck substitution remain available separately.
Claims 3, 9, and 21 retain status proved/agent. A separate
[agent mathematical audit](notes/2026-09-19-211636-mathematical-audit-of-simplified-proof.md) checked the complete assembly
and its sensitive imports and found no substantive gap. It records an explicit
uniform bound for the interval-count error and validates the equality transfer.
This is not owner verification or formal certification. The live manuscript
follows this assembly, citing Iyama for the quotient structure as recorded above;
frozen F1 and Lean sources remain unchanged.

### 2026-09-12: pursue Serre localization

The owner selected the Serre-localization direction. The
[adjunction and splitting note](notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md)
identifies mod(e Lambda e) intrinsically by inverting bimorphisms in F.
Claim 127 proves an exact defect formula in terms of right tau-sequences
and the number r(M) of localized indecomposable summands. In particular,
localization preserves magnitude if every r(M)=1; in that case the original
module theorem proves the bound and characterizes equality by special
biseriality of the corner. Claim 128 describes transport of tau-sequences.
These are agent proofs awaiting independent audit.

The sharper open comparison is chi(F)>=chi(mod(e Lambda e)), with equality
exactly when localization preserves indecomposables. Its unproved part is
strict positivity whenever some indecomposable splits. It would give a
categorical equality criterion for Claim 124. All 1,718 previous specified
GF(2) cases and 230 new classes over square-zero-loop path algebras satisfy
this criterion. Individual defect terms, and even tau-orbit sums, can be
negative; the stronger guess defect>=max r(M)-1 fails in the cyclic
finite-field tests. Compensation using the transported tau-sequences is
the remaining route, not an established sign argument.

### 2026-09-12: investigate the ambient-simple bound categorically

The owner prefers the tau-categorical realization and authorized serious
investigation of chi(F)>=b for a finite faithful hereditary torsionfree class,
where b counts the ambient simples belonging to F; use the dual formulation
for torsion classes. Claim 124 remains open. The
[localization and equality note](notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md)
proves equality for every Nakayama ambient algebra, including cyclic cases
(Claim 125), and the inequality for a directed class with b=1 (Claim 126).
These are agent proofs awaiting independent audit.

The canonical Serre localization embeds a representation-finite module
category mod(e Lambda e) in F with exactly b simples. Proving that this
localization cannot increase magnitude would reduce the conjecture to
Claim 21. This comparison and a stronger simple-deletion inequality pass
the specified 1,718 distinct GF(2) algebra/class pairs, including 408 new
classes in proper quadratic monomial quotients of D4,D5. They remain open
in general. An explicit A3 example shows that the ordinary-Hom form of the
old boundary-compensation AR duality fails in F because of relative
Ext-injectives. The note gives the exact remaining sign problem. F1,
manuscript, and Lean are unchanged; no subagent was launched.

### 2026-09-12: Auslander-regular algebras of global dimension at most two

The owner authorized investigation of this algebraic form of the positive
two-sided additive-function setting. Here chi(Gamma) means the magnitude
of proj Gamma, not mod Gamma. The
[Auslander-regular note](notes/2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md)
identifies the proposed boundary count with p(Gamma), the number of
indecomposable projective-injectives. For monomial Gamma, Claim 123 proves
chi(Gamma)=p(Gamma)+d(Gamma), where d counts vertices with two arrows in
and two out. Thus equality characterizes Nakayama algebras in this class.
The proof uses Klász's classification and Iyama's radical-layer exactness.

The general inequality chi(Gamma)>=p(Gamma) is open (Claim 124), supported
by all 1,310 faithful hereditary torsionfree classes in the stated GF(2)
Dynkin census. The earlier thinness proposal for equality is refuted:
a five-vertex monomial tree algebra has all projective Hom dimensions at
most one but chi=3 and p=2. An all-field proof and QPA certificates over
Q and GF(2) are recorded. Nonmonomial equality includes commutative grids,
so the Nakayama characterization must not be extended beyond its monomial
scope. The analogous bound fails already in global dimension three.
Results are proved/agent; independent audit and novelty assessment remain
pending. F1, manuscript, and Lean are unchanged. No subagent was launched.

### 2026-09-12: magnitude of general finite tau-categories

The owner redirected current exploration from support coefficients and
magnitude homology to finite strict and non-strict tau-categories, including
torsion classes and extriangulated realizations. The
[finite tau-category note](notes/2026-09-12-190320-magnitude-of-finite-tau-categories.md)
proves the strict formula chi=2N-a-p and exhibits two-object strict categories
with magnitude 2-r, already realized as torsionfree classes. Positivity
therefore fails without additional hypotheses. Iyama's radical-layer
recurrence determines the Hom matrix and magnitude-existence question from
the full AR tau-quiver, including non-strict and nonstandard cases (Claim 121).

For finite Hom-finite triangulated categories with AR triangles, magnitude
always exists and equals N-a/2, even when the Hom matrix is singular
(Claim 122). This gives Dynkin cluster values (n+3)/2, n, 7, 10, 16 in types
A_n, D_n, E_6, E_7, E_8, and a stabilization identity for representation-finite
self-injective algebras without semisimple blocks. General non-strict
categories with boundary remain unresolved: the kernel functors correcting
the strict mesh identity are the specific missing ingredient. The
Iyama--Nakaoka--Palu stable/costable extriangulated theorem supplies examples
under its stated hypotheses; an extriangulated category itself need not be
a tau-category. Results are proved/agent, with independent audit and novelty
assessment pending. No subagent, paper edit, or new campaign was initiated.

### 2026-09-12: explore mathematics beyond the conjecture

The owner authorized creative exploration of further phenomena, theorems, and
conjectures inside this mathematical thread. The frozen proof F1 and the
manuscript remain separate unchanged artifacts; the cover-free campaign is
not resumed. No subagent was launched.

The [positive-excess note](notes/2026-09-12-181432-positive-excess-support-and-stability.md) introduces the excess of every vertex
quotient and its Boolean Möbius coefficients. Claim 117 gives explicit positive
coefficients for hereditary Dynkin algebras and proves their transformation
under node splitting, hence positivity for all representation-finite
radical-square-zero algebras. Claim 118 bounds vertex deletions to thinness
and disjoint nonthin supports by the excess in the directed case. Claim 119
is the broader positivity conjecture, supported by the precisely scoped
[QPA computation](../../results/magnitude-module-categories/support-excess.md).

The [nonstandard family proof](notes/2026-09-12-181432-global-excess-nonstandard-family.md) strengthens Claim 94 to all m:
excess 2(m-1) can require the entire m-vertex set, while every proper vertex
quotient is a string algebra. The main new questions are coefficient positivity
beyond the proved classes and the sharp proposed bound s(s+1)/2 on the number
of nonthin indecomposables in a directed algebra of excess s. The exact monomial
support formula is another entry point. None is designated as a new owner
priority or an exact-resolution campaign. New results remain `proved/agent`.

The [Hom-reconstruction argument](notes/2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md)
now establishes primitive-deletion monotonicity for every representation-finite
algebra over an algebraically closed field (Claim 20). The full AR translation
quiver determines all Hom dimensions; its projective rows identify the modules
supported on each vertex subset. Thus every vertex-quotient excess agrees with
that of the standard form (Claim 117), closing the transfer left unresolved in
the first positive-excess note. Claim 114's primitive case holds in full
generality. Coefficient positivity remains open but reduces to standard forms.
Strict decrease at a vertex of dimension at least two still requires
directedness; k[x]/(x^2) disproves it in general. F1 and the paper remain frozen.

At the owner's request, the [magnitude-theory investigation](notes/2026-09-12-184739-magnitude-homology-and-support-filtration.md)
checks the CKL Euler-form interpretation, Leinster--Shulman magnitude homology,
Asao--Ivanov's augmented version, and the distance-algebra/Koszul connection.
Claim 120 gives an augmented bar model for ind A with homology
Tor_*^Aus(A)(E,E), and a quotient complex with Euler characteristic mu_A(T)
whose chains have combined module support exactly T. Positivity remains open.
The unfiltered homology dimensions give only the existing AR counts; even
type A_2 has nonzero reduced homology (1,2,1) with zero excess. Relative maps,
the support filtration, and Yoneda products are concrete further directions.
A scalar mesh-graded magnitude is only N-aq+(N-n)q^2 and supplies no extra
information beyond these counts. No new owner priority or campaign is inferred.

### 2026-09-12: manuscript revised after FR-B for the owner's reviewer

The current manuscript and
24-page PDF implement the
owner-approved writing repairs from FR-B. The preceding 19-page and 23-page
drafts received first-reader FAIL verdicts. All fifteen ranked FR-B findings
have writer-side repairs, with fresh independent review pending. The owner
directed revision, vocabulary checking, commit, and stop, and will launch the
reviewer manually. See the [revision handoff](notes/2026-09-12-095136-magnitude-paper-second-reader-revision.md) and
writing state.

The periodicity paper remains the style exemplar. The main theorem and proof
route are retained. Compilation, structural checks, vocabulary adjudication,
and writer inspection are complete. No subagent was launched. F1 and its
mathematical audit are unchanged, Claim 21 remains `proved/agent`, and no Lean
source was changed. The preceding 33-page paper remains under
legacy/2026-09-09;
the previous paper–Lean correspondence points to that archive.

The research simplification phase remains frozen. Paper editing does not
resume it or authorize publication. Older manuscript-status statements below
describe their named historical checkpoints.

### 2026-09-10: freeze the simplified proof for manual audit

The owner ended the simplification phase and requested a frozen proof for an
independent audit by another agent arranged manually. The fixed audit target
is [Frozen research proof, F1](notes/2026-09-10-211227-frozen-research-proof.md). It assembles the
current proof in dependency order, including all eight September 10
simplifications and the corrected crossing-arrow assignment, with exact
literature interfaces and source locators. Its status remains `proved/agent`;
no independent review or owner mathematical check is inferred from the freeze.

Preserve F1 unchanged after its checkpoint commit. Record audit findings and
substantive corrections separately, identifying the frozen sections. Do not
resume open-ended proof simplification without renewed owner direction. No
auditor is launched by this session. The live manuscript and Lean development
remain separate versions; this freeze does not authorize their integration or
change the status of the thread's other theory-development strands.

The independent audit of F1 was completed on 2026-09-10 by Claude
(Fable 5.1); see the
[audit note](notes/2026-09-10-222631-independent-audit-of-frozen-proof-f1.md).
It re-derived every section and checked I1--B3 against the local sources.
It found no false assertion and no missing argument affecting the theorem.
Nine remarks are recorded, all exposition or interface repairs for a later
version: the I1 paraphrase omits the deleted-translate case that (3.3) and
(4.3) use, "tau-projective" is undefined, and a few standard one-line facts
are unstated. Claim 21 remains `proved/agent`; F1 is unchanged.

### 2026-09-10: mathematical proof simplification

The owner authorized free exploration of actual mathematical simplifications
in this thread, distinct from exposition or paper revision. This is a directed
investigation; coverings are allowed, and the former full-resolution
cover-free campaign is not reinstated as the prescribed strategy. The owner
has not authorized subagents in this session. The owner clarified that the
aim is a simpler, more conceptual proof, with no preference for removing
covering or tau-category theory as such, and authorized the boundary
compensation investigation and continued conceptual simplification.
The owner explicitly welcomed continued use of Iyama's machinery while
authorizing further simplification of the arguments.

The first result replaces residual-finite separation and intermediate finite
covers by a finite positive average over deletion orders. An elementary
incoming-Hom locality lemma supplies its uniform control. Both the inequality
and equality transfer are proved at `proved/agent` level in the
[new proof note](notes/2026-09-10-085127-deletion-order-average-without-finite-covers.md).
The local directed-deletion theorem and universal cover remain inputs. The
manuscript and Lean source have not been changed to use this argument.

The second result gives an ordinary module-theoretic proof of boundary
compensation. For a new mesh `0 -> M -> U -> N -> 0`, the dimensions
`dim Ext_A^1(E,M)` and `dim Ext_A^1(N,E)` add to one; a new arrow `X -> Y`
has `dim Ext_A^1(E,X)+dim Ext_A^1(Y,E)<=1`. Hom--Ext exact sequences inject
the mesh contributions into the new middle terms, proving `c>=r` by a
symmetric dimension count. This removes the boundary Nakayama-pair
identification and individual arrow choices from that proof. See the
[Ext boundary proof](notes/2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md),
at `proved/agent` status. Independent review and formalization are pending;
the intrinsic poset argument remains a separate input.

The intrinsic follow-up gives a smaller structural refinement: along any
chain adding one support element at a time, `epsilon=sum_i(delta_i-1)`,
where `delta_i` is the radical depth of the corresponding one-dimensional
inclusion. Such an inclusion has depth greater than one exactly when the
added element belongs to a three-element antichain straddling that support.
The [proof](notes/2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md)
also replaces the slice-tree assertion by a count recurrence. It is
`proved/agent`, pending independent review. This clarifies the intrinsic
term but retains its realization and grading dependencies.

The realization now has a shorter
[reconstruction proof](notes/2026-09-10-095630-faithful-quotient-and-concrete-realization.md):
Iyama's abstract existence theorem, a faithful quotient, and Morita theory
recover the concrete subspaces. Degree projections then prove purity by
indecomposability. This is `proved/agent`, pending independent review; the
separate minimal-realization and Nakayama calculations are unnecessary for
this route, while the existence theorem and homogeneous mesh model remain.

The [new boundary proof](notes/2026-09-10-113511-zero-end-boundary-from-schur-images.md)
also replaces the support-restricted quadratic argument for the zero-end
estimate. Iyama's existence theorem applies before boundary thinness is
known. After reconstruction, nonproportional maps from a Schur projective
to a Schur injective with simple socle have nonisomorphic images. Finiteness
forces the needed Hom spaces to be lines. This is `proved/agent`, pending
independent review and formalization.

The [finite-support and equality reduction](notes/2026-09-10-122636-finite-support-quotients-and-two-sided-equality.md)
uses finite support quotients for local deletion and projective radicals,
replacing convex enlargement. It also transports both beta bounds through
the full AR translation quiver, making the separate Gabriel comparison
unnecessary in this proof. The published two-sided biseriality criterion
remains an input. These reductions are `proved/agent`, pending review.

The [weighted converse](notes/2026-09-10-130616-biserial-converse-from-weighted-upper-bound.md)
uses the already proved general lower bound and the weighted upper bound
after socle rejection. It omits the explicit string-module and
Butler--Ringel one-middle-mesh argument. It also derives Claim 1 directly
from maps to simples. Status is `proved/agent`, pending independent review.

### 2026-09-09: paper repairs drafted; separate review pending

The owner authorized correction of the AR-duality quotients and multiplicity
appendix introduction, integration of the direct left/right beta comparison,
and a short formalization account. The owner requested both paper skills and
prohibited subagents because the reviewer is separate. These edits are drafted
in the live manuscript and its 33-page PDF; compilation and vocabulary checks
pass their writer-side gates. Independent continuous and editorial review remain
pending. See the
[draft handoff](notes/2026-09-09-161424-paper-repairs-awaiting-independent-review.md)
and [paper–Lean correspondence](../magnitude-conjecture-formalization/PAPER-CORRESPONDENCE.md).
The Lean source is unchanged. This authorization does not resume cover-free
research or authorize publication.

### 2026-09-05: continuation paused by owner

The owner briefly resumed fresh cover-free exploration, then explicitly
paused it to reserve tokens for other work and requested cleanup. Do not
continue the campaign without renewed owner direction. The interrupted
partial-splitting argument, diagnostic observations, and unfinished verifier
are preserved in the
[paused handoff](notes/2026-09-05-094220-partial-splitting-paused-handoff.md).
They do not establish a general splitting inequality or a completed proof.

### 2026-09-05: first round of fresh cover-free exploration

The owner authorized a first directed investigation of a new cover-free
proof route. The paused material may be consulted for usable results and
obstructions; the former leaf-routing campaign is not reinstated as the
prescribed strategy or as a full-resolution mandate.

The first-round result is a cover-free node-splitting theorem
(`proved/agent`): splitting a vertex through which all two-arrow
compositions vanish increases magnitude and rank by one, preserving both
surplus and special biseriality. A direct Hom-matrix argument proves it.
It supplies an additional reduction and a cyclic branching family with
rank `r+1`, magnitude `2r`, and surplus `r-1` for every `r>=2`.
The established `Pi(A4)/soc` control has neither nodes nor
projective--injectives, so these reductions do not finish the problem.
The proposed upper bound `dim Rep_Aus(A)(1)<=N-rank(A)` is refuted by an
affine nine-space for hereditary `D4`, where `N-rank=8`.
See
[`notes/2026-09-05-091058-node-splitting-magnitude-surplus.md`](notes/2026-09-05-091058-node-splitting-magnitude-surplus.md)
for the theorem, its exact limits, and the finite verification record.

### 2026-09-04: cover-free proof paused; theory exploration active

As of 2026-09-04 the owner has **completely paused the cover-free proof
campaign** and redirected this thread to a theory-development program.  The
goal is to build new observations and theory around the magnitude of module
categories and around Conjecture A itself, so that the eventual paper is more
than a proof of one conjecture.  Standing instructions:

- The covering proof of Conjecture A (Claim 21, `proved/agent`) is the fixed
  base.  Do not read or continue the cover-free attempt material (Claims 22
  onward, the terminal leaf-routing strands, `CAMPAIGN.md`) while this program
  runs; those records are preserved but inactive.
- New strands are logged in the section "Theory exploration log
  (2026-09-04)" below, each with its note and evidence status.
- Only the owner resumes the cover-free campaign.

The direction text that follows (2026-08-29 through 2026-09-02) describes the
paused campaign and is retained for provenance only.


As of 2026-08-29, the owner has approved a full-resolution campaign to find
another proof of Conjecture A which avoids covering techniques.  The exact
scope, exclusions, resolution standard, and return conditions are recorded in
[`CAMPAIGN.md`](CAMPAIGN.md).  In particular, the complete dependency chain
for both the inequality and equality characterization must avoid coverings,
finite-cover separation and averaging, pushdown, and covering-dependent
standard-form transfer.  The existing covering proof remains a consistency
check rather than an admissible gap-filler.

As of 2026-08-31, the campaign has no automatic time hard stop.  The owner
controls any pause, park, redirection, or end through ordinary conversation.
The active inequality work is narrowed to Claim 80's joint strict
leaf-routing cut.  For a demand set `T`, write `N_m(T),N_e(T)` for its monic-
and epic-anchor path neighborhoods in one escape forest.  The target is

```text
|N_m(T)|+|N_e(T)| >= 2|T|+2
```

whenever `T` contains a three-mesh, with the non-strict `2|T|` bound for
finite-only sets.  This proves strict terminal surplus directly and retains
the two complementary escape defects jointly.  Claim 82's polarized routing
is an optional stronger distribution theorem; Claim 84 shows it does not
follow formally from joint routing and base Hall.  Claim 71's block-union
pair `(BR)+(BL)` is a fallback.  Earlier constructions are supporting
mechanisms rather than independent workstreams.  Equality through rejection
remains secondary until the terminal inequality closes or an exact lifting
lemma arises from the same mechanism.  Diminishing expected value triggers
an owner-facing checkpoint and recommendation, not an automatic status
change.

As of 2026-08-31, Claim 72 proves that every monochromatic critical port is
opposite its canonical one-middle anchor in the complete fixed-charge factor
order and that its charge is private among monochromatic critical ports.  The
active local task is to turn this privacy, finite arrow-orbit endpoints, and
crossing mixed hooks into Claim 71's boundary-leaf injection.  Connected
two-mesh anchor incidence remains false as a general replacement mechanism.
Claim 73 further proves that every intervening factor-order cover is a
two-middle smoothing unless it is registered at a three-middle mesh or the
AR boundary.  The remaining local-to-global step is the capacity of the
resulting factor-order augmenting network.
Claim 74 identifies the three-middle exception as an opposite-colour switch
through the canonical mixed bridge.  Hence the local transition rules are
complete.  Claim 75 proves that every nonlocal three-mesh continuation has
both complementary escapes and that their image subfunctors jointly generate
the radical of the occurrence waist.
Claim 76 identifies the intrinsic functor structure of this comparison: every
bridge cut is an exact chain of cyclic waists, and the first Iyama ladder
radical modulo the bridge intersection is the direct sum of the two escape
defects.
Claim 77 identifies a complementary usable inequality: the two bridges are
coordinate pushouts of one exact fork, the farther quotient splits its
pullback, and the defect-length jump across the nonlocal cover is exactly one
simple top plus both escape defects plus the intersection excess.
Claim 78 turns this identity into the needed rank.  The common
covariant/contravariant defect excess `g=D-depth-1` is nonnegative, stays
constant across ordinary two-middle smoothings, and strictly decreases from
the farther term of a nonlocal cover to either escape.  Thus no directed
closed alternating occurrence walk exists, without the stronger open
factor-depth transfer lemma or its equality classification.  Claim 79 then
selects one distinct escape strip for every nonlocal cover and obtains a
directed path forest.  Claim 80 two-colours the entire degree-`(2,<=2)`
escape graph, so both complementary choices give path forests.  Its strict
leaf-routing reduction uses two copies of each complete finite orbit and
three-mesh plus two extra copies of a chosen three-mesh; a matching into the
`2u` canonical one-mesh paths proves strict terminal surplus directly.  The
748-state exact diagnostic has no matching or reserve failure for any choice
of reserve mesh.  The universal Hall/min-cut statement remains open, with
complete finite-orbit hook stitching as its load-bearing obstruction.  This
direct terminal route no longer requires the stronger block-union reduction
`(BR)`, although `(BR)+(BL)` remains a valid fallback.  Claim 81 excludes a
tempting stronger shortcut: in 22 exact-corpus states, no proper colouring
of the two escape forests makes the pair of path labels injective on every
finite orbit, while both forests still satisfy all matching tests.  The Hall
proof must therefore count repeated finite-orbit visits collectively rather
than separate them pointwise.  Claim 82 halves the routing network:
each anchor polarity has exactly `u` paths, and matching the `f+t` base
demands plus one additional three-mesh into either side gives the strict
inequality.  Across all 748 exact states both polarized base matchings exist,
and every one of 4,323 three-meshes supports the extra copy on at least one
side.  Eleven meshes fail on one side.  Claim 83 gives the
exact abstract obstruction form: a minimal base failure is cyclic or a
demand tree with degree-two resource vertices, while a minimal reserve-tight
closure is cyclic or a rooted tree with one mesh-private resource leaf.  All
seven non-singleton tight closures in the exact corpus are cyclic; the two
acyclic closures are singleton meshes.  Claim 84 shows abstractly that base
Hall and Claim 80's joint matching do not imply polarized routing: crossed
tight rooted closures may obstruct both sides.  The exact cyclic closures
also balance their strict `g`-drop by a finite-orbit or mesh reset.  Hence the
active task is the joint Claim 80 cut, where the two escape-defect units and
the two boundary ends of each finite orbit remain together.  The missing
lemma is cancellation of hook resets in the sum of the monic and epic cut
slacks.
The stronger one-bridge waist-cut balance and the proposed interior-edge
pairing are refuted already in hereditary Dynkin `D6`; individual bridge
bounds and sum bounds are also false.  Any continuation must retain the two
escape branches jointly.

As of 2026-08-31 evening, Claims 85--86 add unconditional supply theorems
for the joint cut.  Kernels of irreducible epis are never injective and
cokernels of irreducible monos never projective, so every monochromatic
three-mesh spawns three one-middle meshes through its critical charges,
globally distinct per colour by Claim 72's privacy; hence
`u >= 3 max(t_00, t_33)`.  Each one-middle mesh is owned by the unique
arrow orbit containing its two arms, giving `|N(O)| >= 2 m(O)` through
private anchors, and nonsimple orbit-end charges spawn further
one-meshes, distinct per side by Claim 33.  Epi-to-mono polarity flips
occur only at one-meshes, mixed hooks, and nonaligned `(1,2)` columns,
so orbits owning no one-mesh are confined to hook-reset material.  Claim 87 pins the
projective/injective boundary occurrences to the unique far extremum of
their factor orders (Nakayama plus splitting), so critical and boundary
spawn charges never collide and `u >= 3 t_33 + e_mono`,
`u >= 3 t_00 + e_epi` for the nonsimple-ended orbit counts.  A new
closed 328-state seven-point incidence stratum passes every strict
leaf-routing and reserve test, and the exact minimum joint Hall slack
over all demand subsets is at least `2` for mesh-containing subsets on
both corpora.  All observed joint-tight closures carry the ownership
balance `|N(T)| = 2 sum m(O)`.  Exact flip-invariance of the defect
excess is refuted in the corpora; only the tendency survives.  The
secondary equality strand keeps the one-rejection localization of
[`notes/2026-08-30-190231-rejection-equality-localization.md`](notes/2026-08-30-190231-rejection-equality-localization.md):
the special-biserial condition lifts through a rejection unless a
surviving mesh combines the new projective with two further
nonprojective middle occurrences.

Claim 88 closes the escape-forest geometry.  Occurring charges are never
projective or injective, so with Claim 87 the AR-boundary alternative of
Claim 73's cover trichotomy is vacuous and every cover is a smoothing or
a three-mesh registration with both escapes.  Forest sinks are exactly
the near-extremum strips, components biject with occurring charges, and
a component is leaf iff its sink charge's mesh is one-middle; every
nonleaf component sinks at a simple end of a monochromatic mesh, and
mixed meshes absorb no leaks.  The census over both corpora finds zero
violations; outside the incidence families every component is leaf.
Combined with the collision census (two collisions in 6,234 meshes, both
sibling-escape at mixed meshes), the joint cut now reduces to a
quantitative leak bound at monochromatic simple charges.

Claim 89 then reduces that leak bound to one open local lemma `(NS)`:
three-middle arm charges are always anchored at one-middle meshes.
Under `(NS)`, leaks are isolated extremal ports at upper monic or
lower epic arms only, and a mesh of type `(p,q)` loses at most
`2 - s` ports, so surplus-zero meshes keep four leaf ports.  The full
anatomy is exact in all 459 incidence algebras and vacuous in the
other families.  Unconditionally, lower-arm quotients never factor
through projectives.  `(NS)` is the designated next target, with four
enumerated sub-cases and an all-lift rigidity lever.

The equality strand closed its one-step lift on 2026-09-01 (Claim
92, cover-free, unconditional): after Butler--Ringel handles the
noninjective case, the projective-injective tower configuration is
impossible over any bound path algebra — shared branch tops yield a
projective-line family of non-isomorphic quotients via the
socle-shift lemma (End of a projective-injective acts by scalars on
socle sections), contradicting representation-finiteness, while
distinct tops force two live compositions into the socle arrow,
violating the special biserial predecessor bound.  Two model
algebras anchor the anatomy (26/26 predictions, including QPA's
independent NonDistributive diagnosis).  Special biseriality
descends through every rejection step; the equality half of
Conjecture A now reduces to the terminal algebra, where terminal
equality must force a string algebra — a target inside the
inequality program itself.  On the inequality side the same night,
residue (A) of the rebuilt degree audit was reduced to a single
local lemma (Claim 93): a complete census of radical-equality
columns at negative-surplus meshes (435 multi-radeq meshes, 1016
columns, all strata) shows multi-radeq meshes are always fully
anchored while the ten leak meshes carry exactly one radeq column,
and the anchor one-mesh's monic upper arm is itself the second
occurrence that kills the leak's singleton condition.  The (L4)
orbit census then sharpened into the tau-corridor discovery: a
boundary-leak arrow orbit interleaves two tau-orbits, the leak
projective is the terminal tau-translate of the boundary injective,
and the orbit's owned one-meshes are that thin orbit's entire
interior — so (L4)'s target is now the thin-orbit law (no three-arm
mesh on the orbit of a leak projective), stated in the Claim 45
block vocabulary.  Two shortcuts were refuted en route: the sibling
anchors are never the owned one-meshes (0/16), and top-injectivity
does not characterize the anchors (15 of 130 Dynkin-D multi-radeq
tops are anchored but not injective).  Residue (B) was then reduced
by order totality to the no-triple-sibling lemma: two covers on one
polarity force all three arms of that side onto one charge, so at
most one cover per polarity — hence at most two total — follows
once a `(0,3)` mesh can never have all three lower cokernels
isomorphic (dual for kernels).  A new intersection identity
(`K_l ~ B_i ∩ B_j` at every `(0,3)` mesh) and the almost-split
factorization of the order's divisor endomorphisms form the
platform.  The night closed with first magnitudes for the char-2
nonstandard family (Claim 94): `chi = 3m - 2` against rank `m` for
types `(D_{3m}, 1/3, 1)`, m = 2, 3, 4 — strict surplus `2(m-1)`,
equal to the standard partner's, so magnitude is AR-quiver-level
and the terminal-equality base's nonstandard danger is defused:
positive surplus is rejection-invariant, and the family never
reaches a balanced terminal state.  The inequality endgame's items
converged the same night: residue (A) and naked-orbit routing (L4)
are governed by one local object, the boundary leak, and the sound
two-branch (NS) platform (irreducible, or through the mesh diagonal)
replaced the withdrawn case collapse.  The following morning
(2026-09-01, Claims 95-96) the residue-B platform gained the
direct-sum quotient identities — `X/(B_i n B_j) ~ C_i + C_j` and
`T/(K_i + K_j) ~ C_l` at every `(0,3)` mesh, so every arm cokernel
is a quotient of `tau X` — plus a two-case dichotomy that fully
rigidifies the triple-sibling configuration (Case II: one common
intersection `D`, one common kernel `N`, the almost split sequence
layered over `0 -> C -> C^3 -> C^2 -> 0`), and the twist-3 danger
stratum was built and cleared: type `(D_4, s, 3)` crown algebras
(s = 1..4) have `chi = 6s` against rank `4s`, terminal census
`E_1 = 12s`, `E_3 = 4s`, `ell = 6s` with exact Claim 30
compensation, and NO sibling pair or triple at any 3-middle mesh —
the admissible order-3 twist acts at tau-distance `5s` and cannot
identify same-mesh charges.  Claim 94's range was also pushed to
m = 7 (chi = 3m - 2, counts 204 and 280 as the type formula
demands).  Before dawn the residue-B front moved again: both real
sibling pairs measure SIMPLE EXTREMAL charges (simple injective
mono-side, simple projective epi-side); a rep-finite bound path
algebra has no parallel arrows and no double loops (elementary
cover-free propositions), so `Ext^1` between simples is at most
one-dimensional while Case II forces two — Case II with simple
charges is IMPOSSIBLE outright.  The open kernel of Lemma B' is
now Case I, the nonsimple branch (equivalent to a branching
tau-corridor between the two charges — the `(L4)` object), and
pair-charge simplicity; an injective-charge multiplicity law
(`mult_S(top tau X) = 2 mult_S(top X) - 3`) quantifies the Case I
target.  The dawn block then turned to `(L1)` itself: the `(0,3)`
charge-anchoring law (Claim 97, 420 charges over 151 algebras)
was recognized as the `(0,3)` slice of `(NS)`, the census was
extended to the FULL `(NS)` scope (2,313 arms, zero violations,
six new strata), and Claim 99's dimension pincers PROVED `(NS)`
outright at types `(3,3)`, `(0,0)`, `(2,3)`, `(0,1)`, `(1,2)` and
the non-index slots of `(1,3)`/`(0,2)` — slot-level predictions
confirmed 101/101.  `(NS)`'s open simple case now lives only at
type `(0,3)` and the index/epic-upper slots of the epi-heavy
types.  Four more shortcut routes were refuted with witnesses
(projective-target exclusivity, boundary-pair, corridor lever,
unanchored-singleton), keeping the open kernel honest.  At dawn
Claim 100 removed Lemma L from most of residue `(A)`: at a `(3,3)`
mesh, two radical-slot-free radeq columns with an injective
`tau^-` translate are impossible (proved via socles and injective
envelopes; audited 0 forbidden pairs among 67 on 151 algebras,
with the identity `alpha(tau^- P) = 1 + slots(P)` 84/84 and
slot-free exactness 66/66), so under (H1) — leak projectives
radical-slot-free, verified 8/8 — a double leak needs case
(gamma), both translates noninjective with coinciding socles; the
corridor note's rung-thinness prose was corrected (rungs have
`alpha >= 3` by mesh symmetry).  The (gamma) case then collapsed
through three more proved layers (Claims 101-103): the
incomparability lemma; the K0 ladder identity with TOP CAPTURE
(both tops anchored at any dimension-1 ladder level; 26/26 thin
pairs captured); the cross-SES theorem (the B-line interleaves
the P-lines); and the death theorems (synchronized death, (D1)
rung-injective or (D2) death mesh with kernels = {gamma, gamma'}
by K0 co-top capture, 17/17 census).  Residue (A) is now (H1)
plus two rigid never-dim-1 death-end exclusions.

On 2026-09-02 (Claim 105) the never-dim-1 exclusion was CLOSED
under (H1).  An almost split sequence with an indecomposable
injective middle has simple end term, so every (D1) death is a
capture; the K0 ladder identity at the death level plus Cartan
symmetry give the death-socle rule `{soc I, soc I'} = {gamma,
gamma'}` with parity; and comparing the additive function
`dim Hom(gamma, -)` along the two lines (equal at `P, P'` because
`soc P = soc R`, unequal at `I, I'`) forces `gamma` onto the
ladder: `alpha(gamma) = alpha(gamma') = 1`.  Audited 153 algebras
(26/26 thin pairs, 52/52 tops).  Residue (A) is therefore (H1)
alone, plus two scope checks (leak columns have projective
middles; terminal versus ambient projectivity).  A census shows
the conclusion holds for all 29 branched columns too, so removing
(H1) is the designated next target.  See
[`notes/2026-09-02-083356-radeq-top-capture-theorem.md`](notes/2026-09-02-083356-radeq-top-capture-theorem.md).

Two hours later (Claim 106) hypothesis (H1) was removed entirely.
The middle term of the almost split sequence ending at a simple
`S_x` embeds in `I(top rad P_x)`, so `alpha(S_x)` is at most the
number of arrows out of `x`, and a simple with one outgoing arrow
is anchored; two non-isomorphic projectives with isomorphic
radicals force that radical's top to be simple (otherwise a
Kronecker or four-cycle path algebra is a quotient of `A`).  Hence
both tops of any two radeq columns are anchored: Lemma L is a
theorem.  Audited on 481 algebras (153 audit strata plus all 328
seven-point incidence algebras) with zero failures.  Residue (A) is
now Lemma Y alone: at a `(3,3)` mesh an upper monic arm with simple
unanchored cokernel has projective middle (5/5 observed; false at
the other three-middle types, so the proof must use the all-monic
structure).  See
[`notes/2026-09-02-092335-shared-radical-anchoring-theorem.md`](notes/2026-09-02-092335-shared-radical-anchoring-theorem.md).

By mid-morning (Claim 107) the occurrence chain of a simple charge
was shown to transfer top multiplicities exactly: for a column with
nonprojective middle, `top A` contains `top rad P_x` unless a rung of
the chain is a simple target (which happens only at out-degree one in
all 556 tested algebras).  Hence a `(3,3)` mesh cannot carry a radeq
leak together with a second leak: two vertices would share two arrow
targets and the separated quiver would contain a four-cycle.  With
Claim 106 this closes residue (A) except for three leaks with all
three middles nonprojective, which Lemma Y' (nonprojective middle at
`(3,3)` implies out-degree one; exact in scope, open) would exclude.
The `(3,3)` mesh was also identified as the pullback of the cosyzygy
sequence of `A` along `X -> Omega^{-1}A`, with `B_j` the preimages of
the three cokernels inside `I(A)`.  See
[`notes/2026-09-02-102241-three-mesh-chain-transfer-and-radeq-isolation.md`](notes/2026-09-02-102241-three-mesh-chain-transfer-and-radeq-isolation.md).

Claim 108 then turned the count into a full exclusion: with thin
chains and the local-top law `|top A| <= n_x + 1` at each leak column
(both exact in scope: 118/118 and 436/436), three leaks at one
`(3,3)` mesh force either two vertices sharing two arrow targets or the
hexagon `x_1 -> q_2,q_3; x_2 -> q_1,q_3; x_3 -> q_1,q_2` in the
separated quiver, so the algebra is representation-infinite.  Along
the way: `psi` is surjective iff `|top A| = n_x`, and a surjective
non-injective `psi` has simple kernel.  Residue (A) is now exactly
(H-thin) + (H-local) at unanchored `(3,3)` columns; the exact laws
`|top A| <= 2` and `n_x <= 2` at such columns point at a bound on the
top of `tau X` as the mechanism.  See
[`notes/2026-09-02-103833-three-leak-exclusion-under-local-top.md`](notes/2026-09-02-103833-three-leak-exclusion-under-local-top.md).
An addendum records the equivalent overlap forms (a cycle in the
separated quiver follows from overlap at least three among the three
target sets; `top X = (+) S_{x_i}` suffices; a radical slot at `A` is
impossible in a three-leak mesh) and the exact start-term laws over
143 `(3,3)` meshes: `|top A| = 1` unless the mesh carries a radeq
leak, `|top X| = |soc A| + 2`, `n_x <= 2`.  See
[`notes/2026-09-02-104806-three-leak-overlap-forms-and-start-term-laws.md`](notes/2026-09-02-104806-three-leak-overlap-forms-and-start-term-laws.md).

Claim 109 gives a second, independent route: when the three leak
columns have occurrence chains of length one and no injective
co-slot sits at `A` or at the three radicals, the mesh at `A` has
exactly the radicals as middles, `tau A` maps onto each radical, and
the resulting overlap of the three target sets forces a cycle in the
separated quiver.  Residue (A) is thus closed under either the
local-top law or chain-length-one plus co-slot-freeness; the shared
open content is the case of longer occurrence chains at a
hypothetical three-leak mesh.  See
[`notes/2026-09-02-110601-three-leak-exclusion-ladder-form.md`](notes/2026-09-02-110601-three-leak-exclusion-ladder-form.md).

Claim 90 (single leak per polarity) was proved and REFUTED in full
within one evening: four meshes carry two same-polarity leaks with
distinct simple charges, incomparable across different factor orders,
and no leaking quotient in the seven-point stratum is an AR arrow (0
of 224), refuting the irreducibility lemma too.  The root cause is a
false "V.5.6 dichotomy" applied to non-almost-split arm sequences
(the kernel-side form drops an irreducible map into rad^2 whenever
the source has two arrows out); the (NS) case collapse and
single-stack reduction are withdrawn with it, so (NS) is open at
every configuration, the length-two stack only a computational
candidate.  What Claim 90 aimed at holds anyway where it is true:
under (NS) a charge leaks at most once per polarity globally (a
leaking port is the minimum of its total order), and Claim 91's
column identities, sibling census (two sibling meshes in 6,234, both
type (0,3), leak-free), and eight-type restriction rebuild the
per-mesh audit with residues (A) (B) (C) exactly named.  Claim 91 rebuilds the audit
unconditionally: cross-column monicity (a monic upper forces both
opposite lower arms monic; exactly eight mesh types exist; surplus is
at least `-1`) and sibling rigidity (same-charge monic lower siblings
force an all-epic upper row).  Every mesh then keeps four leaf ports
except three unobserved residues: a third same-polarity leak at
`(3,3)`/`(0,0)`, three-plus adjacent sibling covers at `(0,3)`, and
long-range collisions.

As of 2026-08-21, this is the owner's active dedicated conjecture thread, not
a temporary target strand of the paper-conjecture selection umbrella.  Work
on the magnitude conjecture, including its literature, computations, proof
state, and eventual resolution, belongs here.  The umbrella remains
unallocated and does not control this campaign.

The exact target is Børve--Horiatakis--Kalck Conjecture A in *Magnitude of
module categories*, arXiv:2607.07555v1, TeX lines 201--207.  For every
representation-finite bound path algebra `Lambda=kQ/I` of rank `n`, prove

```text
chi(Lambda-mod) >= n,
```

and prove that equality holds exactly when `Lambda` is special biserial; or
give a certified substantive counterexample to either assertion.  A
semisimple or similarly removable formulation edge case is not an acceptable
campaign return.

The campaign succeeds only through an agent-produced full-scope proof or
certified refutation.  Finding an existing exact literature solution is a
target-eligibility correction, not success; because this dedicated thread has
no mandate to choose a different conjecture, such a finding requires a return
to the owner.  Literature remains available for proof ingredients and
background.

The owner is specifically interested in this conjecture.  Iyama's
tau-category papers I--IV and the finite Auslander--Reiten-quiver machinery in
the sibling `../subcat-research` OP-conjecture work are priority resources.
New representation-theory papers may be fetched when useful.  Computation
should enumerate indecomposables by Auslander--Reiten knitting whenever
possible, not by a broad length-bounded module census.

The campaign works over an algebraically closed field.  This uses the owner's
permission to choose a suitable field assumption; a certified counterexample
over `GF(2)` or `C` would also resolve the corresponding assertion at that
field.

From 2026-08-21 to 2026-08-22 the owner asked for a proof avoiding covering
techniques.  That strand produced Claims 22--23 and remains recorded below,
but it is no longer the active return condition.

As of 2026-08-22, the owner has pivoted the campaign to proof simplification
and conceptual refactoring.  Covering techniques are allowed.  The active
goal is to make the proved/agent resolution in Claim 21 as short, transparent,
and human-understandable as possible while preserving a complete proof.  The
intended spine is:

1. one directed primitive-deletion lemma, separating the intrinsic
   thin-peak tau-factor excess from boundary compensation;
2. one finite-locality covering lemma transferring directed deletion
   monotonicity to standard representation-finite algebras; and
3. the equality argument via multiplicity-one simple-composition supports in
   the universal cover and projective-local biserial descent.

As of 2026-08-23, the owner has directed a full-resolution repair campaign
whose additional requirement is that the proof avoid finite-hammock theory
and von Höhne's theorem, using Iyama's methods where possible.  Work is
confined to this magnitude thread; the separate formalization campaign is out
of scope.  The campaign closes the concrete-realization gap through Iyama's
minimal realization and an elementary incidence-category argument, and
replaces the remaining von Höhne boundary estimate by a local directed-
algebra proof.

The campaign returns only when this proof has been assembled and audited and
no further credible simplification, conceptual consolidation, or genuinely
shorter proof route has worthwhile expected value.

As of 2026-08-26, the owner restarted this as an explicit proof-simplification
campaign.  Every load-bearing component remains eligible for simplification
regardless of whether it has already been formalized.  The first phase excluded
the TeX manuscript and both Lean formalizations while other agents owned those
surfaces.  Later that day the owner explicitly authorized a substantial
whole-paper revision followed by fresh-reader and skeptical-editor cycles.
The Lean formalizations remain out of scope.

For the Iyama refactor, theorem lists are a record of what is already known,
not the search space of allowable arguments.  The active method is to read
the proofs of the radical-layer, ladder, and rejective-resolution results,
extract their mechanism, and prove the exact comparison needed here.  A
turnkey-literature-lemma hunt is not the intended endpoint.

## Theory exploration log (2026-09-04)

Program state: cover-free proof paused; the covering proof (Claim 21) is the
fixed base.  Each strand below records its note, evidence status, and the
claims it created.

### Strand 1: magnitude over arbitrary fields (Claims 110--113)

Note:
[`notes/2026-09-04-113000-magnitude-over-arbitrary-fields.md`](notes/2026-09-04-113000-magnitude-over-arbitrary-fields.md).
The valued AR count weights every indecomposable by `1/d_X`; the surplus
against `chi(Lambda/rad Lambda) = sum_S 1/d_S` has the local form
`sum_{nonproj}(2-alpha)/d - sum_P ell(P)/d_P`.  For hereditary algebras over
any field `chi(mod Lambda) = (h-1) chi(Lambda)`, proved and checked by exact
Hom-matrix inversion on 218 oriented species; equality types `A_n`, `C_n`.
The generalized conjecture (Claim 113) replaces `n` by the magnitude of the
semisimple part and "special biserial" by `beta <= 2` with multiplicity.

### Strand 2: recollement superadditivity (Claim 114)

Note:
[`notes/2026-09-04-121500-recollement-superadditivity.md`](notes/2026-09-04-121500-recollement-superadditivity.md);
census
[`results/magnitude-module-categories/recollement-superadditivity-census.md`](../../results/magnitude-module-categories/recollement-superadditivity-census.md).
`chi(mod A) >= chi(mod eAe) + chi(mod A/AeA)` for every idempotent, and the
stronger local monotonicity of deletion losses, hold on all 822 tree
monomial algebras of the `D5/D6/E6` families with no exception; the
primitive case is proved for every A by Claim 20 and the September 12
Hom-reconstruction transfer; nonprimitive idempotents remain open. Non-tree strata: trivial extensions
`T(kA_3), T(kA_4), T(kD_4), T(kD_5), T(kE_6)` (126 idempotents, 326 triples,
no violation) and incidence algebras of posets with at most six points (242 certified
representation-finite posets, 12,286 idempotents, 35,875 triples, no
violation).

### Strand 3: proved cases of superadditivity (Claim 114)

Note:
[`notes/2026-09-04-134500-hereditary-superadditivity-highest-root.md`](notes/2026-09-04-134500-hereditary-superadditivity-highest-root.md).
For Dynkin path algebras and every vertex set `e`,
`chi(mod kQ) >= chi(mod e kQ e) + chi(mod kQ/(e))` follows from
`chi(mod kQ) = ht(theta)` and the dominance of the highest root over every
positive root (applied to `kQ e (x) M_C` on the subalgebra side and to the
subsystem roots on the quotient side).  For string algebras, `eAe` is again
a string algebra, so all surpluses vanish.

### Strand 4: behaviour under standard constructions

Note:
[`notes/2026-09-04-150000-magnitude-under-standard-constructions.md`](notes/2026-09-04-150000-magnitude-under-standard-constructions.md).
Table of known and new behaviours (Morita, products, scalars, rejection,
tilting, finite Galois coverings `chi(mod Lambda~) = |G| chi(mod Lambda)`,
one-point extensions, idempotent recollements).  Key new observation:
`Ae (x)_{eAe} -` is fully faithful, so `chi(mod eAe)` is the magnitude of a
full subcategory `U` of `ind A` with `Hom(U, T) = 0` for
`T = ind A/AeA`; superadditivity is thus a statement about two disjoint full
subcategories of `ind A`, and `eAe` inherits directedness from `A`.  A
skew-group-algebra formula is recorded as unverified only.

### Strand 5: weightings and curvature

Note:
[`notes/2026-09-04-151500-curvature-weightings.md`](notes/2026-09-04-151500-curvature-weightings.md).
The coweighting of the Hom matrix is `2 - alpha(Y)` at nonprojectives and
`1 - ell(P)` at projectives (dually for the weighting); magnitude is total
curvature, and Conjecture A is `E_1 >= ell + E_3 + 2E_4`.  Exposition
material for the introduction; no new claim.

### Strand 6: positive excess and vertex supports (2026-09-12)

[Proofs and conjectures](notes/2026-09-12-181432-positive-excess-support-and-stability.md);
[global nonstandard contribution](notes/2026-09-12-181432-global-excess-nonstandard-family.md);
[computation](../../results/magnitude-module-categories/support-excess.md).
Claims 117–119 record the support coefficient formula, directed stability,
and general positivity question. Claim 94 is strengthened to an all-rank
family with every proper vertex quotient of excess zero. The tests cover
1,647 algebras over GF(5) and six specified controls/family members over GF(2);
they do not prove the conjectures. The quadratic nonthin-count prediction is
recorded in the note, including its sharp hereditary D-family and the
proved local restriction when the excess is one.
The subsequent Hom-reconstruction note above proves that these support
functions are invariants of the full AR translation quiver and establishes
vertex-deletion monotonicity for arbitrary nonstandard algebras as well.

## Conventions

- `N`, `A`, and `E` are the numbers of vertices, arrows, and meshes in the
  Auslander--Reiten quiver; `E=N-n`.
- For a nonprojective indecomposable `X`, `alpha(X)` is the number of
  indecomposable middle summands, with multiplicity, in the almost-split
  sequence ending at `X`.
- `beta(Lambda)` is the maximum number of nonprojective middle summands in an
  almost-split sequence.  The source's cited criterion says that `Lambda` is
  special biserial exactly when `beta(Lambda)<=2`.
- `ell` is the number of Auslander--Reiten arrows whose target is projective.
  All arrow and mesh counts use the source paper's unvalued bound-path-algebra
  conventions.

## Existing covering resolution (2026-08-21)

Conjecture A is proved (`proved/agent`, Claim 21) for every
representation-finite bound path algebra over an algebraically closed
field: `chi(Lambda-mod) >= rank`, with equality iff special biserial.
The proof is: directed primitive-deletion inequality (Claims 3 and 9,
with the direct counting identity and ordinary Ext boundary compensation),
covering reduction to the directed case by the finite deletion-order
average on the universal cover (Claim 20), induction on rank through the
standard form, and the thinness/biseriality argument for equality.
Resolution note:
[`notes/2026-08-21-233000-conjecture-a-resolution.md`](notes/2026-08-21-233000-conjecture-a-resolution.md).

The equality transfer has since been shortened.  Once the universal-cover
indecomposables are thin, finite convex projective neighborhoods are
biserial.  Bongartz--Gabriel exact pushdown preserves radicals and
uniseriality, hence descends the biserial decomposition of projective
radicals to the standard form.  The common AR quiver then transfers
`beta<=2` to the original algebra.  This removes the former mesh-by-mesh
finite-window control from equality; see
[`notes/2026-08-26-105655-projective-descent-equality-transfer.md`](notes/2026-08-26-105655-projective-descent-equality-transfer.md).

The one-sided beta step in that transfer is now supported internally rather
than only by Gabriel's private communication as reported by
Skowroński--Waschbüsch.  Auslander--Reiten translation and the
Bautista--Brenner four-term theorem reduce a hypothetical asymmetry to an
injective three-arm boundary; exactness and locality of the translated
projective arm exclude it.  Thus `beta_R <= 2 ↔ beta_L <= 2`, and both
invariants equal three if either is at least three.  The result is
`proved/agent`; see
[`notes/2026-09-04-161547-gabriel-beta-comparison-proof.md`](notes/2026-09-04-161547-gabriel-beta-comparison-proof.md).

The directed lemma is now maintained at its exact global interface:
`Delta_x>=0`, with equality forcing thinness at `x`.  Its proof needs only
the direct count, the one-way intrinsic implication
`epsilon=0 => thinness`, and the labelled Hoshino/`Ext^1` injection.  The
reverse intrinsic equality implication is optional stronger information;
see
[`notes/2026-08-26-111029-minimal-local-curvature-package.md`](notes/2026-08-26-111029-minimal-local-curvature-package.md).

The previous complete assembly and dependency audit are
[`notes/2026-08-26-112321-simplified-complete-proof.md`](notes/2026-08-26-112321-simplified-complete-proof.md).
Its global step is now replaced by the
[deletion-order average](notes/2026-09-10-085127-deletion-order-average-without-finite-covers.md).
The proof has five blocks: AR counting, local directed curvature, the finite
average of deletion orders, standard-form induction, and equality/converse.
Residual finiteness and intermediate finite covers have been removed from this
research proof. Boundary compensation now uses the
[symmetric Ext count](notes/2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md).
The intrinsic poset remains; the previously tested shorter sign/shelling
replacements still fail.

The corresponding whole-paper refactor, two continuous reads, skeptical
editorial audit, bounded regressions, and final build/vocabulary checks are
recorded in
[`notes/2026-08-26-161025-whole-paper-proof-refactor.md`](notes/2026-08-26-161025-whole-paper-proof-refactor.md).

Cycle 11 exposed one false manuscript overstatement: an opposite-side mesh
need not contain only one crossing arrow.  The correct bijection sends a
crossing arrow to the mesh at its endpoint outside the deleted support, and
that assigned arrow is unique.  The direct count and Claim 21 are unchanged.
The independent audit, field-independent `A_4` counterexample, B1 repair,
corrected B2 scope, and source-interface checks are
[`notes/2026-08-27-224753-independent-cycle11-mathematical-audit.md`](notes/2026-08-27-224753-independent-cycle11-mathematical-audit.md).
The B2 pre-paper refactor discards the arbitrary control-set property list and
uses the constructed finite layers `A_x subset T_x subset W_x`; its proof and
consumer regression are
[`notes/2026-08-28-095203-constructed-finite-deletion-control.md`](notes/2026-08-28-095203-constructed-finite-deletion-control.md).

## Current hammock-free repair

The streamlined hammock-free proof is
[`notes/2026-08-22-165222-hammock-free-short-proof.md`](notes/2026-08-22-165222-hammock-free-short-proof.md).
It has two intended lemmas:

```text
directed deletion cost = intrinsic tau-factor excess + new arrows - new meshes,

standard deletion cost = average of finite directed deletion costs.
```

For `Q=(A-mod)/[(A/AeA)-mod]`, standard mesh grading descends to the
homogeneous factor. A concrete realization of `Q` as a category of poset
subspaces makes each subspace graded. An indecomposable `Q`-object is
therefore concentrated in one degree, and every irreducible map raises degree
by one. This supplies the AR grading directly, without the
Ringel--Vossieck no-strong-hook theorem. The mesh sweep and the poset-space
radical chains give

```text
epsilon(Q)=1^T phi 1-1>=0,
```

with equality exactly when the simple composition multiplicity is one on
every surviving indecomposable.

The deletion identity is now a scalar direct count.  The zero-end lemma pairs
crossing-arrow occurrences with ambient meshes whose translation endpoints
lie on opposite sides, giving `r=x-(p-1)`.  Directly partitioning vertices,
arrows, and meshes then gives

```text
S(A)-S(A/AeA)=epsilon(Q)+c-r.
```

For the boundary inequality, a new relative mesh has complementary Iyama
Nakayama evaluations. Hoshino's torsion-class argument proves that applying
the maximal `B`-submodule functor to the ambient almost-split sequence is
already minimal; this is the no-cancellation step that Iyama II, Lemma 6.3.1
did not by itself justify. For a plus mesh, one connecting map gives

```text
0 != Hom(E,T) -> Ext^1(E,R).
```

It supplies a new incoming arrow with the same plus label. The minus statement
is dual, and the labels make the mesh-to-arrow assignment injective. Thus
`c>=r`. No finite-hammock classification, hammock length inequality,
Scheuer side decomposition, or one-point-extension formula remains in the
directed proof.

For the second lemma, start with the finite set of modules nonzero at the
deleted lift and close it under the finitely many two-sided Hom-neighbourhood,
rejection-adjoint, mesh, and factorization operations used in the deletion
comparison.  This one finite package contains all changed terms and works
through all intermediate orbit deletions.  Residual finiteness separates its
translates, and telescoping the local density gives the exact covering
average; see
[`notes/2026-08-22-145332-finite-deletion-control-covering-average.md`](notes/2026-08-22-145332-finite-deletion-control-covering-average.md).
No uniform radical radius on the infinite cover is used.  Induction through
the standard form proves the inequality.  Equality makes every lifted simple
composition factor thin.  Finite convex projective neighbourhoods are then
biserial by Pogorzały--Skowroński, and exact radical-preserving pushdown
descends their two uniserial branches to the standard form; the common AR
quiver transfers `beta<=2` to the original algebra.

A source audit first found a real load-bearing citation gap in the first
lemma: Iyama IV, Theorem 3.4, gives an abstract `mod_sp Lambda` realization
but does not by itself identify the displayed projective-Hom functor with the
required `T`-space equivalence.  The repair is now proved/agent in
[`notes/2026-08-23-115324-iyama-incidence-hammock-free-repair.md`](notes/2026-08-23-115324-iyama-incidence-hammock-free-repair.md).
Iyama's **minimal** realization fixes the realizing object as the sum of the
tau-projective boundary objects.  Faithfulness and their unit boundary values
make that boundary an incidence category.  Iyama's Section 3.2 description of
the minimal realization then identifies its essential image with the modules
having projective socle, and the incidence coordinates identify those modules
exactly with `T`-spaces.  This proves the displayed functor's fullness and
essential surjectivity rather than assuming them.

The September 10
[alternative reconstruction](notes/2026-09-10-095630-faithful-quotient-and-concrete-realization.md)
supplies this bridge using a faithful quotient and Morita theory after the
abstract existence theorem. It replaces the additional minimal-realization
calculations in the current simplified proof.

The same incidence model gives the needed boundary Nakayama pair.  For the
principal-filter object `p_t` and complementary-ideal object `q_t`, the
pointwise sequence `0->V_t->V->V/V_t->0` is the minimal injective resolution
of the projective representable.  Iyama's degree-one Nakayama construction
therefore gives `nak^+(p_t)=q_t`, hence the complementary evaluations used by
the Hoshino/`Ext^1` boundary injection.  The directed deletion proof is now
independent of Ringel--Vossieck finite-hammock theory, the hammock length and
no-strong-hook theorems, Scheuer sides, and one-point-extension formulas.

The last residual dependency was the coordinate estimate attributed to von
Höhne.  It is replaced in
[`notes/2026-08-23-135659-hammock-free-zero-end-boundary.md`](notes/2026-08-23-135659-hammock-free-zero-end-boundary.md)
by the weaker zero-end statement actually used: in an almost-split sequence,
if a simple has multiplicity zero at one end, its multiplicity at the other
end is at most one.  The proof first restricts to the support of the middle
term, then uses Ringel's standard sincere-directing/Euler-form results and a
displayed four-line Coxeter calculation.  Ambient projective and injective
boundary objects are handled by the classical schurian lemma of
Martínez-Villa--de la Peña (via Jans).  Iyama II, 1.4(2), then supplies the
factor-boundary dichotomy, and the same zero-end lemma gives the two exact
crossing-arrow bijections needed by the mesh-matrix cancellation.

An independent skeptical audit is recorded in
[`notes/2026-08-23-135809-independent-zero-end-boundary-audit.md`](notes/2026-08-23-135809-independent-zero-end-boundary-audit.md).
It found no load-bearing gap after adding the module-side convention, the
explicit derivation of the Iyama dichotomy, and the endpoint/converse guards
for crossing arrows.  This audit checked the durable proof note, whose cycle
argument correctly uses a summand of the sincere middle term; it did not
certify the later manuscript transcription.  The manuscript replaced that
summand by the sincere indecomposable directing module `W`, creating a
degenerate case when the chosen injective or projective coincides with an end
term.  The correction and the exact nondegenerate cycles are recorded in
[`notes/2026-08-23-172139-manuscript-boundary-cycle-transcription-gap.md`](notes/2026-08-23-172139-manuscript-boundary-cycle-transcription-gap.md).
The manuscript repair, proof-focused audit, bounded delta regression,
vocabulary adjudication, and compilation check are recorded in
[`notes/2026-08-23-173710-appendix-boundary-cycle-repair.md`](notes/2026-08-23-173710-appendix-boundary-cycle-repair.md).
The later cycle-6 first reader handed four compressed steps back to the proof
side in
[`notes/2026-08-23-200229-manuscript-compressed-steps-handoff.md`](notes/2026-08-23-200229-manuscript-compressed-steps-handoff.md).
The proof response
[`notes/2026-08-23-204219-compressed-steps-proof-audit-response.md`](notes/2026-08-23-204219-compressed-steps-proof-audit-response.md)
closes all four. In particular, the common basis for the two chain
filtrations makes every `V_t` coordinate, while the cross-chain inclusions
make each basis line's support upward closed; hence every width-two `T`-space
still splits into one-dimensional `T`-spaces. The dual-arrow labels, Ringel's
strict definition of weak positivity, and the missing Hom exactness step are
also reconstructed explicitly. No claim status or dependency changes.
The earlier Iyama--incidence repair also passed its
independent audit in
[`notes/2026-08-23-121826-independent-iyama-repair-audit.md`](notes/2026-08-23-121826-independent-iyama-repair-audit.md).
Standardness is taken directly from Ringel 2.4(10)--(11), so the old short
note's intermediary Ringel--Vossieck pointer is not a current dependency.

The equidistribution paper identifies the same simple-composition row with a
mixed Coxeter coordinate and gives a useful recurrence.  A fixed exact
verifier now shows that unique two-sided reduced-subword support plus
nonnegativity does not force boundary value one in abstract Coxeter data; the
witness is not asserted realizable.  Thus the recurrence is a useful
formalization interface, while the module-category realizability input above
is essential.

Together with the finite-local covering average and standard-form induction,
the repaired route proves Claim 21 at `proved/agent` status with no
load-bearing theorem of von Höhne, Ringel--Vossieck, or finite-hammock theory.
The live manuscript integrates the Iyama incidence realization, local
standardness grading, crossing cancellation, finite covering average, and
equality transfer.  Its main-body proof of the exact weak boundary lemma uses
the short Ringel--Vossieck corollary attributed there to von Höhne, so the main
theorem remains supported.  Appendix A gives the independent directed-algebra
proof and now contains the correct middle-summand cycles.
Consequently, Ringel--Vossieck/von Höhne remains the source of the retained
short main-body proof but is not load-bearing for the logical completeness of
the manuscript as a whole.

The hypothesis audit
[`notes/2026-08-23-145148-directedness-standardness-dependency-audit.md`](notes/2026-08-23-145148-directedness-standardness-dependency-audit.md)
separates the remaining inputs.  Iyama's radical-layer recurrence,
`H=phi^(-1)`, the ambient mesh inverse, the rejective factor, and the Schur
complement require neither directedness nor standardness.  Directedness is
used for acyclicity/source--sink structure, the unit tau-boundary and crossing
bijections, and antisymmetry of the incidence boundary.  Local standardness
is load-bearing only for transferring path length from the mesh category to
the actual factor category; Iyama's full `T`-space realization then proves
purity in one radical degree. The direct construction below now proves
this local standardness property from the tau-sequences themselves, at
`proved/agent` status; an actual mesh model remains necessary.

This local standardness is distinct from the standard form and universal
cover used later to pass from the directed deletion lemma to an arbitrary
representation-finite algebra.  The latter would remain even if a new
intrinsic purity proof replaced the former.

## Current simplification checkpoint (2026-09-10)

The proof is frozen in [F1](notes/2026-09-10-211227-frozen-research-proof.md), which is the
single mathematical audit target. The following paragraphs describe its
components; their older notes are provenance rather than instructions to
reassemble a different version.

The frozen research proof combines the
[established assembly](notes/2026-08-26-112321-simplified-complete-proof.md)
with the [new global reduction](notes/2026-09-10-085127-deletion-order-average-without-finite-covers.md),
[Ext boundary proof](notes/2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md),
[concrete reconstruction](notes/2026-09-10-095630-faithful-quotient-and-concrete-realization.md),
[zero-end replacement](notes/2026-09-10-113511-zero-end-boundary-from-schur-images.md),
[finite-support and equality reduction](notes/2026-09-10-122636-finite-support-quotients-and-two-sided-equality.md),
[weighted converse](notes/2026-09-10-130616-biserial-converse-from-weighted-upper-bound.md),
and [direct mesh grading](notes/2026-09-10-173409-direct-mesh-grading-of-the-primitive-factor.md),
at `proved/agent` status. The new arguments have not undergone independent
review or formalization. The global reduction proves the deletion difference is a finite
positive weighted sum of directed local costs, with positive weight on the
undeleted cover. Thus it retains the equality transfer while removing
residual-finite separation and intermediate finite covers.

The exact local deletion interface is

```text
Delta_x(C)=epsilon(Q_x)+c_x-r_x>=0,
r=x-(p-1).
```

The crossing formula uses a multiplicity-preserving assignment from each
crossing arrow to the mesh at its complement endpoint; it does not assert that
the whole mesh contains only one crossing arrow.  The scalar deletion identity
therefore needs neither the Schur complement nor the inverse Hom matrix of
`Q_x`.

The new finite control uses only incoming Hom spaces. The density at `Y` is
determined by the surviving indecomposables mapping to `Y`: these compute its
incoming radical quotients and whether the sum of radical maps is epic.
Starting with the modules nonzero at `x`, one outgoing Hom-neighbourhood
contains all possible affected densities, and its incoming Hom-neighbourhood
controls every earlier deletion. The previous constructed source/sink witness
remains valid for the earlier finite-cover proof.

The boundary proof now starts with the ordinary short exact sequence
`0 -> R(q) -> q -> q/R(q) -> 0`, where `q=tau_A N` and `R(q)=M` for a new
relative mesh. Its Hom--Ext sequence supplies the complementary boundary
dimensions. Directedness gives `Hom(U,V)!=0 => Ext_A^1(U,V)=0` for
indecomposable modules, which prevents a new arrow from carrying both
contributions. The two Hom--Ext sequences of the relative mesh then give
the needed injections into new middle terms. The boundary Nakayama pairing,
incidence evaluation at `E`, and selected-arrow matching are unnecessary in
this proof. The intrinsic positivity and thinness argument still uses the
tau-category and its poset realization.

The intrinsic argument has a further local description in the
[support-inclusion note](notes/2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md).
Its excess is the sum of the extra radical depths along any saturated
chain of one-dimensional supports. The note classifies the irreducible
inclusions between these objects for arbitrary finite posets and fields,
and replaces the slice-tree proof by a recurrence for arrow and vertex
counts. This is a structural refinement of the existing length argument;
the concrete realization, grading, and two-filtration decomposition remain.

The concrete reconstruction replaces an arbitrary realizing algebra R by
R/ann(I_0), where I_0 is the sum of injective envelopes of its projective
simples. This preserves mod_sp R and makes every projective belong to it.
The tau-projectives then recover a projective generator, so Morita theory
identifies the required restricted Yoneda functor and its essential image.
The incidence argument finishes the subspace realization. Fullness lifts
degree projections to idempotents, proving that an indecomposable occupies
one grade. This retains Iyama IV Theorem 3.4 as an existence input.
The homogeneous grading is now constructed directly as described below.

The zero-end replacement moves the boundary estimate after abstract
realization. Ambient composition additivity already verifies Iyama IV
Theorem 3.4(5), with defects only at the source and sink; no multiplicity
bound is needed for that step. In the reconstructed category, the
injective envelope of the unique projective simple has simple socle and
scalar endomorphisms. Images of nonproportional maps from any indecomposable
projective are pairwise nonisomorphic indecomposables, by injective extension and
projective lifting. Finiteness over the infinite field forces these Hom
spaces to have dimension at most one, giving the unit tau-boundary and
then the zero-end lemma by factor-species restriction. Only afterwards is
the boundary identified as an incidence category. This order avoids
circularity and removes the earlier sincere-support, Euler-form, Coxeter,
and separate Schurian-algebra calculations from this proof.

The direct mesh construction applies to the finite directed strict
factor D once its scalar endomorphism rings are known. Process vertices
in topological order. At a nonboundary vertex X, the already chosen
outgoing irreducibles of tau X form a minimal left almost-split map;
transport its tau-sequence to choose the incoming arrows of X and make
its quadratic mesh relation vanish. Hom exactness then proves full
faithfulness by induction on the target, ruling out additional relations.
This constructs an actual homogeneous mesh model directly on D and
replaces the separate ambient Ringel standardness theorem and homogeneous
quotient argument. Degree projections in the concrete poset realization
still supply purity. The width and two-filtration arguments, and the
global standard-form and universal-cover inputs, remain unchanged.

Finite localization now uses the quotient of C by all objects outside the
chosen finite support K. Its modules form the full exact subcategory of
C-modules supported on K, even when K is not convex. Taking K to contain
the incoming-Hom control package gives the exact finite deletion cost;
taking K to be a projective's support preserves that projective and its
submodule lattice. Thus neither localization requires convex enlargement.
For the final standard-form transfer, the right AR quiver also records
the left beta invariant: it counts noninjective middle summands by duality.
The full translation-quiver isomorphism therefore transports both bounds
separately, allowing direct use of the two-sided biseriality criterion.
The direct Gabriel comparison remains valid but is not used in this route.

For the converse, Claim 1 gives
`sigma(B)=-sum_(alpha(Z)=1)(length(top Z)-1)<=0` whenever `alpha(B)<=2`.
Skowronski--Waschbusch reduce a representation-finite biserial A to such
a B by removing the socles of its nonuniserial projective-injectives, and
rejection preserves sigma. The independently proved general inequality
then gives `0<=sigma(A)=sigma(B)<=0`. This removes explicit string-module
analysis and the Butler--Ringel arrow/one-middle-mesh bijection from the
assembled proof. The upper bound itself is independent of the magnitude
inequality; equality is deduced only afterwards, so the order is noncircular.
The weighted identity now also has a direct proof by applying Hom(-,S),
with S the sum of the simples, to the left almost-split sequences and
summing their dimensions.

The August 28 live-paper repair, fresh whole-paper reading, skeptical
editorial audit, bounded regression, build, vocabulary adjudication, and
finite-example regressions are recorded in
[`notes/2026-08-28-113546-whole-paper-mathematical-repair.md`](notes/2026-08-28-113546-whole-paper-mathematical-repair.md).
At that checkpoint no manuscript gap was known, and no further strict proof
deletion was supported by its audit. The later September 7 formalization audit
found the three paper issues addressed in the September 9 draft above; its
independent review is pending. The Lean formalizations were not modified by
either paper-repair checkpoint.

## Current theory map

The source reduces the conjecture to the combinatorial surplus

```text
chi(Lambda-mod)-n = 2E-A.
```

Claim 1 gives two exact refinements.  If `t(X)` is the composition length of
`top X` and `u(X)` is the composition length of `soc(tau X)`, then

```text
chi(Lambda-mod)-n
  = sum_X (t(X)-1)(alpha(X)-2)
  = sum_X (u(X)-1)(alpha(X)-2),
```

where both sums run over the nonprojective indecomposables.  Thus the problem
is a global compensation statement between one-middle meshes and branching
meshes.  It is not termwise: actual representation-finite algebras have
`alpha(X)=1` with `t(X)=2`, and a top-length superlevel sum can be negative.

Iyama IV supplies an exact characterization of finite Auslander--Reiten
quivers by strict tau-categories and Nakayama-pair eta ladders.  Claim 13
identifies the total multiplicity of a nonprojective `X` in the canonical
ladders starting at nonsimple injectives as

```text
b_1(X)=dim Ext^1_A(X,A/rad A)=length(top(Omega X)).
```

The ladder recurrence telescopes to a third exact surplus formula

```text
chi(A-mod)-rank(A)=sum_X(alpha(X)-2)(b_1(X)-1).
```

In particular every nonprojective is covered.  The long exact Ext sequence
makes `b_1` mesh-subadditive, but this is not yet the required adjoint global
sign: actual terminal cases have negative individual `b_1` superlevels.

Claim 2 packages composition length as the stronger two-sided unit system

```text
K^T d = p,                    K d = i,
```

for the mesh matrix `K` and the projective/injective indicator vectors.  Exact
small synthesis through nine vertices finds no forbidden unit-additive
configuration, but this is bounded diagnostic evidence only.

For a representation-directed algebra, Claim 3 gives a new induction
decomposition under deletion of a primitive idempotent.  If `H_E` is the
support of the simple composition function, `p_E` its number of
tau-projective boundary vertices, `x_E` the number of arrows crossing its
boundary, and `c_E` the number of new irreducible arrows in the quotient, then

```text
S(A)-S(A/AeA)=e(H_E)+(p_E-1+c_E-x_E).
```

Iyama's existence theorem, the faithful-quotient reconstruction, and the
incidence structure of the tau-projective boundary realize the primitive
factor concretely as a poset-space category; see the
[reconstruction proof](notes/2026-09-10-095630-faithful-quotient-and-concrete-realization.md).
This proves `e(H_E)>=0`, with equality exactly when the composition
multiplicity of `E` is one on every object of `H_E`.  Claim 4 injects the
entering and leaving boundary arrows into the two
tau-boundaries and identifies both boundaries through Iyama's Nakayama
bijection.  If `m_E` is the overlap of the resulting subsets of the `p_E-1`
non-source projective boundary vertices, then

```text
x_E<=p_E-1+m_E,                 p_E-1+c_E-x_E>=c_E-m_E.
```

Claim 5 identifies the exact defect more directly.  If `r_E` is the number of
new quotient meshes, then

```text
r_E=x_E-(p_E-1),                 p_E-1+c_E-x_E=c_E-r_E.
```

The correction of mesh matrices is the Schur complement
`K_BH(K_HH)^(-1)K_HB`, whose total sum is `c_E-r_E`.  Claim 4 gives
`r_E<=m_E`; before Claim 9, the exact directed frontier was `c_E>=r_E`.

Claim 6 gives dual rejection-adjoint boundary gradients for the same
correction.  Applying the maximal `B`-quotient and maximal `B`-submodule
functors to source and sink maps proves exact expressions for `c_E-r_E` as
total changes in indecomposable-summand counts along the two hammock
boundaries.  Neither gradient is termwise nonnegative, so the remaining sign
is a global boundary statement.

Claim 8 removes a former ambiguity in this route.  Because `B-mod` is the
rejective subcategory for the idempotent ideal, the adjoint image of an
ambient source or sink resolution is already the minimal relative
resolution.  Thus the new-arrow and new-mesh counts are sourcewise

```text
c_M=lambda(Y),                 r_M=lambda(tau_A^-(M)) in {0,1}.
```

The Schur correction has a bipartite support graph whose positive edges are
new arrows and whose negative edges are new meshes.  A negative component
would have to be a unit alternating tree of defect `-1` whose negative edges
form a perfect matching.

Claim 9 excludes this obstruction and proves the magnitude inequality for
every representation-directed algebra.  The paired boundary evaluations of
a new mesh are complementary.  On the plus side, the unique `E`-containing
ambient middle term `Y` has `Hom(E,Y)=0`; for its maximal `B`-submodule `R`,
the quotient `T=Y/R` has `E` in its socle.  The connecting map
`Hom(E,T)->Ext^1(E,R)` supplies a new arrow into the mesh target whose source
marker remains plus.  The minus side is dual.  The labels make the choices
disjoint, giving `c_E>=r_E`; Claim 3 then proves the inequality by induction
on rank.

Claim 10 completes the equality characterization in the directed class.  If
the surplus of `A` is zero, then for every simple `E` the deletion identity
and Claim 9 force `e(H_E)=0`.  The thin-peak equality criterion says the
function `dim_E` is therefore identically one.  Hence every
indecomposable module is composition-multiplicity-free.
Pogorzały--Skowroński's general multiplicity-free proposition makes `A`
biserial, and representation-finite biserial algebras are special biserial.
Together with the converse proved in the source paper, this resolves the full
conjecture for representation-directed algebras.

Claim 14 resolves a second broad class, including genuinely cyclic examples:
all representation-finite self-injective algebras.  If a connected
nonsemisimple component has stable AR quiver
`ZQ/<zeta tau^(-r)>`, with `d=|Q_0|` and Coxeter number `h_Q`, its stable
part has `rd` vertices and `2r(d-1)` arrows.  The Riedtmann configuration
adds `rank(A)` projective vertices and twice that many arrows.  Hence

```text
S(A)=2(r-rank(A))=2r(h_Q-1-d)/(h_Q-1).
```

This is nonnegative and vanishes exactly for tree class `A`.  The maximum
number of nonprojective middle summands is the maximum valency of `Q`, so
tree class `A` is also exactly the special-biserial case.

Claim 15 combines the two-sided unit system with the full separated graph in
a symmetric signed Gram form.  If

```text
             [ I       K-I   ]
L_big =      [               ],       D=(d,d),       u=(1,1),
             [ K^T-I    I    ]
```

then solid edges are AR arrows, dotted edges are the translation matching,
the `2n` unmatched vertices are the projective/injective boundary, and

```text
L_big D=(i,p),
<u,D>=2n,
q(u)=2 chi(A-mod),
S(A)=-1/2<u,D-u>.
```

Thus the entire conjectural inequality is the mixed signed-Gram-form bound
`<u,D-u><=0`.  Brenner's universal-cover hammocks supply Weyl roots on cuts,
but ordinary weak positivity of a Tits form does not by itself control this
mixed pairing.  In the standard unit-form bigraph normalization, each
incidence represented by an off-diagonal entry of `L_big` is a doubled line;
the matrix identities are unchanged.

Claim 16 gives an unrestricted primitive-deletion reduction.  For a simple
`S`, put `B=A/AeA`, split the indecomposables into `C=ind B` and its
composition-hammock complement `D`, and write `K=H^(-1)` for the inverse Hom
matrix.  If

```text
h=(K_DD)^(-1),       a=(K^T 1)|_D,       b=(K 1)|_D,
```

then `S(A)-S(B)=a^T h b-1`.  Removing the forced projective/injective simple
hammock contribution gives the sharper exact formula

```text
S(A)-S(B)=x^T h y-(m-1),
```

where `m=[P(S):S]=[I(S):S]` and `x,y` are the residual left and right
boundary vectors.  Hence the leading induction target is
`x^T h y>=m-1`.  All 380 primitive deletions in the 75-algebra QPA corpus
and 118 deletions in the tested Bongartz--Gabriel numerical AR families obey
this inequality, but the vectors have mixed signs and the finite evidence is
not a proof.

Claim 17 supplies the categorical content of Claim 16's matrices.  The
subcategory `B-mod` is rejective, and `h` is exactly the Hom matrix of the
factor category `(A-mod)/[B-mod]`.  If `lambda(X)` and `rho(X)` count the
indecomposable summands of the maximal `B`-quotient and maximal `B`-submodule,
then

```text
ell=-h^T x=d-1+rho,             r=-h y=d-1+lambda
```

are nonnegative integral vectors and

```text
x^T h y=ell^T K_DD r.
```

Iyama's factor ladders identify `d_X` with the total multiplicity of
`P(S)` in all radical layers ending at `X`, and dually with the total
`I(S)` multiplicity in the reverse ladder.  Thus `d-1` removes one chosen
root/coroot occurrence, while `m-1=dim rad_Q(P(S),P(S))` is exactly the
nonidentity return count which the Euler pairing must cover.

The distinguished adjoint boundary terms vanish:
`lambda(P(S))=rho(I(S))=0`.  Thus the surplus drop becomes either of the
dual curvature forms

```text
S(A)-S(B)=-ell^T b=-a^T r.
```

Equivalently, writing `u=1-rho` and `v=1-lambda`, Claims 16--17 give the
compact primitive-deletion identity

```text
S(A)-S(B)+1=u^T K_DD v.
```

Thus the current obstruction is an Euler-form sign in an actual finite
factor tau-category, not positivity of an unexplained Schur matrix.  Iyama's
essential rejective ladders are now the precise mechanism to test against
the negative one-extension terms.

Claim 18 opens a complementary convex-geometric route.  A finite
quotient-closed subcategory is right rejective, and its splitting projectives
are exactly its extreme points.  Hence complete right-rejective chains are
precisely Fac-shellings; there is no further matrix-admissibility condition.
For a shelling cover `C>R=C\{X}`, its exact magnitude curvature is

```text
chi(C)-chi(R)
 =(1-1_R^T H_R^(-1)h_RX)(1-h_XR H_R^(-1)1_R).
```

When two objects are simultaneously extreme, the two legal deletion orders
are related by the explicit unipotent two-object exchange of Claim 18.  This
provides the local move needed to seek a globally nonnegative shelling.  All
75 current QPA examples admit such a shelling; the 63 special-biserial cases
have only zero/one curvatures with exactly `rank(A)` ones, while every one of
the twelve `beta=3` controls has one curvature two.  This remains diagnostic
finite evidence.  An exhaustive search in the two former hard examples also
shows that a nonnegative shelling cannot in general be forced to end at the
subcategory of all simples.  Rank labels therefore have to move through the
shelling rather than remain at a fixed semisimple endpoint.

Claim 19 gives the exact categorical meaning of one curvature coordinate.  If
`Y_X->X` is the minimal monic right approximation at a Fac-cover, then
`q_X=1-|Y_X|_oplus`.  Thus `q_X<=0` yields an exact composition-vector
relation inside the remaining category, and only `q_X=1` can lower its
`K_0` span.  Zero curvature does not suffice: exhaustive branching-control
audits contain many rank drops with `(q_X,p_X)=(1,0)`.

The surviving rank-transport target is capacitated rather than linear.  Give
each positive-curvature object `X` exactly `q_Xp_X` slots and join it to its
composition factors.  A matching of all simples proves the inequality.  This
matching exists for the selected nonnegative shellings in all 75 controls and
for an adversarial `D5_quot_1` shelling whose positive composition vectors
have rank four rather than five.  Standard-label matching, automatic positive
spanning, and direct locally nonnegative surplus shellings are false.

Claim 20 supplies a covering route from the general case back to the directed
primitive-deletion theorem.  Replace an arbitrary algebra by its standard
form `Abar`, which has the same AR quiver, surplus, rank, and `beta`.  Its
universal mesh cover is directed.  A finite-index normal subgroup of the free
covering group separates the fixed third Hom-neighbourhood containing every
constructed deletion witness.  Deleting the finitely many lifts successively
expresses

```text
S(Abar)-S(Abar/Abar e Abar)
```

as the average of local primitive-deletion differences in directed
intermediate categories.  Claims 3 and 9 make every summand
nonnegative, so standardizing at each induction step proves the general
inequality.  Equality forces every lifted simple-composition support in the
universal cover to have multiplicity one; Pogorzaly--Skowronski and the
`beta<=2` criterion then give special biseriality.  The Codex audit passes
Claims 3, 8, and 9 and replaces the
draft's explicit radius by a finite Hom-neighbourhood argument.  It also
corrects the scope: primitive-deletion monotonicity is proved for the standard
form, not necessarily for a nonstandard original algebra, and the finite
windows lie in successive directed quotients of the universal cover.

Drozd--Kirichenko rejection preserves both magnitude and rank while removing a
nonsimple projective--injective.  Krause's four-terms theorem then reduces the
inequality to a terminal quotient with no four-middle mesh, where the exact
target is `|E_1|>=ell+|E_3|`.  This does not yet reduce the equality statement:
a rejected four-middle mesh can carry three nonprojective summands and hide a
`beta=3` obstruction.

Claim 7 shows that this terminal quotient need not be directed.  In Iyama IV,
Example XDE(3), both rejection orders give the same cyclic, `beta=3` terminal
quiver with no projective--injectives and surplus two.  Its stable component
has tree class `A4` and AR Euler characteristic six; a transient raw surplus
of eight is reduced by twelve attachment arrows.  Thus the general terminal
problem is a stable-reserve versus attachment-cost inequality, not a hidden
reduction to the directed or special-biserial case.

Claim 11 gives two exact cyclic replacements for the directed hammock
picture.  Primitive deletion of a simple `E` satisfies

```text
S(A)-S(A/AeA)=R_E+c_E-r_E,
R_E=|I_E|-a_E+t_E-1,
```

where `a_E` and `t_E` count the arrows and meshes incident with the projected
composition support `I_E`.  In a cyclic AR quiver, `R_E` need not equal the
excess of the unfolded radical-depth hammock: XDE(3) gives `(e(H),R)=(0,1)`
for one projective.

Independently, split every AR arrow between a left port at its noninjective
source and a right port at its nonprojective target.  If the resulting
internal port graph has `C` components, `b` boundary half-edges, and cycle
rank `h`, then

```text
S(A)=C-b-h.
```

Every finite-path translation orbit of arrows contributes two boundary
half-edges.  The exact terminal inequality is therefore a global sectional
balance `C>=b+h`, not positivity on individual meshes, arrow orbits, or port
components.  All 422 terminal port components in the 75-algebra QPA corpus
are trees and inject into the base AR vertices, but some meet a tau-orbit
twice and must be lifted before applying cut theory.  This is finite
diagnostic evidence only.

Claim 12 gives a complementary exact normalized-charge decomposition over
arrow-translation orbits.  Charges sum to `2E`; on a cyclic arrow orbit they
take the form

```text
2 sum_j z_j/(z_(j-1)+z_(j+1)).
```

This individual cyclic expression can have charge defect below zero for
arbitrary positive lengths, already on five entries.  Negative defects also
occur on actual finite arrow orbits in the QPA corpus (for example `-4/7` and
`-4/15` in terminal `onepoint_bowtie_P1`), although the global surplus remains
nonnegative.  The necessary statement is therefore global: Dynkin reserve in
the periodic part and positive finite-orbit contributions must pay the total
deficit of the remaining transient and attachment orbits.

Claim 22 gives the current cover-free one-socle quotient formula.  For a
one-dimensional two-sided ideal `kw`, let `B=A/(w)`, let `D` be the
indecomposables not annihilated by `w`, let `K_D` be their block of the
inverse Hom matrix, and let `u_X` and `v_X` count the indecomposable summands
of `X_w` and `X/Xw`.  If `sigma_w` is the total Schur correction, then

```text
sigma_w=u^T K_D v,
Delta_w=chi(A-mod)-chi(B-mod)=sigma_w+q-a-b,
q=1^T K_D1,       a=u^T K_D1,       b=1^T K_Dv.
```

Here `sigma_w=c_w+ell_w-r_w`: besides new quotient arrows and new quotient
meshes, one must count ambient meshes with retained endpoints but a deleted
middle summand.  The missing `ell_w` term is already forced by
`k[x]/(x^2)->k`.  The cross blocks prove that `a` and `b` are nonnegative
boundary-arrow-minus-crossing-translation charges.  Exactly

```text
Delta_w=(q-a)+(sigma_w-b).
```

The provisional split through `max dim Xw` is false by the bipartite `E_8`
factor.  The corrected diagnostics satisfy `q>=a` and `sigma_w>=b`; equality
`a=b` is also observed but is not needed.  The live route is to prove the two
displayed inequalities by essential rejection ladders.  On the correction
side the bounded S5 evidence identifies `sigma_w` with `dim H_0+dim H_1` of
a net Schur graph; local and edge-disjoint-path strengthenings are false, so
the desired ladder map must transport charge globally and retain cycles.  See
[`notes/2026-08-22-051652-one-socle-schur-boundary.md`](notes/2026-08-22-051652-one-socle-schur-boundary.md).

Claim 23 makes both signs categorical.  For the faithful factor-hammock
function `d_X=dim Xw`, the full mesh defects are differences of two units:
`K_A^T d=e_P-e_(P/(w))` and its injective dual.  Hence total `d`-mass on
the relative projectives equals total `d`-mass on the incoming ambient
boundary, and dually at the exits.  With `z=d-1`, this gives

```text
q-a=e^+(Q,d)+sum_(C->X)(d_X-1),
e^+(Q,d)=q-1-sum_(R in Proj Q)(d_R-1)
        =sum_X(d_X-1)(indeg_D(X)-2).
```

The correction has the exact Hall form

```text
sigma-b=sum_(X->C)rho_X-sum_(R in Inj Q\{I})rho_R,
```

with an incoming `lambda` dual.  Thus the two open lemmas are generalized
finite-hammock excess and essential-ladder boundary dominance.  The former
holds in 201 tested factors, but positivity at each `d`-superlevel is false
for the central bipartite `E_8` factor; compensation must remain global.
See
[`notes/2026-08-22-070243-one-socle-factor-hammock-excess.md`](notes/2026-08-22-070243-one-socle-factor-hammock-excess.md).

Claim 24 supplies an intrinsic rank-one skeleton for this frontier.  Every
`X in D`, with `d_X=dim Xw`, has source and target frames by `d_X`
rank-one objects whose kernels and cokernels are `B`-modules.  The rank-one
objects form a bounded incidence category with endpoints `P_i,I_j`.  The
five-term frame sequences need not split in the factor: they carry relative
two-extension classes.  Thus the remaining essential-ladder map must retain
those classes and send independent boundary charges into endpoint or cycle
homology; replacing a thick object by unrelated lines would lose the exact
datum used by the four failed path-flow cases.  See
[`notes/2026-08-29-073820-one-socle-rank-one-frames.md`](notes/2026-08-29-073820-one-socle-rank-one-frames.md).

Claim 25 closes the generalized-excess half when the one-socle factor is
thin.  The faithful functor `F=Q(P_i,-)=D Q(-,I_j)` is a sincere
projective--injective factor module with simple top and socle and composition
multiplicity vector `d`; hence `d-1_D` is its reduced Grothendieck class and
has self-Euler value `q-1`.  In the thin case Claim 24 makes the whole factor
a bounded incidence category, whose total Mobius sum is exactly one.  Thus
`e^+=e^-=0` and `q-a=q-b=0`; only boundary Hall dominance remains.  A
five-object `loop_rad2_D4, w=x` factor gives value `-2` on the all-ones vector
for the natural augmented quadratic form, so global weak positivity of that
form cannot prove the thick inequality.  See
[`notes/2026-08-29-082206-thin-factor-and-reduced-pi-class.md`](notes/2026-08-29-082206-thin-factor-and-reduced-pi-class.md).

Claim 26 closes the remaining correction sign for a thin one-socle factor.
Iyama's minimal realization identifies the whole factor with the
distributive lattice `Up(T)`.  The two quotient adjoints have interval
boundaries at the strict upper and lower cuts of each `t in T`, together
with one common exceptional upset `s`; the equality of the exceptional
points follows from the intrinsic transpose identity
`tau_A(P_i/kw)=R(I_j)`.  The resulting signed Schur graph has a negative
matching, the Hasse edges of `T`, two boundary fans, and one star edge.  It
is connected and satisfies

```text
sigma_w=1+beta_1(G_s),           Delta_w=beta_1(G_s)>=0.
```

Thus the one-socle route is now complete in the thin stratum.  Its remaining
gap is entirely thick: prove the generalized factor excess and the coupled
boundary sign while retaining the relative two-extension classes of the
rank-one frames.  See
[`notes/2026-08-29-093546-thin-one-socle-lattice-correction.md`](notes/2026-08-29-093546-thin-one-socle-lattice-correction.md).

Claim 27 imports the part of the recent Auslander-regular structure theory
which survives in the cyclic thick factors.  For the diagonal Auslander
algebra of the factor, `C=F/S_I` is a canonical exceptional 1-perfect brick
with `Phi[C]=[rad F]`.  The revised grade-bijection theorem makes the final
injective/projective endpoint multiplicity one.  Consequently the grade-one
and grade-two injective coresolutions give an exact nonnegative recurrence:

```text
d_(pi(r))=d_r,
sum_r a_jr d_r=d_j+d_(pi(j)).
```

This is verified in all 58 tested thick factors and explains why grade-one
excess is transported globally along the grade permutation.  It does not yet
prove the required sign: the two hard S5 factors have `(E_I,e^-)=(4,1)` and
only compensate after distant grade-two terms.  Peña--Simson prinjective
positivity cannot be applied directly because `z=d-1` is a virtual class with
zero peak coordinate, while the natural augmented form is not weakly positive
on the full orthant.  A load-bearing use would require an actual finite matrix
realization of the distinguished augmented coordinate.  See
[`notes/2026-08-29-122120-auslander-perfect-quotient-and-grade-recurrence.md`](notes/2026-08-29-122120-auslander-perfect-quotient-and-grade-recurrence.md).

Claim 28 identifies the module structure hidden by that recurrence.  If
`L_r=Ext^1(S_r,Gamma)`, then its distinguished simple socle is
`T_(pi(r))` and its strong-grade-two quotient has exact composition vector
`sum_j a_jr T_(pi(j))`.  For the reduced semisimple module `Z` these assemble
to an actual sequence

```text
0 -> R_z -> direct_sum_r L_r^(z_r) -> V_z -> 0,
length(R_z)=E_I.
```

Up to sign, the derived dual class is

```text
[R_z]+[V_z]-[J_z]=Phi z,
```

so the open sign is exactly

```text
q_(Gamma^op)([R_z]+[V_z]-[J_z])>=length(R_z).
```

The canonical perfect brick `C=F/S_I` is pure and `Z` lies in `C^perp`.
This puts the problem on a canonical exceptional perpendicular slice, but it
does not make the displayed class nonnegative: two controls have both `1`
and `-1` among its grade-two coordinates.  Claim 29 also refutes a direct
cycle-product proof.  In the hard 38-vertex S5 factor, the two grade cycles
have `(E,q-contribution)=(1,-1)` and `(3,6)`; only the cross-cycle modules
`V_r` compensate.  The next map must therefore compare `V_z` and `J_z`
globally while retaining Claim 24's relative two-extension classes.  See
[`notes/2026-08-29-132601-grade-dual-filtration-and-cross-cycle-obstruction.md`](notes/2026-08-29-132601-grade-dual-filtration-and-cross-cycle-obstruction.md).

Claim 30 gives a sharper terminal cover-free reduction which bypasses the
one-socle virtual class.  After nonsimple projective--injective rejection, let
`p_X` and `q_X` count the mono arms on the `tau X` and `X` sides of a mesh.
Global mono-arrow counting and the local length equation give

```text
chi(A-mod)-rank(A)
  =E_1-ell-E_3
  =sum_(alpha(X)=3)(q_X-p_X-1).
```

At a three-arm mesh `q_X>=p_X`; equality occurs only when all six component
maps are epi or all six are mono.  These monochromatic meshes are exactly the
negative units in the displayed sum.  Every other negative contribution has
been eliminated, so the open inequality is precisely that the meshes with
`q_X-p_X>=2` compensate the monochromatic meshes.

Opposite arms have the same mono--epi type at a two-arm mesh.  Smoothing them
produces finite paths rather than cycles: Liu's original radical argument
makes left degree strictly decrease on epi strands and right degree strictly
decrease on mono strands.  The kernel is constant along an epi strand and the
cokernel along a mono strand, by the pullback--pushout square of the two-arm
mesh.  This is valid in cyclic terminal components and uses no covering.  The
missing theorem is now a capacity bound for these fixed charges.  Even after
that bound, equality must still be lifted through rejected four-middle
meshes.  See
[`notes/2026-08-29-183918-terminal-mono-epi-degree-strands.md`](notes/2026-08-29-183918-terminal-mono-epi-degree-strands.md).

Claim 31 further separates anchored from exceptional charges.  Krause's
kernel theorem and its dual force every nonsimple epi kernel or mono cokernel
to occur canonically at a one-arm mesh.  If the relevant source or target
mesh has more than one middle term, the charge is simple and the defining
kernel inclusion or cokernel projection factors through a projective or
injective.  For one fixed charge, all such inclusions or projections are
totally ordered by factorization.  See
[`notes/2026-08-29-190009-charge-anchors-and-factor-order.md`](notes/2026-08-29-190009-charge-anchors-and-factor-order.md).

Claim 32 proves the order-adjacency part: opposite fixed-kernel or
fixed-cokernel occurrences at a two-arm mesh are covers in their
factorization order.  The bicartesian mesh square turns a hypothetical
intermediate into a factorization of a sheared irreducible mesh component,
forcing the intermediate to equal an endpoint.  The canonical one-arm
occurrence is also an order extremum by the left/right almost-split property.

Claim 33 adds the exact charge-support dichotomy. Auslander--Reiten--Smalø
Corollary V.5.8 forces every mono cokernel to have `q=0` and every shifted epi
kernel to have `p=alpha`; in the terminal local table these are precisely
one-arm supports or monochromatic all-epi/all-mono two-/three-arm supports.
The latter are exactly the simple projective/injective-factorized exceptions
of Claim 31. At the actual boundary, uniqueness of projective covers and
injective envelopes gives `ell` distinct projective-end labels and `ell`
distinct injective-start labels. Claim 33 made no assertion that the two sets
agree; the two cardinality statements alone do not show that their union has
size `ell`.
See
[`notes/2026-08-29-202748-charge-support-and-boundary-injectivity.md`](notes/2026-08-29-202748-charge-support-and-boundary-injectivity.md).

Claim 34 gives the exact meaning of equality: it is transpose invariance of
the almost-projective modules whose projective cover and first syzygy are
indecomposable. Claim 35 refutes it under the full terminal hypotheses. For
`B=Pi(A4)/soc(Pi(A4))` over `C`, Geiss--Leclerc--Schroer's AR quiver gives 36
indecomposables and no projective--injectives; `B_P` is the set of four
simples, while `B_I` consists of their four nonsimple inverse AR translates.
The sets are disjoint. Claim 36 supplies the correct replacement: each finite
arrow-translation orbit canonically pairs one injective-end label with one
projective-end label, giving bijections from the `ell` boundary orbits to
each colour separately. See
[`notes/2026-08-29-213648-terminal-boundary-transpose-counterexample.md`](notes/2026-08-29-213648-terminal-boundary-transpose-counterexample.md)
and the independent finite-field certificate
[`../../results/magnitude-module-categories/boundary-transpose-obstruction.md`](../../results/magnitude-module-categories/boundary-transpose-obstruction.md).

Unrestricted three-arm extremality is false at the arbitrary-Artin level.
The explicit 24-indecomposable `GF(2)` algebra with quiver `a:1->1`,
`b:1->2`, `c:2->3` and relations `a^3=a^2b=abc=0` has boundary labels of
three-arm degree four and seven nonextremal incidences.  All exceptions in
that exact example are boundary labels.  The finite-field witness is not by
itself a counterexample under the campaign's algebraically closed field
hypothesis.  A subsequent proposed refinement asked for exactly `ell`
boundary labels, capacity two for every other label, and three distinct
nonboundary labels at each three-arm mesh. Claim 35 refutes this uncoloured
formulation: the terminal complex example has `2ell` distinct boundary
labels. The replacement target is a signed
two-colour capacity theorem, using `B_P` for mono-cokernel charges and `B_I`
for normalized epi-kernel charges. Such a theorem could still imply
`3E_3<=2(E_1-ell)`. This was the route proposed before Claim 37. See
[`notes/2026-08-29-193305-two-arm-factor-order-covers.md`](notes/2026-08-29-193305-two-arm-factor-order-covers.md).

Claim 37 refutes the signed theorem under the terminal and algebraically
closed hypotheses.  For the incidence algebra of

```text
e<u1<t,  e<u2<t,  v<t,
```

the projective-boundary label `S_e` has a two-summand almost-split middle
term. Hence `B_P` is not contained in the one-arm labels. Exact uncapped QPA
profiles over seven finite fields give `(E_1,E_2,E_3,ell)=(8,2,3,4)`: the
terminal surplus is one, but `3E_3=9>8=2(E_1-ell)`, and one three-arm mesh
has only two usable signed pairs. Thus boundary normalization, local signed
supply, and the stronger signed inequality are removed from the route. See
[`notes/2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md`](notes/2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md)
and
[`../../results/magnitude-module-categories/boundary-normalization-counterexample.md`](../../results/magnitude-module-categories/boundary-normalization-counterexample.md).

Claim 38 records an exact sufficient Hall target. Construct a bipartite graph
with the one-arm labels on the right and, on the left, one demand for every
finite arrow-translation orbit and every three-arm mesh. A finite orbit uses
the one-arm labels available at either boundary end; a three-arm mesh uses
the normalized one-arm labels of its incoming and translated outgoing arms.
A left-saturating matching gives `ell+E_3<=E_1` directly. Such a matching
exists in Claim 37's example and all 75 earlier terminal diagnostic states,
but Claim 39 refutes its universal endpoint-only hypothesis.

The field-independent Claim 39 witness is the incidence algebra of the
six-point poset with Hasse arrows

```text
0->1, 0->2, 1->3, 1->5, 2->3, 2->4.
```

It is representation-directed and terminal over every field, with
`(E_1,E_2,E_3,ell)=(13,12,4,5)` and surplus four. One of its five finite
arrow orbits has two degree-two endpoint labels, so the endpoint-only graph
has an isolated orbit demand and matching size eight on nine demands. The
active repair expands a non-one-arm endpoint through the mesh supporting that
label and uses the one-arm normalized labels on its incoming and translated
outgoing arms. This restores a matching of size nine in the witness and has
no failures in the 75-state corpus, the two earlier boundary examples, or all
131 positive-definite incidence algebras of connected unlabelled five- and
six-point posets. In that incidence stratum, every exceptional endpoint
resolves fully into one-arm support labels in one step, and every subset
containing a three-arm demand has Hall slack at least one; the earlier corpus
also has no tight mixed subset. The repair proposed at that checkpoint was the one-step
resolution lemma and the strict mixed Hall inequality for this expanded
graph. The strict form would force positive terminal surplus whenever
`E_3>0`. See
[`notes/2026-08-30-073929-exceptional-boundary-hall-obstruction-and-support-expansion.md`](notes/2026-08-30-073929-exceptional-boundary-hall-obstruction-and-support-expansion.md)
and
[`../../results/magnitude-module-categories/exceptional-boundary-hall-obstruction.md`](../../results/magnitude-module-categories/exceptional-boundary-hall-obstruction.md).

Claims 40--41 replace the unproved one-step support normalization by a
classical successor construction. If a simple module has minimal projective
presentation `0->P->Q->S->0` with `P,Q` indecomposable projectives, the
argument inside Martínez-Villa's Proposition 14 embeds the middle of the
almost-split sequence ending at `S` into the indecomposable injective
`D(P*)`; hence `alpha(S)=1`. Consequently every irreducible arrow between
projectives has a one-arm cokernel label, and dually every irreducible arrow
between injectives has a one-arm normalized kernel label. Replace only a
non-one-arm endpoint by these successor labels, or by the one-arm terminal
label `tau^(-1)P` or `I` when there is no successor, leaving the three-arm
neighborhoods unchanged. The standard almost-split sequences at `P` and `I`
show that these replacement sets are nonempty. A left-saturating matching in this
successor-augmented graph still gives `ell+E_3<=E_1`.

This augmentation repairs Claim 39's isolated orbit: its matching rises from
eight to nine. Exact uncapped `GF(2)` diagnostics have no failures in all 131
positive-definite incidence algebras of connected unlabelled five- and
six-point posets or in the counterexamples of Claims 37 and 39; every mixed
incidence subset has strict Hall slack. Each one-sided graph fails in seven
census states, and both fail in one of them, while their two-sided union
succeeds; both colours are essential for that repair. Universal Hall for the
two-sided successor graph remains a sufficient target, with strict slack for subsets containing a
three-arm demand. See
[`notes/2026-08-30-091657-boundary-successor-hall-repair.md`](notes/2026-08-30-091657-boundary-successor-hall-repair.md)
and
[`../../results/magnitude-module-categories/boundary-successor-hall-diagnostics.md`](../../results/magnitude-module-categories/boundary-successor-hall-diagnostics.md).

Claims 42--44 give a cleaner projective-boundary formulation. Decompose each
`rad P` into indecomposables `M_d`. A basis of `top M_d` gives a nonempty
block `B_d` of pairwise distinct Butler--Ringel one-arm modules; the blocks
are disjoint and have total size `|Q_1|`. Use `B_d` as the neighborhood of
the boundary demand `M_d->P`, while retaining Claim 38's six-arm
neighborhoods for the three-arm demands. This removes boundary normalization
entirely and still reduces the terminal theorem to Hall.

More exactly, for a set `T` of three-arm meshes let `N(T)` be its union of
one-arm neighbors and let `b(T)` count the Butler--Ringel blocks contained in
`N(T)`. Universal Hall is equivalent to

```text
|N(T)| >= |T|+b(T),
```

and strict mixed Hall is equivalent to an additional `+1` for nonempty `T`.
Exact uncapped `GF(2)` diagnostics satisfy the strict form in all 131
positive-definite incidence states and the two named boundary reruns. The
same graph also passed separate scratch regressions on the earlier 75-state
corpus and 70 cyclic/monomial three-vertex states.

One stronger shortcut is false. If all `|Q_1|` Butler--Ringel modules are
reserved before the three-arm meshes are matched, two field-independent
six-point incidence algebras have residual matching size three on four
meshes, even though `(E_1,|Q_1|,E_3)=(11,7,4)`. Their residual neighborhoods
are two copies of a three-element set and two copies of a disjoint singleton.
Thus compensation must move between label components; a literal injection of
three-arm meshes into `A_1` minus the full Butler--Ringel set is unavailable.

Claim 45 gives a sharper leading target that no longer needs a Hall graph.
For three-arm type counts, put

```text
M=n_01+n_02+n_03-n_23-n_33,
E=n_03+n_13+n_23-n_00-n_01.
```

Then Claim 30's terminal surplus is exactly `M+E`.  The proposed tau-orbit
lemma says that on every finite tau-orbit, ordered from its injective end to
its projective end, every prefix has nonnegative `M`-balance and every suffix
has nonnegative `E`-balance.  The three-arm meshes should form one consecutive
block, and every nonempty block should have strictly positive combined
surplus.  Summing would prove the terminal inequality and make terminal
equality equivalent to `E_3=0`.

Exact uncapped `GF(2)` diagnostics have no failure in 748 terminal states:
the 131 positive-definite incidence states, the earlier 75-state bound-path
corpus, 70 cyclic/monomial `S5` states, and all 472 orientations of hereditary
`D4,...,D8,E6,E7,E8`.  They contain 4,836 tau-orbits, including 49 cyclic
ones, and 622 maximal three-arm blocks.  No orbit has two separated blocks;
every nonempty block has combined surplus at least one.  For consecutive block
types `(p_i,q_i)`, put `d_i=q_i-p_(i+1)`.  Every `d_i` is nonnegative, and on
every linearly cut block `d_1+...+d_r>=r-1` for all initial words.  The exact
statement is stronger: every contiguous gap word satisfies
`d_a+...+d_b>=b-a`.  A linearly cut block starts with `p_1<=1`, ends with
`q_L>=2`, and has endpoint difference at least two; in the borderline
difference-two case its full gap is at least `L-1`.  Together these statements
imply strict block surplus by the transport telescoping identity.  Liu's
elementary five-arrow length comparison gives the correct adjacent boundary
obstruction, and Brenner's arbitrary-algebra no-hook remark is the candidate
mechanism preventing separated blocks and uncompensated full-persistence
transitions.  One-step type monotonicity is false: boundary-free transitions
`(2,3)->(2,3)` and `(2,3)->(3,3)` occur, so the unresolved lemma must control a
whole branching block.  Bautista's sectional `D4` Coxeter recurrence cannot do
this alone: its projective correction cone admits repeated synthetic `(2,3)`
transitions.  See
[`notes/2026-08-30-123833-tau-orbit-branch-balance.md`](notes/2026-08-30-123833-tau-orbit-branch-balance.md)
and
[`notes/2026-08-30-131919-tau-transport-stress-test.md`](notes/2026-08-30-131919-tau-transport-stress-test.md)
and
[`notes/2026-08-30-135631-interval-transport-and-endpoint-strictness.md`](notes/2026-08-30-135631-interval-transport-and-endpoint-strictness.md)
and
[`notes/2026-08-30-142051-three-mesh-phase-potential.md`](notes/2026-08-30-142051-three-mesh-phase-potential.md)
and
[`../../results/magnitude-module-categories/tau-orbit-branch-balance.md`](../../results/magnitude-module-categories/tau-orbit-branch-balance.md).

Claim 46 gives a valid conditional telescoping criterion using a 0/1 phase
on triples, and Claim 47 verified one fixed 25-state table in the exact
748-state scope.  Claim 49 refutes the universality of that particular table.
For the radical-square-zero algebra of the bidirected three-star, whose
separated quiver is `D4 disjoint union D4`, exact QPA knitting gives one
linear block

```text
types (03,33,00,03),
gaps  (0,3,0).
```

All contiguous interval inequalities hold and the block surplus is two, but
the fixed table assigns phase zero to both overlapping triples and its final
shift condition becomes the false inequality `0>=1`.  The middle gap `3`
has discharged the deficit created by the first zero.  Thus no counterexample
to the interval target or magnitude conjecture occurs; the correction is to
carry the actual running reserve.  Equivalently, a zero gap stores one unit
of deficit and later excess must discharge it before the next zero.  Claim 50
makes this exact: the interval theorem is equivalent to excluding a factor
`0,1,...,1,0`.  See
[`notes/2026-08-30-154339-fixed-phase-obstruction.md`](notes/2026-08-30-154339-fixed-phase-obstruction.md)
and
[`../../results/magnitude-module-categories/rsz-phase-obstruction.md`](../../results/magnitude-module-categories/rsz-phase-obstruction.md).

Claim 51 excludes the simplest length-theoretic repair.  In two hereditary
`D5` orientations the same one-mesh signature
`((0,2),7,5,(3,3,6))` occurs immediately before and immediately after a zero
gap.  A binary phase satisfying `d_i>=1+h_i-h_(i+1)` would have to assign the
signature both zero and one.  Hence no phase determined by `(p,q)`, the two
central composition lengths, and the unordered middle-length multiset works
universally, although both blocks satisfy every interval inequality.  The
reserve must retain global sectional or strand ancestry.  See
[`notes/2026-08-30-162335-length-signature-phase-obstruction.md`](notes/2026-08-30-162335-length-signature-phase-obstruction.md)
and
[`../../results/magnitude-module-categories/length-signature-phase-obstruction.md`](../../results/magnitude-module-categories/length-signature-phase-obstruction.md).

Claim 52 gives a stronger exact global pattern.  Among all 622 blocks in the
748-state scope, exactly six have at least two zero gaps: three gap words are
`(0,3,0)` and three are `(0,2,2,0)`.  Hence no intervening unit gap occurs
between zeros.  This suggests the global irreversibility lemma that, after a
zero-persistence level, one unit-loss level prevents any return to zero in
the same block.  It is computationally supported, not proved.  See
[`notes/2026-08-30-164132-multi-zero-gap-rigidity.md`](notes/2026-08-30-164132-multi-zero-gap-rigidity.md).

Claim 53 introduces a separate global sectional-ancestry object.  Glue the
finite fixed-type strands of Claim 30 at every three-arm mesh, separately for
monic and epic arrows, and retain arrow multiplicities.  If the resulting
incidence multigraphs have component counts `C_m,C_e` and cycle ranks
`h_m,h_e`, while `n_00,n_33` count the two monochromatic three-arm types, then

```text
M=C_m-h_m-ell+n_33,
E=C_e-h_e-ell+n_00,
chi(A-mod)-rank(A)
 =C_m+C_e-h_m-h_e-2ell+n_00+n_33.
```

These are proved Euler identities, not a sign argument.  In Claim 45's exact
748-state scope all 6,347 monic and 6,326 epic components are trees; the
bidirected-three-star obstruction of Claim 49 also has six trees of each
colour.  Universal acyclicity would leave the exact bicoloured boundary target
`C_m+C_e+n_00+n_33>=2ell`, but positivity is not componentwise: the
bidirected-three-star has a negative monic `33` component compensated by
separate `03` components.  Thus cycle exclusion and global boundary capacity
are distinct remaining lemmas.  See
[`notes/2026-08-30-173202-bicoloured-incidence-euler-reduction.md`](notes/2026-08-30-173202-bicoloured-incidence-euler-reduction.md).

The boundary lemma has a sharp two-fold Hall form.  Give each of the `ell`
finite arrow-translation orbits two demands and let it use every mono/epi
component containing one of its arrows, plus the correction token of every
type `00` or `33` mesh met by an arm.  A left-saturating matching proves the
boundary target.  The exact 748-state graph matches all 8,056 demands into
13,024 statewise resources, and Claim 49's example matches 12 demands into 14
resources.  The universal matching remains open; a minimal failure should be
converted, with colours intact, into the same pre-sectional crown sought in
the acyclicity step.  Claim 54 proves the exact graph-theoretic part: an
inclusion-minimal deficient set of labelled demands has deficiency one, no
private resource, and a connected cycle-rank-at-least-two core; deletion of
any left vertex leaves a perfect matching.  Under incidence acyclicity the
unique component paths lift a cycle basis to a coupled family of coloured
crowns.  What remains open is the representation-theoretic orientation of
this bicyclic core, not the Hall-obstruction extraction.  See
[`notes/2026-08-30-185010-minimal-hall-obstruction-coloured-crown.md`](notes/2026-08-30-185010-minimal-hall-obstruction-coloured-crown.md).

Claim 55 gives the exact capacity form inside that core.  For any selected
orbit set `T`, its two canonical endpoint resources are the epic component at
the injective end and the monic component at the projective end.  If
`kappa(T)` counts endpoint collisions beyond the first endpoint in each such
component and `X(T)` consists of every other component and `00/33` token met
by `T`, then Hall is equivalent to `|X(T)|>=kappa(T)`.  Under the conjectural
incidence forests, `kappa(T)` counts the joins in the unique endpoint-spanning
subtrees.  The representation-theoretic frontier is now a distinct-exit
assignment for those joins, not cycle exclusion by itself.

Claim 56 orients every opposite turn intrinsically.  If `U_i,V_j` are the
mono cokernel charges on opposite upper/lower arms of a three-mesh, with
third middle term `B_k`, then `0->B_k->V_j->U_i->0` is nonsplit; dually the
epi kernel charges satisfy `0->L_j->K_i->B_k->0`.  A fixed-charge strand is
constant, so charge length strictly rules out a monochromatic closed walk
whose turns all follow these directions.  Only same-level and same-index
turns remain for the no-exit lemma.  See
[`notes/2026-08-30-185010-opposite-charge-extensions-at-three-meshes.md`](notes/2026-08-30-185010-opposite-charge-extensions-at-three-meshes.md).

Claim 57 uses those extensions to choose a global hook-free splice.  At each
three-arm mesh, a derangement matching saturates every upper monic port into
the lower monic ports and every lower epic port into the upper epic ports,
leaving exactly `q_X-p_X` unmatched ports of each colour.  Splicing Claim
30's fixed-charge strands through these opposite ports produces finite
directed paths: charge length is constant along a strand and strictly drops
at each three-arm splice.  Both colours realize
`E_1=ell+sum_X(q_X-p_X)`.  The remaining inequality is therefore an exact
global compensation statement: match every no-end `00/33` mesh into the
extra unmatched ends beyond the first one at a nonmonochromatic mesh.  Local
same-index hooks can be avoided, but this extra-end injection is still open.
See
[`notes/2026-08-30-185010-opposed-port-path-decomposition.md`](notes/2026-08-30-185010-opposed-port-path-decomposition.md).

Claim 58 replaces the earlier two-fold boundary graph by a smaller Hall
interface.
Pair the two path families at their common one-mesh sources, at the two ends
of each finite arrow-translation orbit, and once at each nonmonochromatic
three-mesh.  The resulting degree-one/two multigraph has exactly
`R=sum_X(q_X-p_X-1)` open components, where the sum is over
nonmonochromatic three-meshes.  Join each `33` or `00` demand to every open
component containing a selected passage.  A left-saturating matching gives
the terminal inequality.  The corrected 749-state `GF(2)` graph has no Hall
failure, but the proposed proof by two open marks per demand and resource
load at most two is false in 18 states for the coordinated ordinary-switch
choice.  The initial diagnostic compared the
wrong port coordinates and admitted same-arm splices; the corrected verifier
uses genuine distinct middle indices.  The live no-hook task is Hall for this
smaller graph, and strict saturation remains an additional equality
obligation.  See
[`notes/2026-08-30-203133-alternating-component-mark-reduction.md`](notes/2026-08-30-203133-alternating-component-mark-reduction.md).
Correction and witnesses:
[`notes/2026-08-30-210914-alternating-mark-verifier-correction.md`](notes/2026-08-30-210914-alternating-mark-verifier-correction.md).

Claim 59 supplies the intrinsic sectional lift and a sharper Hall target.
Assem--Simson--Skowroński's no-multiple-arrows theorem makes almost-split
middle terms squarefree in finite representation type.  Hence every opposed
port passage lifts to a sectional two-step centre path in the original finite
AR quiver, and the selected mono and epi paths are sectional without any
unfolding.  Coordinating the local derangements also makes every ordinary
unmatched three-mesh switch sectional; only the one-mesh and finite-orbit
same-index hook turns remain.  Hall now follows from two exact separation
statements: an open component meets at most one distinct demand of each
colour, and the unique neighbor of every degree-one demand is private.  These
statements reduce a
minimal failure to, and then exclude, a tree whose resource vertices all have
degree two.  Both hold in the corrected 749-state computation: the 355
demands have degree profile `26,155,174`, all 26 degree-one demands are
private, and the only three shared resources form `K_(2,3)` between the
unique `33` and `00` demands in `incidence_6_21`.
The universal separation proof remains open at the source and boundary hook
switches between sectional colour paths.  See
[`notes/2026-08-30-215240-squarefree-sectional-two-colour-hall.md`](notes/2026-08-30-215240-squarefree-sectional-two-colour-hall.md).

A sharper finite profile now separates the sectional and hook obligations.
Every one of the 519 selected `33` passages in the exact corpus lies on a
monic path with no other matched three-mesh passage; 513 of these paths end
at the projective boundary and six at type `(0,2)`.  Dually the 546 `00`
passages split as 540 injective-boundary endpoints and six type `(1,3)`
endpoints.  The resulting token-absorption lemma is open universally.  It
would prove same-colour uniqueness on individual paths.  Brenner propagation
and no-sectional-bypass arguments can act along those sectional paths, but
Liu pre-sectionality cannot cross the squarefree same-index turn at a
one-middle mesh; the turn is the one-term mesh-zero relation.  Thus joining
distinct marked paths across source and finite-orbit hooks remains a separate
open step.  See
[`notes/2026-08-30-232152-monochromatic-path-extremality-and-hook-barrier.md`](notes/2026-08-30-232152-monochromatic-path-extremality-and-hook-barrier.md).

Claim 60 localizes the individual-path problem to monochromatic
anchor incidence.  Claim 56 makes every lower cokernel charge at type `33`
nonsimple, so Claim 31 gives its canonical one-mesh anchor; dually every
upper kernel charge at type `00` has such an anchor.  If the marked
occurrence lies in the anchor's component of two-middle fixed-charge
smoothings, its monochromatic mesh is the first three-mesh on that colour
path, proving individual-path same-colour uniqueness.  The exact 749-state
diagnostic verifies this for all 519 mono and 546 epi marked occurrences.
Global fixed-charge connectedness is refuted in the same scope: charge labels
can split into three components.  The universal anchor-incidence lemma and
the later same-index hook stitching remain open.  See
[`notes/2026-08-31-001631-monochromatic-anchor-incidence-target.md`](notes/2026-08-31-001631-monochromatic-anchor-incidence-target.md).

Claim 61 supplies the outgoing-side, matching-independent version of the same
individual-path problem.  A non-anchor fixed-cokernel monic component is a
squarefree strip of bicartesian two-middle meshes from an upper three-mesh
port to the projective boundary or a lower three-mesh port.  If every finite
endpoint has `p=0`, a path leaving type `33` cannot continue through another
monic passage; dually it is enough that every finite non-anchor epic endpoint
has `q=3`.  These no-second-fork statements are open universally.  The exact
749-state census has no failure: all ten finite monic endpoints have `p=0`
and all ten finite epic endpoints have `q=3`.  The critical profiles are
`513+6` for type `33` (boundary and lower `(0,2)`) and `540+6` for type `00`
(boundary and upper `(1,3)`).  Brenner's unconditional fork propagation
operates along the strip, but the missing step is still to construct a genuine
sectional bypass from two endpoint forks without assuming ABPRS condition
`(A)`.  See
[`notes/2026-08-31-005559-fixed-charge-no-second-fork-target.md`](notes/2026-08-31-005559-fixed-charge-no-second-fork-target.md).

The translated-strip shortcut does not close this target.  Brenner's exact
1998 switch theorem says that when an irreducible epi translates to a mono,
the old kernel and new cokernel have matched simple top/socle and exactly one
is simple, with the dual statement for a monic-to-epic switch.  It does not
force a polarity.  In the exact 749-state diagnostic arbitrary fixed-charge
components can mix translated phases.  Critical type-`33` monic and type-`00`
epic source components are phase-homogeneous there, but both phases occur
even at the six finite endpoints of each colour and simplicity does not select
one.  Ringel--Schmidmeier's submodule-category translation formula and
Brenner's later kernel theorem supply no additional endpoint incompatibility.
Thus translation phase is retired as a standalone route: no-second-fork still
requires an intrinsic endpoint-factorization, sectional-bypass, or
finite-degree argument, or a pivot to the minimal alternating Hall core.
See
[`notes/2026-08-31-015617-translated-strip-switch-obstruction.md`](notes/2026-08-31-015617-translated-strip-switch-obstruction.md).

Claims 62--63 now remove the apparent local exception.  Exactness forbids an
upper monomorphism and a lower epimorphism at distinct summand indices, so an
actual type `(1,2)` mesh has complementary upper-monic and lower-monic index
sets; the aligned exception in the abstract matching problem is unrealizable.
Thus any specified monic or epic port at a nonmonochromatic mesh can be left
unmatched.  At positive reserve `q-p>=2`, one prescribed port of each colour
can simultaneously be kept extra while a further distinct-index pair remains
for the ordinary stitch.  Every such ordinary stitch carries a canonical
nonsplit exact bridge from its upper epic kernel through the third middle
summand to its lower monic cokernel.  The bridge maps factor through the
almost-split endpoints and are not irreducible.  The remaining deficient-tree
target is therefore global: reserve-zero ordinary bridges and same-index
source/boundary hooks, together with competing requests for the same local
capacity.  See
[`notes/2026-08-31-020658-prescribed-port-absorption.md`](notes/2026-08-31-020658-prescribed-port-absorption.md)
and
[`notes/2026-08-31-022835-cross-polarity-exclusion-and-simultaneous-absorption.md`](notes/2026-08-31-022835-cross-polarity-exclusion-and-simultaneous-absorption.md).

Claims 64--65 complete the local exact-network package and identify its hard
edge.  The three middle summands at every three-mesh can be partitioned by
complementary index into same-colour passage tokens, one ordinary bridge
token, and exactly `q-p-1` reserve tokens.  Summing all local short exact
sequences gives Claim 64's global `K_0` state sum.  Ordinary bridges induce
nonzero stable maps between normalized labels, while one-mesh source labels
coincide.  No such orientation exists at the finite-orbit boundary: the
six-point incidence algebra in Claim 65 has two paired boundary labels in
opposite orders with Hom zero both ways, while a hereditary `D5` example has
paired labels orthogonal in every Ext degree.  Sourcewise boundary/ordinary
complementarity is also false in exact incidence examples.  Hence the
remaining Hall target must retain the complete boundary orbit intervals and
use them in a pre-sectional/no-hook argument; neither a local endpoint
relation nor sourcewise cancellation can replace them.  See
[`notes/2026-08-31-024804-middle-summand-state-sum-and-boundary-hom-obstruction.md`](notes/2026-08-31-024804-middle-summand-state-sum-and-boundary-hom-obstruction.md).

Claim 48 settles the adjacent part of this target without a boundary-free
qualification.  Liu's five-arrow lemma, combined with the multiplicity-aware
length-one form of Brenner's no-hook propagation, forbids a continuing arm
from being monic at the upper left and epic at the translated lower right.
For adjacent types `(p,q),(p',q')`, the exact remaining count is

```text
q-p'=a+b-c,
```

where `a` counts continuing epic-to-monic gains, `b` counts monic lower
right projective-boundary arms, and `c` counts monic upper left
injective-boundary arms.  One has `c<=1`, and the case `c=1` cannot make the
gap negative because the paired projective middle term contradicts the only
possible lower type `(0,0)`.  At gap zero, all three correction counts vanish.
A second fork-propagation argument then excludes projective and injective
middle occurrences altogether, so every arm continues with persistent
mono/epi orientation.  The current frontier is a whole-block no-hook proof
that each zero's stored deficit is discharged before the next zero, followed
by the endpoint alternatives.  See
[`notes/2026-08-30-144721-boundary-safe-adjacent-transport.md`](notes/2026-08-30-144721-boundary-safe-adjacent-transport.md).

The strict Butler--Ringel boundary-block inequality remains a valid fallback.
Claims 31--32 order fixed mono and epi charges and make two-arm smoothings
cover relations; its missing step is still the conversion of a minimal
deficient set into an oriented alternating crown retaining colour,
factor-order direction, projective blocks, and translated opposite arms. See
[`notes/2026-08-30-105636-butler-ringel-boundary-block-hall.md`](notes/2026-08-30-105636-butler-ringel-boundary-block-hall.md).

The recent Auslander-regular literature adds real structure but not the
missing sign.  In particular, arXiv:2608.03856v2 supplies the endpoint
multiplicity-one argument used in Claim 27, while the grade/Coxeter and Bruhat
results in arXiv:2508.19079v1 and arXiv:2501.09447v2 organize the recurrence
of Claims 27--28.  Claim 66 gives the exact full-Auslander formulation: for
the sum `S` of all simples of the classical Auslander algebra, Conjecture A is

```text
dim Ext^1(S,S) <= 2 dim Ext^2(S,S).
```

This is still the total arrow--mesh inequality.  It is not a consequence of
Auslander-regularity or diagonality: the survey's four-vertex commutative
diamond is right diagonal Auslander-regular and has Ext dimensions `(4,1)`.
Thus the AR/grade permutation, endpoint multiplicity one, perfect simples,
and Coxeter--Bruhat triangularity cannot supply the sign without using the
additional classical-Auslander condition `domdim>=2`.  The AR/grade
bijection also does not control whether a first syzygy inclusion has
indecomposable image or is irreducible; Claims 35 and 37 show respectively
that terminal transpose invariance and boundary normalization are false.
None of these source-checked results supplies the mixed two-sided Hall
inequality, bounds the monochromatic meshes, or makes Claim 28's virtual
Euler class nonnegative.  See
[`notes/2026-08-31-031117-auslander-ext-reformulation-and-regular-counterexample.md`](notes/2026-08-31-031117-auslander-ext-reformulation-and-regular-counterexample.md).

Claim 67 supplies the first successful nonlocal replacement for the failed
adjacent-mesh injection.  Every arrow occurrence is allowed to use the two
copies of every mesh along its complete arrow-translation orbit.  For an
orbit family `T`, the exact Hall slack is

```text
sum_(X met by T)(2-r_X(T)-p_X(T)+q_X(T)).
```

All partial-mesh terms are nonnegative; only a fully selected type `00` or
`33` mesh contributes `-1`.  Thus the universal terminal target is now the
exclusion of a connected negative-curvature family of complete arrow orbits,
with the zero-curvature partial boundary patterns as the precise no-exit
surface.  In the established exact 748-state `GF(2)` corpus, the expanded
graphs match all 60,446 arrows using two slots at each of 32,708 meshes and
4,051 arrow orbits; the adjacent-only doubled graph fails in 339 states.
The stronger forced maximum-closure test is strictly positive around all
4,323 three-arm meshes.  Universally, that strict statement would prove both
Hall and terminal strictness when `E_3>0`.  This is finite evidence, not the
universal exclusion.  Of the worst forced closures, 182 are proper; all 719
of their partial boundary occurrences are mixed two-mesh hooks with one
selected upper-monic/lower-epic arm, and none is a partial three-mesh.  This
identifies a sharply localized candidate boundary lemma but does not prove
it.  See
[`notes/2026-08-31-033643-arrow-orbit-mesh-hall-reduction.md`](notes/2026-08-31-033643-arrow-orbit-mesh-hall-reduction.md).

Claim 68 turns the observed mixed-hook boundary into an exact conditional
reduction.  Collapsing arrow orbits through every three-mesh and nonmixed
two-mesh gives hook-cut branching blocks.  For a union `U` of blocks,

```text
curvature(U)=sum_(C in U)w(C)+2e_in(U),
```

where inward mixed hooks are counted with mesh multiplicity.  Hence the
terminal proof has two sharply separated obligations: reduce a minimal
nonpositive family to a block union, and prove positive weight for one block
containing a three-mesh.  The exact corpus has 622 such blocks and all are
positive; 66 directed block-pairs carry 200 mixed-hook occurrences.  Their
aggregate profiles and actual mesh partitions agree with the older 622
tau-blocks in every exact state.  The universal identification is still the
no-second-fork problem: one must exclude a nonmixed two-mesh strip joining
separated three-mesh runs.  See
[`notes/2026-08-31-042827-hook-cut-branching-block-reduction.md`](notes/2026-08-31-042827-hook-cut-branching-block-reduction.md).

Claim 69 supplies an intrinsic degree rank without proving no-second-fork.
Right degree strictly rises along every distinct-index continuation of a
monic fixed-cokernel strip, and left degree rises dually for epic fixed-kernel
strips.  The only unranked aligned exceptions have types `(1,3)` and `(0,2)`;
both contribute the positive block weight `q-p-1=1`.  The next block target
is therefore to contract ranked continuations and charge every residual
monochromatic defect to one of these positive units or to a true AR-boundary
exit.  A bare tree-Euler proof cannot do this: the exact 622 block-incidence
multigraphs all have first Betti number between 2 and 29 while retaining
positive weight.  This is the degree-ranked exceptional-core frontier; the
sectional Coxeter recurrence remains the fallback.  See
[`notes/2026-08-31-050956-degree-ranked-continuations-and-block-topology.md`](notes/2026-08-31-050956-degree-ranked-continuations-and-block-topology.md).

Claim 70 refutes raw mixed-hook DAG induction.  Exactly two states in the
748-state corpus have a directed block cycle; each pairs a weight-two
branching block with a branching-empty carrier consisting of one type `00`
and one type `22` two-mesh.  Suppressing branching-empty internal carriers
leaves no directed edge between distinct branching blocks anywhere in the
corpus, and the two cycles become self-returns to their original positive
blocks.  The revised local target is carrier isolation plus an aligned
`(0,2)`/`(1,3)` reserve on every self-return, not raw acyclicity.  Serial
monochromatic defects inside one isolated block remain open.  See
[`notes/2026-08-31-054611-mixed-hook-carriers-and-raw-cycle-obstruction.md`](notes/2026-08-31-054611-mixed-hook-carriers-and-raw-cycle-obstruction.md).

The schema-4 refinement shows that empty carriers are not generally paths:
the 92 carriers incident with mixed hooks realize 20 topology profiles, with
incidence first Betti number up to three and several parallel entrances and
exits.  Exactly four have both an entrance and an exit.  Two are the known
positive self-returns, one runs only between empty blocks, and one leaves a
weight-six branching block but terminates in empty material.  Thus the zero
reduced edge count remains a striking finite diagnostic, but a universal
proof would have to retain full arrow-orbit polarity histories.  Carrier
isolation is now secondary to the degree-ranked exceptional-core inequality.
See
[`notes/2026-08-31-060853-empty-carrier-topology-and-strategic-pivot.md`](notes/2026-08-31-060853-empty-carrier-topology-and-strategic-pivot.md).

Claim 71 gives an exact boundary-leaf formula which cancels all internal
two-mesh topology.  For a union `U` of hook-cut blocks,

```text
curvature(U)=u(U)+b(U)-f(U)-t(U),
```

where the terms count one-meshes, crossing mixed two-meshes, finite arrow
orbits, and three-meshes.  For one block,

```text
w=u+h_out-f-t-h_in.
```

Consequently strict block-union curvature is precisely
`u+b>=f+t+1`, and block positivity is the oriented version.  The schema-5
verifier checks the identity in all 622 exact blocks; 588 are hook-free, 34
have a crossing hook, and only the two Claim 70 self-returns have an incoming
hook.  The inequality and block reduction remain open.  See
[`notes/2026-08-31-062958-block-union-boundary-leaf-identity.md`](notes/2026-08-31-062958-block-union-boundary-leaf-identity.md).

A QPA corpus of 75 concrete representation-finite bound path algebras has no
negative surplus and no equality case with `beta>2`.  Its exact distribution
is 63 special-biserial cases of surplus zero, six `beta=3` cases of surplus
one, and six `beta=3` cases of surplus two.  This is diagnostic finite
evidence, not a resolution or a claimed exhaustive boundary.

## Durable claims

See [`CLAIMS.md`](CLAIMS.md).

## Previous non-covering campaign (superseded 2026-08-22)

- Prove the theorem directly, without Claim 20 or any replacement by a
  covering argument.  The leading route is Claims 16--19: unrestricted
  primitive deletion as an Euler pairing in the rejective factor category,
  together with quotient-closed/Fac-shelling rank transport.  It is enough
  either to find one surplus-monotone primitive deletion at every
  nonsemisimple stage and control equality, or to construct a complete
  shelling whose curvature capacities cover all simple labels.
- Prove a convex-shelling transport theorem from Claims 18--19.  Use adjacent
  extreme-point exchanges to construct a nonnegative shelling for which
  every simple set `T` satisfies the composition-factor Hall inequality
  `sum_(supp(X) meets T) q_Xp_X>=|T|`.  This yields the inequality directly;
  the remaining equality step must force an extra capacity unit when
  `beta>2`.  Do not replace this by positive-vector spanning or matching only
  the standard-label supports: both stronger shortcuts are false.
- Use Claim 17's nonnegative adjoint-boundary vectors in Iyama's essential
  left/right factor ladders to match the nonidentity `P(S)` return layers
  and prove `ell^T K_DD r>=m-1`, equivalently
  `ell^T b<=0`.  It is enough for induction to find one such primitive
  deletion in every nonsemisimple algebra; proving it for every simple is the
  stronger pattern seen in all current diagnostics.
- For thick one-socle quotients, prove Claim 23's generalized hammock
  inequality `e^+(Q,d)>=0` (or its dual) and transport each relative
  exit/entry through an essential rejective ladder to a boundary arrow with
  at least the same `rho`/`lambda` multiplicity.  This proves `q>=a` and
  `sigma>=b`, hence quotient monotonicity.  Do not split by `max d` or by
  individual `d`-superlevels: both strengthenings are refuted.
- Extend Claim 14's stable-reserve/projective-configuration count from the
  self-injective case to terminal cyclic components with transient vertices.
- (Claude, 2026-08-22) Two new cover-free reduction targets, both
  `numerical` so far: recollement superadditivity
  `chi(A)>=chi(A/AeA)+chi(eAe)` (640/640 idempotents of the 48 census
  algebras) and quotient monotonicity `S(A)>=S(A/I)`, whose one-dimensional
  form `S(A)>=S(A/(w))` for `w` in the two-sided socle gives the inequality
  of Conjecture A by a chain of `dim rad A` steps with no rank drop
  (`chi(A)-chi(A/(w))=a^T h b` on `D_w={X: Xw!=0}`, `h` the factor-category
  Hom matrix, Claim 16 for arbitrary quotients).  See
  `notes/2026-08-22-014100-recollement-and-quotient-monotonicity.md`.
  Update 02:12: M1 verified on all 134 one-dimensional ideals and 99 Loewy
  truncations of the census; exact closed forms
  `chi(A)-chi(A/I)=sum_X(rho(RX)-1)(outdeg X-2+[X inj])` (and the dual and
  the bilinear form) are proved for every quotient algebra; termwise
  positivity fails; supermodularity over socle pairs holds 157/157.  M1 is
  now the single open inequality for a cover-free proof (note §§4--6).
  Update 02:28: S5 stratum (62 new algebras) confirms M1 (217/217) and
  supermodularity (272/272).  Obstruction: no termwise-nonnegative
  Fac-shelling exists in 18/63 records (note §9), so Claims 18--19 style
  one-module telescoping cannot prove M1 by signs alone.
  The self-injective formula shows exactly what survives when every
  nonprojective vertex lies in the stable Riedtmann quotient; the remaining
  issue is to bound the cost of transient attachments.
- Prove the global top/socle compensation inequality by interpreting the two
  weights together with Claim 13's first-Betti coverage as forward and
  backward multiplicities of Iyama Nakayama ladders.  The exact terminal
  target is that excess first-Betti coverage at three-middle meshes dominates
  excess coverage at one-middle meshes.
- Prove the equivalent terminal port-section bound `C>=b+h`.  Lift port
  components to remove self-intersections, then use their two-sided port
  saturation and the absence of nonsimple projective--injectives to control
  cycles and boundary.  Ordinary finite-section theory is insufficient, and
  a local bound per component is false.
- Isolate a branching invariant of a finite admissible tau-category whose
  value is `2E-A`, and show that it vanishes exactly when every mesh has at
  most two nonprojective middle terms.
- (Claude, 2026-08-22) Section-drop route.  In Iyama's completely graded
  tau-category `G^(A-mod)` (tau-categories I, 5.2, from the Igusa--Todorov
  radical layers theorem), with degree cover `L` on objects `(X,d)`, delete
  the lifts `(P(E),k)`, `k<0`, and let `S={(X,d_max X): X in H_E}` be the
  hammock of `(P(E),0)` in the remaining subcategory `C`.  The
  Schur-complement drop `a^T h b - 1` of `S` in `C` equals
  `S(A)-S(A/AeA)` in all 156 census pairs (top and bottom sections; exact
  arithmetic; includes Iyama XDE(3)).  Remaining: rejectivity/locality of
  lift deletion in `L` (Iyama II 6.1/6.3), a tau-categorical form of
  Claim 9 (`c>=r`) for the section hammock, the identity itself (window
  telescoping), and a cover-free equality step from thin `H(E)`.  Route
  note: [`notes/2026-08-22-013000-graded-tau-category-route.md`](notes/2026-08-22-013000-graded-tau-category-route.md);
  cover-free exact counts and the refuted termwise split:
  [`notes/2026-08-22-005012-cover-free-deletion-framework.md`](notes/2026-08-22-005012-cover-free-deletion-framework.md).
- If the ladder axioms permit negative branching, turn the smallest valid
  Iyama/Igusa--Todorov configuration into an actual bound path algebra and a
  certified counterexample.  Raw reduced words or translation quivers which
  fail the eta or numerical-realizability axioms are not candidates.

## Corrections and durable obstructions

- Reducedness and interval alternation of an Auslander--Reiten word do not by
  themselves characterize a realizable finite Auslander--Reiten quiver.
  Iyama's Nakayama boundary condition, or the exact Igusa--Todorov numerical
  axioms in the appropriate setting, is load-bearing.
- Neither local mesh positivity nor positivity separately on every
  top-length superlevel is true.  Any proof that silently replaces the global
  weighted identity by either assertion is invalid.
- (2026-08-22) The closed-star term `R_E=N_E-a_E+t_E-1` of Claim 11 is not
  nonnegative in general: `R_E=-1` for the `rad^2=0` algebras
  `x:1->1, a:1->2, b:2->1` at `E=S_2` and `1->2->3->1` plus `2->1` at
  `E=S_3` (both special biserial, `Delta=0`, `c_E-r_E=1`).  The radical-layer
  hammock excess `e(H(E))` also fails as a first term (`Delta<e(H(E))` for
  loop_x3_arm_dx2, `E=1`).  Any split of `S(A)-S(B)` into "support excess
  plus boundary" must use the section drop, not these.
- A stable Riedtmann quotient describes only the stable part in general and
  does not by itself control the projective boundary needed by this
  conjecture.
- Finite sectional subgraphs of a finite AR quiver need not be Dynkin:
  Bautista--Brenner construct Euclidean realizations.  Their theorem only
  forces a non-Dynkin section to meet projective and injective boundaries, so
  `h=0` cannot be inferred from finite-section theory alone.
- The normalized charge of an individual cyclic arrow orbit need not dominate
  its arrow count for arbitrary positive length data.  Claim 12's exact
  decomposition therefore requires a global stable/attachment estimate.
- A terminal quotient with no nonsimple projective--injectives need not be
  directed or special biserial.  Iyama XDE(3) remains cyclic with `beta=3`.
- Matching each arrow to one of its two adjacent mesh slots is false even in
  the exact Iyama example; the necessary compensation is nonlocal.
- The projected composition support of a simple need not be isomorphic to
  its radical-depth hammock in a cyclic AR quiver.  In particular,
  `R_E=e(H(E))` is false outside the directed/simple-cover setting.
- Projective--injective rejection preserves the numerical surplus but need not
  visibly preserve `beta`; equality cannot be lifted from the terminal quotient
  without an additional local argument.
- A complete right-rejective chain is just a maximal chain in the
  quotient-closure convex geometry, equivalently a Fac-shelling by splitting
  projectives.  Do not impose the former greedy `UL` sign test as an
  additional legality condition.
- Keeping the entire simple subcategory as the endpoint of a nonnegative
  shelling is false in the exact `onepoint_D4_S1` and
  `reject_insert_three_arm` diagnostics.  A successful rank proof must
  transport simple labels through a full shelling rather than reserve all
  simples until the end.
- Zero Fac-cover curvature does not imply preservation of the span of
  composition vectors.  The failure mechanism is exactly `q_X=1,p_X=0`;
  only `q_X<=0` has the short-exact-sequence rank guard of Claim 19.
- Positive-curvature composition vectors need not span `K_0(A)` for every
  nonnegative shelling, and standard-label support need not admit a capacity
  matching.  The robust diagnostic is instead matching through ordinary
  composition-factor support.
- Fac-shelling the left or right surplus pairing directly with nonnegative
  local increments is false in both hard branching controls.
- The one-socle Schur correction does not satisfy
  `sigma_w>=max_X dim Xw`: for the bipartite `E_8` arrow `3->4`, one has
  `sigma_w=3` and maximum width five.  Claim 22's exact compensation identity
  survives; only this proposed sign split is refuted.
- `lem:crossing-meshes` of the manuscript overstates its own proof: "Each such
  mesh contains exactly one crossing arrow" is false, while "exactly one arrow
  out of the `B`-endpoint is crossing" is what the proof gives and what the
  count needs. Counterexample `k(1->2->3->4)` with `e=e_2`, mesh
  `(0,0,1,1) => (0,1,1,0)`, verified on QPA for all four primitive idempotents.
  The identity `r = z-(p-1)` is unaffected; the bijection sends a crossing arrow
  to the mesh at its `B`-endpoint.  An independent audit gives a direct interval
  proof, reruns the QPA certificate, supplies B1, and records both failed B2
  property-list repairs:
  [`notes/2026-08-27-224753-independent-cycle11-mathematical-audit.md`](notes/2026-08-27-224753-independent-cycle11-mathematical-audit.md).
  The replacement constructed-witness lemma and its regression against local
  deletion and covering uniformity are
  [`notes/2026-08-28-095203-constructed-finite-deletion-control.md`](notes/2026-08-28-095203-constructed-finite-deletion-control.md).
- A repair pass needs independent regression as much as a draft does. Four
  round-2 findings in cycle 11 were defects introduced by the round-1 repairs:
  a stale property count, a letter collision created by a rename, a circular
  justification under a new display, and a definite article orphaned by
  compressing the introduction.
- Delta regression over micro-windows stops paying after two rounds. Rounds 3
  and 4 of cycle 11 contradicted each other on the same sentence, and one
  round-3 "repair" was a regression that round 4 caught. Narrow the scope and
  ask for a plain readability judgment instead of a flag list.
