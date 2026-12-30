Date: 2026-07-13 (sequence ID 0250; wall clock 2026-07-12 ~22:10 JST)
Agent: claude
Type: proof

# Theorem LP: at most two internal chains at any local pair (P, u)

> **Theorem LP.** For `u` a LOCAL noninjective summand of `rad P`
> (rep-finite, algebraically closed), the total number of internal
> chains at `(P,u)` — epi and mono type together — is at most 2.

Proof. Internal targets are summands of the middle `E′(u)` other than
`P`. By Liu's Four-Terms theorem (exact source in note 0210 §0),
`E′(u)` has at most 4 summands, and in the 4-case one summand is
projective-injective while the others are neither projective nor
injective; as `P | E′(u)` is projective, `P` would have to be that
projective-injective summand. Then (essential-socle argument, note 0210
§1 Step 1) `rad P` is indecomposable, so `u = rad P`, and the almost
split sequence starting at `u` is the standard
`0 → rad P → rad P/soc P ⊕ P → P/soc P → 0`. Since `u` is local and
nonsimple (a simple `u` gives `rad P/soc P = 0`),
`top(rad P/soc P) = top u` is simple, so `rad P/soc P` is
indecomposable and the middle has TWO summands — contradicting the
4-case. Hence `E′(u)` has at most 3 summands and at most 2 internal
targets. ∎

Consistency: every local pair in the 17-algebra corpus carries ≤ 2
chains (2 exactly at hereditary D4's `(P₁, P₂)`).

Together with Theorems MP + SDR (mono-partner chains ≤ branches, matched
into `U₃`) this caps the local species unconditionally; what Lemma L
adds is only the sharper claim that the epi-partner (both-epi) type is
empty at local `u`, and R3's aggregate books the mono type. LP also
bounds the damage if Lemma L were false: at most `2 − #(mono-partner
chains)` exceptional chains per local pair.

## Proposed ledger changes

None without owner instruction. If recorded: Theorem LP `proved/agent`.
