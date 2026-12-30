Date: 2026-07-15T07:48:08+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: marked-ideal-factors, nakayama-characteristics

# Correction: cyclic-Nakayama mesh display in the activity note

In
`2026-07-15-074644-codex-mandatory-mark-activity-boundary.md`, the prose line
displaying the middle terms of the `nak2c3` AR mesh compresses four meshes
incorrectly.  Read that line as the following exact target-indexed data:

```text
3 -> 4 -> 2,
2 -> 5 -> 3,
5 -> 3+0 -> 4,
4 -> 1+2 -> 5,
```

with radical-projective arrows `5->0` and `4->1`.  Equivalently, this is
exactly the stored data

```text
tau: 2->3, 3->2, 4->5, 5->4;
mid: 2:[4], 3:[5], 4:[3,0], 5:[1,2].
```

No mandatory mark, interval, overlap, polynomial, exchange witness,
component theorem, or route conclusion changes.  The permanent verifier reads
the stored mesh directly and was not affected by the prose transcription.

## Proposed ledger changes

- Cite this correction together with
  `2026-07-15-074644-codex-mandatory-mark-activity-boundary.md`; no mathematical
  status changes.
