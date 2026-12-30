# Campaign: a short conceptual proof of the multiplicative-basis theorem away from two

Status: approved 2026-08-29; revised 2026-08-30 for the repair phase, owner approved 2026-08-30

## Exact target

Let `k` be an algebraically closed field with `char(k)≠2` and let `A` be a
basic finite-dimensional representation-finite `k`-algebra with ray category
`P=ray(A)` (unit orbits of nonzero morphisms between primitive idempotents,
with the BGRS ray product).  Prove, by a proof that is substantially shorter
and more conceptual than the 69-page manuscript of
[`multiplicative-basis-away-from-two`](../multiplicative-basis-away-from-two/LEDGER.md):

1. `A` has a normed multiplicative basis containing the primitive
   idempotents and one representative of every nonzero ray, whose
   intersection with every radical power is a basis of that power;
2. the induced map `kP→A` is an algebra isomorphism.

Secondary targets, in this order: transport to arbitrary (nonbasic,
disconnected) algebras by matrix units; mesh standardness
`k(Γ_A)≃ind(mod A)`.  The secondary targets may be imported from the parent
thread when their existing proofs are already short and conceptual.

Conventions follow the parent manuscript: left-to-right composition,
right modules, `A(x,y)=e_xAe_y`.

## Current phase: repair the audited gaps

The graded-deformation architecture
(`ray ideals → AR degree → gr_J(A) → degree-zero exactness → positive-degree
linear elimination`) survived the
[independent proof audit](notes/2026-08-30-124505-independent-proof-audit.md)
and the
[dependency audit](notes/2026-08-30-124506-dependency-and-simplification-audit.md)
of 2026-08-30.  The proof built on it did not.  The goal of this phase is to
close every gap named by those audits and to deliver one proof document.

Gaps to close, in the auditor's repair order:

1. **Fold supports at different bases.**  Prove that two folds whose cycles
   meet at a nonbase vertex share no unknown of the linear system, or
   retain parent Prop. 6.3(1) and count it.
2. **Long-side diamonds.**  The star-lemma exclusion of fan-in and fan-out
   assumes the diamond sides are ordinary arrows.  Prove the reduction to
   sides of length two, or a relative-arrow version of the star lemma with
   its factorization tests, or retain the long-side part of parent
   Prop. 7.1(2) and count it.
3. **Source `A_27`.**  Give a hand proof of natural coefficient projection
   for the relation-bearing eight-object source (extend the tree criterion
   to Schurian sources, or verify the Lemma 3.3 equations directly), or
   declare the parent certificate load-bearing for this one fact.
4. **Ray-only hypotheses.**  Restate every imported local fact (Lemma 6.1,
   Props. 6.2--6.4, Prop. 4.3, Lemmas 4.1--4.2) with the hypotheses actually
   available before any zero-detecting presentation exists, and check each
   proof against its former uses of zero detection.
5. **Consolidated proof.**  Write the classification of valued equations
   and the triangular elimination in full: every valued zero-path and
   contour equation assigned to a proved local form; every variable used
   for elimination with a proved privacy or controlled-sharing statement;
   later stages shown not to disturb earlier equations.
6. **Scope statement.**  State Theorem H for `P=ray(A)` with its
   categorical radical degree, or for a mild `P` with a positive additive
   degree having the required endpoint-layer properties.

Not in this phase: new simplification of parent Sections 2, 3, 6.1, 8, 11.
Those are deferred until the repaired proof passes a second audit.

## Scope and exclusions

- The task is conceptual.  No QPA or other computer searches; no finite
  certificates as load-bearing steps.  Small hand examples are allowed.
- Allowed baseline: elementary algebra and linear algebra, finite
  combinatorics, standard textbook Auslander--Reiten theory (ARS, ASS), the
  Iyama tau-category machinery accepted in the sibling threads, elementary
  Morita theory.
- Not allowed as black boxes: BGRS, Bongartz's contour and mild-contour
  theorems, Bretscher--Gabriel standard forms, covering theory, Gabriel
  openness, or any theorem that already performs a load-bearing part of
  normalization or standardness.  Their concepts and proof ideas may be
  rebuilt.
- The parent thread's Claims 1--11 are a `proved/agent` backbone and a
  regression source.  The campaign aims to replace its long packages; it may
  import a package only when the import is itself short.  Retaining a
  parent result to close a gap is allowed in this phase, but it must be
  named and counted in the dependency map.
- Literature reading for ideas is authorized.

## Resolution standard for this phase

One proof document in the thread, satisfying the auditor's checkpoint
criterion:

- the exact hypotheses on `P` and its degree are stated;
- every valued zero-path and contour equation is assigned to a proved local
  form;
- every variable used for triangular elimination has a proved privacy or
  controlled-sharing statement;
- every representation-infinite source used has an explicit natural Hom
  retraction, with any retained certificate identified honestly;
- the dependency list and the page estimate are derived from that document,
  not from notes.

Claims stay `unverified` until a second independent audit by another agent
passes.  No page number is recorded before that.

## Return conditions

- The proof document is complete by the standard above: return for the
  second audit.
- A gap can be closed only by retaining a parent package that is not short:
  return with the gap, the package, and its length.
- A gap would need a currently excluded black box.
