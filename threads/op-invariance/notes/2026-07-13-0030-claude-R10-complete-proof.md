Date: 2026-07-13 00:30 JST
Agent: claude
Type: proof

# R10, complete proof: a descent triangle admits no extra middle with external τ

Response to the codex settlement audit (`2026-07-12-2032-...`), which
correctly found that R10 was assumed by the checker and that the previous
notes recorded only fragments (m = 3) plus an erroneous feasibility claim
at m = 2 (the tube-end defects were omitted). This note is the complete
proof, all branches. Throughout, `ℓ` = composition length; "mesh at `w`"
means `ℓ(w) + ℓ(τw) = Σ_{v ∈ N⁻(w)} ℓ(v)·mult ≥ Σ_{v ∈ N⁻(w)} ℓ(v)`
(AR additivity); "P-defect" `ℓ(P) ≥ 1 + Σ_{v∈N⁻(P)} ℓ(v)`; "I-codefect"
`ℓ(I) ≥ 1 + Σ_{v∈N⁺(I)} ℓ(v)`.

**Statement (R10).** Let `A` be rep-finite (alg. closed base), `A₀ = P`
projective noninjective with the descent arrow `A₁ → A₀`
(`A_k := τ⁻ᵏA₀`, defined for `0 ≤ k ≤ m` with `A_m` the first injective;
`m ≥ 2` is part of the hypothesis since `A₂` exists). Then the mesh at
`A₂` has NO member `x ∈ N⁻(A₂)` with `x ∉ {A₀, A₃}`, `x ∉ P`, and
`τx ∉ {A₀, A₁, A₂, x}`.

(This is exactly the configuration carried by all 24 residual patterns —
verified this session: every violation has a nonprojective external-τ
extra middle. `x = A₄`-type orbit self-feeding is covered: the proof never
assumes `x` off the orbit, only the stated inequations.)

## 0. Forced arrows (each one mesh rotation; all proved in `...2155`)

From `A₁ → A₀`: descents `A_{k+1} → A_k` (k+1 ≤ m) and skips
`A_k → A_{k+2}` (k+2 ≤ m). From `x → A₂` (σ and σ⁻¹ chains):

```text
(A₁ → x), (x₁ → A₁), (A₀ → x₁), (x₂ → A₀)          [up; x_j := τʲx]
(A₂ → x₋₁), (x₋₁ → A₃), (A₃ → x₋₂), (x₋₂ → A₄), …  [down]
```

each step defined as long as the required τ/τ⁻ exists; the up-chain needs
`x ∉ P` (hypothesis) and `x₁ ∉ P` (Case B below; Case A is `x₁ ∈ P`);
the down-chain continues while `x_{−j} ∉ I` and `A_{j+2} ∉ I`. Note
`x₁ ≠ A₂` (else `τx = A₂`, internal — excluded) and `x₂ ≠ A₁` (else
`x = A₃` — excluded), so all displayed feeders are distinct where used.
Write `a_k = ℓ(A_k)`, `ξ_j = ℓ(x_j)`.

## 1. Case A: `x₁ = τx` is projective

`x₁`'s P-defect with `A₀ ∈ N⁻(x₁)`: `ξ₁ ≥ 1 + a₀`. Mesh at `A₁`
(`N⁻(A₁) ⊇ {A₂, x₁}`, distinct as above): `a₁ + a₀ ≥ a₂ + ξ₁ ≥ a₂ + 1 + a₀`,
so `a₁ ≥ 1 + a₂`. `A₀`-defect (`A₁ ∈ N⁻(A₀)`): `a₀ ≥ 1 + a₁`.
*Chain claim: `a_k ≥ 1 + a_{k+1}` for `0 ≤ k ≤ m−1`.* Base `k = 0, 1` ✓.
Step (`k ≥ 1`): mesh at `A_{k+1}`, `N⁻(A_{k+1}) ⊇ {A_{k+2}, A_{k−1}}`
(descent + skip): `a_{k+1} + a_k ≥ a_{k+2} + a_{k−1} ≥ a_{k+2} + 1 + a_k`
by induction, so `a_{k+1} ≥ 1 + a_{k+2}`. ∎(chain)
I-codefect at `A_m` (`A_{m−1} ∈ N⁺(A_m)` by the descent): `a_m ≥ 1 + a_{m−1}`,
contradicting `a_{m−1} ≥ 1 + a_m`. ∎(Case A)

