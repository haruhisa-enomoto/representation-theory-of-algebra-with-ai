# (ETA): the non-nilpotent dual loop — x²-lemma proved, trace skeleton complete modulo FFR

Date: 2026-08-08T00:23:40+09:00
Agent: claude

`Λ = T(V)/(R)` finite-dimensional quadratic over `k^r`, loop
`x ∈ e_vVe_v`, dual `η = x* ∈ e_vE₁e_v` in `E = T(V*)/(R^⊥)`.

## The sharpened conjecture

```text
(ETA): if Λ is finite-dimensional and Koszul, the dual loop η is
NOT nilpotent in E:  η^i ≠ 0 for all i.
```

(ETA) ⟹ (EC-Koszul): `η^i ≠ 0` forces `e_vE_ie_v ≠ 0` for all `i`.
Equivalent finite form: `x*^{⊗i} ∉ Σ_a V*^{⊗a}R^⊥V*^{⊗b}` — pure
finite linear algebra once `Λ_j = 0` (`j > ℓ`) and Backelin
distributivity are imposed. Calibrations: `E = T(V*)` (dual of
`Λ = k ⊕ V`): loops non-nilpotent ✓; round-40 variant 2
(`x²−ab, xa, bx`): `K₃`-corner element `x³ − xab − abx` computed,
`x`-pure coefficient 1, so `η³ ≠ 0` there ✓ — the mechanism that
kills `x` in `Λ` (mixed relation `x² ≡ ab`) is exactly what keeps
`η` alive in `E`.

## Lemma (x²-relation lemma; PROVED, no Koszul hypothesis)

If `T(V)/(R)` is finite-dimensional with a loop `x`, then some
defining relation has nonzero `x⊗x`-coefficient; equivalently
`η² ≠ 0` in the quadratic dual.

Proof. Suppose no relation has `x⊗x`-coefficient. Claim by
induction: `x^{⊗i} ∉ Σ_a V^{⊗a}RV^{⊗b} =: W_i`, so `x^i ≠ 0` in
`Λ_i = V^{⊗i}/W_i`. An element of `W_i` is a sum of terms
`u ⊗ ρ ⊗ u'` with `ρ ∈ R`; its `x^{⊗i}`-coefficient is a sum of
(coefficients of `x`-powers in `u, u'`)·(`x⊗x`-coefficient of `ρ`)
`= 0`. So `x^{⊗i}` has zero image-coefficient while having
coefficient 1 in itself: `x^{⊗i} ∉ W_i` for every `i` — `Λ` is
infinite-dimensional, contradiction. ∎

So `(ETA)` holds through `N = 2` always; a nilpotent dual loop needs
`η^N = 0` with `N ≥ 3`.

## The trace skeleton over `E` (complete modulo one lemma)

Key structural facts (proved):

1. `E` has FINITE GLOBAL DIMENSION: the Koszul complex
   `0 → E⊗D(Λ_ℓ) → ⋯ → E⊗D(Λ₁) → E → ⊕T → 0` is exact (`E` Koszul,
   `E^! = Λ`), has length `ℓ = Loewy length of Λ < ∞`, and its terms
   are FINITELY GENERATED free (`Λ_i` finite-dimensional). So every
   graded simple over `E` has a finite f.g. free resolution, and
   `gldim E ≤ ℓ`.
2. `[E,E]₁` is the OFF-DIAGONAL part of `E₁`: degree-1 commutators
   come from `[E₀, E₁]` with `E₀ = k^r`, and `[e_u, ζ]` kills the
   diagonal (loop) components. A loop class `η ≠ 0` is NEVER in
   `[E,E]₁`.
3. Hattori–Stallings: `tr(η·|E) = η mod [E,E]` in degree 1.

Skeleton: suppose `η^N = 0`. The filtration
`E ⊇ ηE ⊇ ⋯ ⊇ η^N E = 0` is by graded right ideals; `η` maps each
layer into the next, so the induced endomorphism on every layer
`η^iE/η^{i+1}E` is zero. If each `η^iE` admits a finite f.g. free
resolution (FFR), the HS trace is defined and additive along the
filtration:

```text
η ≡ tr(η·|E) = Σ_i tr(0 | η^iE/η^{i+1}E) = 0  mod [E,E],
```

contradicting fact 2. Hence `η` is not nilpotent: (ETA), hence
(EC-Koszul), hence graded EC on the whole Koszul stratum.

## The one remaining gap

```text
(FFR-η): over a Koszul algebra E with finite-dimensional dual, each
right ideal η^iE has a finite resolution by f.g. graded free modules.
```

`pd(η^iE) ≤ ℓ` is automatic (gldim); the issue is FINITE GENERATION
of syzygies — `E` need not be noetherian (`T(V*)` already is not),
so this is not free. This is precisely the hypothesis pattern of
Lenzing's theorem (nilpotent elements of rings of finite global
dimension lie in `[R,R]`; Math. Z. 1969 — LOCATOR TO FETCH: exact
hypotheses; if Lenzing's proof works for locally finite graded
rings with FFR simples, (ETA) follows verbatim). Fallback: prove
(FFR-η) directly from Koszul structure (η^iE is generated in the
single degree i; candidate: relate ann(η^i) to the finite Koszul
complex), or fight the finite linear-algebra form at each `N ≥ 3`.

## Why this is the right stratum: the anchor-kill is ABSENT

The campaign's recurring obstruction (rounds 33, 42: stabilization
kills the trace anchor; Postnikov boundary at infinity) does not
exist here: over `E` the resolutions are FINITE (gldim < ∞), so the
HS trace needs no stabilization. The Koszul stratum is exactly where
the ILP mechanism runs at full strength on the DUAL side.

## Canonical implications

- Ledger: round 44; (ETA) formulated with the x²-lemma proved
  (`N = 2` closed unconditionally), the trace skeleton complete
  modulo (FFR-η), Lenzing locator queued. A proof of (FFR-η) yields
  a NEW EC theorem stratum (all Koszul algebras) strictly beyond
  GSZ monomial / LM special biserial.
