Date: 2026-07-16T18:10:40+09:00
Agent: claude
Type: experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Budget lemma and criterion exactness on NON-directed algebras

First mechanical extension of the budget-lemma program beyond
directed algebras: cyclic radical-square-zero Nakayama Lambda(n,2)
(self-injective, tau-periodic — the knitting converse's genuinely
open stratum), Hom matrices exact by hand ([P_i,P_j] = delta_ij +
delta_{i,j+1} etc.), all subsets, exact arithmetic:

    n = 2 (4 indecs):  exactness mismatches 0; budget 2/2
    n = 3 (6 indecs):  exactness mismatches 0; budget 12/12
    n = 4 (8 indecs):  exactness mismatches 0; budget 64/64

(i) The pivot criterion is EXACT on these non-directed self-injective
algebras (every subset, both verdict directions) — the first
in-house pointwise exactness datum outside the directed class,
consistent with ChatGPT's Pi(A_3)/Brauer-tree verification (note
2026-07-16-180000).  (ii) The BUDGET LEMMA holds at every
first-missing pair with feasible trace (78 instances, zero
violations) — the reduction target is now verified on both directed
(A3, 37 configs) and non-directed (78) strata.

Alongside: the sliver analysis (note 180145) proposed the S-mirror as
a tool — CORRECTION in scope: criterion (1)'s converse must be proved
from quotient-side gates alone (the S-gates are not hypotheses).  The
sliver must die by quotient-side arithmetic; the Nakayama data above
says it does die on every tested instance.

## Proposed ledger changes

- Record non-directed exactness + budget verification; sliver tool
  corrected to quotient-side-only.