## 2. Case B: `x₁ ∉ P`. The base chain

(1) mesh at `x₁` (`A₀ ∈ N⁻(x₁)`): `ξ₁ + ξ₂ ≥ a₀`.
(2) `A₀`-defect (`A₁, x₂ ∈ N⁻(A₀)`, distinct): `a₀ ≥ 1 + a₁ + ξ₂`.
(1)+(2): `ξ₁ ≥ 1 + a₁`. (★)
(3) mesh at `A₁` (`A₂, x₁ ∈ N⁻(A₁)`, distinct): `a₁ + a₀ ≥ a₂ + ξ₁`.
(3)+(★): `a₀ ≥ 1 + a₂`. (★★)
(4) mesh at `A₂` (`A₀, x₀ ∈ N⁻(A₂)`, plus `A₃` if `m ≥ 3`):
`a₂ + a₁ ≥ a₀ + ξ₀ + [a₃] ≥ 1 + a₂ + ξ₀ + [a₃]` by (★★), so
`a₁ ≥ 1 + ξ₀ + [a₃]`. (★★★)
(5) *By-two chain: `a_k ≥ 1 + a_{k+2}` for `0 ≤ k ≤ m−2`.* Base `k = 0`
is (★★); `k = 1` is (★★★) (when `m ≥ 3`). Step (`k ≥ 2`): mesh at
`A_{k+1}` with `N⁻ ⊇ {A_{k+2}, A_{k−1}}` and `a_{k−1} ≥ 1 + a_{k+1}`:
`a_{k+1} + a_k ≥ a_{k+2} + 1 + a_{k+1}`, i.e. `a_k ≥ 1 + a_{k+2}`. ∎

## 3. Case B, endgame by tube depth

Let `j₀ ≥ 0` be minimal with `x_{−j₀} ∈ I` ("tube death"), or `j₀ = ∞`
if the down-chain instead survives to the orbit end.

**B1: `j₀ = 0` (`x ∈ I`).** Codefect at `x` (`A₂ ∈ N⁺(x)`):
`ξ₀ ≥ 1 + a₂`. If `m = 2`: codefect at `A₂` (`A₁ ∈ N⁺(A₂)`):
`a₂ ≥ 1 + a₁`; (★★★) reads `a₁ ≥ 1 + ξ₀ ≥ 2 + a₂ ≥ 3 + a₁` — contradiction.
If `m ≥ 3`: (★★★) gives `a₁ ≥ 1 + ξ₀ + a₃ ≥ 2 + a₂ + a₃`; mesh at `A₃`
(`N⁻ ⊇ {A₁}`, the tube term absent): `a₃ + a₂ ≥ [a₄] + a₁ ≥ 2 + a₂ + a₃`
— contradiction. ∎

**B2: `0 < j₀ ≤ m−3`.** Codefect at `x_{−j₀}` (`A_{j₀+2} ∈ N⁺(x_{−j₀})`
by the down-chain diagonal): `ξ_{−j₀} ≥ 1 + a_{j₀+2}`. Mesh at
`A_{j₀+2}` (`N⁻ ⊇ {A_{j₀}, A_{j₀+3}, x_{−j₀}}`): 
`a_{j₀+2} + a_{j₀+1} ≥ a_{j₀} + a_{j₀+3} + 1 + a_{j₀+2}`, so
`a_{j₀+1} ≥ 1 + a_{j₀} + a_{j₀+3}`. Mesh at `A_{j₀+3}`
(`N⁻ ⊇ {A_{j₀+1}}`; the tube term is dead): 
`a_{j₀+3} + a_{j₀+2} ≥ [a_{j₀+4}] + a_{j₀+1} ≥ 1 + a_{j₀} + a_{j₀+3}`,
so `a_{j₀+2} ≥ 1 + a_{j₀}` — contradicting the chain `a_{j₀} ≥ 1 + a_{j₀+2}`. ∎

