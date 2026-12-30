# Exact QPA checks for suspension, mapping cones, smash products, and cofibration–fibration Koszul duality

- **Date:** 2026-12-10T09:40:16+09:00
- **Agent:** Antigravity
- **Status:** `verified-computationally` over `ℚ` and `𝔽₂` in the finite parameter and degree ranges listed below.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_smash_cone_duality_q01.py`](../../experiments/auslander-reiten-counterexample/verify_smash_cone_duality_q01.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_smash_cone_duality_q01.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/smash-cone-duality-q01.json`. It contains a UTC run timestamp, so its hash changes on rerun; the run recorded here had `9548` bytes and SHA-256 `ff3bd3421a6812ae7962feb512b2786db51bd38e9baef1786a1092d11a7bd2d8`.
- **Engine:** `qpa-rust 0.2.1` through `import qpa`, Python `3.12.11`, `Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35`, exact field arithmetic over `ℚ` and `𝔽₂`. Runtime 40 seconds.
- **Conventions:** matching [`results/auslander-reiten-counterexample/pushout-mayer-vietoris.md`](pushout-mayer-vietoris.md), QPA path products are written in traversal order and QPA right modules encode the note's left modules. Singular self-Hom in degree `n` is computed as `dim Hom(Ω^s Z, Ω^{s−n} Z) − dim 𝒫(Ω^s Z, Ω^{s−n} Z)` with `s ∈ {4, 5}` exceeding the highest nonzero degree of `Ext^*(Z, algebra)`.
- **Statements checked:** [`notes/2026-12-10-094016-smash-products-mapping-cones-and-cofibration-fibration-koszul-duality-on-module-pairs.md`](../../threads/auslander-reiten-counterexample/notes/2026-12-10-094016-smash-products-mapping-cones-and-cofibration-fibration-koszul-duality-on-module-pairs.md), Theorems 1, 2, and 4 and Corollary 5, in the five finite families of Section 6.

## Summary of finite models and verified outputs

### 1–3. Ordinary suspension `T_Σ^ord`, mapping cones `T_cone^ord`, and `5`-block zigzag smash product `T_∧^ord`

Here `(C_2, Z_2)` over `ℚ` is the `8`-dimensional pure-boundary circle pair of Claim 74 (`q = 2`, `Ext^*(Z_2, Z_2) = H^*(S^1)`, `RHom_{C_2}(Z_2, C_2) = ℚ^2[−1]`, `SingHom^*(Z_2, Z_2) = H^*(S^1)`), `(C_1, N_1)` over `ℚ` and `𝔽₂` is the `4`-dimensional Kronecker circle pair (`N_1 = P_0 / (k · a_1)`, `dim N_1 = 2`, `gldim C_1 = 1`), and `(B_{S^2}, S_1)` over `ℚ` and `𝔽₂` is the `5`-dimensional `2`-sphere pair (`k(1 ⇄ 2)/(s t = 0)`, `gldim B_{S^2} = 2`, `Ext^*(S_1, S_1) = H^*(S^2)`).

| Construction | Field | `dim T` | `dim Z` | `Ext^{0…m}(Z, Z)` | `Ext^{0…m}(Z, T)` | `SingHom^{−2…3}(Z, Z)` |
|---|---|---:|---:|---|---|---|
| `T_Σ^ord(C_2, Z_2)` (`m = 6`) | `ℚ` | `14` | `4` | `1, 0, 1, 0, 0, 0, 0` (`H^*(S^2)`) | `0, 0, 4, 0, 0, 0, 0` | `0, 0, 1, 1, 0, 0` (`H^*(S^1)`) |
| `T_Σ^ord(C_1, N_1)` (`m = 6`) | `ℚ`, `𝔽₂` | `10` | `4` | `1, 0, 1, 0, 0, 0, 0` (`H^*(S^2)`) | `0, 0, 4, 0, 0, 0, 0` | `0, 0, 0, 0, 0, 0` (`0`) |
| `T_cone^ord(id_{C_2})` (`m = 6`) | `ℚ` | `27` | `5` | `1, 0, 0, 0, 0, 0, 0` (`ℚ`) | `0, 0, 3, 0, 0, 0, 0` | `0, 0, 1, 1, 0, 0` (`H^*(S^1)`) |
| `T_cone^ord(p_1 : C_2 × C_2 → C_2)` (`m = 5`) | `ℚ` | `91` | `7` | `1, 1, 1, 0, 0, 0` (`H^*(S^1 ∨ S^2)`) | `0, 0, 11, 0, 0, 0` | `0, 0, 1, 2, 1, 0` (`H^*(S^1 × S^1)`) |
| `T_∧^ord((C_2, Z_2), (C_2, Z_2))` (`m = 5`) | `ℚ` | `118` | `10` | `1, 0, 1, 0, 0, 0` (`H^*(S^2)`) | `0, 0, 18, 0, 0, 0` | `0, 0, 1, 2, 1, 0` (`H^*(S^1 × S^1)`) |
| `T_∧^ord((C_1, N_1), (B_{S^2}, S_1))` (`m = 5`) | `ℚ`, `𝔽₂` | `47` | `7` | `1, 0, 0, 1, 0, 0` (`H^*(S^3)`) | `0, 0, 7, 5, 0, 0` | not computed (`gldim < ∞`) |

