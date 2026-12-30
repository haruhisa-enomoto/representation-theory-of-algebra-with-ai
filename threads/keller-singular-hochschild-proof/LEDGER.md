# Thread: proof of Keller's singular-Hochschild conjecture

Status: strong split-basic theorem proved/agent; singular operation compatibilities audited
Active mode: owner-directed operation audit and manuscript repair complete; Lean handoff prepared
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: [CAMPAIGN.md](CAMPAIGN.md)

## Current paper attribution — 1 October 2026

Xi–Zhang, [arXiv:2609.35363v1](https://arxiv.org/abs/2609.35363v1),
states the strong canonical-map form for every split finite-dimensional
algebra over any field, including the split-basic campaign scope and
split-nonbasic algebras. See the [statement and scope match](notes/2026-10-01-224835-xi-zhang-paper-attribution.md).
This is a paper attribution update without a proof audit; existing evidence
statuses, review verdicts and formalization obligations are unchanged.
The earlier no-collision search predates this preprint.

## Owner direction and exact target

On 2026-09-16 the owner authorized verification of the formalization-reported
operation issues, a mathematical audit and any necessary repairs in this
thread, followed by manuscript repair and a handoff to the Lean worker.
The owner expressly waived subagent exposition reviews for that revision.

On 2026-09-05, after alignment on the surviving results and audit gaps, the
owner resumed the strong-form proof campaign for split basic finite-dimensional
algebras over arbitrary fields, with arbitrary radical multiplication and
sinks included. The [campaign mandate](CAMPAIGN.md) requires the induced map
on cohomology to be Keller's specified

```text
Phi_A: HH_sg^*(A,A) -> HH^*(S_dg(A),S_dg(A)).
```

The strong proof campaign authorized mathematical research, verification,
and canonical recording; its independent mathematical audit condition is met.
After reading the corrected proof report and approving the integration plan,
the owner separately authorized manuscript revision: "Then revise the paper.
No need for further subagent review for now." That integration is complete.
Split-nonbasic extension, nonsplit descent, and broader noetherian scope remain
outside the mandate.

This thread owns the Keller attack within the historical
[`homological-conjecture-proof-campaign`](../homological-conjecture-proof-campaign/LEDGER.md).
The original broader target allowed every separable semisimple quotient;
that broader target is still open here. Earlier owner mandates and the
2026-08-31 pause are preserved in Git and the cited notes.

## Current mathematical state

The [September 16 operation audit](notes/2026-09-16-091037-singular-operation-compatibility-audit.md) proves the two compatibility
families left open by the Lean development: arbitrary cup--brace
distributivity and the unary differential--brace identity. The cup proof uses
conjugation by ordered insertion operators. The differential proof reduces to
the square-zero multiplication, separates the two distinguished-coefficient
parts, and telescopes an adjacent-slot difference before applying the
normalized multiplication perturbation. This is additional `proved/agent`
evidence; no new Lean, independent-review, or owner-check status is asserted.
The audit also proves total representative-independence of the normalized
differential. Its individual quotient-product faces need not descend.
The current operation formulas and theorem scope survive. The
completed manuscript revision
also supplies the full-idempotent reduction needed for matrix blocks in a
split semisimple base; the old vertex-string decomposition directly applies
only to bases of the form `k^t`. The live TeX and PDF are rebuilt, and the
Lean handoff
is prepared. The frozen source and Lean package are unchanged.

The [relative-operation repair and proof audit](notes/2026-09-07-214426-relative-operations-repair-and-proof-audit.md) supplies
ordered cup and brace formulas over split semisimple bases and corrects the
suspended cup sign in primitive twisting. The live TeX and PDF are repaired.
The relative-to-absolute comparison uses the existing triangular zigzag:
the stagewise inclusion proposed in the formalization status report fails
stabilization already for `Lambda=E=k x k` and must not be used. This repair
is `proved/agent`; it is neither an owner check nor a new independent audit
of every part of the global proof. The frozen source and Lean files are
unchanged, and complete Lean statement fidelity remains uncertified.

The strong canonical-map form at the full split-basic scope is `proved/agent`
(claim 6), on the evidence of the
[dual-cobar candidate](notes/2026-09-05-143554-dual-cobar-kernel-strong-candidate.md)
together with its [independent audit and finite-stage sign correction](notes/2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md).
The audit accepts the conclusion after correcting the raw adjunction by
`(-1)^p` at form stage `p`. This factor occurs in both arrows of the singular
roof and cancels, leaving the candidate's final map unchanged. The
dg-natural one-sided-dual kernel, opposite transport, and canonical sink
square pass. The weaker existence-only catalog entry is subsumed. The
[opposite-target and sink repair](notes/2026-09-01-095549-opposite-target-and-sink-repair.md)
and its [fresh proof audit](notes/2026-09-01-102540-fresh-audit-of-opposite-target-and-sink-repair.md)
control the existence comparison used by the corrected strong proof. An
abstract `B_infinity` isomorphism alone does not identify its cohomology map
with `Phi_A`.

The raw comparison with `K^e(DX)` remains false already for a
radical-square-zero algebra with two loops and a projective bimodule. The
corrected proof uses its one-sided derived dual. This diagnostic is not a
counterexample to Keller's conjecture.

The complementary established scope is the strong theorem for
algebras with split semisimple quotient and radical square zero, including
the Morita-nonbasic case (claim 1). Claims 2--5 retain the primitive twisting,
square-zero action, no-sink existence comparison, and split normalization
interfaces used by the corrected proof. Xi–Zhang now report the nonzero-radical
split-nonbasic extension in arXiv:2609.35363v1; its proof was not audited in
this attribution update. Nonsplit descent remains open here.

## Conventions and essential corrections

Use Keller's right-module convention. Put `Lambda=A^op=E direct-sum J`,
`E=k^r`, in CKWW's left-module model. Its regular left dg Leavitt module has
endomorphism algebra `L_mu^op`; the correct relative Hochschild target is
`C_E(L_mu^op)`. The graded arrow--ghost isomorphism sends an arrow to its
dual tensor generator and a ghost to minus its corresponding radical
symbol. The primitive in the opposite singular source is `-s mu`.

The [candidate](notes/2026-09-05-143554-dual-cobar-kernel-strong-candidate.md) fixes the positive cobar differential
`d xi_b=sum mu(a,c;b) xi_c xi_a` by taking `tau(c_b)=-xi_b`.
The finite dual alone reverses variance; a one-sided perfect-module dual is
needed to recover the covariant selected Yoneda functor and Keller's action.
The raw finite-stage adjunction is `widehat Xi_p=(-1)^p Xi_p`; accordingly
the actual dual connecting map is `(-1)^p epsilon b_p`. Use the
[audit correction](notes/2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md)
when interpreting the candidate's finite-stage maps as derived morphisms.

The earlier [finite-dual audit](notes/2026-08-31-195414-independent-audit-of-finite-dual-action-repair.md)
accepted an internal Koszul--Moore-side finite-stage construction but rejected
its claimed identification with Keller's right adjoint. Both endomorphism
actions and naturality on actual finite syzygy maps must be proved. Equality
of diagonal objects or a coordinate calculation alone does not suffice.

The [category-Morita audit](notes/2026-08-31-185235-fresh-independent-audit-of-category-morita-stable-kernel.md)
accepted the category-level localization square and the restricted diagonal.
The [decisive tensor audit](notes/2026-08-31-155502-second-independent-correctness-audit-of-morphism-kernel.md)
refuted the ordinary-equals-derived tensor formula involving the acyclic
localized complex `U_L`. That formula must not be used.

The corrected relative semi-free resolution and finite bar section survive;
see the [resolution proof](notes/2026-08-31-084137-semifree-dg-leavitt-resolution.md)
and [twisting-kernel construction](notes/2026-08-31-132007-twisting-kernel-canonicality-repair.md).
The section contains nonzero higher bar terms when radical multiplication
is nonzero. Odd suspended-cell signs are essential. A homotopy equivalence
of resolutions does not itself identify the transported Keller class.

The split triangular normalization of claim 5 induces the canonical identity
on singular bimodule Ext. A naive separability section need not commute
with stabilization. Sinks are removed through one-point-coextension
invariance; the no-sink path map was not proved to descend directly.

The former basis-free nonsplit comparison was
[retracted](notes/2026-08-10-154138-scope-correction-from-basis-dependence.md).
Faithful scalar extension cannot create missing descent data. No new claim
here is `proved/literature` or `proved/owner-checked`.

## Manuscript state

The current manuscript
states the strong split-basic theorem and proves that its comparison
induces Keller's specified map. The SE2 repair checkpoint
records TeX blob `6bd13fa1172dd0a10de61555b1972cc08ffd123f`, a clean
38-page PDF, explicit evidence interfaces in Section 7, exact theorem and
prior-work referents, consistent notation, and the complete writer-side
adjudication of SE-1--SE-22. The preceding
SE2 intake and locator correction
records a clean
38-page PDF, the correction of the bounded-extension citation to Theorem
4.1(3), and the outstanding editorial repair scope. The earlier
citation repair checkpoint
records a clean
38-page PDF, corrected published locators, the two added forward citations,
and indirect published-source confirmation of Wang's numbering. The
review revision checkpoint
records a clean 38-page PDF, expanded imported results, map comparisons and
sign derivations, publication-only references for published works, and the
completed vocabulary and aggregate-diff checks. The theorem, scope and section
structure are preserved. Sections 7--8 give the natural dual tensor-action
kernel and corrected finite-form calculation; Section 10 includes the
canonical sink square. The initial integration checkpoint
preserves the 33-page revision on which the following two reviews were based.

The owner expressly waived further subagent review for the integration
itself. The owner then directed a separate reviewer-side reading, and the
independent manuscript audit of the strong integration
found no proof-breaking error: the composite typechecks at every arrow, the
sink induction is complete, and the section 5, 6 and 8 sign identities were
re-derived and hold. It records three citation-locator defects (the
Booth--Chuang--Lazarev monoidality subsection, and version-inconsistent
numbers for Braun--Chuang--Lazarev and Keller), one misattributed hypothesis
in Wang's theorem, and three load-bearing steps compressed far below the
surrounding text: the identification of the localized Koszul equivalence with
the singular Yoneda equivalence, the unit-mate passage from an endomorphism of
the unit to a morphism of dg category bimodules, and the transport of the
computed class to the opposite algebra. The audit does not change evidence
level and is not an owner check.

The writer's revision (blob `0f05ad60e2151066e56ff310bbf3c0a5cf711747`,
38 pages) implemented both reviews and correctly moved the bibliography to the
published editions. A follow-up
[locator audit against those editions](notes/2026-09-05-212500-published-locator-audit.md)
found that the Chen--Li--Wang Memoir reorganized the preprint: its Section 10
became Chapter 14, Sections 11--14 became Chapters 10--13, Chapter 8's
subsections were transposed, and statement numbers drifted in Chapters 5, 8
and 9. The note supplies the corrected table. Chen--Wang's published version
keeps the preprint numbering, so its twelve locators stand. Wang's published
numbering is confirmed indirectly by the published Chen--Li--Wang Memoir,
which cites Wang's published article as reference [90] and explicitly invokes
its Theorem 3.6, Subsections 4.1 and 5.2, Section 5, and Theorem 5.1 for the
same constructions used here. No mathematical claim is affected.

