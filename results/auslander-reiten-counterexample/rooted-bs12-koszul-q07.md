# Exact QPA checks for 3-layer Koszul Baumslag–Solitar pencil algebras, Euler-deficit laws, and state-free root obstructions

- **Date:** 2026-12-10T10:49:08+09:00
- **Agent:** Antigravity
- **Status:** `verified-computationally` over `ℚ`, `𝔽₂`, `𝔽₃`, and `𝔽₇` in the finite parameter and degree ranges listed below.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_rooted_bs12_koszul_q07.py`](../../experiments/auslander-reiten-counterexample/verify_rooted_bs12_koszul_q07.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_rooted_bs12_koszul_q07.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/rooted-bs12-koszul-q07.json`. It records elapsed runtime, so its hash changes slightly if timing varies; the run recorded here had `20340` bytes and SHA-256 `cf94705efa921eb667a3b0c927594e936193fac7895f97ccc1b5a230d3ce4c8b`.
- **Engine:** `qpa-rust 0.2.1` through `import qpa` (plus SymPy exact integer RREF/determinant checks for relation-sublattice saturation), Python `3.12.11`, `Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35`, exact field arithmetic over `ℚ`, `𝔽₂`, `𝔽₃`, and `𝔽₇`. Runtime `2.069` seconds.
- **Conventions:** QPA path products are written in chronological traversal order and QPA right modules encode transposed column-action representations of the note's multi-sorted left operator systems `(A * B)^T = B^T * A^T`. Global dimension on finite-dimensional acyclic path-algebra quotients is certified by checking `max_{i, j} {d ≤ 3 : Ext^d(S_i, S_j) ≠ 0}` across all simple modules.
- **Statements checked:** [`notes/2026-12-10-104908-koszul-pencil-linearization-and-mealy-root-returns-for-baumslag-solitar-algebras.md`](../../threads/auslander-reiten-counterexample/notes/2026-12-10-104908-koszul-pencil-linearization-and-mealy-root-returns-for-baumslag-solitar-algebras.md), Theorems 1, 2, 3, and 4(a), in the four finite families of Section 6.

## Summary of finite models and verified outputs

### 1. Unrooted `BS^+(1, q)` `3`-layer Koszul compilation (`U_2`, `U_2^!`, `U_3`) and Fox–Lyndon characteristic-`p` resonances

Theorem 1(b) compiles `k BS^+(1, q) = k⟨T, D | D T = T^q D⟩` before any localization into the `3`-vertex `3`-layer Koszul algebra `U_q` (`dim U_q = 3q + 12`, `q + 5` arrows, `q + 2` quadratic relations, sparse Koszul dual dimension `2q + 10`, `gldim U_q = 2`) and full-commuting Koszul dual `U_q^!` (`dim U_2^! = 16`, `det = −1`, `gldim U_2^! = 2`, tilted ordinary modules `X_x` of dimension `6 N_x`). Theorem 2 predicts `Ext^{0…3}(M_x, M_y) = (ω_q(g), ω_q(g) + ω_{q, k}(g), ω_{q, k}(g), 0)` for `N_x = q x + 1`, `g = gcd(N_x, N_y)`.

