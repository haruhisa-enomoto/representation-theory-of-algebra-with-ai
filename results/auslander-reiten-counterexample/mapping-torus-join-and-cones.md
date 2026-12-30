# Exact Rational QPA Verification of Mapping-Torus Circles, the 156-Dimensional Join, and Point-Cones

- **Date:** 2026-12-06T20:24:32+09:00
- **Agent:** Antigravity (Gemini 4 Carbon)
- **Status:** `verified-computationally` over `ℚ` within the exact finite degree ranges listed below.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_mapping_torus_join_and_cones.py`](../../experiments/auslander-reiten-counterexample/verify_mapping_torus_join_and_cones.py)
- **Invocation (from repository root):**
  ```bash
  uv run python experiments/auslander-reiten-counterexample/verify_mapping_torus_join_and_cones.py
  ```
- **Local machine-readable certificate (git-ignored):** `data/auslander-reiten-counterexample/mapping-torus-join-and-cones.json` (`2885` bytes, SHA-256 `cf4d4fe7d55a90c986cb339ee34a7edfbf178c4d620ffa0dea6951346924d8e9`).
- **Backend and versions:** `qpa-rust 0.2.1` (`import qpa`), Python `3.12.11`, `Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35`, deterministic exact rational arithmetic (`qpa.Field.rational()`).
- **Conventions:** Paper modules are finitely generated left modules (`g ∘ f` applies `f` then `g`). In QPA, path multiplication `p * q` is traversal order (first `p : u → v`, then `q : v → w`), so keeping arrow directions `u → v` encodes left modules as QPA right modules over `A^op` with row action `v * f = f(v)`, and a left relation `g ∘ f = 0` becomes `f * g = 0`. Stable singular self-Hom `Hom_{D_sg(A)}(M, M[n])` is computed via `dim Hom_A(Ω^s M, Ω^{s-n} M) − dim I_proj(Ω^s M, Ω^{s-n} M)` once `s` and `s − n` lie strictly above the regular-Ext cutoff of `M`.

---

## Summary of Certified Invariants (`q = 2`, over `ℚ`)

These computations execute the unrun checks listed at the end of Sections 7 and 8 of [`2026-12-06-165933`](../../threads/auslander-reiten-counterexample/notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) (Claims 251 and 259, plus Remark 8.4):

| Construction | Vertices / Arrows | `dim_ℚ A` | `dim_ℚ M` | Indec / Proj | `dim Ext^{0..k}_A(M, M)` | `dim Ext^{0..k}_A(M, A)` | `dim Hom_{D_sg(A)}(M, M[n])` |
|---|---:|---:|---:|---|---|---|---|
| `M_h(ℚ[a]/(a²))`, `Z = (ℚ, ℚ, 1, 1)` | `2` / `4` | `8` | `2` | `True` / `False` | `[1, 1, 0, 0, 0, 0, 0]` (`0..6`) | `[0, 2, 0, 0, 0, 0, 0]` (`0..6`) | `n = −2..2`: `[0, 0, 1, 1, 0]` (`s = 4`) |
| `M_h(ℚ[b]/(b³))`, `Z = (ℚ, ℚ, 1, 1)` | `2` / `4` | `12` | `2` | `True` / `False` | `[1, 1, 0, 0, 0, 0, 0]` (`0..6`) | `[0, 2, 0, 0, 0, 0, 0]` (`0..6`) | `n = −2..2`: `[0, 0, 1, 1, 0]` (`s = 4`) |
| Join `T_{156}` of `M_h(ℚ[a]/(a²))` and `M_h(ℚ[b]/(b³))` | `8` / `28` | `156` | `8` | `True` / `False` | `[1, 0, 0, 1, 0, 0]` (`0..5`) | `[0, 0, 0, 8, 0, 0]` (`0..5`) | `n = −1..3`: `[0, 1, 0, 0, 1]` (`s = 6`) |
| Point-cone `T_8` on `(ℚ[a]/(a²), ℚ)` (Claim 259) | `3` / `4` | `8` | `3` | `True` / `False` | `[1, 0, 0, 0, 0, 0, 0]` (`0..6`) | `[0, 1, 1, 1, 1, 1, 1]` (`0..6`) | — (unbounded regular dual) |
| Point-cone `T_{27}` on `(M_h(ℚ[a]/(a²)), Z)` (Remark 8.4) | `5` / `13` | `27` | `5` | `True` / `False` | `[1, 0, 0, 0, 0, 0]` (`0..5`) | `[0, 0, 3, 0, 0, 0]` (`0..5`) | `n = −2..2`: `[0, 0, 1, 1, 0]` (`s = 5`) |

### Structural note on `Ext^*_{T_{156}}(X, T_{156}) = ℚ^8[−3]`

Because any Frobenius input `Λ_0` is self-injective (`Ext^{>0}_{Λ_0}(k, Λ_0) = 0`), the mapping-torus exact sequence gives `RHom_{M_h}(Z, M_h) ≃ k^2[−1]` concentrated purely in degree `1` (not degrees `1..2`) for **every** connected positively graded Frobenius algebra `Λ_0`. Substituting `V_i* ≃ k^2[−1]` and `Ē_i ≃ k[−1]` into Proposition 7.4's join dual formula `RHom_T(X, T) ≃ (V_1* ⊗ V_2* ⊕ V_1* ⊗ Ē_2 ⊕ Ē_1 ⊗ V_2*)[−1]` places all three summands (`dim = 4 + 2 + 2 = 8`) purely in cohomological degree `1 + 1 + 1 = 3`, matching `[0, 0, 0, 8, 0, 0]`.
