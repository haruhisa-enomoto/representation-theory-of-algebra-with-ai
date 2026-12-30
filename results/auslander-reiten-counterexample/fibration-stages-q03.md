# Exact QPA checks for ARC-Q03 and the ARC-Q09 stage interface

Date: 2026-12-10T20:15:38+09:00
Agent: Antigravity
Status: verified-computationally (finite scope recorded below)

## Manifest

- **Script:** [`experiments/auslander-reiten-counterexample/verify_fibration_stages_q03.py`](../../experiments/auslander-reiten-counterexample/verify_fibration_stages_q03.py)
- **Command:** `uv run python experiments/auslander-reiten-counterexample/verify_fibration_stages_q03.py`
- **Engine:** `qpa-rust 0.2.1` (`import qpa`), Python `3.12.11`, `Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35`
- **Conventions:** QPA path multiplication is traversal order (`p * q` means arrow `p` followed by arrow `q`); QPA `MatrixModule` objects are right modules over the algebra.
- **Certificate output:** `data/auslander-reiten-counterexample/fibration-stages-q03.json` (`12223` bytes, SHA-256 `710f50214792a90d4bf027e1f3fed3ad8089b1fddd4f5196fdf5d01d951479e8`, elapsed `126.685s`)
- **Companion proof note:** [`threads/auslander-reiten-counterexample/notes/2026-12-10-201538-algebraic-serre-fibrations-equivariant-lefschetz-conservation-and-ordinary-twisted-stages.md`](../../threads/auslander-reiten-counterexample/notes/2026-12-10-201538-algebraic-serre-fibrations-equivariant-lefschetz-conservation-and-ordinary-twisted-stages.md)

## Summary of certified finite checks

### 1. One-way triangular invariance and `64`-dimensional ordinary twisted degree-`3` stages (`Theorem 1.2` and `Theorem 1.3`)

1. **One-way triangular invariance (`dim 5 -> 8`, over `ℚ`, `𝔽₂`, `𝔽₃`):**
   On `A = k(0 -a-> 1 -b-> 0)/(a b)` (`dim A = 5`) and the one-way triangular extension `L` adjoining `0 -m-> 2` (`dim L = 8`, `L ->> A`), `Ext^{0..5}_L(S_0, S_0) = Ext^{0..5}_A(S_0, S_0) = [1, 0, 1, 0, 0, 0]` identically across `ℚ`, `𝔽₂`, and `𝔽₃`.
2. **One-vertex ordinary realization `L_η` of twisted `S³` stages (`dim 7 -> 64 = (7 + 1)²`, over `𝔽₅` and `𝔽₇`):**
   On the `7`-dimensional `gldim = 3` oriented `3`-cycle algebra `A = k(0 -a-> 1 -b-> 2 -c-> 0)/(a b, b c)` with `σ(c) = ν c` (`σ(S_0) ≅ S_0`, `σ(c_3) = ν c_3`), QPA builds `L_η` via `StructureConstantsAlgebra` and verifies its quiver presentation:

   | Field | `ν` | `ord(ν)` | `dim L_η` | `Ext^{0..6}_{L_η}(S_0, S_0)` | `Ext^{0..6}_{L_η}(S_0, L_η)` | `Ext^{0..4}_{L_η}(S_ω, q L_η)` |
   |---|---|---|---|---|---|---|
   | `𝔽₅` | `1` | `1` (`r = 5`) | `64` | `[1, 0, 0, 0, 0, 0, 0]` | `[8, 0, 1, 0, 0, 0, 0]` | `[0, 6, 0, 0, 0]` |
   | `𝔽₅` | `2` | `4` (`2r = 8 > 6`) | `64` | `[1, 0, 0, 0, 0, 0, 0]` | `[8, 0, 1, 0, 0, 0, 0]` | `[0, 6, 0, 0, 0]` |
   | `𝔽₇` | `1` | `1` (`r = 7`, `2r = 14`) | `64` | `[1, 0, 0, 0, 0, 0, 0]` | `[8, 0, 1, 0, 0, 0, 0]` | `[0, 6, 0, 0, 0]` |
   | `𝔽₇` | `2` | `3` (`2r = 6`) | `64` | `[1, 0, 0, 0, 0, 0, 1]` | `[8, 0, 1, 0, 0, 0, 0]` | `[0, 6, 0, 0, 0]` |
   | `𝔽₇` | `3` | `6` (`2r = 12 > 6`) | `64` | `[1, 0, 0, 0, 0, 0, 0]` | `[8, 0, 1, 0, 0, 0, 0]` | `[0, 6, 0, 0, 0]` |

   In every case `Ext^{>0}_{L_η}(S_i, q L_η) = [0, 0, 0, 0]` on all three inflated `A`-simples `S_i`, confirming the `2`-term projective resolution `0 -> (L_η q)^{⊕ 6} -> L_η e -> D_k(q L_η) -> 0` (`6 = dim A - 1`) and the shifted regular-dual triangle (`Ext^3_A(S_0, A) = k` shifted by `[+1]` to degree `2`, plus `dim((L_η q) ⊗_k D_k(S_0)) = 8` in degree `0`).

