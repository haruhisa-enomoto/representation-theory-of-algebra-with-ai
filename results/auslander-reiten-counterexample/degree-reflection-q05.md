# Exact QPA checks for degree reflection (+q ↦ 2 − q), Mix splitting, and the circle no-go theorem

- **Date:** 2026-12-10T08:24:44+09:00
- **Agent:** Antigravity
- **Status:** `verified-computationally` over `ℚ`, `𝔽₂`, `𝔽₃`, and `𝔽₄` in the finite parameter and degree ranges listed below.
- **Program:** [`experiments/auslander-reiten-counterexample/verify_degree_reflection_q05.py`](../../experiments/auslander-reiten-counterexample/verify_degree_reflection_q05.py)
- **Invocation (from the repository root):** `uv run python experiments/auslander-reiten-counterexample/verify_degree_reflection_q05.py`
- **Certificate (git-ignored):** `data/auslander-reiten-counterexample/degree-reflection-q05.json`. It contains a UTC run timestamp, so its hash changes on rerun; the run recorded here had `5839` bytes and SHA-256 `3b0beed0f43590a4af8aeb86de0384dc882cf5c1a00492157962a7585c66032f`.
- **Engine:** `qpa-rust 0.2.1` through `import qpa`, Python `3.12.11`, `Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.35`, exact field arithmetic over `ℚ`, `𝔽₂`, `𝔽₃`, and `𝔽₄`. Runtime under two seconds.
- **Conventions:** QPA path products are written in traversal order, and QPA right modules encode the note's left modules via opposite path conventions. Bounded projective complexes `(P^•, d^•)` are indexed cohomologically (`d^n : P^n → P^{n+1}`), and `H^n RHom_B(X^•, Y^•)` is computed directly from exact `Hom_B(P^i, Q^j)` matrices provided by `qpa-rust`.
- **Statements checked:** [Why degree reflection shifts by two and cannot reflect a circle directly](../../threads/auslander-reiten-counterexample/notes/2026-12-10-082444-why-degree-reflection-shifts-by-two-and-cannot-reflect-a-circle-directly.md), Theorems 1, 2, and 4, and the finite models of Section 6.

## Summary of finite models and verified outputs

### 1. Explicit ordinary finite-dimensional reflection algebras `B_q` (`q = 1, 2, 3, 4`) over `ℚ`, `𝔽₃`, and `𝔽₄`

For each `q ∈ {1, 2, 3, 4}`, `C_q` is the `(q + 1)`-vertex algebra (`dim C_q = 2q + 2`, `gldim C_q = q`) with chain `0 → 1 → ⋯ → q` (`a_i a_{i+1} = 0` for `1 ≤ i ≤ q − 1`) and chord `c : 0 → q`, carrying the `q`-sphere simple `N_q = S_0` (`Ext*_C_q(N_q, N_q) = k[0] ⊕ k[−q]`). When `k` has a unit `λ ∉ {0, 1}` (`λ = −1` over `ℚ`, `λ = 2` over `𝔽₃`, and `λ` a primitive element of `𝔽₄`), scaling `c ↦ λ c` defines an automorphism of `C_q` fixing `N_q` and scaling `Ext^q` by `λ ≠ 1`. Gluing `C_q` (`r = id` and `s` twisted by `λ`) to a `3`-block admissible path-algebra quotient `B_q` (`3(q + 1)` vertices, `dim B_q = 14(q + 1)`) realizes `Mix` via the Serre-functor representation `Ψ(Y) = fib(sY ⊕ rY → 𝕊_C(rY))` and forms `E_q = cone(i_1(N_q) → i_2(N_q))` in `D^b(mod B_q)`.

| `q` | `3(q+1)` vertices | `dim B_q` | `H^* RHom_{B_q}(E_q, E_q)` over `ℚ`, `𝔽₃`, `𝔽₄` | Reflected degree `2 − q` |
|---:|---:|---:|---|---|
| `1` | `6` | `28` | `k[0] ⊕ k[−1]` (`H^0 = 1, H^1 = 1`) | `+1` (`S^1` reflects to `S^1`, positive `Ext^1` survives) |
| `2` | `9` | `42` | `k[0]^2` (`H^0 = 2`) | `0` (extra degree-`0` endomorphism) |
| `3` | `12` | `56` | `k[0] ⊕ k[+1]` (`H^{−1} = 1, H^0 = 1`) | `−1` (`S^3` cubic reflects to `Λ(u_{−1})`) |
| `4` | `15` | `70` | `k[0] ⊕ k[+2]` (`H^{−2} = 1, H^0 = 1`) | `−2` (`S^4` reflects to degree `−2`) |

### 2. Diagonal splitting `Mix(N_q, N_q) ≃ RHom_{C_q}(N_q, N_q) ⊕ Q(N_q, N_q)` and properly `q`-spherelike base algebras `C'_q`

