Date: 2026-07-17T20:16:18+09:00
Agent: codex
Type: synthesis
Strand: representation-directed OP proof simplification
Campaign: complete proof-simplification campaign
Related strands: Hom-matrix closure, AR orbit words, Coxeter cancellation

# Representation-directed OP proof-simplification synchronization

## Synchronized outcome

The owner-authorized proof-simplification campaign is complete.  Claim 124
remains `proved/agent`, independently reproved, for every basic
finite-dimensional representation-directed algebra over an algebraically
closed field.  There is no status or scope upgrade, and universal OP remains
open.

The proof now has two substantive lemmas followed by the Bruhat Subword
Property.

1. For `D=(ind A)-E`, the complementary-basis inverse satisfies
   `M_D^(-1)>=0` exactly when `E` is quotient-closed.
2. For the full AR orbit word, `M_D^(-1)>=0` exactly when `D` is the
   greedy-left reduced support of the element it spells.
3. Passage to `A^op` reverses the word and gives the colexicographically
   maximal greedy-right support.  Bruhat inversion and the Subword Property
   give the common polynomial `sum_(u<=w_A)q^(N-ell(u))`.

The first lemma now uses the elementary AR identity
`K e_X=K^T e_(tau X)` and two-sided Hom rigidity.  Zwara's degeneration
theorem, orbit dimensions, rejective determinants, and the ambient coverage
theorem are no longer load-bearing.  The second lemma packages the former
three sign statements into one greedy complementary-basis theorem and one
first-cancellation identity.  The auxiliary coefficientwise mesh grading is
not needed for claim 124.

## Final evidence package

- campaign audit and saturation record:
  `2026-07-17-195502-representation-directed-op-proof-simplification-audit.md`;
- detailed Zwara-free closure proof:
  `2026-07-17-193457-ar-mesh-two-sided-hom-rigidity-removes-zwara.md`;
- detailed Coxeter compression:
  `2026-07-17-193850-greedy-complementary-basis-proof-compression.md`;
- definitive self-contained proof:
  `2026-07-17-201458-representation-directed-graded-op-definitive-simplified-self-contained-proof.md`;
- correction lineage for greedy-right order and explicit operators:
  `2026-07-17-201157-greedy-right-order-and-self-containment-correction.md`;
- owner-facing report:
  `representation-directed-op-simplified-proof-2026-07-17.html`.

The earlier `2026-07-17-195822-...` and `2026-07-17-201108-...`
self-contained drafts are append-only superseded records.  The definitive
`2026-07-17-201458-...` note is the sole final Markdown entry point.

## Audit and regression

Three independent line-by-line subaudits checked the closure/factor argument,
the ladder and interval-word argument, and the cancellation/Bruhat argument.
The final pass corrected greedy-right from ordinary lexicographic maximality
to colexicographic maximality, explicitly constructed the word
translation quiver, formalized the honest/pruned operators on
`Z^(Delta_0)`, aligned the Hom and word orders, and distinguished plain
transpose coordinates from reversal-permutation conjugation.  No further
mathematical gap was found.

The deterministic fifteen-object nonhereditary `D5` script was rerun.  Its
committed artifacts were unchanged; it again gives 492 compatible AR readings
and 840 closed sets on each side.  Exact small-word enumerations give
`6`, `24`, and `18` positive complementary bases for the `A2`, `A3`, and
`1--0--2` controls.  These are convention checks only.

The campaign tested and rejected as shorter proofs: run splitting without
old-label transport, fixed root configurations, positive distinguished
subexpressions alone, direct pivot induction, bounded braid sorting, and a
global repetition-quiver embedding.  Reproving Iyama strictness directly is
longer.  A targeted literature search found no exact theorem subsuming the
representation-directed result; Oppermann--Reiten--Thomas covers the
hereditary path-algebra setting.

## Canonical state changes

- Add claim 125, two-sided Hom rigidity from AR-mesh symmetry, at
  `proved/agent` status.
- Update claim 93 to depend on claim 125 and Iyama factor strictness; retain
  Zwara as checked historical alternative evidence, not as a status component.
- Present claim 123 canonically as the greedy complementary-basis theorem,
  defining greedy-right by reversal/colexicographic maximality; preserve the
  former automaton notes as detailed proof lineage.
- Add the definitive proof, report, and this synchronization note to claim
  124 without changing its statement or status.
- Set `Active mode: none`, set `Active state: none`, remove `ACTIVE.md`, and
  retain the thread as active because universal OP remains open.

## Proposed ledger changes

- Apply the canonical state changes above and synchronize `LEDGER.md`,
  `CLAIMS.md`, and `threads/INDEX.md` through this note.
- Record that the simplification campaign is complete and no OP proof
  campaign is currently active.