Every module is nonprojective with `1`-dimensional endomorphism ring `k`. The `Ext^2(Z, T)` dimensions `4 = 1 + 1 + 2`, `3 = 1 + 0 + 2`, `11 = 1 + (4 + 4) + 2`, and `18 = 1 + (4 + 4 + 4) + 1 + 2 + 2` match the exact `(H1)` regular-dual formula of Theorem 1 and Corollary 2.

### 4. Exact infinite-grade defect formula on `B = End_A(A ⊕ M)^op`

Theorem 4(b) predicts that for a nonprojective brick `M ∈ mod A` with first non-ARC degree `d = min{n ≥ 1 : Ext^n_A(M, A ⊕ M) ≠ 0}`, the simple module `S` at `f = id_M` over `B = End_A(A ⊕ M)^op` satisfies `Ext^i_B(S, B) = 0` for `0 ≤ i ≤ d` and `dim Ext^{d+1}_B(S, B) = dim Ext^d_A(M, A ⊕ M)`.

| Input pair `(A, M)` | Field | `dim A` | `d` | `Ext^{0…d+1}_A(M, A)` | `Ext^{0…d+1}_A(M, M)` | `dim B` | `Ext^{0…d+2}_B(S, B)` |
|---|---|---:|---:|---|---|---:|---|
| `(k[x]/(x^2), k)` (`M^* = k ≠ 0`) | `ℚ`, `𝔽₂` | `2` | `1` | `1, 0, 0` | `1, 1, 1` | `5` | `0, 0, 1, 0` |
| `(C_1, N_1)` (`1`-sphere) | `ℚ`, `𝔽₂` | `4` | `1` | `0, 2, 0` | `1, 1, 0` | `7` | `0, 0, 3, 0` |
| `(C_2, N_2)` (`2`-sphere) | `ℚ`, `𝔽₂` | `6` | `2` | `0, 0, 2, 0` | `1, 0, 1, 0` | `9` | `0, 0, 0, 3, 0` |
| `(C_3, N_3)` (`3`-sphere) | `ℚ`, `𝔽₂` | `8` | `3` | `0, 0, 0, 2, 0` | `1, 0, 0, 1, 0` | `11` | `0, 0, 0, 0, 3, 0` |

### 5. Fibration-side vertex amalgamation `B_{1 \amalg 2} = B_1 ×_k B_2`

Corollary 5(c) predicts `RHom_{B_1 ×_k B_2}(S_f, S_f) ≃ RHom_{B_1}(S_1, S_1) \amalg_k RHom_{B_2}(S_2, S_2)` (coproduct of augmented dg algebras over `k`, with Hilbert series `(H_1(z)^{−1} + H_2(z)^{−1} − 1)^{−1}`).

| Amalgamated algebra `B_1 ×_k B_2` | Field | `dim` | `Ext^{0…6}(S_f, S_f)` | Coproduct ring `ℒ_1 \amalg_k ℒ_2` |
|---|---|---:|---|---|
| `B_{S^2} ×_k B_{S^2}` | `ℚ`, `𝔽₂` | `9` | `1, 0, 2, 0, 2, 0, 2` | `k⟨u_2, v_2⟩ / (u_2^2, v_2^2)`, `(2/(1 + z^2) − 1)^{−1} = (1 + z^2)/(1 − z^2)` |
| `B_{S^2} ×_k k[x]/(x^2)` | `ℚ`, `𝔽₂` | `6` | `1, 1, 2, 3, 4, 6, 9` | `k[u_2]/(u_2^2) \amalg_k k[t_1]`, `(1/(1+z^2) + (1−z) − 1)^{−1} = (1 + z^2)/(1 − z − z^3)` |

All predictions were fixed in the verification script and confirmed with zero mismatches over both `ℚ` and `𝔽₂`.
