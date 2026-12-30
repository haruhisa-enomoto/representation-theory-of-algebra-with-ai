Date: 2026-07-12 19:40 JST
Agent: claude
Type: proof

# Lemma X (wall 2-cycles are projective-injective) and the proof of (E0)

Claude corank-4 campaign, round 5. This note proves identity (E0) of the
monomial reduction (`2026-07-12-1856-claude-monomial-reduction.md`) for
every representation-finite artin algebra, by a mechanism that REPLACES the
end-matching step refuted in T4: instead of matching exclusion events at
the two orbit ends, a new length-defect lemma shows the events do not exist.

Conventions: `Γ = Γ_A`, `ℓ` = composition length (a positive additive
function: `ℓ(w) + ℓ(τw) = Σ_{v ∈ N⁻(w)} ℓ(v)·mult ≥ Σ_{v ∈ N⁻(w)} ℓ(v)`
by AR-sequence additivity, with strict wall defects
`ℓ(P) ≥ 1 + Σ_{N⁻(P)} ℓ(v)` from `ℓ(P) = ℓ(top P) + ℓ(rad P)` and dually
`ℓ(I) ≥ 1 + Σ_{N⁺(I)} ℓ(v)`). Lemmas C/D of ledger row 33 are used for
τ-fixedness of 2-cycle members.

## 1. Lemma X

**Lemma X.** Let `A` be a representation-finite artin algebra and
`{P, u}` a 2-cycle in `Γ_A` with `P` projective. Then `P` is injective.
Dually, a 2-cycle at an injective forces it projective. In particular
`Γ_A` has NO 2-cycles at strictly-projective or strictly-injective
vertices.

Proof. By Lemma C (row 33(ii); `P` projective has no `τ`), the partner `u`
is τ-fixed: `τu = u`, hence `N⁻(u) = N⁺(τu) = N⁺(u) =: N(u)` — every
neighbour of `u` is a 2-cycle partner. Suppose `P` is noninjective and let
`X₀ = P, X₁ = τ⁻P, …, X_m` be the forward τ-orbit of `P`, ending at the
first injective `X_m` (`m ≥ 1`; the orbit ends because `Γ` is finite and
`τ⁻` is defined off `I`).

*Claim: `u ⇄ X_k` for every `k ≤ m`.* Induction; `k = 0` is the
hypothesis. If `u ⇄ X_k` and `k < m` (so `X_k ∉ I`): the arrow
`X_k → u` gives `u ∈ N⁺(X_k) = N⁻(X_{k+1})` (mesh at `X_{k+1} = τ⁻X_k`),
i.e. an arrow `u → X_{k+1}`; τ-fixedness of `u` converts it to the return
arrow `X_{k+1} → u` (`X_{k+1} ∈ N⁺(u) = N⁻(u)`). ∎(claim)

The `X_k` are pairwise distinct (`τ⁻` injective; a repetition would put the
projective `P` in the image of `τ⁻`), all distinct from `u` (loop-freeness)
and all lie in `N⁻(u)`. Now count lengths in the mesh at `u`:

```text
2ℓ(u) = ℓ(u) + ℓ(τu) = Σ_{v ∈ N⁻(u)} ℓ(v)·mult ≥ Σ_{k=0}^{m} ℓ(X_k)
      ≥ (1 + ℓ(u)) + (m − 1) + (1 + ℓ(u)) = 2ℓ(u) + m + 1,
```

using the projective defect at `X₀ = P` (`u ∈ N⁻(P)`), the injective
defect at `X_m` (`u ∈ N⁺(X_m)`), and `ℓ ≥ 1` in between — a contradiction
since `m ≥ 1`. Hence `P` is injective. The dual statement follows by
applying the lemma to `A^op`. ∎

Machine consistency: the 16-algebra battery has zero 2-cycles at strict
walls (checked directly this session), and zero τ-fixed vertices with
strict-wall partners (`taufixed_wall_identity.py`).

Remark (scope). The proof uses only: mesh, loop-freeness, finiteness,
positive additivity of `ℓ` with strict wall defects, and the τ-fixedness of
2-cycle partners of projectives. So Lemma X holds on any defect-positive
translation quiver in which Lemma D's boundary case is available; for AR
quivers all inputs are proved (row 33).