| Algebra | Field | `dim` | `gldim` | Pair `(x, y)` (`N_x, N_y`, `g`) | `Ext^{0…3}` | Mechanism |
|---|---|---:|---:|---|---|---|
| `U_2` (and `U_2^!`) | `ℚ`, `𝔽₂`, `𝔽₃` (`U_2` also `𝔽₇`) | `18` (`16`) | `2` | `(1, 2)` (`3, 5`, `g = 1`) | `1, 1, 0, 0` | Coprime `⟨2⟩`-orbit `{0}`, `2^1 − 1 = 1 ≠ 0` |
| `U_2` (and `U_2^!`) | `ℚ`, `𝔽₂` (`U_2` also `𝔽₇`) | `18` (`16`) | `2` | `(1, 4)` (`3, 9`, `g = 3`) | `2, 2, 0, 0` | Orbits `{0}, {1, 2}`, `2^2 − 1 = 3 ≠ 0` |
| `U_2` (and `U_2^!`) | `𝔽₃` | `18` (`16`) | `2` | `(1, 4)` (`3, 9`, `g = 3`) | `2, 3, 1, 0` | Resonance `2^2 ≡ 1 (mod 3)` on `{1, 2}` |
| `U_2` | `ℚ`, `𝔽₂` | `18` | `2` | `(3, 3)` (`7, 7`, `g = 7`) | `3, 3, 0, 0` | Orbits `{0}, {1,2,4}, {3,6,5}`, `2^3 − 1 = 7 ≠ 0` |
| `U_2` | `𝔽₇` | `18` | `2` | `(3, 3)` (`7, 7`, `g = 7`) | `3, 5, 2, 0` | Resonance `2^3 ≡ 1 (mod 7)` on two `3`-orbits |
| `U_3` | `ℚ`, `𝔽₃` | `21` | `2` | `(0, 1)` (`1, 4`, `g = 1`) | `1, 1, 0, 0` | `3^1 − 1 = 2 ≠ 0` in `ℚ, 𝔽₃` |
| `U_3` | `𝔽₂` | `21` | `2` | `(0, 1)` (`1, 4`, `g = 1`) | `1, 2, 1, 0` | Resonance `3^1 ≡ 1 (mod 2)` on `{0}` |
| `U_3` | `ℚ`, `𝔽₃` | `21` | `2` | `(1, 1)` (`4, 4`, `g = 4`) | `3, 3, 0, 0` | Orbits `{0}, {2}, {1, 3}`, `3^1 − 1, 3^2 − 1 ≠ 0` |
| `U_3` | `𝔽₂` | `21` | `2` | `(1, 1)` (`4, 4`, `g = 4`) | `3, 6, 3, 0` | All `3` orbits resonate (`3 ≡ 1 mod 2`) |

### 2. Naively rooted `BS_raw(1, 2)` Koszul pair `A_raw(2)` (`dim = 56`) and `A_raw(2)^!` (`dim = 51`)

On `X = U ⊕ O ⊕ I` (`dim M_x = (1, x)` on sorts `(P, B)`), Higman compilation of `D P = P D = P`, `D T = T^2 D` gives the `6`-vertex `3`-layer Koszul algebra `A_raw(2)` (`19` arrows, `16` quadratic relations, `dim = 56`, sparse Koszul dual rank `41`, `gldim = 2`) and the materialized full-commuting Koszul dual `A_raw(2)^!` (`24` arrows, `dim = 51`, pivot determinant `+1`, `gldim = 2`, tilted ordinary modules `X_0, X_1, X_2, X_3` of dimensions `10, 23, 36, 49 = 10 + 13x`). Over all three fields `ℚ`, `𝔽₂`, and `𝔽₃`, both `Ext^*_{A_raw(2)}(M̃_x, M̃_y)` and `Ext^*_{A_raw(2)^!}(X_x, X_y)` confirm Theorem 3(a) on all `16` pairs `0 ≤ x, y ≤ 3`:

| `x \ y` | `0` (`N = 1`) | `1` (`N = 3`) | `2` (`N = 5`) | `3` (`N = 7`) |
|---|---|---|---|---|
| `0` (`N = 1`) | `1, 0, 0, 0` | `0, 0, 2, 0` | `0, 0, 3, 0` | `0, 0, 4, 0` |
| `1` (`N = 3`) | `0, 0, 2, 0` | `1, 0, 2, 0` | `0, 0, 4, 0` | `0, 0, 5, 0` |
| `2` (`N = 5`) | `0, 0, 3, 0` | `0, 0, 4, 0` | `1, 0, 4, 0` | `0, 0, 6, 0` |
| `3` (`N = 7`) | `0, 0, 4, 0` | `0, 0, 5, 0` | `0, 0, 6, 0` | `1, 0, 6, 0` |

