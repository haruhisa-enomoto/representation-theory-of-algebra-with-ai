Date: 2026-07-14T08:52:49+09:00
Agent: codex
Type: synthesis
Campaign: OP / weak-OP full-resolution relaunch
Strand: P1 — decorated String-PV minors

# Evidence correction for the interrupted P1 checkpoint

## Scope

This synchronization correction covers
`2026-07-14-084956-codex-interrupted-op-campaign-checkpoint.md` and the two
campaign notes synthesized there. It preserves that note's interruption state,
theoretical package, O1 update, and all open-status conclusions, but corrects
the evidence treatment before ledger commit.

## Correct evidence status

The signed-clause substitution proof, closure of pinned signed-PV states under
successive pivots, the hereditary-`A3` bottom-clause transition, and the
two-pivot conditioning diamond are self-contained arguments in
`2026-07-14-075418-codex-pinned-signed-pv-minors-and-compensation-diamond.md`.
They support `proved/agent` for the durable theoretical package.

The reported `528` sidewise pivot-pair checks were produced as fixed regression
controls, but the interrupted session did not preserve an exact permanent
command or paired `data/op-invariance/` and `results/op-invariance/` artifacts.
Under the repository's computation policy they therefore remain note-only
diagnostics and do **not** support a `verified-computationally` ledger status.
The theoretical package does not depend on them.

One harmless internal citation in the proof note refers to equations
`(2.1)--(2.3)`, although Section 2 has displays `(2.1)--(2.2)` followed by
Proposition 2.1. Read that sentence as referring to the state definition,
profile definition, and Proposition 2.1. No mathematical assertion changes.

## Proposed ledger changes

- Use this note as both `Synchronized through` and `Synchronization note`.
- Apply the interruption, claim ID 47, O1, Active run, correction, and INDEX
  changes proposed in the `084956` synthesis.
- Give ID 47 status `proved/agent` only. Do not promote the unpaired regression
  checks to canonical computational evidence.
- Keep row 25, weak OP, and general OP open.
