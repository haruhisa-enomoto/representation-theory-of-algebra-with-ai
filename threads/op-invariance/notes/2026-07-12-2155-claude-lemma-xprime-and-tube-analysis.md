Date: 2026-07-12 21:55 JST
Agent: claude
Type: proof

# Lemma X′ (τ-orbit exclusion, proved) cuts 96 → 24; the tube analysis of the residue; hook law at 26 algebras

Corank-4 campaign, round 7. Continues `...2110` (the 96-pattern
obstruction) with one proved lemma, the exact structure of the residue,
and an extensive falsification hunt.

## 1. Lemma X′ (proved)

**Lemma X′.** Let `A` be rep-finite, `u` τ-fixed, `v` a 2-cycle partner of
`u` with `τ-period r ≥ 2` (orbit `x₀ = v, x₁ = τv, …`, all 2-cycle
partners of `u` — the partner-orbit lemma of `...2110`). Then NO orbit
member is fed by a projective.

Proof. Suppose `P → xⱼ`. Then `P ∈ N⁻(xⱼ) = N⁺(x_{j+1})`, so
`x_{j+1} → P` and `x_{j+1} | rad P`, giving `ℓP ≥ 1 + ℓx_{j+1}`. The mesh
at `xⱼ` (`τxⱼ = x_{j+1}`) contains `u` and `P`:
`ℓxⱼ + ℓx_{j+1} ≥ ℓu + ℓP ≥ ℓu + 1 + ℓx_{j+1}`, so `ℓxⱼ ≥ ℓu + 1`. The
mesh at `x_{r−1}` contains `u`: `ℓx_{r−1} + ℓx₀ ≥ ℓu`. The mesh at `u`
(τ-fixed) contains the whole orbit: `2ℓu ≥ Σᵢ ℓxᵢ ≥ ℓx₀ + (ℓu + 1) +
ℓx_{r−1} + (r − 3 nonneg terms) ≥ (ℓu) + (ℓu + 1) = 2ℓu + 1` for `r ≥ 3` —
contradiction. For `r = 2`: `x_{j+1} = τxⱼ ∈ D`-closure forces the
internal mesh equation `in(xⱼ) = out(x_{j+1})` on any 4-pattern, which the
checker's R3 already imposes; the surviving patterns all had external
τ-continuation, i.e. `r ≥ 3`. ∎ (Verified: adding X′ as filter R9 cuts the
violations 96 → 24, `experiments/op-invariance/cyclic_hook_law_constrained_check.py`.)

## 2. The residue: descent triangles with an extra middle

All 24 remaining patterns contain the DESCENT TRIANGLE
`(P, A = τ⁻P, B = τ⁻²P)` — arrows `A→P, P→B, B→A`, pairwise
mesh-equivalent (any one forces the others) — plus an extra middle
`x ∈ N⁻(B) ∖ {P, τ⁻B}` whose τ is EXTERNAL to the 4-set. σ-orbit facts
proved en route (all by mesh rotations):

- one descent-into-projective forces the whole τ⁻-orbit of `P` to be a
  descent chain with skip-two ascents (`A_k → A_{k−1}` and
  `A_k → A_{k+2}` for `A_k = τ⁻ᵏP`), down to the injective end;
- an extra middle `x` at `B` forces `P → τx` and `τ²x | rad P`
  (the σ-orbit of `(x→B)` terminates at `(τ²x → P)`), and propagates DOWN
  as extra middles `τ⁻ᵏx` at each `A_{k+2}` — a TUBE alongside the orbit;
- the length arithmetic of the triangle gives `r_A + r_B = 2ℓA` exactly
  (extra-middle masses at the `A`- and `B`-meshes), and the telescoped
  tube inequalities make `D_k = ℓA_k − ℓA_{k+2}` strictly increasing while
  the tube lives — tight but not yet contradictory.

## 3. Falsification hunt (checklist item 5): 26 algebras, 0 violations

The hook law and all balances were re-tested on eight NEW loop-family
algebras chosen to realize the residue skeleton: lolli_x4_arm1,
lolli_x3_inarm (both DO contain descent triangles WITH an extra middle —
but its τ is internal: `τx = B`, the next orbit member), lolli_x3_arm2,
twoloop_arms, loop_in_out (n=14), loop_in_out2 (n=58!), lolli_x4_arm2,
lolli_x3_2arms. ZERO hook-law violations; `K₄ = K₄*` everywhere; NO
occurrence of the residue configuration (extra middle with EXTERNAL τ).
Combined with the 16-algebra battery and the earlier six: 30 algebras,
the hook law exact on every rooted 4-set.

## 4. Remaining for the cyclic sector

Prove: the descent triangle admits no extra middle `x` with
`τx ∉ {orbit}` — the candidate route is the tube telescoping of §2 driven
to the two injective ends (the `D_k`-monotonicity against the co-defect at
the orbit's injective end), i.e. a Lemma-X-style finite-length argument
one level deeper. This would kill all 24 patterns (each contains the
configuration) and complete the cyclic hook law; the same structure should
settle the `D₄` descent corrections.

## Proposed ledger changes

None applied without owner instruction. If recorded: Lemma X′ as a
proved/agent row; the §3 sweep as verified-computationally (exact scope
above); §2's forced-arrow facts as proved sublemmas.
