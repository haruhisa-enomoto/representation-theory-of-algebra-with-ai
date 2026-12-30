Date: 2026-07-14T06:33:32+09:00
Agent: codex
Type: synthesis

# trace-top-peck ledger migration

## Coverage

This migration covers the complete legacy ledger through its 2026-07-11 16:38
Q11 cutoff. The only pre-existing thread note is the 2026-07-11 14:00 seeding
record, so there was no post-cutoff note backlog.

## Consolidation decisions

- Preserved stable claim IDs 1--24 and all evidence and owner-priority labels.
- Preserved dormant (not parked) status and the owner's declared Priorities
  1--7 as re-entry coordinates, while recognizing that OP and broad rank theory
  now live in successor threads.
- Organized the established region around trace-top copoints,
  dependency/supersolvability, the bowtie and loop counterexamples, exact
  computer-assisted minimality, and the lollipop family data.
- Kept normalized matching as a sufficient certificate only; retained the
  palindromy, log-concavity, reversal, and cycle-obstruction refutations.

No mathematical status was upgraded by this migration.

## Intentionally note-only work

None. There are no post-cutoff mathematical notes.

## Proposed ledger changes

- Migrate to canonical synchronization metadata anchored at this note.
- Add a concise theory map, dormant opportunity table, and adversarial
  checklist while preserving rows 1--24.