A separate forward-blind exposition review of the same revision returned
`Continuous-reader verdict: FAIL`
(preserved report).
It is independent of the audit: the reader saw only the manuscript. Its
decisive findings land on the same passages the audit flagged as compressed —
the two one-sentence steps carrying the theorem's second clause, and the sign
matchings that are asserted rather than computed — so the two reviews
corroborate each other. The exposition verdict concerns readability, not
correctness, and does not change the evidence level of claim 6. The separate
[mathematical audit of the corrected strong proof](notes/2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md)
remains its proof evidence. Earlier manuscript reviews concern older
revisions: the September 1 mathematical audit
passed the existence manuscript, while the
[latest precision repair](notes/2026-09-01-223407-skeptical-editor-precision-repair.md)
left independent editorial regression pending and its source editorial
verdict at `FAIL`. Writer checks do not replace either independent verdict.

After discussing both reports, the owner authorized the agreed repairs,
a vocabulary check and slight final revision, then stopping. Those writer
tasks are complete. The owner explicitly prohibited subagents for this
revision and assigns its independent review elsewhere; no new review was
launched and no source verdict was upgraded.

That owner-arranged skeptical-editor review has now returned and is preserved
as SE2.
It passes necessity, fails referential precision, and returns overall `FAIL`
with SE-1--SE-22. Its central evidence-interface findings remain live after
the citation-only revision. The same reviewer also found the new bounded-
extension locator error; it is corrected to Theorem 4.1(3). The subsequent
writer revision repairs and adjudicates all twenty-two findings, but the
source report remains `FAIL` until independent regression. The report is an
exposition audit and does not change the mathematical evidence level.

