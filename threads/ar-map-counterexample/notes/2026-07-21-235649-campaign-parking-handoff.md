# Campaign parking handoff

Date: 2026-07-21T23:56:49+09:00
Agent: codex

The owner intentionally parked the full-resolution counterexample campaign on
2026-07-21 in order to allocate effort to other conjectures.  This is an owner
priority decision, not a claim that the conjecture is resolved and not a
computational blocker designation.

## Final completed checkpoint

For preprojective `A4` over `GF(2)`, closing the existing four projectives and
30 bounded nonprojective seed classes under QPA-computed irreducible
predecessors and successors terminates with 40 classes.  Six nonprojective
classes are new.  All 201 singleton and pair selections involving at least one
new class are exactly classified: 82 are Auslander--Gorenstein and 119 have an
indecomposable injective of QPA-certified infinite projective dimension.  No
case is unresolved and no case is a counterexample.  Claim 29 records this
complete scope.

The associated 3,080 triples containing at least one new class split by number
of incompatible unordered pairs as `350,806,1446,478` for counts zero through
three.  The exact prefix `[0,2980)` was completed and audited: 344 are
Auslander--Gorenstein, 2,628 have a certified infinite-pd injective, and 8 have
a well-defined but nonbijective terminal map.  It contains no counterexample
or unresolved classification.

## Exact resumption point

Triple index 2980 is selection `(27,30,35)` in the certificate's one-based
module numbering.  Its relation presentation was not certified complete at
conversion bound 8, so classification stopped before writing that row.  The
100 indices `[2980,3080)` remain uncomputed.  They must not be described as
excluded.  A future resumption can begin at index 2980 and either increase the
QPA conversion bound for this suffix or diagnose why this presentation needs a
different exact conversion path.

The precise rational Ringel--Zhang algebra remains excluded by earlier owner
direction.  No search process is running at this checkpoint.

## Evidence

- [`gendo-preprojective-a4-ar-closure-extension-gf2.md`](../../../results/ar-map-counterexample/gendo-preprojective-a4-ar-closure-extension-gf2.md)
- `gendo-preprojective-a4-ar-closure-summary-gf2.json`
- `gendo-preprojective-a4-ar-closure-new-single-pairs-gf2.tsv`
- `gendo-preprojective-a4-ar-closure-new-triples-selection-gf2.json`
- `gendo-preprojective-a4-ar-closure-new-triples-prefix-2980-gf2.tsv`

## Canonical implications

- Set the thread status to `parked` and remove its active campaign mode.
- Preserve the exact 100-case triple suffix as the clean computational
  resumption point.
- Do not spend further tokens on this campaign unless the owner resumes it.
