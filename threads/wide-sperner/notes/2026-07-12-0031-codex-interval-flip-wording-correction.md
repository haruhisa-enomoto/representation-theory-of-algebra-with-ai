Date: 2026-07-12 00:31 JST
Agent: codex
Type: correction

# Correction: mutation edges connect the interval chain graph

In `2026-07-12-0022-codex-tau-mutation-uncrossing.md`, Theorem 2.1 correctly
proves that the saturated-chain graph `C(U,V)` is connected by a sequence of
single-rank tau-exceptional mutations.  Its sentence

> Moreover, every edge can be realized by a left or right tau-exceptional
> mutation inside `V`.

is stronger than the proof and should be deleted.  The exact proved statement
is:

> The graph whose vertices are saturated chains from `U` to `V` and whose
> edges are nontrivial single tau-exceptional mutations is a connected
> spanning subgraph of `C(U,V)`.

Indeed, an adjacent-pair mutation fixes every wide in the associated chain
except possibly one, so every nontrivial mutation gives an edge of
`C(U,V)`.  Transitivity connects all chain vertices by such edges.  Conversely,
if two chains differ at one rank, their two middle elements lie in the same
rank-two mutation orbit, but they need not be consecutive in that orbit; the
corresponding edge of `C(U,V)` may therefore require several mutations, all
changing only that same rank.

This correction does not affect Corollary 2.2, the two-path uncrossing, the
frozen-rank Hall lemma, or the four-path strengthening in
`2026-07-12-0028-codex-linear-window-four-path.md`.  All those arguments need
only mutation connectivity and the existence of a second middle in every
rank-two interval.

## Proposed ledger changes

- If recording the interval theorem, use the corrected connected-spanning-
  mutation-subgraph formulation above; do not claim that every arbitrary
  one-rank chain flip is one mutation.
- No other proposed change and no ledger edit in this session.
