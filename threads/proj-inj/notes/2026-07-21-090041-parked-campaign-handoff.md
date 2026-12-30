# Parked Proj=Inj campaign handoff

Date: 2026-07-21T09:00:41+09:00
Agent: codex

## Owner direction

The owner asked to pause and clean up the Proj=Inj campaign because the
general conjecture is presently too hard. The thread is parked, not resolved
or refuted. Resumption requires new owner direction.

## State at parking

The exact target `PIC_all` remains open. No certified counterexample and no
universal rank proof was found. The durable mathematical progress is fully
recorded as `proj-inj:1` through `proj-inj:11` in `CLAIMS.md`.

The three main surviving barriers are:

1. The self-injective restriction is exactly the open second Tachikawa
   conjecture, outside the positive radical-cube-zero class recorded in
   `proj-inj:11`.
2. For good Wakamatsu modules, the full stable-category route reaches the
   open Auslander--Reiten simple-count conjecture. The repetitive `K_0`
   invariant proves the nonsingular-Cartan cases but loses all rank
   information in explicit singular examples.
3. For arbitrary Wakamatsu modules, neither goodness nor a finite
   approximation/higher-kernel structure is automatic. Any witness must have
   genuinely infinite resolution behavior.

The cleanest candidate-side filter at parking is that a negative-defect good
witness must have Cartan-singular base and failure of tau-rigidity on its
positive-defect side; its defect is also even when the Cartan pencil is
nonzero. If its dual endomorphism algebra is split local, it must have
composition length at least five.

## Possible restart points

- Analyze split local semidualizing/Wakamatsu bimodules beginning at
  composition length five.
- Determine whether the degree-shift-compatible repetitive equivalence
  preserves the number of equivariant simple orbits without invoking the
  full stable-equivalence Auslander--Reiten conjecture.
- Construct or exclude a Hom-finite exact category with finitely many but
  unequal indecomposable projectives and injectives and genuinely infinite
  resolution behavior.

No disposable computation or uncommitted Proj=Inj edit is required for this
handoff. Detailed transient route state remains recoverable from Git history.

## Canonical implications

- Mark the campaign and thread `parked` by owner direction.
- Remove `ACTIVE.md`; its durable consequences are already in the ledger and
  claim catalog.
- Mark the thread parked in `threads/INDEX.md`.
