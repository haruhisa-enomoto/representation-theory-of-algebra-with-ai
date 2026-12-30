# Stratum P-29: the left trace kills the defect from the right; locked lines live in l(𝔷')

Date: 2026-07-29T10:23:52+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Setting: `id(_A A) = 2`; `γ² ∈ Ext²_{mod-A}(DA, A) ≠ 0` (claim 11);
`End(DA_A) ≅ A` via `a ↦ a⋆ = D(ρ_a)`, `ρ_a : x ↦ xa` (claim 23 /
AA6); `𝔞 = r-ann_A(γ²) = {a : γ² ∘ (a⋆) = 0}`;
`𝔷 = tr_{E(A_A)}(A)` (right trace, claim 31),
`𝔷' = tr_{E(_A A)}(A)` (left trace); `l(𝔷') = {x ∈ A : x𝔷' = 0}`;
`J⁰ = E(_A A)`. Claim 24(d)/AA6 gives on any counterexample a
locked socle line `U_S ⊆ soc(_A A)` with `U_S·𝔞 = 0` and
`U_S·D(P') = 0` for `P' ∈ 𝒫₀`. This stratum feeds the trace theory
of claims 31–36 into `𝔞`.

## Theorem II12 (the left trace lies in the defect annihilator)

Every `z' ∈ 𝔷'` has: `z'⋆ ∈ End(DA_A)` factors through the
projective right module `D(J⁰)`. Consequently precomposition with
`z'⋆` kills `Ext^i(DA, M)` for every right module `M` and every
`i ≥ 1`; in particular `γ² · z' = 0`. Hence

  `𝔷' ⊆ 𝔞 = r-ann_A(γ²)`,

and the defect class is a bimodule over the two stable quotients:
`𝔷·γ² = 0` (claim 31(a), left action) and `γ²·𝔷' = 0` (new, right
action) — `γ²` is an `(A/𝔷, A/𝔷')`-bimodule.

Proof. Write `z' = h(1)` for some left-linear `h : J⁰ → A` and let
`ι' : A → J⁰` be the envelope. For `x ∈ A`:
`h(ι'(x)) = h(x·ι'(1)) = x·h(1) = xz'`, so `ρ_{z'} = h ∘ ι'`.
Applying `D`: `z'⋆ = D(ρ_{z'}) = D(ι') ∘ D(h)` factors through
`D(J⁰)`, which is projective (dual of a left injective). For any
class `ξ ∈ Ext^i(DA, M)`, `i ≥ 1`:
`ξ ∘ z'⋆ = (ξ ∘ D(ι')) ∘ D(h)` and `ξ ∘ D(ι') ∈ Ext^i(D(J⁰), M)
= 0`. ∎

## Theorem II13 (left mirror of claim 35; direct proof)

For any f.d. algebra: `l(𝔷') = 0` ⟺ `E(_A A)` is torsionless ⟺
`E(_A A)` is projective ⟺ `domdim(_A A) ≥ 1`. Moreover (mirror of
claim 32(a)): `e_v ∈ 𝔷'` iff the left projective `Ae_v` is
injective.

Proof. Mirror the claim-35 proof verbatim (essentiality of `A` in
`J⁰`, evaluation map into `A^N`, injective submodule of a free
module splits); the claim-32(a) argument mirrors likewise
(a left proj-injective `Ae_v` is a summand of `J⁰`, and the
component projection composed with the inclusion `Ae_v ⊆ A`
evaluates `1 ↦ e_v`; conversely `e_v = h(1)` makes `Ae_v` a summand
of a quotient... exactly as in the right-side proof of claim 32(a)).
No appeal to Müller symmetry is needed. ∎

## Corollary II13.1 (new pins on the locked line)

On a GSC counterexample with `id(_A A) = 2` (so `domdim = 0` on both
sides by claim 22 + Müller, hence `r(𝔷) ≠ 0` and `l(𝔷') ≠ 0`):

1. `U_S·𝔷' = 0`, i.e. `U_S ⊆ l(𝔷') ∩ soc(_A A)`.
2. `U_S` avoids left proj-injective columns: `U_S·e_v = 0` whenever
   `Ae_v` is injective (from `e_v ∈ 𝔷'`).
3. In reachability coordinates: `R ⊇ (l(𝔷'))^⊥ ≅ D(A/l(𝔷'))`
   inside `DA` — the locked quotient `q : DA ↠ S` factors through
   `D(l(𝔷'))`.

Proof. (1) `𝔷' ⊆ 𝔞` (II12) and `U_S·𝔞 = 0` (AA6.1). (2) is (1)
plus II13. (3): `Σ_{z' ∈ 𝔷'} im(z'⋆) = Σ_{z'} (ker ρ_{z'})^⊥ =
(∩_{z'} ker ρ_{z'})^⊥ = (l(𝔷'))^⊥`, and `R ⊇ Σ_{z' ∈ 𝔷'} im(z'⋆)`
since `𝔷' ⊆ 𝔞`. ∎

Remark (sanity): if `l(𝔷') = 0` then (3) gives `R = DA`, hence
Gorenstein by claim 23(b) — consistent with II13 + claim 22, which
already exclude `domdim ≥ 1` on a counterexample. The new content is
strictly the pins (1)–(2) on the battlefield `l(𝔷') ≠ 0`.

## What this changes

The locked-simple hunt (AA6 frontier 2) now reads: a counterexample
at `id(_A A) = 2` carries a simple left socle line

  `U_S ⊆ l(𝔷') ∩ soc(_A A)`, `U_S·𝔞 = 0`, `U_S·D(P') = 0`
  (`P' ∈ 𝒫₀`), `U_S·e_v = 0` for every left proj-injective column,

with `𝔷' ⊆ 𝔞` an explicitly computable lower bound for `𝔞`. Killing
GSC at `n = 2` through this route now needs: show that on every
`id(_A A) = 2` algebra, `soc(_A A) ∩ l(𝔷')` cannot support a line
annihilating both `𝔞` and `D(𝒫₀)` — or exhibit the extra
witness-origin constraint that separates counterexamples from
Gorenstein algebras carrying "fake locks".

## Frontier

1. Compute the lock data (`γ²`, `𝔞`, `𝒫₀`, `R`, locked lines) on
   the 9 Gorenstein `id = 2` calibration anchors: do fake locks
   exist on Gorenstein algebras? If never, the coverage criterion
   is plausibly an equivalence and deserves a direct attack; if
   sometimes, the lock needs the witness-origin supplement.
2. Characterize `𝔞` exactly: which `a` have `ρ_a` factoring through
   a left module `X` with `Ext²(D(X), A) = 0`? (`𝔷'` is the
   `X = J⁰` case; `𝒫₀`-traces are the `X = D(P')` case — unify.)
3. Cross pin (1) with claim 16 anatomy and the claim-24(d) socle
   structure.
