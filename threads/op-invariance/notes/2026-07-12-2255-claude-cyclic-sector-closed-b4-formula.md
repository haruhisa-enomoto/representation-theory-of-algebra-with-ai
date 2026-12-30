Date: 2026-07-12 22:55 JST
Agent: claude
Type: proof

# Cyclic W₄-sector closed (τ-fixed orbits carry no hooks); the exact B₄ formula; the spiral route for the last balance

Corank-4 campaign, round 8.

## 1. τ-fixed-head cyclic σ-orbits contribute nothing (proved)

Let `O` be a cyclic σ-orbit with a τ-fixed head `u`. Then the strand
collapses to the alternation `…, u, v, u, τv, u, τ²v, …` (2-cycle spiral
around `u`; the partners `τʲv` are τ-periodic by the partner-orbit lemma).
Its meshes are of two types, and NEITHER carries a hook:

- `(u, τʲv, u)`-meshes: the backarrow `b → u_M` is present
  (`b = u → τʲv` from the 2-cycle), so the marking fails (Lemma W form);
- `(τʲ⁺¹v, u, τʲv)`-meshes: `u_M = u` is τ-fixed — excluded.

Hence `W₄ᵗᵒᵗ`-terms vanish identically on such orbits, on both sides. ∎
With Theorem C (`...2055`) this PROVES the cyclic σ-orbit sector of
`W₄ᵗᵒᵗ = W₄ᵗᵒᵗ*` entirely: non-degenerate cyclic orbits balance at
`#{visiting chain orbits}`; degenerate ones vanish.

## 2. The exact B₄ formula (verified 16 × 2, exact)

```text
B₄ = #{(P, u₁) : P ∈ P∖I, u₁ ∈ N⁺(P) ∖ (P ∪ I)}          [raw]
   − #{… with descent arrow τ⁻u₁ → u₁}                    [desc]
   − #{… with arrow P → τu₁}                              [ptau]
```

(the τ-fixed and backarrow exclusions of (B) are VACUOUS by Lemma X;
the remaining marking conditions reduce by mesh slides to the two listed
events). Verified exactly against the both-returns-chain count on all 16
battery algebras, both sides (`B₄ = FBOTH`; lollipop: raw 1 − desc 1 = 0).
`raw` is PROVED balanced: it equals `#{chain σ-orbits of length ≥ 4}` on
both sides (the T4 orbit-position argument, now legitimate — its
exclusions are eliminated by Lemma X instead of the refuted end-matching).

## 3. The remaining balance: desc + ptau events (spiral route)

A descent arrow anywhere on a τ-orbit `T` forces the full DESCENT SPIRAL
(one σ-orbit containing all descents `τ⁻w → w`, ascents `w → τw`, and
skips across `T`; `σ²(τ⁻w → w) = (w → τw)`). The spiral's terminal is the
descent into `T`'s projective top `Q₀`, and its penultimate is the skip
`(Q₀ → τ⁻²Q₀)` — which is exactly a raw-event pair carrying a descent. The
candidate final lemma (X″): penultimate arrows into spiral-alive positions
come ONLY from the spiral itself (an R10-style feeding exclusion), whence
desc_Q counts spiral top-ends with strict-projective anchor and interior
head, desc_S the mirrored bottom-ends, and the balance reduces to a
per-spiral end-condition symmetry (length-defect style). `ptau` events are
zero on the whole battery; their structure (P feeding two consecutive
τ-positions) should succumb to the same exclusion family.

## 4. Settlement checklist (updated)

- Theorem H (hook law + doubles): PROVED (`...2235`).
- `W₄ᵗᵒᵗ` cyclic sector: PROVED (§1 + Theorem C).
- `W₄ᵗᵒᵗ` chain sector: (PKT) pinned; DR-component boundary table
  remaining (fold-free after codex Lemma DR) + small-`L ∈ {3,4}`.
- `B₄`: raw PROVED; desc/ptau balance remaining (§3 route).
- Assembly + adversarial audit.

## Proposed ledger changes

None applied without owner instruction.
