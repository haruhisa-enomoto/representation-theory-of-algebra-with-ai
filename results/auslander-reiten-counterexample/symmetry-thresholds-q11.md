# Exact QPA verifications for ARC-Q11: simple-fixing anti-involutions, Graham–Lehrer cellular thresholds, and non-split radical-cube-zero algebras

Date: 2026-12-10T14:12:12+09:00
Agent: Antigravity
Status: verified-computationally (finite families over `ℚ`, `𝔽₂`, `𝔽₃`, and `𝔽₅`)

## Verification manifest

- **Script:** [`experiments/auslander-reiten-counterexample/verify_symmetry_thresholds_q11.py`](../../experiments/auslander-reiten-counterexample/verify_symmetry_thresholds_q11.py)
- **Command:** `uv run python experiments/auslander-reiten-counterexample/verify_symmetry_thresholds_q11.py`
- **Engine:** `qpa-rust 0.2.1` (`import qpa`; preflight `uv run python tools/research_preflight.py --profile qpa` passed)
- **JSON output (git-ignored under `data/`):** `data/auslander-reiten-counterexample/symmetry-thresholds-q11.json`
  - Size: `27317` bytes
  - SHA-256: `ffa5721f775181bbaa9ca7564ca657fad261fc2a0a6960f638940156ba827811`
  - Runtime: `2.042s`
- **Durable theory note:** [`threads/auslander-reiten-counterexample/notes/2026-12-10-141212-simple-fixing-anti-involutions-cellular-thresholds-and-nonsplit-radical-cube-zero-bounds.md`](../../threads/auslander-reiten-counterexample/notes/2026-12-10-141212-simple-fixing-anti-involutions-cellular-thresholds-and-nonsplit-radical-cube-zero-bounds.md)
- **Conventions:** Paper/note statements use finite-dimensional left modules; QPA `MatrixModule` encodes them as right modules in path-traversal order (so left `A`-modules are right `A^op`-modules).

## Summary of certified families

### Family 1 — Simple-fixing anti-involutions, Type II cover no-go (`e₀ J e₀ ≠ 0`) (Theorem 1)

Checked over `ℚ` and `𝔽₅` (where `q = 2 ∉ {0, ±1}` and `2, 3 ∈ k^×`):

| Algebra | `dim_k` | Vertices | Cartan matrix | Simple-fixing anti-involution `ι`? | Module & QPA-certified `Ext^{0…4}` invariants |
|---|---:|---:|---|---|---|
| `C₂ = End_{H₂}(H₂ ⊕ L₂)^op` | `10` | `2` (`a, b`) | `[[4, 2], [2, 2]]` (`det = 4`) | **Yes** (`ι_C(x) = −2y`, `ι_C(u) = t`, `ι_C(t) = u`) | Over `ℚ`: `Ext^{0…4}(S_b, S_b) = [1, 0, 0, 0, 0]` (over `𝔽₅`: `[1, 0, 0, 0, 1]` by `ord(−2 mod 5) = 4`), `Ext^{0…4}(S_b, P_a) = [0, 0, 0, 0, 0]`, `Ext^{0…4}(S_b, P_b) = [0, 0, 1, 0, 0]`; `dim(e_b J e_b) = 1 ≠ 0` |
| `B_join(2, 2) = e(C₂ ⊗ C₂)e` | `72` | `3` (`o, h, v`) | `[[16, 8, 8], [8, 8, 4], [8, 4, 8]]` | **Yes** (`ι_B = ι_C ⊗ ι_C`) | `Ext^{0…4}(M_join, M_join) = [4, 0, 0, 1, 0]`, `Ext^{0…4}(M_join, B_join) = [12, 0, 0, 0, 0]` |
| `T₁₉₃` (`ι`-stratifying cover, `ℚ`) | `193` | `4` (`o, h, v, F`) | `[[32,24,16,4],[24,24,12,4],[16,12,12,2],[4,4,2,1]]` | **Yes** (`ι_{T₁₉₃}` fixes `o, h, v, F`) | `Ext^{0…4}(X₁₃, X₁₃) = [1, 0, 2, 1, 0]`, `Ext^{0…4}(X₁₃, P_F) = [0, 1, 3, 1, 0]` (non-empty interior in deg `2`) |

### Family 2 — Quasi-hereditary cellular inflation `B(A)`, Happel trivial extension `T(B(A))`, and non-cellular `det C < 0` separation (Theorem 2(1)–(3))

Checked identically across `ℚ`, `𝔽₂`, and `𝔽₃`:

1. **Cellular inflation `B(A) = (A *_S A^op) / ⟨J^∘ · J⟩`:**
   - `A₂ = k(1 → 2)` (`dim 3, gldim 1`) `↦ B(A₂) = k(1 ─a→ 2 ─b→ 1)/(b a)` (`dim = 5`, `gldim = 2 = 2 gldim A₂`, `C = [[2, 1], [1, 1]] = C_{A₂} C_{A₂}^T`, `det C = 1 > 0`).
   - `A₃ = k(1 ─a→ 2 ─b→ 3)/(a b)` (`dim 5, gldim 2`) `↦ B(A₃)` (`dim = 9`, `gldim = 4 = 2 gldim A₃`, `C = [[2, 1, 0], [1, 2, 1], [0, 1, 1]] = C_{A₃} C_{A₃}^T`, `det C = 1 > 0`).
