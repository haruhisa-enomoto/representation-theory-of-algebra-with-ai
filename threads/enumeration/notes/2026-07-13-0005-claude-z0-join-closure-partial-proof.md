Date: 2026-07-13 00:05 JST
Agent: claude
Type: proof

# Z0 join-closure: direction 1 proved; direction 2 reduced to one residual configuration

Sharpens the n!-conjecture handle of note `2026-07-12-2150` (P1), using
the technique of capped-T2 Lemma 4′ (note 2026-07-12-2345 §2).
Hereditary linear A_n coordinates (NOTE3): Z0(β) has columns
Z_d = E_d ∩ (s_d, d]. CLAIM (verified-computationally n ≤ 7): if
Z0(β) = Z0(γ) columnwise then Z0(β ∨ γ) = Z0(β).

## Proved: Z_d ⊆ Z0_d(δ), δ = β ∨ γ (direction 1, all columns)

Let a ∈ Z_d; then a ∈ E_β ∩ E_γ ⊆ E_δ and a > s_β, a > s_γ. It
suffices to produce a δ-stopper < a. If γ_{s_β} ≤ d−1 then
δ_{s_β} = d−1 is one. Otherwise s_β ∈ E_γ; then s_β ≤ s_γ, for
s_β > s_γ would put s_β ∈ E_γ ∩ (s_γ, d] = Z_d ⊆ E_β, contradicting
β_{s_β} = d−1; and s_β ≠ s_γ since γ_{s_β} ≥ d. Now for the row
s_γ (> s_β): if β_{s_γ} ≤ d−1 then δ_{s_γ} = d−1 is a δ-stopper, and
s_γ < a because a ∈ Z_d ⊆ (s_γ, d]. If β_{s_γ} ≥ d then
s_γ ∈ E_β ∩ (s_β, d] = Z_d ⊆ E_γ, contradicting γ_{s_γ} = d−1. ∎

## Direction 2 (Z0_d(δ) ⊆ Z_d): three of four subcases closed

Let a ∈ E_δ ∩ (s_δ, d], wlog a ∈ E_β, t := s_δ < a.
(i) If β_t = d−1: s_β ≤ t < a gives a ∈ Z_d. ∎
(ii) Else γ_t = d−1, β_t ≤ d−2. If a ∈ E_γ: s_γ ≤ t < a gives
     a ∈ Z_d. ∎
(iii) Else γ_a ≤ d−1. DESCENT STEP 1 (column c := β_t + 1 ≤ d−1): row
     t is a β-stopper at c, and t ∈ E_c(γ) (γ_t = d−1 ≥ c; t ≤ c).
     If t > s_c(γ): t ∈ Z_c ⊆ E_c(β) forces β_t ≥ c = β_t + 1,
     absurd. ∎  So γ has no stopper < t at column c.
     DESCENT STEP 2 (column c′ := γ_a + 1 ∈ [a, d]): row a is a
     γ-stopper at c′ and a ∈ E_{c′}(β) (β_a ≥ d ≥ c′).
     If a > s_{c′}(β): a ∈ Z_{c′} ⊆ E_{c′}(γ) forces γ_a ≥ c′ =
     γ_a + 1, absurd. ∎  So β has no stopper < a at column c′.
     Additionally, if a ≤ c (= β_t + 1) and Z_c = ∅ arises with
     s_c(γ) = ∞: a ∈ E_c(β) ⊆ [1, s_c(β)] ⊆ [1, t] < a, absurd. ∎

(iv) RESIDUAL CONFIGURATION (the only unproved case): γ_t = d−1,
     β_t ≤ d−2, γ_a ≤ d−1, together with the two derived facts
     "γ has no stopper < t at column β_t + 1" and "β has no stopper
     < a at column γ_a + 1". The machine says this configuration
     never coexists with full Z0-equality (join-closure holds
     exhaustively n ≤ 7), so a further descent (iterating steps 1–2
     on the derived stopper-free windows, columns strictly decrease)
     should close it; the bookkeeping for the well-founded chase is
     the remaining work. Note the exact analogue in capped-T2's
     Lemma 4′ closed because the α-code carries per-column maximality
     (candidates-empty leverage), which Z0-equality supplies only
     through direction 1's argument — the residual case is where the
     two invariants genuinely differ.

## Proposed ledger changes

- Row 14: direction 1 proved/agent; direction 2 proved except the
  residual configuration (iv) — status "partial proof + exact residual
  case identified"; evidence this note.
