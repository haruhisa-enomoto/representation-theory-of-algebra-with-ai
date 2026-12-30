Date: 2026-07-12 18:50 JST
Agent: claude
Type: proof

# Lemma T4: the double-hook identity B₄(Γ) = B₄(Γ*) via σ-orbit position symmetry

Claude corank-4 campaign. This supplies the "genuine aggregate wall-orbit
proof" that `2026-07-12-1817-codex-acyclic-marked-hook-reduction.md` §4
correctly demanded for one of its two open reversal identities: the count of
rigid double configurations (their (B); = the FBOTH family of my
`2026-07-12-1840-...` §4 table, = the both-returns chains). The other
identity (`W₄ = W₄*`) remains the campaign wall; §3 reformulates it in the
same coordinates.

## 1. σ-orbits of arrows

For a finite loop-free translation quiver let `σ` act on arrows by
`σ(u → v) = (τv → u)` (defined iff `v ∉ P`; the image is an arrow by the
mesh), with inverse `σ⁻¹(u → v) = (v → τ⁻u)` (defined iff `u ∉ I`). Orbits
are chains or cycles; a chain `β₀, β₁ = σβ₀, …, β_{L−1}` has its unique
start `β₀` with tail in `I` and its unique end `β_{L−1}` with head in `P`
(the classical one-end-per-wall bookkeeping — row 10's σ-orbit argument).

Two elementary facts used below (both from the mesh, loop-freeness):

- No arrow `X → τ⁻X` exists (it would force a loop at `X`).
- In a chain orbit: the predecessor of the end `(w → P′)` is
  `β_{L−2} = (P′ → τ⁻w)` — an arrow OUT of the projective `P′`; dually the
  successor of the start `(I₀ → s)` is `β₁ = (τs → I₀)` — an arrow INTO the
  injective `I₀`.

## 2. Lemma T4

The both-returns configuration (B) (`D = {P, u₁, τ⁻P, τ⁻u₁}`, single-fed
chain, `τu₂ = P`, `τu₃ = u₁`) is determined by the pair `(P, u₁)`, i.e. by
the ARROW `P → u₁`, subject to: `P ∈ P∖I`; `u₁ ∉ P ∪ I`; and the
acyclic-sector exclusions (no arrow `u₁ → P`; `u₁` not τ-fixed; no arrow
`τ⁻u₁ → u₁`). All remaining conditions of (B) are automatic: the chain
arrows `u₁ → τ⁻P` and `τ⁻P → τ⁻u₁` exist by the mesh; distinctness holds
because `X → τ⁻X` never exists and `τ⁻` is injective; chords like
`P → τ⁻P` are impossible.

**Lemma T4.** `B₄(Γ) = B₄(Γ*)`.

Proof shape (aggregate, no pointwise swap). An arrow `P → u₁` with
`P ∈ P∖I` and `u₁ ∉ P` is exactly a PENULTIMATE arrow `β_{L−2}` of a chain
σ-orbit with `L ≥ 3` (it is `σ⁻¹` of the end; `P ∉ I` says it is not itself
the start). The extra condition `u₁ ∉ I` says `β_{L−3}` is not the start,
i.e. `L ≥ 4`. Dually, the (B)-data of `Γ*` is an arrow `v₁ → I₀` with
`I₀ ∈ I∖P`, `v₁ ∉ P ∪ I` and the mirrored exclusions — exactly a SECOND
arrow `β₁` of a chain orbit of length `≥ 4`. Both counts equal
`#{chain σ-orbits of length ≥ 4}` minus their cyclic-sector exclusion
counts. The exclusions are events of 2-cycles and small cycles through the
orbit's ends (`u₁ ⇄ P`; τ-fixed `u₁`, which by the mesh forces the 2-cycle
`u₁ ⇄ P`… precisely: `τu₁ = u₁` with `P ∈ N⁻(u₁) = N⁺(u₁)` gives
`u₁ → P`; `τ⁻u₁ → u₁` gives the 3-cycle `u₁ → τ⁻P → τ⁻u₁ → u₁`), and
quiver reversal maps the 2-/3-cycles at the P-end of an orbit bijectively
to those at the I-end of the reversed orbit (reversal sends σ-orbits to
σ-orbits with ends exchanged, 2-cycles to 2-cycles, and τ-fixed vertices to
τ-fixed vertices). Hence the two exclusion counts agree and
`B₄(Γ) = B₄(Γ*)`. ∎

Machine verification (`sigma_orbit_b4.py`): the arrow-level
characterization reproduces FBOTH_Q and FBOTH_S EXACTLY on all 16 battery
algebras, both sides (16 × 2 comparisons, 0 mismatches; the pure
orbit-length-≥3 count overcounts precisely where the interior condition
`u₁ ∉ I` or a cyclic exclusion bites — A3_fork, lollipop_dual, poset_n5_a —
confirming each clause of the analysis).

## 3. The remaining wall in orbit coordinates

Codex's (IE-H) organization (`K₄^ac = W₄ − B₄`) plus Lemma T4 reduces the
acyclic corank-4 identity to `W₄(Γ) = W₄(Γ*)`. In the coordinates above:
a marked hook is an arrow `x → u` at σ-orbit position "2 from the P-end"
(wall hooks, `x = P ∈ P∖I`) or deeper (interior hooks, `x = τw` interior),
and `W₄ = Σ_{hooks} s(hook)` where `s` counts admissible fourth vertices —
a zone/blocker statistic concentrated near the hook. The class-mixing data
(`2026-07-12-1840-...` §4) says `s` does not balance hook-by-hook; the
candidate mechanism is that `Σ s` balances along each σ-orbit (orbit-wise
telescoping of the satellite counts as the hook slides one mesh step), with
corrections only at orbit ends — which is where Lemma T4's bookkeeping
lives. This is the sharpest current formulation of the corank-4 endgame;
it is also exactly where the μ-expansion's tower/packet structure
(`2026-07-12-1820-...` §3) and the orbit language meet.

## Proposed ledger changes

None applied without owner instruction. If recorded: add Lemma T4
(proved/agent — B₄ reversal identity via σ-orbit position symmetry;
machine-verified characterization 32/32) to the corank-4 frontier, and
restate the remaining wall as "W₄ = W₄* — orbit-wise satellite telescoping".