### 3. Radix-`3` naively rooted `BS_raw(1, 3)` (`A_raw(3)`, `dim = 106`) and Kummer `μ_2` jump in characteristic `2`

On `X = U ⊕ C_1 ⊕ C_2 ⊕ C_3`, `D T = T^3 D` compiles to the `6`-vertex `3`-layer Koszul algebra `A_raw(3)` (`30` arrows, `29` quadratic relations, `dim = 106`, sparse Koszul dual rank `65`, `gldim = 2`). Theorem 3(a) predicts `Ext^{0…3}(M_x, M_y) = (0, 0, 2(x + y) + 1, 0)` for `x ≠ y` over every field, `(1, 0, 4x, 0)` on the diagonal when `char(k) ∤ (3 − 1) = 2`, and `(1, 1, 4x + 1, 0)` when `char(k) = 2` (because `δ_0 = (1 − 3) e_0 = −2 e_0 ≡ 0 mod 2`, demonstrating Theorem 4(b)'s Kummer characterization of `q = 2`):

| Pair `(x, y)` (`N_x, N_y`) | `A_raw(3)` over `ℚ` and `𝔽₃` | `A_raw(3)` over `𝔽₂` |
|---|---|---|
| `(0, 0)` (`1, 1`) | `1, 0, 0, 0` | `1, 1, 1, 0` |
| `(1, 1)` (`4, 4`) | `1, 0, 4, 0` | `1, 1, 5, 0` |
| `(2, 2)` (`7, 7`) | `1, 0, 8, 0` | `1, 1, 9, 0` |
| `(0, 1)` and `(1, 0)` (`1, 4`) | `0, 0, 3, 0` | `0, 0, 3, 0` |
| `(0, 2)` and `(2, 0)` (`1, 7`) | `0, 0, 5, 0` | `0, 0, 5, 0` |
| `(1, 2)` and `(2, 1)` (`4, 7`) | `0, 0, 7, 0` | `0, 0, 7, 0` |

### 4. State-free root-return coranks and exhaustive `43,890` word-operator verification at `q = 2`

- **Odd-row boundary support coranks (`[δ_h | e_{odd > 0} | e_{odd < 0}]` in `ℤ^{[−2x, 2y]}`):** Over both `ℚ` and `𝔽₂`, the diagonal matrix `x = y` (`0 ≤ x ≤ 6`) has `corank = 0` (unimodular `(4x + 1) × (4x + 1)` basis), whereas off-diagonal `t = y − x ∈ {1, …, 7}` at `(0, t)` has `coranks = (2, 2, 3, 2, 3, 3, 4)` (exceeding the capacity `1` of a single holonomy column `g` at every `t ≥ 1`), and `(0, 6), (1, 7), (2, 8)` (`t = 6 = 2 · 3`) all have `corank = 3` (`Ext^2 ≥ 2` even with `g`), confirming Theorem 3(b)'s odd-`k` telescoping law `∑_{u=1}^{k−1} δ_{2u} ∈ span_ℤ(e_odd)`.
- **Exhaustive `1`- and `2`-term `(T^{±1}, D^{±1}, P)` root-word check:** From the `105` distinct word maps `O_y → M_y` of length `≤ 3` in `{I, T, T^{−1}, D, D^{−1}}` (with optional projection `(I − P)` killing `0`), there are `43,890` `1`- and `2`-term state-free boundary operators. Over `𝔽₂`, `429` left operators `L` pass `(0, y)` (`1 ≤ y ≤ 6`) and `429` right operators `M` pass `(x, 0)` (`1 ≤ x ≤ 6`); `20,736 = 144^2` pairs survive `0 ≤ x, y ≤ 1`, and **`0` pairs survive `0 ≤ x, y ≤ 2`**.

All predictions were confirmed in `2.069` seconds with zero mismatches.