### 2. Characteristic-free `52`-dimensional twisted join `S²` stage and `134`-dimensional mixed `S² ∨ S³` stage (`Theorem 1.3` and `Theorem 2.2`)

1. **Characteristic-free twisted join `S² = S¹ * S⁰` (`dim 26 -> 52`, over `ℚ`, `𝔽₂`, `𝔽₃`, `𝔽₅`):**
   On the `8`-vertex `26`-dimensional join algebra `T` of `(K_2, Z)` (`S¹`) and `(k × k, k ⊕ k)` (`S⁰`) with `8`-dimensional join module `X`, the swap involution `σ` fixes `X` and the characteristic-free twisted `2`-cocycle `η = δ(Δ ⊗ e_+) ∈ HH^2(T, T_σ)` evaluates to `c_2 ∈ Ext^2_T(X, X)` with `σ(c_2) = -c_2` (`ε q = (-1)(-1) = +1`) in every characteristic. Over `L = T ⋉_η T_σ` (`dim L = 52`):

   | Field | `dim T` | `Ext^{0..6}_T(X, X)` | `dim L` | `Ext^{0..6}_L(X, X)` | Match with `k[u^p] ⊗ Λ(c u^{p-1})` (`r = ∞` over `ℚ`, `r = p` over `𝔽_p`) |
   |---|---|---|---|---|---|
   | `ℚ` | `26` | `[1, 0, 1, 0, 0, 0, 0]` | `52` | `[1, 0, 0, 0, 0, 0, 0]` | Exact contraction (`r = ∞`) |
   | `𝔽₂` | `26` | `[1, 0, 1, 0, 0, 0, 0]` | `52` | `[1, 0, 1, 1, 1, 1, 1]` | `p = 2` (`u^2` in deg `2`, `c u` in deg `3`, `u^4` in deg `4`, `c u^3` in deg `5`, `u^6` in deg `6`) |
   | `𝔽₃` | `26` | `[1, 0, 1, 0, 0, 0, 0]` | `52` | `[1, 0, 0, 1, 1, 0, 1]` | `p = 3` (`u^3` in deg `3`, `c u^2` in deg `4`, `u^6` in deg `6`) |
   | `𝔽₅` | `26` | `[1, 0, 1, 0, 0, 0, 0]` | `52` | `[1, 0, 0, 0, 0, 1, 1]` | `p = 5` (`u^5` in deg `5`, `c u^4` in deg `6`) |

2. **Simultaneous mixed-dimension `S² ∨ S³` ordinary stage (`dim 13 -> 134`, over `𝔽₁₃`):**
   Compressing the degree-`3` attachment on the `13`-dimensional `4`-vertex `S² ∨ S³` bouquet algebra `A` via the `10`-dimensional `σ`-stable projective faithful left `A`-module `F = A e_1 ⊕ A e_2 ⊕ A e_3` (`dim J_F = 10² - 13 = 87`) realizes both `η_1 ∈ HH^2(A, A_σ)` and `η_2 ∈ HH^3(A, A_σ)` simultaneously in the one-vertex ordinary algebra `L(ν) = [[A ⋉ (A_σ ⊕ J_F), F], [D_k(F), k]]` (`dim L(ν) = 13 + 13 + 87 + 10 + 10 + 1 = 134`):

   | Field | `ν` | `dim L(ν)` | `Ext^{0..7}_{L(ν)}(S_0, S_0)` | Interpretation |
   |---|---|---|---|---|
   | `𝔽₁₃` | `1` (central) | `134` | `[1, 0, 1, 2, 3, 5, 8, 13]` | Exact Fibonacci survivor sequence `1 + (1 + t) ∑_{d ≥ 2} κ_d(1) t^d` from `[u_1, u_2] = u_1 u_2 - u_2 u_1` (`κ = [0, 1, 1, 2, 3, 5, 8]`) |
   | `𝔽₁₃` | `2` (`ord₁₃(±2) = 12`) | `134` | `[1, 0, 0, 0, 0, 0, 0, 0]` | Vanishing in all positive degrees `1..7` below `ord₁₃(±2) = 12` |

   Super-word operator coranks were also checked against the closed-form super-PBW series `(1 - t^2)/((1 - t - t^2)(1 + t))` for `(2, 3)` (`[0, 1, 1, 2, 3]`) and `(1 - t^2)/((1 - t - t^2 - t^3)(1 + t)(1 + t^3))` for `(2, 3, 4)` (`[0, 1, 1, 3]`).

### 3. Standalone loop-space realizations (`Theorem 3.1`, over `ℚ`, `𝔽₂`, `𝔽₃`)

