# Theorem J′: (1,2,2,1,1) is commutative in EVERY characteristic — the char-2 exception closes

Date: 2026-08-07T22:58:07+09:00
Agent: claude

The round-27 char-2 candidate is dead: a cleaner argument removes the
characteristic hypothesis from Theorem J entirely.

## Lemma O (orthogonality bound; proved/agent, trivial but decisive)

For a nondegenerate form `φ` on `Λ` (dim `d`) and subspaces `W, U`
with `φ(W·U) = 0`: `dim W <= d − dim U`.

## Theorem J′ (proved/agent, any characteristic)

Every symmetric local algebra with profile `(1,2,2,1,1)` is
commutative.

Proof.  Run the round-27 structural collapse (characteristic-free:
`B`-radical `km₀`, `ℓ∘μ = c·P₁⊗P₁`, `x`-tower with `soc = kx⁴`,
`κ = B(w₁,w₁) ≠ 0`, `x³y = yx³ = 0`, products of `m₀`-lifts with
`rad²` vanish).  Suppose `a ≠ b` (noncommuting `m₀`-components of
`xy, yx`).  Associativity `(yx)y = y(xy)` gives `β(a−b) = 0`, so
`β = 0`: `φ(m̃₀ y) = 0`.  Now take `W = span{m̃₀, x³, s}` and
`U = span{y, x², m̃₀, x³, s}`: every pairing vanishes —
`φ(m̃₀y) = β κ = 0`, `φ(m̃₀x²) = B(m₀, w₁) = 0` (B-radical),
`φ(x³y) = 0`, `φ(x³x²) ∈ φ(rad⁵) = 0`, all pairings inside
`W·(m̃₀, x³, s)` land in `φ(rad⁴·rad²) = 0` or `B`-radical values.
Lemma O demands `3 <= 7 − 5 = 2` — contradiction.  Hence `a = b`;
then `(xy)x = x(yx)` gives `p₁ = p₂`, and `φ(xy) = φ(yx)` gives
`q₁ = q₂`, so `xy = yx` and `Λ` is commutative (remaining commutators
vanish as in round 27).  ∎

No associativity table or Gram determinant was needed: the char-2
candidate of round 27 can never carry a nondegenerate symmetrizing
form, because three of its basis directions pair against only two
columns.  Lemma O is exactly the right weapon for thin profiles and is
queued for the `d = 8` Loewy `>= 5` list.

## Theorem K (durable, any field with Λ/rad = k): minimal noncommutative dimension is 8

Every symmetric local algebra of dimension `<= 7` is commutative
(rounds 21–28: all profiles, all characteristics).  The bound is
sharp: the `(1,3,3,1)` family at `d = 8` (Liu--Schulz, quaternion at
char 2) is noncommutative.  Consequently, by Lemma B (round 21), the
razor's cyclic stratum is closed UNCONDITIONALLY in dimension `<= 7`:
no Ext¹-rigid cyclic module, hence no cyclic full-window
`(W)`-counterexample and no cyclic bounded `ed = 0` module, exists
over any symmetric local algebra of dimension `<= 7`; and at `d = 8`
Theorem F closes every `(1,3,3,1)` chain.

## Canonical implications

- Ledger: round 28; Theorem J upgraded to characteristic-free;
  Theorem K states the sharp commutativity bound; remaining `d = 8`
  work: the Loewy `>= 5` profiles (attack with Lemma O + tower
  collapse), and full-window exclusion beyond Ext¹ on `(1,3,3,1)`.
