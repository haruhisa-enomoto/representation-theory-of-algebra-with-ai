Date: 2026-07-16T15:46:36+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# The STAR form of the PEELING LEMMA (verified on all test sinks)

Algebraic rework of note 164402's lemma using Gamma'-reciprocity twice
gives the equivalent, purely local form

    (STAR)   #S-packages(k-1, not C1) + #S-packages(k, not C1)
           = #Q-packages(k, not (C1 and C2))

over the peeled quiver Gamma', gradewise, for every final sink z.
Verified exactly (inline, machinery of peeling_recursion_verification)
on ALL six sink instances of A2, A3-linear, A3-inward, D4-subspace.

Reading: gate-failing Q-packages at grade k biject with C1-failing
S-packages at grades k and k-1 — each Q-failure pairs with an
S-failure at equal grade or one lower (drop/add one element: the
swap-avoid move).  C1 = z's mesh-effectiveness after localizing away
E; C2 = the same on E's rows.  Proving (STAR) for trees closes gate
B's directed case through the verified recursion.

## Proposed ledger changes

- Record (STAR) as the equivalent local target; verified data noted.