## Theory inputs and current opportunity

Keller (arXiv:1809.05121v10) constructs `Phi_A` and proves its graded-algebra
isomorphism under smoothness of the bounded dg derived category. The
Elagin--Lunts--Schnürer smoothness result covers the split-basic scope. This
does not itself establish a `B_infinity` lift of the specified map.
Chen--Li--Wang (arXiv:2007.06895v3) supply the square-zero comparison and
one-point invariance. CKWW (arXiv:2109.11278v3) supply the selected
Yoneda/Leavitt model and derived localization. The new candidate also uses
enveloping Koszul--Moore duality and its natural monoidal comparison, with
exact primary-source locators in the note.

The mathematics added by the three review-repair revisions was checked in a
bounded correctness audit
covering blob `885605...` to blob `6bd13fa1172dd0a10de61555b1972cc08ffd123f`.
No error was found: the two new lemmas, the new source-reversal proposition,
and the two proofs supplied by the precision repair are correct, and the sign
identities of the base audit survive intact. Ten new published locators were
verified against the sources; two of them are sharper than this reviewer's own
earlier corrections. The Keller Koszul-duality locator is verified only
against the preprint, not the cited Contemp. Math. edition.

The September 5 [forward-citation check](notes/2026-09-05-215823-forward-citation-and-novelty-check.md)
found no collision within its coverage at that date. It predates Xi–Zhang's
September 28 preprint. Known existence cases include radical
square zero, gentle and skew-gentle algebras, while one-point operations,
singular equivalences with levels and bounded extensions give inheritance
results. The current manuscript cites the skew-gentle and bounded-extension
results. The historical search does not support a present-day absence of a
matching paper or a claim of novelty.

The independent mathematical audit accepts the corrected strong proof at
`proved/agent`, and the owner-authorized manuscript integration is complete.
No owner check is recorded. Broader algebraic scope requires further owner
authorization.
