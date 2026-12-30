# Thread: counterexample to the Auslander--Reiten-map characterization

Status: resolved / closed (target ruled out over every field by audited `arXiv:2608.03856v1`; historically parked by owner 2026-07-21)
Active mode: none (target resolved negatively by literature)
Last updated: 2026-12-30 (status sync)
Claim catalog: inline
Active state: none

## Paper attribution — 1 October 2026

The v2 AR-bijection characterization retains the statement already used to rule out the target in v1. The source-version update does not change parking or extend the old proof audit.

Statement and version comparisons: [armap](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#armap). Proofs were not audited in this update.

## Owner direction

The original target was a finite-dimensional algebra over an algebraically
closed field with a well-defined bijective right Auslander--Reiten map which
was not Auslander--Gorenstein. The owner parked the search on 2026-07-21 and
has not directed that this thread be closed.

Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, now proves that
such an algebra cannot exist, even over an arbitrary field. The
conjecture-settling proof passes the repository audit. Do not resume the
counterexample search unless a later source correction invalidates that
theorem or the owner gives materially different direction.

## Conventions

- Modules use the source's finitely generated right-module convention.
- The right Auslander--Reiten map is well-defined when every indecomposable
  injective has a finite minimal projective resolution whose last nonzero term
  is indecomposable projective; it is bijective when these terminal terms give
  a bijection onto the indecomposable projectives.

## Current theory map

For every finite-dimensional algebra `A` over any field,

```text
A is Auslander--Gorenstein
    <=> its right Auslander--Reiten map is well-defined and bijective.
```

This is [`homological-implications:56`](../homological-implications/CLAIMS.md#56-auslander--reiten-map-characterization-theorem),
with the exact v1 proof check owned by
[`ar-map-characterization-paper-review`](../ar-map-characterization-paper-review/LEDGER.md).
Consequently the proposed counterexample locus is empty.

The former finite searches, scalar-extension arguments, structured
endomorphism-ring families, and the exact 100-case computational suffix are
preserved in this thread's notes, results, data, and Git history. They remain
valid within their stated scopes but are strictly subsumed as evidence about
the characterization and no longer form present-facing prerequisites.

## Durable claims

- [`homological-implications:56`](../homological-implications/CLAIMS.md#56-auslander--reiten-map-characterization-theorem)
  (`proved/literature`): the right Auslander--Reiten-map characterization holds
  for every finite-dimensional algebra over every field.

## Current opportunities

- Check a later version of arXiv:2608.03856 against the audited v1 induction
  before changing the evidence version.
- No mathematical counterexample opportunity remains under the original
  target. Thread closure is an owner disposition.

## Corrections and durable obstructions

The earlier negative computations are not evidence for the unrestricted
theorem and should not be presented as contributing to its proof. Their value
is historical and constructional; the unrestricted resolution is entirely
literature-theoretic.
