Date: 2026-07-12 21:50 JST
Agent: claude
Type: computation

# The n! minimal-middles conjecture: fiber structure and refuted parameterizations

Progress on frontier P5 (= pretorsion-partner row 33's open n!
conjecture: #distinct Z_min(T) = #distinct Z0(β) over T ∈ L_Q(kA_n
linear) equals n!). Coordinates of NOTE3 (pretorsion note
2026-07-11-1810): Z0(β) has columns E_d ∩ (s_d, d], E_d = {a ≤ d :
β_a ≥ d}, s_d = min{a : β_a = d−1}. All computations exhaustive over
all (n+1)!·… full β-ranges, inline (scratch-level, reproducible from
the formulas; no recorded artifact needed for these negative results).

## Findings

(P1) MAX-CLOSURE (new structural lemma, verified-computationally
     n ≤ 7): every fiber of β ↦ Z0(β) is closed under coordinatewise
     join; hence each Z0-value has a canonical maximal representative
     β*(Z0), and #Z0-values = #max-representatives. This is the exact
     analogue of the key join-closure lemma in the Bell theorem's proof
     (NOTE3 §6 Lemma 4) — but for the FULL Z0, not the α-code.
     A hand-proof attempt reduces all but one case to single-column
     bookkeeping; the residual case (δ-stopper coming from the
     γ-stopper while a ∉ E_d(γ), a < s_d(β)) is NOT refutable
     column-locally and seems to need cross-column input — recorded so
     the next attempt starts there.

(P2) Fibers are NOT min-closed (n ≥ 3) and NOT staircase-connected to
     their max (single-coordinate raises can exit and re-enter the
     fiber), so the fiber is genuinely non-convex; naive "raise until
     stuck" does not characterize β*.

(P3) REFUTED parameterizations (each has the right total n! but is not
     a bijection — do not retry):
     - max-representatives = {β : β_a ≥ a for all a} ("no born-dead
       rows"): FALSE from n = 3 ((2,3,2) is a max-rep with a born-dead
       row; (2,2,3) is born-dead-free but not a max-rep);
     - "every fiber contains exactly one born-dead-free β": FALSE from
       n = 3 (counts range 0..20 at n = 7);
     - the column-size vector (|Z0_d|)_d ∈ ∏[0, d−1]: neither injective
       nor surjective from n = 3;
     - uniform prefix-branching of max-reps in the β-order: branching
       factors at depth 1 already vary (3 or 4 at n = 5).

## Proposed ledger changes

- Frontier P5: add the max-closure lemma (P1) as the working handle
  (prove it, then characterize max-representatives), and the dead-end
  list (P3) as binding.
