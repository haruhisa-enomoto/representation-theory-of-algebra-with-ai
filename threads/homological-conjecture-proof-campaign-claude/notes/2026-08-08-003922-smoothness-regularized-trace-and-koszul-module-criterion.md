# Smoothness of E, the zero regularized trace, and the Koszul-module FFR criterion

Date: 2026-08-08T00:39:22+09:00
Agent: claude

Continuation of round 45; target (FFR-η). Also: CDC (census claim
45, read verbatim) re-examined as a pivot candidate — Cartan
determinant conjecture, open, isolated; no better proof leverage
than EC's current reduction, so no pivot (pivot rule).

## 1. E is homologically smooth (proved)

For Koszul `E` with `E^! = Λ` finite-dimensional, the BIMODULE
Koszul complex `⋯ → E ⊗₀ D(Λ_i) ⊗₀ E → ⋯ → E ⊗₀ E → E → 0` is
exact of length `ℓ = LL(Λ)` with FINITELY GENERATED free bimodule
terms (`Λ_i` fin-dim). So `E` is perfect over `E ⊗ E^op`: smooth of
Hochschild dimension `≤ ℓ`, and `HH_*(E)` is computed by a finite
complex with degreewise-finite terms. (ETA) is thereby the
noncommutative-graded analogue of "smooth ⟹ reduced": regular
commutative rings have no nilpotents; (ETA) says smooth Koszul
algebras with fin-dim duals have no nilpotent LOOPS.

## 2. Sharpened no-go: the canonical regularized trace is identically zero (proved)

For any f.g. `M ⊆ E` stable under left multiplication `λ_η`, the
smooth resolution gives the canonical finite free resolution
`M ⊗₀ D(Λ_•) ⊗₀ E → M` (infinite rank, degreewise finite) with the
CANONICAL lift `λ_η ⊗ 1 ⊗ 1`. Every diagonal entry of this lift is
ZERO (`λ_η` strictly raises the coefficient grading), so the naive
trace along this resolution is 0 — for EVERY module, including
`M = E`, where the rank-one resolution `[E]` gives trace `η ≠ 0`.
Conclusion: for infinite-rank resolutions the HS trace is
RESOLUTION-DEPENDENT even among canonical choices; the comparison
homotopy has infinite support and shifts the value by exactly the
round-45 ladder. No regularization scheme on infinite-rank
resolutions can work; (FFR-η) is irreplaceable for the trace route.

## 3. FFR criterion via module Koszul duality (proved) and where ηE fails it

If `M` is a KOSZUL (linear-resolution) `E`-module, its dual
`M^∨ = ⊕_i Tor_i^E(M,T)`-space is a graded module over `E^! = Λ`;
since `Λ` is finite-dimensional (noetherian), `M^∨` f.g. ⟺ `M^∨`
finite-dimensional ⟺ `Tor_i(M,T) = 0` for `i ≫ 0` with finite
dims — i.e. FFR for `M` is EQUIVALENT to finite-dimensionality of
its Koszul dual over the noetherian side. This moves (FFR-η) to the
noetherian side of the duality — real leverage — but `ηE` need not
be a Koszul module: the loop module `X_η` (Λ-side shadow) has
`Ω¹` generated in degrees 1 AND 2 whenever `x·Λ₁ ⊄ (other
arrows)·Λ₁` — nonlinear first syzygy. The gap is now: extend the
criterion from Koszul modules to modules with FINITELY many linear
strands (each strand dualizes to a f.g. Λ-object; `ηE` plausibly
has ≤ 2 strands, matching the two-generator-degree structure).

## Standing queue

- (FFR-η) via strand decomposition (above) or graded coherence of
  Koszul duals of fin-dim algebras (Piontkovski — locator to fetch).
- The full non-Koszul case: realizability/(EC-A∞) (rounds 41–42).

## Canonical implications

- Ledger: round 46; smoothness of `E` proved (new structural fact),
  regularized-trace no-go sharpened (all infinite-rank canonical
  traces vanish identically), FFR criterion for Koszul modules
  proved with the exact point of failure for `ηE` located (strand
  count); CDC pivot declined under the pivot rule.