## 2. Theorem E0

**Theorem E0.** For every representation-finite artin algebra,
`q0(Γ) = q0(Γ*) = #{chain σ-orbits of arrows of length ≥ 3}`. In
particular identity (E0) of the monomial reduction holds.

Proof. `q0 = #{arrows P → u : P ∈ P∖I, u ∉ P, τu ≠ u, no backarrow}`
(definition + Lemma W). First, the last two conditions are VACUOUS: if
`τu = u` or `u → P` exists, then (Lemma D for the backarrow case; directly
for the τ-fixed case, since `P ∈ N⁻(u) = N⁺(u)`) `{P, u}` is a 2-cycle at
the projective `P`, so Lemma X makes `P` injective — excluded by `P∖I`. So
`q0 = #{arrows P → u : P ∈ P∖I, u ∉ P}`.

σ-orbit positions: for such an arrow, `σ(P→u) = (τu → P)` is defined
(`u ∉ P`) and terminal (head `∈ P`), so `(P→u)` is the penultimate arrow
of a chain orbit; `P ∉ I` says `σ⁻¹(P→u) = (u → τ⁻P)` exists, so the
orbit has length ≥ 3. Conversely the penultimate arrow of any chain orbit
of length ≥ 3 is an arrow out of a projective (predecessor of the terminal
is `(P′ → τ⁻w)` — note `...1850` §1, the part unaffected by the T4
correction) with nonprojective head (else it would itself be terminal) and
non-injective tail (else it would be the start, forcing length 2). The
correspondence is bijective: each chain orbit of length ≥ 3 has exactly one
penultimate arrow. Hence `q0 = #{chain orbits of length ≥ 3}`.

Dually, the mirror count `q0*` (arrows `u → I`, `I ∈ I∖P`, `u ∉ I`, with
its two exclusions vacuated by the dual Lemma X) equals the number of
SECOND arrows of chain orbits of length ≥ 3: the second arrow of a chain
orbit is `σ(I₀ → s) = (τs → I₀)`, an arrow into the start's injective
tail; its head `I₀` is strictly injective exactly when the orbit continues
past it (length ≥ 3), and its tail `τs` is automatically noninjective
(image of `τ`). Each length-≥3 chain orbit has exactly one second arrow.
Hence `q0* = #{chain orbits of length ≥ 3} = q0`. ∎

Note the difference from the refuted T4 argument: no matching of exclusion
data between opposite ends is used — Lemma X ELIMINATES the exclusions on
both sides. This is exactly the realizability input the T4 counterexample
demanded (that quiver is not defect-positive:
`results/op-invariance/additive_function_feasibility_b4cex.md`).

## 3. Impact on B₄/D₄ᵗᵒᵗ and the remaining walls

For the both-returns count `B₄` (= `D₄ᵗᵒᵗ`), the data `(P, u₁)` with
`P ∈ P∖I` carries three exclusions; Lemma X vacuates "`τu₁ = u₁`" and
"backarrow `u₁ → P`" exactly as above. The remaining exclusion is the
DESCENT-ARROW event (`τ⁻u₁ → u₁`, closing a 3-cycle in the configuration):
descent arrows `v → τv` do exist (battery: only lollipop_dual, 4 arrows,
in its cyclic region where `B₄ = 0`). So

```text
B₄ = #{chain orbits length ≥ 4} − #{those with a descent arrow at the
     penultimate head},
```

and the mirror likewise at the second arrow. The remaining task for the
`D₄`-identity is the balance (or emptiness under further hypotheses) of the
descent-arrow corrections — a sharply localized question. The corank-4
assembly now stands at: (E0) PROVED; (E1) open (next target, same
machinery: vacuate its exclusions via Lemma X, then position-count);
descent-arrow corrections; cyclic hook law.

## Proposed ledger changes

None applied without owner instruction. If recorded:

1. New row (proved/agent): "Lemma X — 2-cycles at projectives force
   projective-injective (length-defect + τ-orbit induction); dually at
   injectives; no strict-wall 2-cycles in rep-finite AR quivers."
2. New row (proved/agent): "Theorem E0 — the hook-triple count equals
   `#{chain σ-orbits of length ≥ 3}` on both sides; identity (E0) of the
   corank-4 monomial reduction holds for every rep-finite artin algebra."
