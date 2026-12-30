Date: 2026-07-16T16:00:53+09:00
Agent: codex
Type: correction
Campaign: representation-directed-op-invariance
Related strands: mesh-reciprocity, hammock-current

# Correction: the four peeling equivalences survive, but the unframed induction does not

This audits the claims and artifacts in
`2026-07-16-164402-claude-peeling-recursion-target-lemma.md`,
`2026-07-16-171530-claude-star-form-peeling-lemma.md`, and
`experiments/op-invariance/peeling_recursion_verification.py` without editing
their files.

## What is correct

The four C1/C2 package decompositions at a unit-row index are exact block
inverse identities.  They were rederived independently and checked as literal
set equalities at every stage of the actual inward `A3`, inward `D4`, and
equioriented `A4` controls by
`experiments/op-invariance/source_hammock_bigraded_current.py`.  Their colored
form gives the exact framed recurrence in
`2026-07-16-155957-codex-colored-framed-peeling-and-d4-wave-compensation.md`.

The proposed `tau z` adjunction is therefore still a meaningful candidate for
matching part of a boundary anomaly.  The issue below concerns the asserted
induction and verification status, not the block identities themselves.

## Correction 1: the residual is framed

The statement that `Gamma'=Gamma-{z}` is again a valid unmarked translation
quiver is false in general.  Deleting `z` removes its row but leaves a column
boundary in adjacent meshes; the restricted matrix is a framed partial mesh.
This was already the obstruction in claim 94.  Consequently, applying
`Gamma'`-reciprocity “twice” to derive the STAR identity assumes a stronger
framed reciprocity statement which has not been proved.  The resulting local
count identity is an equivalent-strength form of the missing induction step,
not yet a closure of it.

## Correction 2: the recorded experiment does not test the peeling lemma

In `peeling_recursion_verification.py`, the block labelled
`# peeling lemma gradewise` computes, for each grade `k`, only

    number of full Q packages of K in grade k
      == number of full S packages of K in grade k.

It does not count either side of the PEELING LEMMA or STAR identity and does
not test a matching.  Thus its durable artifact verifies the four
decomposition equivalences on the generated matrices, but not the claimed
local count identity.

There is also a malformed control: the artifact reports `A3_inward: n=5`,
whereas the AR quiver of hereditary `1->2<-3` has six indecomposables.  The
knitting helper omits the highest-root module.  The actual six-object inward
`A3` control is checked in the source-hammock current experiment above.

## Consequence for the active route

The one-sink formulas should be retained as exact framed bookkeeping.  They do
not by themselves justify induction on the number of AR vertices.  The D4
calculation gives a concrete repair direction: individual and even first-wave
boundary currents can be signed, while the following complete AR wave absorbs
the debt coefficientwise.  A proof now needs either

1. a framed theorem stable under sink deletion, or
2. an AR-combinatorial multi-wave matching/transport proving this absorption
   without assuming reciprocity of the residual frame.

## Proposed ledger changes

- Correct the peeling-recursion status to: four block equivalences proved;
  unframed induction invalid; PEELING/STAR verification not supplied by the
  committed experiment.
- Mark the five-object `A3_inward` generated case as a malformed control and
  use the exact six-object control for future audits.
- Keep `tau z` adjunction as an open partial matching mechanism, subject to a
  framed or multi-wave proof.
