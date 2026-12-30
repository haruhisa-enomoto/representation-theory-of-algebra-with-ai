# OGR refuted; the orbit-local law is exactly the killer marginal

Date: 2026-07-11
Time: 15:28 JST
Agent: claude
Type: counterexample

Owner authorized the OGR proof (2026-07-11, after consolidating row 32). Per
the adversarial checklist (census-artifact laws), the proof attempt began with
a robustness scan on dangerous shapes OUTSIDE the 16-algebra base. The scan
REFUTED the target within the hour, then mapped the true boundary of the
orbit-local phenomenon with three further mixer algebras. Seven new case
configs were added to `subcat.faithful_oracle.FL1_CASES` (now 23; unit test
updated) and to the hypergraph experiment's table; all certificates merged
into `data/faithful-coefficient/faithful_orbit_graded.json` and
`.../faithful_defect_hypergraph_extended.json` (paired results files).

## 1. OGR is FALSE

Witnesses (level-0 orbit content of the cores differs; total core sizes and
full faithful profiles still match):

- `comm_square_tail` (commutative square + tail 4->5; n=18, m=6):
  gamma(K_Q) = [1,1,1,2,1] vs gamma(K_S) = [1,1,1,1,2] on orbits
  [[1],[2,13,10,8],[3,14,11,7],[4,15,18,16,6],[5,12,17,9]] — one core unit
  trades between the last two orbits.
- `crossing_tail` (crossing + tail 3->5; n=18, m=8):
  [2,1,1,1,1,2] vs [1,1,1,1,2,2] — one unit between orbits 1 and 5.
- Also `comm_square_tail2`, `crossing_two_tails` (deeper tails, same failure).
- Contrast: `grid_2x3` (commutative ladder, n=29, strata 1920/1920) passes
  even the FULL orbit grading — the failure is tail-ASYMMETRY, not size.

So the tau-orbit localization of Ringel's core-size theorem is a census
artifact of the original 16 algebras. Row 32 must move to refuted (Lemma R1,
the Ext-form equivalence, stands as proved and remains the clean statement of
what fails). The tails were decisive: `comm_square` and `crossing` pass, their
one-arrow extensions fail.

## 2. What survives — and it is exactly the KILLER marginal

On the same witnesses and mixers (23 algebras total now):

- **Per-orbit killer balance (row 30 core statement): 23/23.** Every tau-orbit
  of every tested algebra has equally many Q-killers and S-killers — including
  `comm_square_tail` (2/2, 2/2, 3/3, 1/1) and `crossing_two_tails` (edge counts
  29 vs 21!) where the level-0 grading fails.
- **Ballot dominance (prefix Q >= S from the projective end): 23/23.**
- **Strict alternation (in-flight charge <= 1): REFUTED** at `grid_2x3` — two
  orbits carry charge 2 (`3[Q] -> 15 -> 26[Q] -> 23[S] -> 12 -> 10[S]`);
  dominance still holds there. Row 30's alternation form must be weakened to
  the ballot form.
- **The addable marginal is NOT orbit-local**: since per-orbit outsider counts
  |X_Q ∩ O| vs |X_S ∩ O| differ at the witnesses (level-0 complement) while
  killer counts match, per-orbit ADDABLE counts differ (e.g. comm_square_tail
  orbit [4,15,18,16,6]: 0 vs 1 addables). Only the global f^1 balances. So the
  orbit-local invariant is the killer count specifically — not f^1, not the
  cores, not the outsiders.

FL1 itself and the per-algebra faithful identity `F_Q = F_S` hold on all 23
(strata up to 1920/1920).

## 3. Why the killer marginal localizes when nothing else does

The kill-transport mechanism is SOURCE-CONFINED: adjacency transport (L10)
and the B-corner unification (B1) move a kill certificate's SOURCE one step
along its own tau-orbit (the victim's orbit never enters), so kill charge is
created, carried, and absorbed within a single source-orbit. Level-0
membership has no such confinement — its canonical transport is Ringel's
SigmaTau, which measurably JUMPS orbits (orbit-swaps at bowtie, crossing,
res7_k2: 8 of 22 core points; certified in the hypergraph JSON transport
fields). This explains the observed split: level-1 killer counts are
orbit-rigid by the geometry of their transport; core counts are not.

## 4. State of the orbit program after this note

- The orbit story is now fully mapped: ONE orbit-local law survives (per-orbit
  killer balance with ballot dominance, 23 algebras), everything else —
  level-0 grading, full grading, addable marginal, strict alternation,
  pointwise transports — is refuted with named witnesses.
- The owner-approved OGR proof target is void; the unique surviving structural
  route to FL1 remains the killer-marginal balance, whose missing lemma is
  charge conservation for source-confined transport (T1/T2/T3, row 30) — the
  route the owner had deprioritized as too technical before OGR briefly
  appeared to offer a cleaner path. Owner redirect needed.

## Proposed ledger changes

- Row 32 (OGR): open -> REFUTED; witnesses comm_square_tail, crossing_tail
  (+ comm_square_tail2, crossing_two_tails); R1 stays proved/agent; add the
  grid_2x3 full-pass contrast.
- Row 30: restate as: per-orbit KILLER balance + ballot dominance
  (verified 23 algebras, GF(2)); strict alternation REFUTED (grid_2x3, charge
  2); note the addable marginal is NOT orbit-local (witnesses); add the
  source-confinement explanation (L10/B1) as the conceptual basis.
- Row 33: rescope — "ranks m and m+1 always orbit-graded" was true only of the
  16-algebra base; refuted in general by the tail witnesses (rank-m failure =
  OGR failure; rank-(m+1) gamma-multisets inherit the core offset). The
  surviving bottom law is row 30's killer marginal.
- Row 34: scope 16 -> 23 algebras (F_Q = F_S per algebra).
- Row 25/26 housekeeping: case library now 23 (subcat.faithful_oracle), unit
  test updated; certificates merged in place.
- Frontier 2: the OGR proof target is closed-refuted; frontier reverts to
  awaiting owner redirect (options: T1/T2 charge-conservation grind despite
  technicality; a different faithful-thread frontier item; or another thread).
- Dead ends: add OGR; strict alternation; orbit-locality of cores/addables;
  "orbit-graded anything beyond the killer marginal".