| Model | Target `H^*(Ω Y; k)` | `dim A_Ω` | `dim X_Ω` | `Ext^{0..8}(X_Ω, X_Ω)` (or `0..6`) | `Ext^{0..5}(X_Ω, A_Ω)` (or `0..6`) |
|---|---|---|---|---|---|
| `K_2 ⊗_k (k C_4 / J²)` | `H^*(Ω ℂP²; k) = Λ(u_1) ⊗ k[v_4]` | `32` | `2` (non-simple `Z ⊠ S_0`) | `[1, 1, 0, 0, 1, 1, 0, 0, 1]` | `[0, 2, 0, 0, 0, 0]` (bounded at deg `1`) |
| `B(4) = k C_3 / J²` | `H^*(Ω S⁴; k) = k[u_3]` | `6` | `1` (`S_0`) | `[1, 0, 0, 1, 0, 0, 1]` | `[1, 0, 0, 0, 0, 0, 0]` (self-injective) |
| `B(3, 3)` (`2`-petal `J² = 0`) | `H^*(Ω(S³ ∨ S³); k) = k⟨u_{2,1}, u_{2,2}⟩` | `7` | `1` (`S_0`) | `[1, 0, 2, 0, 4, 0, 8]` | `[2, 1, 2, 2, 4, 4, 8]` (exponential `(m - 1) m^k`) |

All three rows hold identically over `ℚ`, `𝔽₂`, and `𝔽₃`.

### 4. Rank-one `q = 0` stage over `𝔽₂`, module-local `k[c_2]` contrast, and Claim 69 swap-twisted `HH^*_τ` (`Theorems 4.1–4.3`)

1. **Rank-one `q = 0` stage (`dim 5 -> 7`, over `ℚ`, `𝔽₂`, `𝔽₃`):**
   On `Γ_7 = k(0 -a-> 1 -b-> 0)/(a b a)` (`Γ_7 ≅ A ⋉ (S_0 ⊗_k e_0 A)` over `5`-dim `A = k(a, b)/(b a)`), `Ext^{0..6}_{Γ_7}(S_0, S_0) = [1, 0, 0, 0, 0, 0, 0]` contracts in one step even over `𝔽₂` (`pdim_{Γ_7}(S_0) = ∞`), while the regular dual blows up in every degree `j ≥ 2`: `Ext^{0..6}_{Γ_7}(S_0, Γ_7) = [2, 0, 1, 1, 1, 1, 1]` across `ℚ`, `𝔽₂`, and `𝔽₃`.
2. **Self-injective `k[c_2]` module-local contrast (`dim 4 -> 5`, over `ℚ`, `𝔽₂`, `𝔽₃`):**
   On self-injective `B_4 = k C_2 / J²` (`Ext^{0..6}_{B_4}(S_0, S_0) = [1, 0, 1, 0, 1, 0, 1]`, `Hom_{B_4}(S_0, B_4) ≠ 0`), adjoining `End_k(S_0)` along `c_2` produces `L_5 = k(0 -a-> 1 -b-> 0)/(b a)` (`dim L_5 = 5`), where `pdim_{L_5}(S_0) = 1`, `Ext^{0..5}_{L_5}(S_0, S_0) = [1, 0, 0, 0, 0, 0]`, and `Ext^{0..5}_{L_5}(S_0, L_5) = [2, 1, 0, 0, 0, 0]`.
3. **Claim 69 swap-twisted `HH^2_τ` vanishing on `M_1 ⊠ M_1` (`dim A_1 = 10`, over `ℚ`):**
   On the `10`-dimensional specialization `A_1 = Γ_{-1}` of Claim 69 over `ℚ`, QPA certifies `Ext^{0..5}_{A_1}(S_1, S_1) = [1, 0, 0, 0, 0, 0]`, `Ext^{0..5}_{A_1}(S_1, A_1) = [0, 0, 1, 0, 0, 0]`, and `M_1 = Ω^3_{A_1}(S_1)` (`dim_vec = [1, 2]`, `Ext^{0..5}_{A_1}(M_1, A_1) = [3, 0, 0, 0, 0, 0]`, `Ext^{0..5}_{A_1}(M_1, M_1) = [2, 1, 0, 0, 0, 0]`). Exact bimodule cochain linear algebra on `A_1 ⊗_ℚ A_1` (`dim = 100`) with swap `τ(c_1 ⊗ c_2) = c_2 ⊗ c_1` confirms `dim_ℚ HH^{0, 1, 2}(A_1 ⊗ A_1, (A_1 ⊗ A_1)_τ) = (2, 1, 1)` and verifies that the unique `1`-dimensional class in `HH^2_τ` evaluates to `0 ∈ Ext^2_{A_1 ⊗ A_1}(M_1 ⊠ M_1, M_1 ⊠ M_1)`.
