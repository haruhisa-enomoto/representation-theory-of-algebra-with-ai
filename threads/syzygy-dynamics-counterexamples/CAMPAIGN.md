# Campaign: syzygy-dynamics counterexamples

Status: dormant / legacy (return condition reached 2026-09-01 after direct Xi-transfer screens were exhausted; first allocation Extension subsequently refuted)
Date: 2026-09-01T13:40:48+09:00
Approved: 2026-09-01T13:40:48+09:00
Scope revised: 2026-09-01T19:17:32+09:00
Agent: codex

## Exact target

Construct and certify a genuinely new counterexample to an open conjecture in
representation theory by transferring a load-bearing idea from Xi--Zhang,
*Examples of nontrivial presilting objects in a singularity category*,
arXiv:2608.29044v1.

The target need not be an eponymous conjecture or a node of
[`homological-implications`](../homological-implications/LEDGER.md).  It may
come from any representation-theory paper or established representation-
theoretic context, provided that the source presents an exact conjectural
assertion with checkable hypotheses and the repository and current-literature
audits show that the selected scope remains open.  An informal question may
supply a lead, but it is not itself a campaign target until an exact
conjectural assertion and its ownership are identified.

The construction method is now restricted.  At least one of the following
Xi--Zhang ingredients must be essential to the counterexample and its proof:

- a module family whose syzygies follow a polynomial or otherwise controlled
  parameter orbit;
- loss of information when ordinary or stable morphisms pass to a singular,
  stabilized, orbit, or quotient category;
- a positive-characteristic degeneration such as an inseparable or
  derivative-zero transition;
- a generators-and-relations construction designed together with the module
  orbit, annihilators, and stabilization maps; or
- a clearly identified generalization of one of these mechanisms.

Merely working in positive characteristic, reusing the same coefficient
field, or citing Xi--Zhang as motivation does not satisfy this method gate.
The transfer must do mathematical work in making the conjecture fail.

The campaign may compare several conjectures during target selection, but it
will allocate and pursue only one exact target at a time.  Target selection
prioritizes directness of the Xi transfer, tractability of an all-scope failure
certificate, and credible novelty.  Every allocation must pass the internal
resolution check and a current primary-source literature audit required by
`docs/CAMPAIGN-CONTRACT.md`.

The former first allocation, the **Extension Conjecture**, was released by
owner direction on 2026-09-01 after several Xi-derived and neighboring
construction strata produced precise recurrence obstructions but no
counterexample.  That work remains durable design evidence; it is not the
current target.  A subsequent tau-Han status audit was interrupted before
allocation when the owner imposed the present Xi-transfer mandate.  Target
selection is currently open.

The terminal goal is a certified counterexample.  If the work instead yields
a complete proof of an eligible open conjecture, preserve and audit it, then
return to the owner rather than silently converting the campaign into a proof
campaign.

## Scope and exclusions

- Targeted literature discovery, primary-source audit, theoretical
  construction, scratch work, and exact computation are authorized during
  target selection and attack throughout representation theory.
- The preferences and source exclusion in standing research conventions
  continue to apply.
- Singular, stable, derived, and dg categories may be used as constructional
  tools, but a target about ordinary finite-dimensional algebras requires an
  explicit ordinary-algebra realization and verification of every transported
  hypothesis.
- Positive characteristic and transcendental field extensions are permitted.
  The final field, splitting assumptions, module side, and quantifier scope
  must match the selected conjecture exactly.
- Existing examples and standard operations such as passage to an opposite
  algebra, Morita equivalence, scalar extension, and tensor constructions may
  be used.  Such a route counts if it produces a certified refutation whose
  exact target and scope were not already settled; record the provenance and
  transport checks explicitly.
- The already refuted Singular Presilting Conjecture is not an eligible target.
  Discovering further examples for a conjecture already known to be false is
  progress only when it develops reusable machinery; it is not campaign
  completion.
- The independent
  [`phantom-counterexample`](../phantom-counterexample/LEDGER.md) campaign
  remains separate.  Cross-citations and shared tools are allowed, but durable
  claims and completion credit have one primary owning thread.
- Another thread's status or previous allocation does not make an otherwise
  eligible conjecture unavailable to this campaign.  Existing
  records should be reused and cited, but they do not reserve the target.
- Broad algebra computations follow `docs/COMPUTATIONS.md`,
  using QPA through the prescribed Python interface by default.  Computation
  may find or verify a witness but does not enlarge its certified scope.
- Do not edit a research paper, contact an author, or make a public novelty or
  priority claim without separate owner direction.  The lead agent alone
  edits canonical state and commits.

## Resolution standard

A campaign resolution requires all of the following:

1. a primary-source audit identifying the exact conjectural statement,
   hypotheses, conventions, and representation-theoretic scope, together
   with evidence that the selected scope was open when allocated;
2. an explicit finite-dimensional algebra or uniformly specified family,
   together with every required module, complex, or categorical realization;
3. a checkable proof that all hypotheses hold and that the conjectured
   conclusion fails;
4. an audit of the complete argument, including field and side conventions,
   stabilization or realization steps, and known positive boundary cases;
5. a novelty audit showing that the exact counterexample conclusion is not
   already in the literature, while disclosing any known examples, standard
   transports, or published ingredients used in its construction; and
6. canonical repository records with provenance.  If computation is
   load-bearing, these also include a concise mathematical note, a
   machine-checkable certificate, and a verification program.

The final audit must additionally identify the precise Xi--Zhang ingredient
used and explain why removing it breaks the construction or proof.  A
counterexample found by an unrelated method does not complete this campaign.

An equivalent-strength reformulation, a candidate without a certificate, a
bounded computation, a new example for a conjecture already known to be
false, an existing literature resolution, or a construction whose essential
compatibility step remains open is progress rather than completion.  If one
witness simultaneously refutes several conjectures, designate one primary
target and record the others as audited consequences rather than claiming
several independent campaign resolutions.

## Working discipline

- Keep only one allocated conjecture under full-resolution attack at a time.
- Before allocation, search representation-theory conjectures by Xi-transfer
  fit, then check the relevant settled registries, owning threads, claims, and
  notes before auditing the primary source and current status.
- Work in bounded strata with explicit outcomes.  A failed construction closes
  only that construction family, not the selected conjecture or the campaign.
- If the credible easy-to-middle Xi-transfer attacks on an allocated target
  reach a precise obstruction, release that target and select another one.
  Do not continue attacking it with unrelated general methods merely because
  the conjecture itself remains open.
- Preserve scratch work under this thread while ideas are fluid.  Promote only
  coherent results, reusable constructions, durable obstructions, necessary
  handoffs, and certified computations.

## Return conditions

Return to the owner on a certified counterexample; a complete proof discovered
incidentally; a need for authority that materially changes the scope; the
exhaustion of credible Xi-transfer targets after a documented selection pass;
or clearly diminishing expected value for the campaign as a whole.

If a literature audit shows that an allocated target was already settled,
record the correction when useful and release it.  Select another eligible
target within this mandate if one has credible expected value; the literature
finding itself is not campaign completion.