**B3: `j₀ = m−2` (death exactly at the orbit end).** Codefect at
`x_{2−m}` (`A_m ∈ N⁺`): `ξ_{2−m} ≥ 1 + a_m`. Mesh at `A_m`
(`N⁻ ⊇ {A_{m−2}, x_{2−m}}`): `a_m + a_{m−1} ≥ a_{m−2} + ξ_{2−m}
≥ (1 + a_m) + (1 + a_m)` using the chain at `k = m−2`; so
`a_{m−1} ≥ 2 + a_m`, contradicting the I-codefect `a_m ≥ 1 + a_{m−1}`. ∎

**B4: tube alive at the orbit end (`x_{2−m} ∉ I`).** Then
`σ⁻¹(x_{2−m} → A_m) = (A_m → x_{1−m})` is defined and forced. I-codefect
at `A_m` (`N⁺ ⊇ {A_{m−1}, x_{1−m}}`): `a_m ≥ 1 + a_{m−1} + ξ_{1−m}`.
Mesh at `x_{1−m}` (`A_m ∈ N⁻`): `ξ_{1−m} + ξ_{2−m} ≥ a_m`, so
`ξ_{2−m} ≥ a_m − ξ_{1−m} ≥ 1 + a_{m−1}`. Mesh at `A_m`
(`N⁻ ⊇ {A_{m−2}, x_{2−m}}`): `a_m + a_{m−1} ≥ a_{m−2} + ξ_{2−m}
≥ (1 + a_m) + (1 + a_{m−1})` — contradiction. ∎

(For `m = 2` the labels B3/B4 specialize: B3 is `j₀ = 0` = B1; B4 reads:
codefect at `A₂`: `a₂ ≥ 1 + a₁ + ξ₋₁`; mesh at `x₋₁`: `ξ₋₁ + ξ₀ ≥ a₂`,
so `ξ₀ ≥ 1 + a₁`; mesh at `A₂`: `a₂ + a₁ ≥ a₀ + ξ₀ ≥ (1 + a₂) + (1 + a₁)`
— contradiction; this replaces the RETRACTED feasibility claim of
`...2215` §3, whose vector `(4,2,3;1,3,1)` violates the codefect at `A₂`
and the `x₋₁`-mesh, both of which are forced.)

All branches contradict; R10 is proved. ∎∎

## 4. Companion: the r = 2 clause of Lemma X′

In the constrained-pattern context of Lemma X′ (τ-fixed `u`, 2-cycle
partner `v`, `τv = v′` internal): if the partner-orbit period were
`r = 2`, then `τv′ = v ∈ D`, so the pattern's τ-data at `v′` would be
internal — but the surviving patterns have `τv′` EXTERNAL (undefined in
`t`), and `τv′ ∉ D` contradicts `τv′ = v ∈ D` in the ambient quiver.
Hence external-τ forces `r ≥ 3` and the length argument of `...2155` §1
applies verbatim. ∎ (This closes the audit's second §1 gap.)

## 5. Status

With this note, the constrained exhaustion
(`experiments/op-invariance/cyclic_hook_law_constrained_check.py`) is a
PROOF of the cyclic hook law: every filter R1–R10 is now proved in the
record. Theorem H stands unconditionally. Remaining from the audit: the
DR boundary table ((FLX′) derivation + rows) and Lemma X‴ — next notes.

## Proposed ledger changes

None applied without owner instruction.
