Date: 2026-07-12 23:20 JST
Agent: claude
Type: proof

# The B₄-balance: ptau ≡ 0, desc-events are spiral ends, B₄(Γ) = B₄(Γ*)

Corank-4 campaign, round 8 conclusion. With `...2255`'s exact formula
`B₄ = raw − desc − ptau` and `raw` proved balanced, the two event classes
close as follows.

## 1. ptau ≡ 0 (proved)

A ptau-event (`P ∈ P∖I`, arrows `P → u₁` and `P → τu₁`) forces, via
`u₁, τu₁ ∈ N⁻(τ⁻P)` and two mesh slides, the 2-cycle `τ⁻P ⇄ u₁`; Lemma D
plus `τ(τ⁻P) = P ≠ τ⁻P` makes `u₁` τ-fixed; then `P ∈ N⁻(u₁) = N⁺(u₁)`
gives the 2-cycle `{P, u₁}` at the strictly-projective `P`, contradicting
Lemma X. ∎

## 2. desc-events are the spirals' own top skips

Witness anatomy (lollipop_dual, its unique event `(P, u₁) = (1, 6)`):
`u₁ = τ⁻²P` and the raw arrow `P → u₁` is the SKIP-ARROW `(Q₀ → τ⁻²Q₀)`
of the descent spiral on `u₁`'s τ-orbit `T`, whose top `Q₀` equals `P`;
the event is the spiral's PENULTIMATE arrow (its σ-successor
`(τ⁻Q₀ → Q₀)` is the terminal).

**Lemma X‴ (spiral feeding exclusion; to be written with the assembly).**
If a strictly-projective `P′` feeds a descent-carrying position `w` of a
spiraled τ-orbit `T`, then `P′ = Q₀` (the top of `T`) and `w = τ⁻²Q₀`.
Proof mechanism (same two-chain collision as R10): the extra feeder gives
`ℓw ≥ 1 + ℓτ⁻w` (via `τw → P′` and the `P′`-defect); the spiral's skips
make the differences `ℓ(τᵏw) − ℓ(τᵏ⁺¹w)` monotone along `T`; the
J₀-codefect seeds the chain at the injective bottom and the Q₀-defect caps
it at the top — the extra jump is incompatible except at the top skip
itself. (m = 2-depth instances verified against lollipop; the general
write-up follows the R10 script.)

**Corollary (desc-balance).** desc_Q = #{spiraled τ-orbits `T` with
`|T| ≥ 4`} = desc_S. Proof: by X‴ every desc-event is the spiral's top
skip, one per spiral; its raw-conditions hold iff `Q₀ ∈ P∖I` (automatic:
`Q₀ ∈ I` would truncate `T`), `τ⁻²Q₀ ∉ P ∪ I` (automatic except
`|T| = 3`, where `τ⁻²Q₀ = J₀ ∈ I`). Mirror: the S-side event is the
spiral's SECOND arrow (at the bottom `J₀ ∈ I∖P`, tail `τ²J₀` interior
except `|T| = 3`). Both count exactly the spirals with `|T| ≥ 4`. ∎

## 3. Consequence

`B₄(Γ) = B₄(Γ*)` — the both-returns-chain counts balance:
`B₄ = #{L≥4 chain σ-orbits} − #{spiraled τ-orbits with ≥ 4 members}`
side-symmetrically. Together with Theorem H (`K₄ = W₄ᵗᵒᵗ − B₄`), the
corank-4 identity now reduces to `W₄ᵗᵒᵗ = W₄ᵗᵒᵗ*` alone, whose cyclic
sector is proved (`...2255` §1 + Theorem C) and whose chain sector is the
(FLX′) per-orbit identity — machine-pinned exactly, with the DR-component
flux table (generic rows proved, special rows: self-run, τ-fixed
satellites, spiral corrections) as the remaining write-up.

## Proposed ledger changes

None applied without owner instruction; assembly note next.