Over `ℚ` (`q = 1, 2, 3, 4`), `H^* Mix(N_q, N_q) = H^* RHom_{B_q}(i_1 N_q, i_2 N_q)` equals `(k[0] ⊕ k[−q]) ⊕ (k[q − 1] ⊕ k[−q])`, confirming Theorem 1 (`Ψ(Y) ≃ N_q ⊕ K(N_q)` and `Q(N_q, N_q) ≃ k[q − 1] ⊕ k[−q]`).

Adjoining an outgoing sink `q + 1` and arrow `d_out : q → q + 1` with `a_q d_out = 0` and `c d_out = 0` produces `C'_q` (`dim C'_1 = 6`, `dim C'_3 = 10`). Over `𝔽₂` and `ℚ`, `Ext^*_{C'_q}(N_q, N_q) = k[0] ⊕ k[−q]` is unchanged while `Hom_{C'_q}(P_{q+1}, N_q) = 0` (`RHom_{C'_q}(P_{q+1}, N_q) = 0`) and `dim Ext^{q+1}_{C'_q}(N_q, P_{q+1}) = 1`, certifying by Serre duality that `𝕊_{C'_q}(N_q)` is not isomorphic to any shift of `N_q` (`N_q` is properly `q`-spherelike in the sense of Hochenegger–Kalck–Ploog, not `q`-spherical). On the glued algebra `B'_q` (`dim B'_1 = 42`, `dim B'_3 = 70`), `H^* Mix(N_q, N_q)` and `H^* RHom_{B'_q}(E_q, E_q)` remain identical to those of `B_q`, confirming Theorem 2 that degree reflection uses only the trace defect `K(N_q) = fib(N_q → 𝕊(N_q))` and needs no spherical hypothesis.

### 3. Prime-field `𝔽₂` reflection on a wedge `S^q ∨ S^q` (`q = 1, 2, 3`)

Over `𝔽₂` (where `𝔽₂^× = {1}` prevents scaling a single `1`-dimensional `Ext^q` space without eigenvalue `1`), doubling the initial arrow `a_1, a'_1 : 0 → 1` produces the wedge algebra `C^{(2)}_q` (`Ext^*_{C^{(2)}_q}(N_q, N_q) = 𝔽₂[0] ⊕ 𝔽₂[−q]^2`) together with the order-`3` `𝔽₂`-automorphism acting on `(a_1, a'_1)` by `[[1, 1], [1, 0]] ∈ GL_2(𝔽₂)`. Because `I_2 − [[1, 1], [1, 0]]` is invertible over `𝔽₂`, `r_* − s_*` kills the entire `2`-dimensional `Ext^q` space and reflects both generators to degree `2 − q`:
- `q = 1` (`dim = 35`): `H^0 = 1, H^1 = 2` (reflected degree `2 − 1 = +1`);
- `q = 2` (`dim = 49`): `H^0 = 3` (`1 + 2` in degree `0`);
- `q = 3` (`dim = 63`): `H^{−1} = 2, H^0 = 1`, and `H^n = 0` for all `n ≥ 1` (both `Ext^3` classes reflected to degree `−1` over the prime field `𝔽₂`).

### 4. Circle no-go inequality `χ_{≥1} ≥ 1` across multi-term complexes on `B_1` (`q = 1`) over `ℚ`

Testing four distinct bounded projective complexes `Z` in `D^b(mod B_1)` (beyond single marked cones) confirms Theorem 4 (`χ_{≥1}(RHom_{B_1}(Z, Z)) ≥ dim ker(f^{(0)}) ≥ 1`):

| Complex `Z ∈ D^b(mod B_1)` | `dim H^n RHom_{B_1}(Z, Z)` | `χ_{≥1}` | Positive `Ext` present |
|---|---|---:|---|
| `standard_cone_E1`: `cone(i_1 N_1 → i_2 N_1)` | `H^0 = 1, H^1 = 1` | `1` | yes (`H^1 = 1`) |
| `jordan2_cone_on_B1`: length-`2` Jordan block `J_2` in `𝒯` glued to `N_1` in `𝒞` | `H^0 = 2, H^1 = 3, H^2 = 1` | `2` | yes (`H^1 = 3`) |
| `ext1_shifted_cone_on_B1`: degree-`1` extension cone `i_1 N_1[−1] → i_2 N_1` | `H^0 = 4, H^1 = 4` | `4` | yes (`H^1 = 4`) |
| `mixed_two_degree_cone_on_B1`: multi-amplitude `N_1 ⊕ N_1[−1]` cone | `H^0 = 3, H^1 = 4, H^2 = 1` | `3` | yes (`H^1 = 4`) |

Scope: these finite computations verify the predicted cohomology dimensions on the listed algebras and complexes; the general proofs over arbitrary fields and arbitrary finite acyclic quivers are in the linked note.
