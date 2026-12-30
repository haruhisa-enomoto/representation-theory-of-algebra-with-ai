# Theorem G: symmetric local algebras of dimension <= 6 are commutative; d <= 6 closed

Date: 2026-08-07T22:47:04+09:00
Agent: claude

The last open `d = 6` profile was `(1,2,1,1,1)` (Loewy length 5,
`V = ⟨x, y⟩`, `rad²/rad³ = kw`, `rad³/rad⁴` and `soc` one-dimensional).

## Theorem G (proved/agent): profile (1,2,1,1,1) forces commutative

Step 1 (normalization).  Some pure square survives: if
`x², y² ∈ rad³` with `xy ∉ rad³`, then every degree-3 product
(`x·xy = x²y`, `y·xy = (yx)y`, `xy·x`, `xy·y`) lands in `rad⁴`, so
`rad³ = rad·rad² ⊆ rad⁴`, collapsing the profile.  Hence WLOG
`w = x²`, and replacing `y ↦ y − ax` makes `xy ∈ rad³`; write
`yx ≡ b x²`, `y² ≡ c x²` mod `rad³`.

Step 2 (quartic form).  For Loewy length 5 the quartic
`Q(v₁,…,v₄) = φ(v₁v₂v₃v₄)` IS well defined on `V` (any lift shift
raises total degree to 5) and cyclic.  It factors:
`Q = κ·β⊗β` with `β` the degree-2 coefficient matrix
(`β(x,x)=1, β(x,y)=0, β(y,x)=b, β(y,y)=c`) and `κ = φ(x⁴)`.
If `κ ≠ 0`, cyclic invariance forces `b = c = 0` (test `(x,x,x,y)`
gives `b = 0`, then `(x,y,y,x)` gives `c = 0`).

Step 3 (`κ = 0` is impossible).  Then `x⁴ = 0`.  If `x³ ∉ rad⁴`:
`soc = rad⁴ = rad·rad³ = k·yx³`, but
`yx³ = (yx)x² ∈ (bx² + rad³)x² ⊆ kx⁴ + rad³rad² = 0` — socle dies.
If `x³ ∈ rad⁴`: every degree-3 product lies in `rad⁴` (each contains
`x²`-factors deep enough), so `rad³ ⊆ rad⁴` collapses.  Contradiction
either way, so `κ ≠ 0` always.

Step 4 (associativity kills the last parameters).  With `b = c = 0`
write `xy = ξ₁x³ + η₁x⁴`, `yx = ξ₂x³ + η₂x⁴`, `y² = ξ₃x³ + η₃x⁴`.
Associativity: `(xy)x = ξ₁x⁴` and `x(yx) = ξ₂x⁴` force `ξ₁ = ξ₂`;
`x·y² = ξ₃x⁴` and `(xy)y = 0` force `ξ₃ = 0`.  Symmetry of `φ`
(`φ(xy) = φ(yx)`) then gives `(η₁ − η₂)κ = 0`, so `η₁ = η₂` and
`xy = yx`.  The generators commute, so `Λ` is commutative.  ∎

Instructive near-miss (recorded deliberately): before imposing
associativity, the configuration `ξ₁ ≠ ξ₂` admits a chain step with
`f(1) + f(0) = m` — an Ext¹-rigid cyclic module.  The f-machinery
alone cannot exclude it; ASSOCIATIVITY of the multiplication table
does.  This confirms the round-19 assessment that exclusion must come
from the multiplication table, and shows exactly how it enters.

## Corollary 1 (durable): every symmetric local algebra of dimension <= 6 is commutative

All `d <= 6` profiles are now forced commutative: Loewy `<= 3`
(round 21), Loewy 4 via the triple-form criterion (rounds 22–23:
`(1,2,2,1)`, `(1,n,1,1)`), `k[x]/xⁿ`, and `(1,2,1,1,1)` (Theorem G).
Sharpness: at `d = 8` the `(1,3,3,1)` family (Liu--Schulz, quaternion)
is noncommutative; `d = 7` is decided by the three remaining profiles
`(1,2,2,1,1)`, `(1,2,1,1,1,1)`, `(1,3,1,1,1)`.

## Corollary 2 (durable): the d <= 6 stratum of the razor is closed

By Lemma B (round 21), over every symmetric local algebra of dimension
`<= 6` no cyclic module `Λ/uΛ` is Ext¹-rigid.  In particular no cyclic
full-window `(W)`-counterexample and no cyclic bounded `ed = 0` module
exists in dimension `<= 6` — the first complete dimension stratum of
the program originally planned as a Groebner computation, closed
entirely by hand.

## Canonical implications

- Ledger: round 25; `d <= 6` complete.  Next: the three `d = 7`
  profiles (same toolkit: quartic/quintic forms + associativity), then
  `d = 8` thin profiles and the `(1,3,3,1)` chain census beyond
  Theorem F's Ext¹ statement.
