Date: 2026-08-15T12:13:34+09:00
Agent: Codex
Type: campaign mandate
Campaign: representation-directed proof simplification

# Campaign: simplify the representation-directed proof

Status: resolved

Resolution:
`2026-08-15-124647-representation-directed-proof-simplification-resolution.md`

## Exact target

Audit every proof-essential part of the established representation-directed
graded OP theorem and replace it whenever a genuinely shorter, clearer, or
more conceptual complete proof is available.  The target is the entire proof
chain, not only the two-orbit lemma, and any mathematical method may be used.

The theorem and its present scope remain fixed: `A` is a basic
representation-directed algebra over an algebraically closed field; the
Auslander--Reiten mesh word is reduced; quotient-closed and submodule-closed
subcategories are parametrized by the two greedy supports in one Bruhat
interval; and the corresponding rank polynomials agree.

## Scope and exclusions

- Work belongs to the `op-invariance` thread and may revise both the canonical
  proof record and the representation-directed part of the live OP manuscript.
- Start from the terminal-rotation proof recorded in
  `2026-08-15-121258-terminal-rotation-proof-of-two-orbit-geometry.md`, then
  inspect every downstream and independent proof step rather than assuming
  that only its immediate consequences can improve.
- Categorical, Auslander--Reiten-theoretic, Coxeter-combinatorial,
  homological, computational, and literature methods are all permitted.
- A shorter argument must retain its ambient category, hypotheses, and
  logical dependencies explicitly enough to remain readable without the
  discarded proof.
- Do not change a theorem statement, weaken a hypothesis, or remove a
  load-bearing explanation merely to reduce page count.  A presentation
  change does not upgrade any evidence status.
- The owner-paused universal OP campaign, covering route, and stronger TQ-OP
  problems remain outside scope.  The separately approved conceptual
  cosize-three/four campaign remains valid but is not part of this campaign.

## Resolution standard

The campaign is resolved when all of the following are complete.

1. There is an explicit dependency map of the representation-directed proof,
   including the two-orbit geometry, word dictionary, word-mesh positivity,
   mixed-coordinate criterion, categorical lifting, first-cancellation
   argument, duality, and Bruhat assembly.
2. Every proof in that chain has been examined for genuine simplification.
   Each credible replacement is either proved and audited or rejected with a
   precise obstruction; absence of an immediate new idea is not an audit.
3. Accepted replacements are integrated consistently into the live
   manuscript and the preferred op-invariance proof record, with stale
   dependencies and obsolete duplicated arguments removed.
4. The resulting complete theorem proof is checked end to end, and the
   manuscript compiles without unresolved references or citations.

A local rewrite, a shorter-looking sketch, or simplification of only the word
dictionary does not resolve the campaign.

## Return conditions

Return for owner direction if a proposed simplification would materially
change the theorem or field hypotheses, reopen an owner-parked universal
route, replace a human proof by a substantial computer certificate, or remove
an explanation whose expository value is a genuine matter of mathematical
taste.  Otherwise continue until the resolution standard is met or all
credible routes have a documented precise obstruction and diminishing
expected value.

## Initial route

The terminal-rotation proof makes the fixed-offset ladder an immediate local
normal form.  The first audit therefore follows its downstream uses:

```text
two-orbit fixed-offset geometry
    -> Auslander--Reiten word dictionary
    -> interval-alternating word meshes
    -> mixed-coordinate recurrence and first cancellation.
```

The categorical closure/lifting argument and the final duality--Bruhat
assembly will then be audited independently, since their present proofs do
not visibly depend on the former height calculation.
