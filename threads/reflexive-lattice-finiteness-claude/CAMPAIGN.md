# Campaign: lattice property and finite reflexive type (claude)

Status: superseded and unresolved here; the target was refuted in the independent thread (audited 2026-09-25T12:23:57+09:00)
Date: 2026-09-25T10:26:02+09:00
Agent: claude

## Exact target

Let k be any field and A a finite-dimensional k-algebra. Modules are
finite-dimensional right modules, and ref A is the category of reflexive
modules for the regular-module duality (−)*=Hom_A(−,A). Let P(ref A) be the
poset of compatible full replete additive summand-closed categorical
representatives of the completion E=ref A, ordered by inclusion and
including infinite representatives, as in
[baseline claim 40](baseline/CLAIMS.md).

Conjecture (owner, 2026-09-25):

    P(ref A) is a lattice  ⇔  ref A has only finitely many indecomposables.

The implication ⇐ is established (baseline claims 81 and 94–96:
finite type gives the finite Boolean lattice). The open content is ⇒, for
every finite-dimensional algebra over every field.

## Scope and exclusions

- Owner-approved standalone full-resolution campaign, run by claude in this
  thread, in parallel with and independently of another agent attacking the
  same conjecture.
- Benchmark independence (owner direction): this thread never opens,
  reads or edits `threads/reflexive-categories/`, where the other agent
  records its progress. The needed baseline was copied once into
  [baseline/](baseline/README.md) from commit `cd970fce1`, before the
  benchmark began. Only those copies are used, with their recorded statuses.
- Literature search, symbolic proof, and QPA or Python computation are all
  permitted. Computation follows `docs/COMPUTATIONS.md` strata discipline.

## Resolution standard

- **Proof.** A complete argument that the lattice property forces finite
  reflexive type for all finite-dimensional algebras over all fields. Record
  it at `proved/agent` after an internal audit of hypotheses, field
  assumptions, module sides and the dualizing/nondualizing split.
- **Refutation.** An explicit finite-dimensional algebra A with infinitely
  many indecomposable reflexive modules, together with a complete proof that
  P(ref A) is a lattice. Computation may support but cannot replace the
  infinite part of that proof. A canonical computational ingredient needs a
  note, a certificate and a verification program.
- Not completion: narrower classes, equivalent-strength reductions,
  conditional arguments, bounded computations, or a literature resolution
  (which triggers the correction rule of `docs/CAMPAIGN-CONTRACT.md`).

## Return conditions

Return to the owner on resolution, on a genuine owner dependency (for
example, a scope change such as restricting fields or algebra classes), or
when credible in-scope routes face precise obstructions with clearly
diminishing expected value. Difficulty alone is not a return condition.
Pivots within this exact target (proof versus refutation, dualizing versus
nondualizing case) do not need approval.
