# Theorems H, I: two of three d = 7 profiles forced commutative

Date: 2026-08-07T22:51:07+09:00
Agent: claude

Same skeleton as Theorem G (round 25): normalize to an `x`-tower, use
the top-degree multilinear form (well defined at top degree), force the
tower to survive (else the filtration collapses), then let cyclicity,
associativity, and `φ`-symmetry kill every noncommutative parameter.

## Theorem H (proved/agent): profile (1,2,1,1,1,1) forces commutative

`L = 6`, `V = ⟨x,y⟩`, thin from `rad²` on.  The mixed-square branch
collapses `rad³` into `rad⁴` (round-25 Step 1 verbatim), so `w = x²`
and `xy ∈ rad³` after shifting `y`.  The QUINTIC
`P(v₁,…,v₅) = φ(v₁⋯v₅)` is well defined (shifts reach degree 6 = 0)
and factors as `P = β(v₁,v₂)β(v₃,v₄)λ(v₅)`, `λ(v) = φ(x⁴v)`.
If `x⁵ = 0` the socle dies (`soc = rad⁵ = k·yx⁴` and
`yx⁴ = (yx)x³ ∈ rad³·x³ ⊆ rad⁶ = 0`), so `κ₅ = φ(x⁵) ≠ 0`.
Cyclicity tests `(x,x,x,x,y)`, `(y,x,x,x,x)`, `(x,x,y,y,x)` force
`φ(x⁴y) = 0`, `b = 0`, `c = 0`: all products of `y` lie in `rad³`.
Associativity: `(xy)x = x(yx)` gives `ξ₁ = ξ₂` AND `η₁ = η₂`
(coefficients of `x⁴, x⁵`); `x(y²) = (xy)y` gives `ξ₃ = 0`,
`η₃ = ξ₁²`.  Then `φ(xy) = φ(yx)` kills the last socle coefficient:
`xy = yx`.  Commutative.  ∎

## Theorem I (proved/agent): profile (1,3,1,1,1) forces commutative

`L = 5`, `V = ⟨x,y,z⟩`, thin middle.  If all pure squares lay in
`rad³`, `β` would be alternating of rank 2 and `rad³ = V·w` lands in
`rad⁴` (each generator kills the surviving product), collapsing the
filtration — so WLOG `w = x²`, and shifts make `xy, xz ∈ rad³`.  The
quartic `Q = κ·β⊗β` (`κ = φ(x⁴)`) with cyclicity kills ALL six mixed
coefficients once `κ ≠ 0`; and `κ = 0` again kills the socle
(`soc = rad⁴ = span{yx³, zx³}` and `yx³ = (yx)x² ∈ rad³·rad² = 0`).
So every product except powers of `x` lies in `rad³ = span{x³, x⁴}`.
Associativity `(vy)x = v(yx)`-type identities force equal
`x³`-coefficients for each commutator pair and `σ₁ = σ₂ = 0` for
`yz, zy`; `φ`-symmetry then equalizes the `x⁴`-coefficients.  All
commutators vanish.  Commutative.  ∎

## d = 7 reduces to (1,2,2,1,1); first evidence it is also commutative

The only remaining `d <= 7` profile is `(1,2,2,1,1)`.  Setup recorded
for next round: the quartic `Q = B∘(μ⊗μ)` where
`B(m,m') = φ(mm')` is a SYMMETRIC bilinear form on the 2-dimensional
middle `rad²/rad³` — the noncommutative modulus is the single number
`δ = B(μ(x,x),μ(y,y)) − B(μ(x,y),μ(x,y))` interacting with the
`V × rad³/rad⁴` pairing (which has a forced 1-dimensional kernel).

Ansatz evidence: the truncated quantum plane
`k⟨x,y⟩/(y², yx − qxy, x²y − λx³, x⁵)` realizes the profile, but
`φ`-symmetry on the pairs `(y, x³)` and `(xy, x²)` forces
`λ(q³−1) = λ(q²−1) = 0` while nondegeneracy of the `y`-row forces
`λ ≠ 0`, so `q = 1`: the symmetric members of the family are exactly
the commutative ones.  Working conjecture: every noncommutative
symmetric local algebra of dimension `<= 7` fails to exist — i.e. the
minimal noncommutative dimension is 8, attained exactly by the
`(1,3,3,1)` family (where Theorem F already closes all cyclic chains).

## Canonical implications

- Ledger: round 26; `d = 7` is one profile away from complete closure;
  the razor's `d <= 8` program now hangs on `(1,2,2,1,1)`, the `d = 8`
  Loewy `>= 5` profiles, and extending Theorem F beyond Ext¹.
