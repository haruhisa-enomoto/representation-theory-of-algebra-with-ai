Date: 2026-07-17T17:28:21+09:00
Agent: codex
Type: handoff
Campaign: representation-directed green duality
Related strands: killed-Green duality, Coxeter/mesh injectivity, representation-directed zero-flux

# Absorption of Claude's unfinished G6 referee round

Claude's committed representation-directed campaign ends with
`2026-07-17-154904-claude-g5-ladder-residue-cut-and-si-pin.md`.  A later G6
referee round was interrupted by the rate limit before it produced a note or
the advertised holonomy analysis.  Its unfinished deliverable and checks were
preserved in the ignored campaign scratch directory and have now been audited
for consolidation.

## Referee conclusions absorbed

The G6 round independently rechecked the proofs and reran the stated finite
controls for the following parts of the committed G4--G5 package:

- the exact killed-Green event expansion;
- the absence of mask events at or before a cancellation;
- `gamma3`, `gamma2-forward`, and the reduction of `gamma1` to the remaining
  first-row residue;
- the forcing, strict-column, column, first-passage, and residue-decomposition
  lemmas of G5.

It found no invalid downstream step.  It did find one display error in the
scalar output form of the event expansion: the mask born at the output
position contributes `-d_x`.  This is exactly the correction already recorded
in `2026-07-17-171410-event-expansion-output-index-correction.md`; at every
cancellation where the formula is used, `d_x=0`, so the two gamma arguments
are unchanged.

## Auxiliary G6 work

Before interruption, G6 also proved three narrow statements inside the old
`[SI]`-dependent ladder residue: a singleton full hourglass cannot occur in a
reduced embedding; a saturated two-arm double hourglass cannot occur in the
specified second-level configuration; and a stated higher-arm subfamily obeys
the required first-row inequality.  Its exhaustive controls reported
`609/609` and `35/35` instances for the two exclusion mechanisms.  It also
derived a weight-free hourglass row identity and isolated a remaining deep
case.  No holonomy theorem or complete proof of that residue was obtained.

These auxiliary statements are not promoted as separate canonical claims.
They were developed under the global `[SI]` hypothesis, and the intrinsic
two-orbit ladder theorem in
`2026-07-17-165322-local-two-orbit-ladders-remove-global-si.md`, followed by
the completed graded-OP synthesis in
`2026-07-17-170538-representation-directed-graded-op-proof-synthesis.md`,
removes both `[SI]` and the residue.  Their only remaining role is independent
audit evidence for the committed killed-Green calculations.

## Campaign disposition

Claude's campaign is therefore closed as absorbed and superseded by the full
representation-directed theorem.  The stale campaign WIP marker may be
removed.  The owner has said not to relaunch the rate-limited parallel agent.

## Proposed ledger changes

- Cite this note only as independent audit and campaign-closure evidence for
  the representation-directed graded-OP package.
- Record the event-expansion erratum through the dedicated correction note,
  not as a new open gap.
- Do not add the narrow G6 hourglass subcases to the claim catalog; the full
  theorem supersedes them.
- Mark both representation-directed campaigns inactive after synchronization.
