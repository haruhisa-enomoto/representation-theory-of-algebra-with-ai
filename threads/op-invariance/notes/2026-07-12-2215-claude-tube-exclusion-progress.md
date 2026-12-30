Date: 2026-07-12 22:15 JST
Agent: claude
Type: proof

# Tube exclusion: m = 3 proved by a three-line length contradiction; general m telescoping mapped; m = 2 is length-feasible (open realization gap)

Corank-4 campaign, round 7 continued. Notation of `...2155` §2:
`A_k = τ⁻ᵏP` (descent chain forced, orbit ends at `A_m ∈ I`), extra middle
`x ∈ N⁻(A₂) ∖ {A₀, A₃}` with `x_j = τʲx`; forced arrows (all by σ-orbit
rotations, proved in `...2155`): descents `A_{k+1} → A_k`, skip-ascents
`A_k → A_{k+2}`, diagonals `A_{1−j} → x_j` and `x_j → A_{2−j}`,
`x₂ | rad P`.

## 1. Case m = 3 (orbit depth 3): EXCLUDED

Three forced inequalities are jointly infeasible:

```text
(c4)  P-defect:        a₀ ≥ 1 + a₁ + ξ₂        (A₁, x₂ ∈ N⁻(P), distinct)
(c5)  I-defect at A₃:  a₃ ≥ 1 + a₂             (descent A₃ → A₂)
(c7)  mesh at A₂:      a₂ + a₁ ≥ a₃ + a₀ + ξ₀  (A₃, A₀, x₀ ∈ N⁻(A₂))
```

Substituting (c4), (c5) into (c7): `a₂ + a₁ ≥ 1 + a₂ + 1 + a₁ + ξ₂ + ξ₀`,
i.e. `0 ≥ 2 + ξ₀ + ξ₂` — contradiction. ∎ (`a = ℓ∘A`, `ξ = ℓ∘x`; the
distinctness `x₂ ≠ A₁` is `x ≠ A₃`, part of "extra middle".)

## 2. General m ≥ 4: telescoping route (mapped, to be written)

The level-k mesh inequalities `a_k + a_{k−1} ≥ a_{k+1} + a_{k−2} + ξ_{2−k}`
telescope to `a₁ + a_{m−2} − a_m ≥ Σ ξ`, and the x-orbit mesh sum gives
the reverse bound `Σ-tube ≥ Σ_{k} a_k`-type inequalities; combining with
the wall defects at `A_m` and at the tube's own injective end
(`ξ_{j₀} ≥ 1 + a_{2−j₀}` via the diagonal arrow `x_{j₀} → A_{2−j₀}`) drives
`a_m ≤ 3 − m < 0` for the full-length tube; TRUNCATED tubes (the x-orbit
hitting `I` early) need the per-truncation bookkeeping — finite cases in
the two parameters (m, tube length). To be written out; no new mechanisms.

## 3. Case m = 2 (B = τ⁻²P injective): LENGTH-FEASIBLE — open gap

The corresponding system admits a solution
(`a₀, a₁, a₂; ξ₀, ξ₁, ξ₂) = (4, 2, 3; 1, 3, 1)` with `x₀ ∈ I`, all
constraints tight. So the m = 2 configuration is NOT excluded by
length-defect arithmetic; either a finer invariant excludes it, or it is
REALIZABLE — in which case the 24-pattern list must be re-examined at
m = 2 decorations (the hook law might acquire corrections there, or the
realized decorations may differ from all 24). MANDATORY next step: a
targeted hunt for an algebra with `P` projective-noninjective,
`τ⁻P`, `τ⁻²P ∈ I`, descent chain, and an extra middle at `τ⁻²P` with
external τ (candidate profile: `ℓP = 4, ℓτ⁻P = 2, ℓτ⁻²P = 3`, simple-ish
`x`). Until settled, the cyclic hook law remains open at exactly this
configuration.

## Status

Cyclic-sector exclusion: 96 → 24 (Lemma X′) → the descent-triangle family,
now excluded at orbit-depth m = 3 (§1), route mapped for m ≥ 4 (§2), OPEN
at m = 2 (§3). Chain sector: DR-component boundary table (fold-free,
codex-repaired). Then descent corrections for D₄, small-L, assembly.

## Proposed ledger changes

None applied without owner instruction.