2. **Happel's symmetric trivial extension `E₁₀ = T(B(A₂)) = B(A₂) ⋉ D_k(B(A₂))` (`dim = 10`, `2` vertices, cross-checked against `StructureConstantsAlgebra` over `𝔽₂` and `𝔽₃`):**
   - `Cartan(E₁₀) = [[4, 2], [2, 2]]`, exact simple-fixing anti-involution `ι_E(a) = b, ι_E(b) = a, ι_E(s) = s`.
   - Every tested nonprojective module (`S₁, S₂, Ω¹(S₁), Ω¹(S₂), Δ(1)`) has `Ext^j_{E₁₀}(M, M) ≠ 0` already for `j ∈ {1, 2}` (strictly within the positive-definite Euler bound `1 ≤ j ≤ d(d + 3) − 1 = 9`).
3. **Separation `simple-fixing anti-involution ⊭ Graham–Lehrer cellular`:**
   - The `12`-dimensional `2`-vertex split basic algebra `A₁₂` carries an exact simple-fixing involutive anti-automorphism over `ℚ`, `𝔽₂`, and `𝔽₃`, yet has `Cartan(A₁₂) = [[2, 4], [4, 2]]` with `det C(A₁₂) = −12 < 0`, violating the cellular factorization `C_A = Δ^T Δ ≥ 0`.

### Family 3 — Sharp dimension threshold `dim = 6` for noncommutative local Graham–Lehrer cellular algebras (Theorem 2(4))

Checked identically across `ℚ`, `𝔽₂`, and `𝔽₃`:

- `L₄ = k⟨x, y⟩ / (x², y², x y)` (`dim = 4`, noncommutative local since `y x ≠ 0 = x y`) is never cellular (`dim ≤ 5` local cellular `⇒` commutative), and has `Ext¹_{L₄}(k, k) = 2`.
- `A₆^cell = k⟨x₁₁, x₁₂, x₂₁, x₂₂⟩ / (𝔪³, all x_{ij} x_{uv} except x₁₁ x₁₂ = x₂₁ x₁₁ = z)` (`dim = 6 = 1² + 2² + 1²`) passes exact cell axioms `(GL1)` and `(GL2)`, has radical series dimensions `[6, 5, 1, 0]` (`𝔪³ = 0`), is noncommutative (`x₁₁ x₁₂ = z ≠ 0 = x₁₂ x₁₁`), and detects positive self-extensions in degree `1 ≤ 2 r = 2` on `S`, `Ω¹(S)`, and `M_cyc`.

### Family 4 — Non-split separable radical-cube-zero Frobenius algebras `N_d^{(3)}(L_d / k)`: `2 r + 1 = 3` vs. `(4 d + 1)/3` geometric growth (Theorem 3)

1. **`StructureConstantsAlgebra` verification of non-split local (`r = 1` over `k`, `r̄ = d` over `k̄`) Frobenius `J³ = 0` algebras `N_d^{(3)}(L_d / k) = L_d⟨ε⟩ / (ε³, ε x − σ(x) ε)`:**
   - `ℚ` (`d = 2`: `L₂ = ℚ(i)`, `dim_ℚ = 6`, radical series `[6, 4, 2, 0]`, `dim_ℚ Z = 3 < 6`; `d = 3`: `L₃ = ℚ[t]/(t³ − 3t + 1)`, `σ(t) = t² − 2`, `dim_ℚ = 9`, radical series `[9, 6, 3, 0]`, `dim_ℚ Z = 1`);
   - `𝔽₂` (`d = 3`: `L₃ = 𝔽₈`, `dim = 9`, `[9, 6, 3, 0]`, `dim Z = 1`, `A/J` semisimple with `r = 1` primitive idempotent; `d = 5`: `L₅ = 𝔽₃₂`, `dim = 15`, `[15, 10, 5, 0]`, `dim Z = 1`, `r = 1`);
   - `𝔽₃` (`d = 2`: `L₂ = 𝔽₉`, `dim = 6`, `[6, 4, 2, 0]`, `dim Z = 3`, `r = 1`; `d = 4`: `L₄ = 𝔽₈₁`, `dim = 12`, `[12, 8, 4, 0]`, `dim Z = 1`, `r = 1`).
2. **Geometric vs. Galois-descending `Ext` comparison on `N_d^{(3)}(k)` across `ℚ`, `𝔽₂`, and `𝔽₃` for `d ∈ {5, 8, 11}` (`d = 3m + 2`):**
   - A single non-descending geometric simple `S₀` has first positive self-extension at degree `(4 d + 1)/3 = 7, 11, 15` for `d = 5, 8, 11` (growing without bound as `r̄ = d → ∞`).
   - Every Galois-invariant module descending to `N_d^{(3)}(L_d / k)` (`S_Gal = ⨁_{m=0}^{d−1} S_m` and `R_Gal = Ω¹(S_Gal)`) has `Ext¹ ≠ 0` and `Ext² ≠ 0`, strictly inside the division-dimension-independent `2 r + 1 = 3` separated-species bound (`r = 1`).
