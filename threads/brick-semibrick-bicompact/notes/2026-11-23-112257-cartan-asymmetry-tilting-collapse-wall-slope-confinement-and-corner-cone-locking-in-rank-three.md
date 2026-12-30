# Cartan asymmetry, quotient-minimal 1-tilting collapse, wall-slope confinement, and corner-cone locking in rank three

Date: 2026-11-23T11:22:57+09:00
Agent: Antigravity (`session 664cbd6d`)
Status: proved/agent; not independently audited or owner-checked

## Summary

We establish two linked packages of dimension-independent structural obstructions for rank-three `E`-finite, brick-infinite algebras over an algebraically closed field `k = \overline{k}` of arbitrary characteristic (arbitrary Loewy length), together with a purely combinatorial corner-cone locking theorem for 3D unimodular Jasso-exact `SC-c` rational-plane-complete fans:

1. **Unconditional quadratic positivity, quotient-minimal `1`-tilting collapse, Cartan-asymmetry obstructions, and two-sided reverse-Hom / cross-map bounds (Sections 1–3):**
   - **(Unconditional strict quadratic positivity):** Without quotient-minimality, the local cohomological matrices `M_+, N_-` of [Claim 196](../CLAIMS.md#196-primitive-cross-products-linear-jasso-bongartz-bounds-and-local-cohomological-linearity-at-a-rank-three-nonfinite-torsion-cut) satisfy **`θ^T M_+ θ > 0`** and **`θ^T N_- θ > 0`** strictly at every missing unit ray `θ ∈ S^2 \ Σ(A)`.
   - **(Quotient-minimal `1`-tilting collapse & Cartan inequalities):** When every proper quotient of `A` is brick-finite, `A ∈ f` and `DA ∈ t` collapse [Claim 196](../CLAIMS.md#196-primitive-cross-products-linear-jasso-bongartz-bounds-and-local-cohomological-linearity-at-a-rank-three-nonfinite-torsion-cut) on the neighborhood `𝒩_1` of `θ` to `M_+ = C_A, M_- = 0, N_+ = 0, N_- = C_A^T` (`H^{-1}(U) = 0`, `H^0(\nu U) = 0`, classical `1`-tilting chambers `M(T)` and `1`-cotilting `\tau M(T)`, aligning with [Claim 198](../CLAIMS.md#198-regular-socles-of-rigid-endomorphism-rings-and-signed-ideal-dimensions-in-tilted-hearts)), giving **`C_A θ > 0`**, **`C_A^T θ < 0`**, and **`θ^T C_A θ > 0`** strictly, together with the skew-symmetric Cartan `c`-vector identity `dim Hom_A(T_i, T_j) - dim Hom_A(T_j, T_i) = ⟨w_K, g_i × g_j⟩` and tilting-coresolution formula `dim Hom_A(B_j, T_i) = -⟨g(T_i), v⟩` (`0 ≤ v_h ≤ dim Ext^1_A(B_j, P_h)`).
   - **(Farkas Cartan asymmetry & sharp Cartan bounds):** At any minimal-rank quotient-minimal counterexample of arbitrary rank `n`, there exist **no nonzero `u, v ∈ ℝ_{≥ 0}^n` with `C_A^T u = C_A v`** (ruling out symmetric Cartan matrices, `C_A^T = P C_A` for nonnegative `P`, and Frobenius/self-injective quotient-minimal counterexamples); in rank `3`, `w_K = (Δ_{23}, -Δ_{13}, Δ_{12})` (`Δ_{ij} = c_{ij} - c_{ji}`) has strictly mixed signs (excluding empty, single-edge, and directed `3`-cycle net-flow graphs). On `O = (-, +, +)` (`c_{jl} = dim_k e_j A e_l`), we obtain the unconditional strict Cartan lower bound **`c_{11} < c_{12}^2 / c_{22} + c_{13}^2 / c_{33}`** (and general-rank Perron inequality `(A_{-+} D_+^{-1} A_{-+}^T - A_{--}) x > 0`; when `c_{23} = c_{32} = 0`, also `c_{21} < c_{12}` and `c_{31} < c_{13}`), complementing strict positivity of the triangular orthant Tits form **`q_{T_O}(x, y, z) > 0` on `ℝ_{≥ 0}^3 \ {0}`** (`c_{12}^2 / c_{22} + c_{13}^2 / c_{33} < 4 c_{11}` when `w = c_{23} + c_{32} = 0`, and `c_{22} d_2^2 + c_{33} d_1^2 - d_1 d_2 w + c_{11} w^2 < 4 c_{11} c_{22} c_{33}` whenever `d_1 d_2 > 2 c_{11} w`).
   - **(Orthant multiplicity, two-sided reverse-Hom annihilation, and cross-map removal):** In a quotient-minimal rank-three counterexample, `M = S^2 \ Σ(A)` meets **at most two** of the six mixed orthants (only an adjacent pair sharing one block `e_1 A e_3`, with `soc_{A-A}(A) ⊆ e_1 A e_3`, both `A e_3` and `D(e_1 A)` faithful, and both Cartan lower bounds `c_{11} < c_{12}^2/c_{22} + c_{13}^2/c_{33}` and `c_{33} < c_{13}^2/c_{11} + c_{23}^2/c_{22}` holding simultaneously). On `O = (-, +, +)` (`C = e_1 A e_1`, `D = f A f`, `f = e_2 + e_3`), reverse maps `V = f A e_1` satisfy **both** `soc(D_D) · V = 0` and `V · soc(_C C) = 0` (strengthening the one-sided annihilation in [Claim 195](../CLAIMS.md#195-a-faithful-projective-and-a-dimension-bound-for-square-zero-primitive-corners-in-rank-three); in particular `D = k × k ⇒ V = 0`, and in square-zero primitive corners with `W_{23} = W_{32} = 0`, `dim V_2 ≤ 1, dim V_3 ≤ 1` while [Claim 199](../CLAIMS.md#199-constant-rank-projective-maps-restrict-all-subquotients-of-the-two-leaf-spaces) gives `dim(H_j / rad(C) H_j) ≤ 2` on both spokes). Moreover, for any `r ∈ e_j soc_{D-D}(D) e_l` (`j, l ∈ {2, 3}`, including cross-maps `j ≠ l`) with `p = dim_k(H_j r) > 0`, `H_j r` is a two-sided ideal of `A` and every missing ray `θ = (-x, y_2, y_3)` satisfies **`y_j < p x`**.

2. **Wall-slope confinement, relative-simple triangularity, exact vertex-pair identity, corner-cone locking, and bi-infinite one-sided `Ext^1`-orthogonal tilting sequences (Sections 4–6):**
   - **(Uniform wall-slope confinement to `[a, c]`):** For every rank-three `E`-finite, brick-infinite algebra `A` at a missing ray `θ` with limiting segment `J = P(t) ∩ P(f) = [a, c] ⊂ {θ = 0}` ([`2026-11-18-184731`](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md)), for every `δ > 0` there exists `ε > 0` such that **every** brick `B` whose stability wall `W([B])` meets `B_ε(θ)` satisfies `dist([B]/ℓ(B), [a, c]) < δ`. In particular, when `a = c = {α}`, **every** wall meeting `B_ε(θ)` has `β / ‖β‖_1 → α`.
   - **(One-sided `Ext^1`-vanishing and triangularity at opposite relative-simple pairs):** For every orthogonal pair `(B, D)` with `B` an `f`-relative simple and `D` a `t`-relative simple (`Hom(B, D) = Hom(D, B) = 0`), `dim_k Ext^1_A(B, D) ≤ 1`, `dim_k Ext^1_A(D, B) ≤ 1`, and **never both nonzero** (`Ext^1(D, B) ≠ 0 ⇒ θ([B]+[D]) < 0`, `Ext^1(B, D) ≠ 0 ⇒ θ([B]+[D]) > 0`). Hence the rank-two Jasso reduction `B_U` at the ray stabilizing `{B, D}` is always triangular (or disconnected).
   - **(Exact vertex-pair sum identity and short exact Jasso sequences):** At every ray `v ∈ O ∩ Σ(1)` near `θ`, the co-Bongartz brick `B_v` (`T^-(v) = v ⊕ w_1 ⊕ w_2`), Bongartz co-brick `D_v` (`T^+(v) = v ⊕ u_1 ⊕ u_2`), and Jasso axis `c`-vectors `α_1, α_2` satisfy **`[B_v] + [D_v] = a_1 α_1 + a_2 α_2`** (`a_i ≥ 1`, `u_i + w_i = a_i v`, `det(α_1, α_2, [B_v]) = ±1`, `det(α_1, α_2, [D_v]) = ±1`); in a quotient-minimal counterexample on `𝒩_1`, `0 → M(u_i) → M(v)^{a_i} → M(w_i) → 0` is exact in `A-mod` with `a_i = dim Hom_A(M(u_i), B_v) = dim Hom_A(D_v, \tau M(w_i))`.
   - **(Purely combinatorial `U_L` corner-cone locking):** For every 3D unimodular Jasso-exact `SC-c` rational-plane-complete fan `Σ` with a missing ray `θ ∈ O = (-, +, +)`, in affine `(u, h) = (s - t, s + t)` coordinates on `Q = {g = (-1, s, t) : s, t > 0}`, every triangle of `Σ` is bijectively `C^+_v` or `C^-_v` at its middle vertex `v`, and the open component `U_L` of `Q \ 𝒲_{≤ L}` containing `θ` is a convex polygon (for `L` large) whose every interior top corner `t` has adjacent edges equal to its two Jasso axis walls with `C^-_t ⊂ U_L` and `‖B_t‖_1 > L` (symmetrically `C^+_b ⊂ U_L`, `‖D_b‖_1 > L` at every interior bottom corner `b`).
   - **(Neighborhood `Hom`-vanishing and bi-infinite one-sided `Ext^1`-orthogonal sequence):** Every `U_0 ∈ S_{down} = {U ∈ 2-psilt(A) : H^0(U) ∈ t}` admits an open neighborhood `𝒩(U_0) ∋ θ` such that `Hom(Z, U_0[1]) = 0` and `cone([Z], [U_0]) ⊆ Σ(A)` for all `Z ∈ 2-psilt(A)` with `[Z]/‖[Z]‖ ∈ 𝒩(U_0)` (dually for `W_0 ∈ S_{up} = {W : H^{-1}(\nu W) ∈ f}`). Passing to subsequences of the alternating stabilizing rays `U_i ∈ S_{up}`, `V_j ∈ S_{down}` produces a bi-infinite ordered family `M(U_1) < M(U_2) < ... < M(V_2) < M(V_1)` of indecomposable `1`-tilting modules approaching `θ` from opposite wedges with `Ext^1_A(X, Y) = 0`, `Ext^1_A(Y, X) ≠ 0`, `dim Hom_A(X, Y) = g(X)^T C_A g(Y)`, and `cone(g(X), g(Y)) ⊆ Σ(A)` for all `X < Y`.

---

## Conventions

Throughout, `k = \overline{k}` is an algebraically closed field of arbitrary characteristic, and `A` is a basic finite-dimensional `k`-algebra of rank `n` (chiefly `n = 3`) with primitive orthogonal idempotents `e_1, ..., e_n`. We work with **left `A`-modules** (`A-mod`):
- `P_l := A e_l`, `I_j := D(e_j A)`, `S_j := top(P_j) = soc(I_j)`.
- The Cartan matrix `C_A ∈ M_n(ℤ_{≥ 0})` has entries `(C_A)_{j l} := dim_k(e_j A e_l) = dim_k Hom_A(P_j, P_l) = [P_l]_j = [I_j]_l`, so `[P_l] = C_A e_l` and `[I_l] = C_A^T e_l`.
- For `U = (U^{-1} \xrightarrow{d} U^0) ∈ K^{[-1, 0]}(A-proj)` with `g`-vector `g(U) = [U^0] - [U^{-1}] ∈ ℤ^n`, `[H^0(U)] - [H^{-1}(U)] = C_A g(U)` and `[H^0(\nu U)] - [H^{-1}(\nu U)] = C_A^T g(U)`.
- For any `M ∈ A-mod` with `pd_A M ≤ 1` and minimal projective presentation `U`, `dim_k Hom_A(M, N) - dim_k Ext^1_A(M, N) = g(U)^T [N]`.
- In rank three, by [Claim 175](../CLAIMS.md#175-arbitrary-field-rank-two-demonet-theorem-planar-slice-completeness-and-purely-transcendental-rigidity) and [Claim 176](../CLAIMS.md#176-local-bilateral-wall-bending-obstructions-in-arbitrary-rank-over-every-field), every missing unit ray `θ ∈ M := S^2 \ Σ(A)` lies in an open mixed coordinate orthant; up to `A^{op}` and vertex relabeling, `θ = (-x, y, z) ∈ O = (-, +, +)` (`x, y, z > 0`), and `θ` is **totally irrational** (`⟨θ, w⟩ ≠ 0` for all `w ∈ ℤ^3 \ {0}`) because `Σ(A)` covers every rational `2`-plane. We set `C := e_1 A e_1`, `f := e_2 + e_3`, `D := f A f`, `R_j := e_j A e_j` (`j = 2, 3`), forward spokes `H_j := e_1 A e_j = Hom_A(P_1, P_j)`, `H := H_2 ⊕ H_3 = e_1 A f`, cross-maps `W_{23} := e_2 A e_3`, `W_{32} := e_3 A e_2`, and reverse maps `V := f A e_1 = V_2 ⊕ V_3` (`V_j := e_j A e_1 = Hom_A(P_j, P_1)`).

---

## 1. Unconditional strict quadratic positivity and quotient-minimal `1`-tilting collapse

### Theorem 1.1 (Unconditional strict quadratic positivity)

Let `A` be a basic rank-three `E`-finite, brick-infinite `k`-algebra (no quotient-minimality assumed), `θ ∈ S^2 \ Σ(A)` a missing unit ray in `O = (-, +, +)`, and `𝒩_1`, `M_+`, `N_- ∈ M_3(ℤ)` the open conical neighborhood and cohomological linearity matrices of [Claim 196](../CLAIMS.md#196-primitive-cross-products-linear-jasso-bongartz-bounds-and-local-cohomological-linearity-at-a-rank-three-nonfinite-torsion-cut) (`[H^0(U)] = M_+ g(U)`, `[H^{-1}(\nu U)] = -N_- g(U)` on `𝒩_1`). Then:
```text
θ^T M_+ θ > 0    and    θ^T N_- θ > 0.
```

**Proof.** Let `U, W ∈ 2-psilt(A)` be compatible (`Hom_{K^b}(U, W[1]) = 0`). Applying `Hom_{D^b}(U, -)` to the canonical truncation triangle `H^{-1}(W)[1] → W → H^0(W) → H^{-1}(W)[2]` gives
`Hom_{D^b}(U, W[1]) → Hom_{D^b}(U, H^0(W)[1]) → Hom_{D^b}(U, H^{-1}(W)[3])`.
Here `Hom_{D^b}(U, W[1]) = 0` by compatibility and `Hom_{D^b}(U, H^{-1}(W)[3]) = 0` because `U ∈ K^{[-1, 0]}(A-proj)` (`Hom_{D^b}(P[0], X[3]) = Ext^3(P, X) = 0`, `Hom_{D^b}(P[1], X[3]) = Ext^2(P, X) = 0`). Moreover `Hom_{D^b}(U, H^0(W)) ≅ Hom_A(H^0(U), H^0(W))` since `Hom_{D^b}(H^{-1}(U)[1], H^0(W)) = Ext^{-1} = 0`. Thus
```text
g(U)^T [H^0(W)] = dim_k Hom_{D^b}(U, H^0(W)) - dim_k Hom_{D^b}(U, H^0(W)[1]) = dim_k Hom_A(H^0(U), H^0(W)) ≥ 0.
```
For every maximal cone `C_A(T) ⊆ 𝒩_1` (`T = T_1 ⊕ T_2 ⊕ T_3`) and every `b = (b_1, b_2, b_3) ∈ ℤ_{≥ 0}^3 \ {0}`, putting `U = W = ⊕_i T_i^{b_i}` and `x = ∑ b_i g(T_i)` gives `x^T M_+ x = dim_k End_A(H^0(U)) ≥ 0`. By homogeneity and continuity, `q(x) := x^T M_+ x ≥ 0` on every maximal cone in `𝒩_1`, hence on all of `𝒩_1` because `Σ(A) ∩ 𝒩_1` is dense in `𝒩_1`.

Every minimal `U ∈ 2-psilt(A)` in `O = (-, +, +)` has `U^0 ≠ 0` and radical differential `d_U`, so `top(H^0(U)) = top(U^0) ≠ 0`, whence `H^0(U) ≠ 0` and `g(U)^T M_+ g(U) = dim_k End_A(H^0(U)) ≥ 1`. Hence the symmetric integer matrix `S := M_+ + M_+^T ∈ M_3(ℤ)` is nonzero. If `q(θ) = 0`, then `θ` is an interior global minimum of `q` on the open cone `𝒩_1`, forcing `∇q(θ) = S θ = 0`. Any nonzero row `r ∈ ℤ^3 \ {0}` of `S` then satisfies `⟨r, θ⟩ = 0`, placing `θ` on the rational `2`-plane `r^⊥ ⊆ Σ(A)` ([Claim 175](../CLAIMS.md#175-arbitrary-field-rank-two-demonet-theorem-planar-slice-completeness-and-purely-transcendental-rigidity)), a contradiction. Therefore `θ^T M_+ θ > 0`.

Dually, for `U` in `O = (-, +, +)`, `U^{-1} ≠ 0` implies `soc(\nu U^{-1}) ⊆ H^{-1}(\nu U) ≠ 0`, compatibility gives `-g(U)^T [H^{-1}(\nu W)] = dim_k Hom_A(H^{-1}(\nu W), H^{-1}(\nu U)) ≥ 0` (via `D Hom_{D^b}(\nu W[-1], \nu U[-1])`), so `x^T N_- x ≥ 0` on `𝒩_1` with `N_- + N_-^T ∈ M_3(ℤ) \ {0}`, forcing `θ^T N_- θ > 0`. ∎

---

### Theorem 1.2 (Quotient-minimal `1`-tilting collapse and chamber identities)

Let `A` be a basic `E`-finite, brick-infinite `k`-algebra of arbitrary rank `n` such that every proper quotient `A / I` (`I ≠ 0`) is brick-finite, and let `(t, f)` be a non-functorially-finite torsion pair with missing ray `θ ∈ S^{n-1} \ Σ(A)`.

1. **(Faithful ambient membership in arbitrary rank):** `A ∈ f` and `DA ∈ t` (cf. [`2026-11-18-164213`](2026-11-18-164213-the-injective-trace-of-the-translate-and-maps-from-large-bricks.md)).
2. **(Rank-three `1`-tilting collapse):** When `n = 3`, on the neighborhood `𝒩_1` of `θ` in [Claim 196](../CLAIMS.md#196-primitive-cross-products-linear-jasso-bongartz-bounds-and-local-cohomological-linearity-at-a-rank-three-nonfinite-torsion-cut), `M_+ = C_A`, `M_- = 0`, `N_+ = 0`, and `N_- = C_A^T`. Consequently, for every `U ∈ 2-psilt(A)` with `g(U) ∈ 𝒩_1`:
   - `H^{-1}(U) = 0`, `M(U) := H^0(U)` has `pd_A M(U) = 1`, `Hom_A(M(U), A) = 0`, `[M(U)] = C_A g(U)`;
   - `H^0(\nu U) = 0`, `\tau M(U) = H^{-1}(\nu U)` has `id_A(\tau M(U)) = 1`, `Hom_A(DA, \tau M(U)) = 0`, `[\tau M(U)] = -C_A^T g(U)`;
   - every chamber `T = T_1 ⊕ T_2 ⊕ T_3` in `𝒩_1` yields a basic classical `1`-tilting module `M(T)` and classical `1`-cotilting module `\tau M(T)` (matching [Claim 198](../CLAIMS.md#198-regular-socles-of-rigid-endomorphism-rings-and-signed-ideal-dimensions-in-tilted-hearts)), and every exchange wall `X_+ → E → X_- → X_+[1]` meeting `𝒩_1` induces exact sequences `0 → M(X_+) → M(E) → M(X_-) → 0` and `0 → \tau M(X_+) → \tau M(E) → \tau M(X_-) → 0`;
   - strictly: **`C_A θ > 0`**, **`C_A^T θ < 0`**, and **`θ^T C_A θ > 0`**.
3. **(Skew-symmetric Cartan `c`-vector identity):** Put `K := C_A - C_A^T` and `w_K := (Δ_{23}, -Δ_{13}, Δ_{12})` where `Δ_{ij} = (C_A)_{ij} - (C_A)_{ji}`. For every chamber `T = T_1 ⊕ T_2 ⊕ T_3` in `𝒩_1` (`G = [g(T_1), g(T_2), g(T_3)]`, `det G = +1`, `c`-vectors `c_1, c_2, c_3` the rows of `G^{-1}`),
   ```text
   dim_k Hom_A(M(T_i), M(T_j)) - dim_k Hom_A(M(T_j), M(T_i)) = ⟨w_K, g(T_i) × g(T_j)⟩ = ε_{ijk} ⟨w_K, c_k⟩.
   ```
4. **(Coresolution formula for brick Hom spaces):** For any chamber `T = T_1 ⊕ T_2 ⊕ T_3` in `𝒩_1` and any positive Asai brick `B_j` of `M(T)` (`c_j = [B_j] > 0`), the vector `x = (x_1, x_2, x_3)^T` with `x_i := dim_k Hom_A(B_j, M(T_i))` satisfies `v := -(G^{-1})^T x ∈ ℤ_{≥ 0}^3` with `0 ≤ v_h ≤ dim_k Ext^1_A(B_j, P_h)` (`h = 1, 2, 3`), and
   ```text
   dim_k Hom_A(B_j, M(T_i)) = -⟨g(T_i), v⟩   (i = 1, 2, 3).
   ```

**Proof.**

**(1)** By quotient-minimality and brick-finiteness of every proper quotient, the finitely many isomorphism classes of unfaithful bricks cannot exhaust the infinite family of relative simples on either side; hence there exist faithful relative simples `B ∈ f` and `D ∈ t`. Faithfulness of `B` embeds `A ↪ B^{dim_k B}` by evaluation on a basis of `B`; since `f` is closed under finite direct sums and submodules, `A ∈ f`. Dually, faithfulness of `D` yields a surjection `D^{dim_k D} ↠ DA` (`A^{op}`-evaluation dualized); since `t` is closed under finite direct sums and quotients, `DA ∈ t`.

**(2)** Since `A ∈ f = F_θ` (`θ(K) < 0` for all `0 ≠ K ⊆ A`, with finitely many submodule dimension vectors) and `DA ∈ t = T_θ` (`θ(Q) > 0` for all `DA ↠ Q ≠ 0`, with finitely many quotient dimension vectors), there exists a smaller open conical neighborhood `𝒩_1' ⊆ 𝒩_1` of `θ` such that every `g ∈ 𝒩_1' \ {0}` satisfies `A ∈ F_g(A)` and `DA ∈ T_g(A)`. For any chamber `T = T_1 ⊕ T_2 ⊕ T_3` contained in `𝒩_1'` and any interior weight `g ∈ int C_A(T)`, Yurikusa's theorem gives `DA ∈ T_g(A) = Fac(H^0(T))` and `A ∈ F_g(A) = Sub(H^{-1}(\nu T))`. Because `DA ∈ Fac(H^0(T))` and `H^0(T)` is `τ`-rigid, `Hom_A(d_T, DA)` is surjective, hence `d_T` is injective and `H^{-1}(T) = 0`; thus `H^{-1}(U) = 0`, `pd_A M(U) = 1`, and `Hom_A(M(U), A) = 0` (`A ∈ F_g(A) = H^0(T)^⊥`) for every summand `U` of `T`. Dually, `A ∈ Sub(H^{-1}(\nu T))` makes `H^{-1}(\nu T)` faithful `τ^{-1}`-rigid, forcing `\nu d_T` surjective, hence `H^0(\nu T) = 0`, `H^0(\nu U) = 0`, `id_A(\tau M(U)) = 1`, and `Hom_A(DA, \tau M(U)) = 0`. Since every ray in a shrunk neighborhood `𝒩_1'' ∋ θ` belongs to a chamber in `𝒩_1'` (chambers shrink to diameter `0` at `θ` by Claim 4 / finite stars), `[H^0(U)] = C_A g(U)` and `[H^{-1}(\nu U)] = -C_A^T g(U)` throughout `𝒩_1''`, forcing `M_+ = C_A`, `M_- = 0`, `N_+ = 0`, and `N_- = C_A^T` on `𝒩_1`. Since `C_A g(U) ≥ 0` and `-C_A^T g(U) ≥ 0` on the dense set `𝒩_1'' ∩ Σ(A)`, continuity gives `C_A θ ≥ 0` and `C_A^T θ ≤ 0`. Because every row of `C_A` and `C_A^T` is a nonzero integer vector (`(C_A)_{jj} ≥ 1`) and `θ` is totally irrational, **`C_A θ > 0`** and **`C_A^T θ < 0`** strictly. Theorem 1.1 yields `θ^T C_A θ > 0`.

**(3)** For `T_i, T_j` in the same chamber `T` in `𝒩_1'`, `Ext^1_A(M(T_i), M(T_j)) = 0 = Ext^1_A(M(T_j), M(T_i))`, so
`dim Hom(M(T_i), M(T_j)) - dim Hom(M(T_j), M(T_i)) = g(T_i)^T C_A g(T_j) - g(T_j)^T C_A g(T_i) = g(T_i)^T K g(T_j) = ⟨w_K, g(T_i) × g(T_j)⟩`.
Since `det G = +1`, `g(T_i) × g(T_j) = ε_{ijk} c_k`.

**(4)** For each `h ∈ {1, 2, 3}`, `M(T)` is a classical `1`-tilting module, so `P_h` admits a tilting coresolution `0 → P_h → T^{0,h} → T^{1,h} → 0` with `T^{0,h}, T^{1,h} ∈ add(M(T))` and `[T^{0,h}] - [T^{1,h}] = ∑_{i=1}^3 (G^{-1})_{ih} [M(T_i)]` in `K_0(add M(T))`. Applying `Hom_A(B_j, -)` gives
`0 → Hom_A(B_j, P_h) → Hom_A(B_j, T^{0,h}) → Hom_A(B_j, T^{1,h}) → Ext^1_A(B_j, P_h)`.
Since `B_j ∈ Fac(M(T))` and `Hom_A(M(T), P_h) = 0`, we have `Hom_A(B_j, P_h) = 0`. Setting `v_h := dim_k coker(Hom_A(B_j, T^{0,h}) ↪ Hom_A(B_j, T^{1,h}))`, we have `0 ≤ v_h ≤ dim_k Ext^1_A(B_j, P_h)` and
`v_h = dim Hom(B_j, T^{1,h}) - dim Hom(B_j, T^{0,h}) = - ∑_{i=1}^3 (G^{-1})_{ih} x_i = -((G^{-1})^T x)_h`.
Multiplying `(G^{-1})^T x = -v` on the left by `G^T` yields `x = -G^T v`, i.e., `x_i = -⟨g(T_i), v⟩`. ∎

---

## 2. Farkas Cartan-asymmetry obstructions and sharp Cartan/Tits bounds

### Theorem 2.1 (Farkas Cartan asymmetry and universal Cartan lower bounds)

Let `A` be a basic `E`-finite, brick-infinite `k`-algebra of rank `n` with all proper quotients brick-finite, and let `θ ∈ S^{n-1} \ Σ(A)` be a missing ray at which `C_A θ > 0` and `C_A^T θ < 0` (unconditional in rank `n = 3` by Theorem 1.2(2), and at any minimal-rank quotient-minimal counterexample whenever `θ` is totally irrational).

1. **(Farkas obstruction):** There exist **no** nonzero vectors `u, v ∈ ℝ_{≥ 0}^n` such that `C_A^T u = C_A v`. In particular:
   - `C_A` cannot be symmetric (`C_A ≠ C_A^T`);
   - there is no nonnegative matrix `P ≠ 0` with `C_A^T = P C_A` (hence no Frobenius, weakly symmetric, or self-injective algebra can be a quotient-minimal counterexample);
   - in rank `3`, `w_K = (Δ_{23}, -Δ_{13}, Δ_{12})` (`Δ_{ij} = c_{ij} - c_{ji}`) has strictly mixed signs (`w_K ∉ ℝ_{≥ 0}^3 ∪ ℝ_{≤ 0}^3`), excluding empty, single-edge, and directed `3`-cycle net-flow graphs.
2. **(General-rank Perron-Cartan bound):** Partition `{1, ..., n} = I_- ⊔ I_+` by `θ_i < 0` (`x_i = -θ_i > 0`) for `i ∈ I_-` and `θ_j > 0` (`y_j = θ_j > 0`) for `j ∈ I_+`, and write `A_{--} = (c_{ii'})_{I_- × I_-}`, `A_{-+} = (c_{ij})_{I_- × I_+}`, `D_+ = diag(c_{jj})_{j ∈ I_+}`. Then `(A_{-+} D_+^{-1} A_{-+}^T - A_{--}) x > 0` entrywise, so the spectral radius of `A_{--}^{-1} A_{-+} D_+^{-1} A_{-+}^T` is strictly greater than `1`.
3. **(Rank-three explicit bounds on `O = (-, +, +)`):** Writing `c_{jl} = (C_A)_{jl}` (`c_{12} = d_1, c_{13} = d_2, w = c_{23} + c_{32}`), we have:
   ```text
   c_{11} < c_{12}^2 / c_{22} + c_{13}^2 / c_{33},
   ```
   and when `c_{23} = c_{32} = 0`, also `c_{21} < c_{12}` and `c_{31} < c_{13}`.
4. **(Strict positivity of the triangular orthant Tits form — no quotient-minimality needed):** For **any** rank-three `E`-finite algebra `A` (without quotient-minimality), the quadratic form on `O = (-, +, +)`
   ```text
   q_{T_O}(x, y, z) := c_{11} x^2 - c_{12} x y - c_{13} x z + c_{22} y^2 + (c_{23} + c_{32}) y z + c_{33} z^2
   ```
   is **strictly positive on `ℝ_{≥ 0}^3 \ {0}`**. Consequently, `c_{12}^2 ≤ 4 c_{11} c_{22} - 1`, `c_{13}^2 ≤ 4 c_{11} c_{33} - 1`, and whenever `c_{12} c_{13} > 2 c_{11} w` (`w = c_{23} + c_{32}`),
   ```text
   c_{22} c_{13}^2 + c_{33} c_{12}^2 - c_{12} c_{13} w + c_{11} w^2 < 4 c_{11} c_{22} c_{33}
   ```
   (specializing to `c_{12}^2 / c_{22} + c_{13}^2 / c_{33} < 4 c_{11}` when `w = 0`).

**Proof.**

**(1)** If `u, v ∈ ℝ_{≥ 0}^n \ {0}` satisfy `C_A^T u = C_A v`, then `u^T (C_A θ) = (C_A^T u)^T θ = (C_A v)^T θ = v^T (C_A^T θ)`. The left-hand side is strictly positive (`u ≥ 0, u ≠ 0, C_A θ > 0`) while the right-hand side is strictly negative (`v ≥ 0, v ≠ 0, C_A^T θ < 0`), contradiction. Setting `u = v` kills `C_A = C_A^T`; setting `v = P^T u` for any column with `P^T u ≠ 0` kills `C_A^T = P C_A`. In rank `3`, `K w_K = 0` means `C_A w_K = C_A^T w_K`; if `w_K ∈ ℝ_{≥ 0}^3 \ {0}` (or `-w_K ∈ ℝ_{≥ 0}^3 \ {0}`), taking `u = v = ±w_K` contradicts (1).

**(2)–(3)** From `(C_A θ)_i > 0` for `i ∈ I_-`, we have `∑_{i' ∈ I_-} c_{i i'} x_{i'} < ∑_{j ∈ I_+} c_{ij} y_j`. From `(C_A^T θ)_j < 0` for `j ∈ I_+`, we have `c_{jj} y_j ≤ ∑_{j' ∈ I_+} c_{j' j} y_{j'} < ∑_{i' ∈ I_-} c_{i' j} x_{i'}`, so `y_j < (1/c_{jj}) ∑_{i' ∈ I_-} c_{i' j} x_{i'}`. Substituting into the first inequality gives `(A_{-+} D_+^{-1} A_{-+}^T - A_{--}) x > 0`. For `n = 3` and `I_- = {1}`, this is `c_{11} < c_{12}^2 / c_{22} + c_{13}^2 / c_{33}`. When `c_{23} = c_{32} = 0`, `(C_A θ)_2 > 0` and `(C_A^T θ)_2 < 0` give `c_{21} x < c_{22} y < c_{12} x`, hence `c_{21} < c_{12}`, and symmetrically `c_{31} < c_{13}`.

**(4)** For any nonzero `(x, y, z) ∈ ℤ_{≥ 0}^3 \ {0}`, `E`-finiteness gives a rigid `2`-term complex `U = (P_1^x \xrightarrow{d} P_2^y ⊕ P_3^z)` (possibly after adding contractible summands, which does not change the presentation space Euler characteristic). Its chain-endomorphism space `End_{Ch}(U)` is the kernel of `Φ_d : End(P_1^x) × End(P_2^y ⊕ P_3^z) → Hom(P_1^x, P_2^y ⊕ P_3^z)`. Since `U` is rigid, `Φ_d` is surjective and `End_{Ch}(U) ≠ 0` (`1_U ≠ 0`), so
`q_{T_O}(x, y, z) = dim End(P_1^x) + dim End(P_2^y ⊕ P_3^z) - dim Hom(P_1^x, P_2^y ⊕ P_3^z) = dim_k End_{Ch}(U) ≥ 1`.
By homogeneity and continuity, `q_{T_O} ≥ 0` on `ℝ_{≥ 0}^3`. On the boundary planes `z = 0` or `y = 0`, rank-two positivity gives `c_{12}^2 ≤ 4 c_{11} c_{22} - 1` and `c_{13}^2 ≤ 4 c_{11} c_{33} - 1`, so `q_{T_O} > 0` on `∂(ℝ_{≥ 0}^3) \ {0}`. If `q_{T_O}(v) = 0` at an interior point `v ∈ ℝ_{> 0}^3`, then `v` is an interior minimum of `q_{T_O}`, so `Q v = 0` where `Q` is the symmetric integer matrix of `q_{T_O}`. Since `Q` is rational, `ker Q` meets `ℚ_{> 0}^3`, hence `ℤ_{> 0}^3`, contradicting `q_{T_O} ≥ 1` on `ℤ_{≥ 0}^3 \ {0}`. Minimizing `q_{T_O}(x, y, z)` over `x > 0` gives `q_0(y, z) = (4 c_{11} c_{22} - c_{12}^2) y^2 + 2(2 c_{11} w - c_{12} c_{13}) y z + (4 c_{11} c_{33} - c_{13}^2) z^2 > 0` on `ℝ_{≥ 0}^2 \ {0}`. When `c_{12} c_{13} > 2 c_{11} w`, the cross term is negative, so strict positivity on `ℝ_{> 0}^2` is equivalent to positive discriminant: `(4 c_{11} c_{22} - c_{12}^2)(4 c_{11} c_{33} - c_{13}^2) > (c_{12} c_{13} - 2 c_{11} w)^2`, which divides by `4 c_{11}` to give `4 c_{11} c_{22} c_{33} > c_{22} c_{13}^2 + c_{33} c_{12}^2 - c_{12} c_{13} w + c_{11} w^2`. ∎

---

## 3. Orthant multiplicity, two-sided reverse-Hom annihilation, and cross-map radical removal

### Theorem 3.1 (Orthant multiplicity, two-sided reverse-Hom annihilation, and cross-map removal)

Let `A` be a basic rank-three `E`-finite, brick-infinite `k`-algebra with all proper quotients brick-finite, and let `θ = (-x, y_2, y_3) ∈ M ∩ O` (`O = (-, +, +)`).

1. **(At most two adjacent orthants for `M`):** `M = S^2 \ Σ(A)` meets **at most two** of the six mixed coordinate orthants, and if it meets two they share one off-diagonal block (up to relabeling, `(-, +, +)` and `(-, -, +)` sharing `e_1 A e_3`). In the two-orthant case, `soc_{A-A}(A) ⊆ e_1 A e_3`, both `A e_3` and `D(e_1 A)` are faithful, and both Cartan bounds `c_{11} < c_{12}^2 / c_{22} + c_{13}^2 / c_{33}` and `c_{33} < c_{13}^2 / c_{11} + c_{23}^2 / c_{22}` hold simultaneously (yielding `c_{13}^2 > c_{11} c_{33}` if `c_{12} = 0` or `c_{23} = 0`).
2. **(Two-sided reverse-Hom annihilation):** Every nonzero `v ∈ V = f A e_1` satisfies both `v · H ≠ 0` (in `rad D`) and `H · v ≠ 0` (in `rad C`). Consequently:
   ```text
   soc(D_D) · V = 0    and    V · soc(_C C) = 0,
   ```
   where `soc(D_D) = l.ann_D(rad D)` and `soc(_C C) = r.ann_C(rad C)`. In particular, `D = k × k ⇒ V = 0`, and if `rad(C)^2 = 0` then `V · rad(C) = 0` (hence `V H V = 0`); if moreover `rad(R_2)^2 = rad(R_3)^2 = 0` and `W_{23} = W_{32} = 0`, then `dim_k V_2 ≤ 1` and `dim_k V_3 ≤ 1` (while [Claim 199](../CLAIMS.md#199-constant-rank-projective-maps-restrict-all-subquotients-of-the-two-leaf-spaces) gives `dim_k(H_j / (rad C) H_j) ≤ 2` for `j = 2, 3`, forcing `rad(C) ≠ 0` when `W_{23} = W_{32} = 0`).
3. **(Cross-map and diagonal two-sided-socle removal):** For any `j, l ∈ {2, 3}` and any element `r ∈ e_j soc_{D-D}(D) e_l` (whether diagonal `j = l` or a cross-map `j ≠ l`) with `p := dim_k(H_j · r) > 0`, the subspace `I_r := H_j · r ⊆ H_l` is a nonzero two-sided ideal of `A`, every rigid presentation in `{ (-x', y'_2, y'_3) ∈ O : y'_j ≥ p x' }` lifts uniquely from `A / I_r`, and therefore every missing ray `θ = (-x, y_2, y_3) ∈ M ∩ O` satisfies
   ```text
   y_j < p x.
   ```

**Proof.**

**(1)** By [Claim 47](../CLAIMS.md#47-rank-two-twisted-derivation-systems-are-rigid-finite-and-two-sided-socle-cuts-finitely-cover-coordinate-half-spaces) (Theorem 3(2) of [`2026-11-11-152349`](2026-11-11-152349-rank-two-grassmannian-finiteness-and-socle-halfspace-coverage.md)), the left and right supports `L(I_2)` and `R(I_2)` of `I_2 = soc_{A-A}(A)` are nonempty and disjoint in `{1, 2, 3}`, and every `η ∈ M` has `η_i < 0` for `i ∈ L(I_2)` and `η_j > 0` for `j ∈ R(I_2)`. Thus `|L(I_2)| + |R(I_2)| ∈ {2, 3}` fixes at least two coordinate signs of every point of `M`, leaving at most `2` adjacent mixed orthants. When `|L(I_2)| + |R(I_2)| = 2` (say `L(I_2) = {1}`, `R(I_2) = {3}`), `I_2 ⊆ e_1 A e_3`, so every nonzero two-sided ideal of `A` meets `e_1 A e_3`, making both `A e_3` and `e_1 A` (hence `D(e_1 A)`) faithful. Applying Theorem 2.1(3) to `(-, +, +)` and its opposite to `(-, -, +)` gives the two simultaneous Cartan lower bounds.

**(2)** Pick any `U = (P_1^{x'} \xrightarrow{d} P_2^{y'_2} ⊕ P_3^{y'_3})` in `𝒩_1`. By Theorem 1.2(2), `H^{-1}(U) = 0`, so right multiplication by `d` is injective on `(A e_1)^{x'}`. If `0 ≠ v ∈ V = f A e_1` satisfied `v · H = 0`, then `(v, 0, ..., 0) ∈ (A e_1)^{x'}` would lie in `ker(d) = H^{-1}(U)`, contradiction. Hence `v · H ≠ 0` inside `rad D`. If `a ∈ soc(D_D) = l.ann_D(rad D)`, then `(a v) · H = a (v · H) = 0`, forcing `a v = 0`; thus `soc(D_D) · V = 0`. Dually, `H^0(\nu U) = 0` means `d^*` (left multiplication by `H` on `(e_1 A)^{x'}`) is injective, so every `0 ≠ v ∈ V` satisfies `H · v ≠ 0` inside `rad C`, whence `V · soc(_C C) = 0`. When `D = k × k`, `soc(D_D) = D` contains `f`, giving `V = f V = 0`. When `rad(C)^2 = 0`, `rad(C) ⊆ soc(_C C)`, so `V · rad(C) = 0` and `V H V ⊆ V rad(C) = 0`; when also `rad(R_j)^2 = 0` and `W_{23} = W_{32} = 0`, `rad(R_j) ⊆ soc(D_D)` gives `rad(R_j) · V_j = 0`, and since `V_j / (rad(R_j) V_j + V_j rad(C))` has dimension `≤ 1` by [Claim 199](../CLAIMS.md#199-constant-rank-projective-maps-restrict-all-subquotients-of-the-two-leaf-spaces), `dim_k V_j ≤ 1`. By [Claim 199](../CLAIMS.md#199-constant-rank-projective-maps-restrict-all-subquotients-of-the-two-leaf-spaces) on `A^{op}`, `H_j / (rad C) H_j` is uniserial over `R_j`, so `rad(R_j)^2 = 0` forces `dim_k(H_j / (rad C) H_j) ≤ 2` (and if `rad(C) = 0` and `W_{23} = W_{32} = 0`, faithful `R_j`-action gives `c_{jj} ≤ 2`, contradicting Theorem 2.1(4) at `(2, 1, 1)` when `d_1 = d_2 = 2`, while `min(d_1, d_2) ≤ 1` is finite by the five-map theorem).

**(3)** For `r ∈ e_j soc_{D-D}(D) e_l`, we have `rad(D) · r = 0` and `r · rad(D) = 0`. Hence `I_r := H_j · r ⊆ e_1 A e_l` satisfies `C · I_r = (C H_j) r ⊆ I_r`, `I_r · D = H_j (r D) = I_r`, `V · I_r = (V H_j) r ⊆ rad(D) · r = 0`, and `I_r · V = H_j (r V) = 0` (since `r ∈ soc(D_D)` and `soc(D_D) · V = 0` by (2)). Thus `I_r` is a nonzero two-sided ideal of `A`, and `A / I_r` is brick-finite by quotient-minimality. On `Hom_A(P_1^{x'}, P_2^{y'_2} ⊕ P_3^{y'_3}) = M_{y'_2 × x'}(H_2) ⊕ M_{y'_3 × x'}(H_3)`, for any scalar matrix `M ∈ M_{y'_l × y'_j}(k)`, the automorphism `g_M = id + M · r ∈ Aut_A(P_2^{y'_2} ⊕ P_3^{y'_3})` (`r^2 = 0` when `j = l`, strictly block-triangular when `j ≠ l`) replaces `(d_2, d_3)` by adding `M · (d_j · r)` to `d_l` while leaving `d_j · r` unchanged (`(d_j + M d_j r) r = d_j r` since `r^2 = 0`). Viewing `d_j · r` as a `y'_j × (p x')` scalar matrix over `k` via a basis of `I_r ≅ k^p`, on the locus `y'_j ≥ p x'` a generic `d_j` has `d_j · r` of full column rank `p x'`, so `M ↦ M · (d_j · r)` surjects onto `M_{y'_l × x'}(I_r)`. Thus the open rigid orbit over `A / I_r` lifts to a single open rigid orbit over `A` at every integral `(x', y'_2, y'_3)` with `y'_j ≥ p x'`, preserving indecomposable decompositions and covering `{ (-x', y'_2, y'_3) ∈ O : y'_j ≥ p x' }` by the finitely many chambers of `Σ(A / I_r)`. Hence every missing ray `θ = (-x, y_2, y_3)` satisfies `y_j < p x`. ∎

---

## 4. Wall-slope confinement and triangularity of opposite relative-simple pairs

### Theorem 4.1 (Uniform wall-slope confinement to `[a, c]`)

Let `A` be a basic rank-three `E`-finite, brick-infinite `k`-algebra (no quotient-minimality assumed), `θ ∈ S^2 \ Σ(A)` a missing unit ray with non-functorially-finite torsion pair `(t, f)` and limiting segment `J = P(t) ∩ P(f) = [a, c] ⊂ {θ = 0}` ([`2026-11-18-184731`](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md)). Write `z(M) = [M] / ℓ(M)` for nonzero `M ∈ A-mod`. Then for every `δ > 0`, there exists `ε > 0` such that **every** brick `B ∈ A-mod` whose stability wall `W([B])` intersects the spherical cap `B_ε(θ) = {g ∈ S^2 : ‖g - θ‖_∞ < ε}` satisfies
```text
dist(z(B), [a, c]) < δ.
```
In particular, if `a = c = {α}`, then `β / ‖β‖_1 → α` uniformly over all walls `W(β)` intersecting `B_ε(θ)` as `ε → 0`.

**Proof.** Let `B` be a brick with a unit stability weight `g_0 ∈ W([B]) ∩ B_ε(θ)`, and take its canonical torsion sequence `0 → t(B) → B → f(B) → 0`. Because `B` is `g_0`-semistable, `g_0(t(B)) ≤ 0` and `g_0(f(B)) ≥ 0`.
- If `t(B) ≠ 0`, then `θ(z(t(B))) > 0` (since `t(B) ∈ t`) while `g_0(z(t(B))) ≤ 0`, so
  `0 < θ(z(t(B))) = (θ - g_0)(z(t(B))) + g_0(z(t(B))) ≤ ‖θ - g_0‖_∞ · ‖z(t(B))‖_1 < ε`.
- If `f(B) ≠ 0`, then `-θ(z(f(B))) > 0` (since `f(B) ∈ f`) while `g_0(z(f(B))) ≥ 0`, so
  `0 < -θ(z(f(B))) = (g_0 - θ)(z(f(B))) - g_0(z(f(B))) ≤ ‖g_0 - θ‖_∞ · ‖z(f(B))‖_1 < ε`.

By [`2026-11-18-184731`](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md), `P(t)` and `P(f)` are compact subsets of the simplex with `P(t) ∩ {θ = 0} = P(f) ∩ {θ = 0} = [a, c]`. Hence for every `δ > 0`, there exists `ε > 0` such that `{z ∈ P(t) : θ(z) < ε}` and `{z ∈ P(f) : -θ(z) < ε}` both lie in the `δ`-neighborhood of `[a, c]`. Since `z(B)` is a convex combination of `z(t(B))` and `z(f(B))` (when both are nonzero) and `[a, c]` is convex, `dist(z(B), [a, c]) < δ`. ∎

---

### Theorem 4.2 (One-sided `Ext^1`-vanishing and triangularity at opposite relative-simple pairs)

Under the hypotheses of Theorem 4.1, let `B ∈ f` be an `f`-relative simple and `D ∈ t` be a `t`-relative simple with `Hom_A(B, D) = 0 = Hom_A(D, B)` (for instance, any adjacent pair `(B_i, D_i)` or `(B_{i+1}, D_i)` along the alternating chain of [`2026-11-18-184140`](2026-11-18-184140-embeddings-and-surjections-across-a-three-simple-nonfinite-torsion-pair.md)). Then:

1. `dim_k Ext^1_A(B, D) ≤ 1` and `dim_k Ext^1_A(D, B) ≤ 1`.
2. Every nonsplit extension `0 → B → E → D → 0` lies in `f`, forcing `θ([B] + [D]) < 0`; every nonsplit extension `0 → D → E' → B → 0` lies in `t`, forcing `θ([B] + [D]) > 0`.
3. Consequently, **`Ext^1_A(B, D)` and `Ext^1_A(D, B)` cannot both be nonzero**, and the rank-two Jasso reduction `B_U` (`mod B_U ≃ Filt(B, D)`) at the stabilizing ray `U` of `{B, D}` is always triangular (or disconnected).

**Proof.**

**(1)** The wide subcategory `W := Filt(B, D) ≃ mod B_U` is rank two and `E`-finite, hence `τ`-tilting finite by [Claim 175](../CLAIMS.md#175-arbitrary-field-rank-two-demonet-theorem-planar-slice-completeness-and-purely-transcendental-rigidity). Because `W` is extension-closed in `A-mod`, `Ext^1_{B_U}(B, D) = Ext^1_A(B, D)` and `Ext^1_{B_U}(D, B) = Ext^1_A(D, B)`. If either had dimension `≥ 2`, `B_U` would admit a `2`-Kronecker quotient, contradicting `τ`-tilting finiteness.

**(2)** Let `0 → B → E → D → 0` be nonsplit, and consider `t(E) ⊆ E`. Since `t(E) ∈ t` and `B ∈ f`, `t(E) ∩ B = 0`, so `t(E)` embeds into `E / B ≅ D`. Because `D` is a `t`-relative simple, every nonzero `t`-submodule of `D` equals `D`. If `t(E) ≠ 0`, then `t(E) → D` is an isomorphism, splitting the sequence, contradiction. Thus `t(E) = 0`, so `E ∈ f` and `θ([B] + [D]) = θ([E]) < 0`.

Dually, let `0 → D → E' → B → 0` be nonsplit, and consider `E' ↠ f(E') ∈ f`. Since `D ∈ t`, `D` maps to `0` in `f(E')`, so `B = E' / D ↠ f(E')`. Because `B` is an `f`-relative simple, every proper quotient of `B` lies in `t`. If `f(E') ≠ 0`, then `B → f(E')` is an isomorphism, splitting the sequence, contradiction. Thus `f(E') = 0`, so `E' ∈ t` and `θ([B] + [D]) = θ([E']) > 0`.

**(3)** The strict opposite signs `θ([B] + [D]) < 0` and `θ([B] + [D]) > 0` are incompatible, so at least one of `Ext^1_A(B, D)` and `Ext^1_A(D, B)` vanishes, making `B_U` triangular (or a product of two local rings). ∎

---

## 5. Exact vertex-pair sum identity and purely combinatorial corner-cone locking

### Theorem 5.1 (Exact vertex-pair sum identity and Jasso short exact sequences)

Let `Σ` be any 3D unimodular Jasso-exact `SC-c` fan (in particular `Σ = Σ(A)` for a rank-three `E`-finite algebra `A`), and let `v ∈ Σ(1)` be any ray lying in the open mixed orthant `O = (-, +, +)` whose Bongartz cone `C^+_v = cone(v, u_1, u_2)` has positive `c`-vectors `α_1, α_2 > 0` (on `(v, u_2)` and `(v, u_1)`) and unique negative `c`-vector `-γ^+ < 0` (on `(u_1, u_2)`), and whose co-Bongartz cone `C^-_v = cone(v, w_1, w_2)` has negative `c`-vectors `-α_1, -α_2 < 0` and unique positive `c`-vector `+γ^- > 0` (on `(w_1, w_2)`), with `u_i + w_i = a_i v` (`i = 1, 2`). (This holds automatically for every ray `v ∈ Σ(A)(1)` in a neighborhood `𝒩_1` of `θ`, with `γ^- = [B_v]` and `γ^+ = [D_v]`.)

1. **`a_1, a_2 ∈ ℤ_{≥ 1}`**, `det(α_1, α_2, γ^-) = ±1`, `det(α_1, α_2, γ^+) = ±1`, and
   ```text
   γ^- + γ^+ = a_1 α_1 + a_2 α_2.
   ```
2. In a quotient-minimal rank-three `E`-finite counterexample `A`, for every ray `v` whose entire star `Star(v)` lies in `𝒩_1`, there are exact sequences in `A-mod`
   ```text
   0 → M(u_i) → M(v)^{⊕ a_i} → M(w_i) → 0   (i = 1, 2),
   ```
   with `a_i = dim_k Hom_A(M(u_i), B_v) = dim_k Hom_A(D_v, \tau M(w_i))`.

**Proof.**

**(1)** All rays of `C^+_v` and `C^-_v` in `O = (-, +, +)` have strictly negative first coordinate, so `u_i + w_i = a_i v` forces `a_i ∈ ℤ_{≥ 1}`. Unimodularity of `C^-_v` and `C^+_v` makes `(-α_1, -α_2, γ^-)` and `(α_1, α_2, -γ^+)` `ℤ`-bases of `ℤ^3`, giving `det(α_1, α_2, γ^±) = ±1`. Evaluating `γ^- + γ^+` on the `ℤ`-basis `(v, u_1, u_2)`:
- `⟨v, γ^- + γ^+⟩ = 1 + (-1) = 0`,
- `⟨u_i, γ^- + γ^+⟩ = ⟨a_i v - w_i, γ^-⟩ + 0 = a_i ⟨v, γ^-⟩ - 0 = a_i` (`i = 1, 2`),
which agrees identically with `a_1 α_1 + a_2 α_2` on `(v, u_1, u_2)`.

**(2)** Since `M(w_i) ∈ Fac(T^-(v)) = Fac(M(v))`, the minimal right `add(M(v))`-approximation `p: M(v)^{⊕ r_i} ↠ M(w_i)` is surjective. Put `K := ker(p)`, giving `0 → K → M(v)^{⊕ r_i} \xrightarrow{p} M(w_i) → 0`. Since `pd_A M(v) = pd_A M(w_i) = 1`, we have `pd_A K ≤ 1` (`Ext^2_A(M(w_i), -) = 0`). Applying `Hom_A(M(v), -)` and using surjectivity of `Hom_A(M(v), p)` and `Ext^1(M(v), M(v)) = 0` yields `Ext^1_A(M(v), K) = 0`. Applying `Hom_A(-, M(v))` and `Hom_A(-, K)` with `Ext^1(M(w_i), M(v)) = 0` and `Ext^2(M(w_i), -) = 0` gives `Ext^1_A(K, M(v)) = 0` and `Ext^1_A(K, K) = 0`. Thus `K ⊕ M(v)` is `τ`-rigid of `pd ≤ 1`, so `K` corresponds to a `2`-term presilting lift of `w_i[-1] ≅ u_i` from `J(v)`. By Jasso's bijection and minimality of `p` (which excludes `M(v)` summands from `K`), `K ≅ M(u_i)` and `r_i = a_i`. Finally, `B_v ∈ Fac(M(v)) ⊆ Fac(T^+(v))` gives `Ext^1_A(M(u_i), B_v) = 0`, so `dim Hom_A(M(u_i), B_v) = ⟨u_i, [B_v]⟩ = a_i`, and dually `D_v ∈ f(T^+(v)) ⊆ f(T^-(v))` gives `Hom_A(M(w_i), D_v) = 0`, so `dim Hom_A(D_v, \tau M(w_i)) = dim Ext^1_A(M(w_i), D_v) = -⟨w_i, [D_v]⟩ = a_i`. ∎

---

### Theorem 5.2 (Affine `(u, h)` bijection and `U_L` corner-cone locking for 3D fans)

Let `Σ` be any 3D unimodular Jasso-exact `SC-c` rational-plane-complete fan in `ℝ^3` with a missing ray `θ ∈ O = (-, +, +)`. Project `O` to the open quadrant `Q = {(s, t) ∈ ℝ_{> 0}^2}` via `g = (-1, s, t)`, and introduce coordinates `u = s - t`, `h = s + t`.

1. **(Monotone wall slopes and middle-vertex bijection):** Every wall `W(β)` (`β = (b_1, b_2, b_3) ∈ ℤ_{≥ 0}^3` primitive, `b_1 > 0, b_2 + b_3 > 0`) lies on a straight line `L(β)` of slope `dh/du = (b_3 - b_2)/(b_3 + b_2) ∈ [-1, +1]`, strictly increasing in `b_3 / b_2`. Every maximal cone `C` of `Σ` inside `Q` has distinct `u`-ordered vertices `u(p_1) < u(p_2) < u(p_3)` and is uniquely assigned to its middle vertex `v = p_2` as either `C^+_v` (Type `(2+, 1-)`, `v` strictly below `p_1 p_3`) or `C^-_v` (Type `(1+, 2-)`, `v` strictly above `p_1 p_3`).
2. **(Corner-cone locking of the `‖β‖_1`-filtration):** For `L ≥ 1`, let `𝒲_{≤ L}` be the finite union of all walls `W(β)` in `Q` with `‖β‖_1 ≤ L`, and let `U_L` be the open connected component of `Q \ 𝒲_{≤ L}` containing `θ`. For all `L` large enough that `\overline{U_L} ⊂ Q`:
   - `U_L` is a **convex polygon**;
   - at every interior vertex `t` of the upper (North) boundary chain of `∂U_L`, the two incident upper boundary edges lie on the exact two Jasso axis walls `L(α_1), L(α_2)` of `t` (`t = ±(α_1 × α_2)`), the entire co-Bongartz cone `C^-_t = Δ(t, w_2, w_1)` is contained in `\overline{U_L}` with `w_2, w_1` on the two incident boundary edges, and its bottom wall satisfies `‖γ^-(t)‖_1 > L`;
   - symmetrically, at every interior vertex `b` of the lower (South) boundary chain of `∂U_L`, the two incident lower boundary edges are its two Jasso axis walls, `C^+_b ⊂ \overline{U_L}`, and `‖γ^+(b)‖_1 > L`.

**Proof.**

**(1)** On `b_2 s + b_3 t = b_1`, moving with `ds > 0, dt < 0` gives `du = ds - dt > 0` and `dh/du = (b_3 - b_2)/(b_3 + b_2) ∈ [-1, +1]`, with `⟨g, β⟩ > 0` above `L(β)` (larger `h`) and `< 0` below `L(β)`. Every cone `C` in `Q` has all three edges on walls `L(c_i)`, so no edge is vertical (`du ≠ 0`) and its three vertices have distinct `u`-coordinates `u(p_1) < u(p_2) < u(p_3)`. If `p_2` lies below `p_1 p_3`, then `C` lies below `p_1 p_3` (`c_{p_2} < 0`) and above `p_1 p_2` and `p_2 p_3` (`c_{p_1}, c_{p_3} > 0`), so `p_2` is the unique negative `c`-vector vertex of `C`, which uniquely characterizes `C = C^+_{p_2}` (its two positive-`c` edges are its Jasso axes). Dually, if `p_2` lies above `p_1 p_3`, `C = C^-_{p_2}`.

**(2)** Since every wall `W(β)` is a finite union of segments whose interior endpoints in `Q` lie on two Jasso axis walls `W(α_1), W(α_2)` with `β = p α_1 + q α_2` (`p, q ≥ 1`), both `‖α_1‖_1 < ‖β‖_1` and `‖α_2‖_1 < ‖β‖_1`, so every endpoint of a norm-`L` wall already lies on `𝒲_{≤ L-1}`. By induction on `L`, no new wall segment can start or end inside the open polygon `U_{L-1}`, so `U_L` is always cut from `U_{L-1}` by full chords and remains a convex polygon (bounded once `L` covers the walls separating `θ` from `∂Q`, which exist since `∂Q ⊂ Σ`).

Let `t` be an interior vertex of the North chain of `∂U_L`, with incoming West edge on `L(α_1)` (slope `m_1`) and outgoing East edge on `L(α_2)` (slope `m_2 < m_1` by convexity), so near `t`, `U_L` is the South wedge `{h < m_1 u, h < m_2 u}` in local coordinates centered at `t`. Let `L(γ_1)` (slope `a_1`) and `L(γ_2)` (slope `a_2 > a_1`) be the two Jasso axis walls passing straight through `t`. Every wall incident to `t` is a nonnegative combination of `γ_1, γ_2`, so `‖γ_1‖_1, ‖γ_2‖_1 ≤ max(‖α_1‖_1, ‖α_2‖_1) ≤ L`, whence both `W(γ_1)` and `W(γ_2)` belong to `𝒲_{≤ L}` and `a_1 ≤ m_2 < m_1 ≤ a_2`. If `a_1 < m_2`, then `W(γ_1)` going East from `t` would enter the open interior of `U_L`, contradicting `U_L ∩ 𝒲_{≤ L} = ∅`; hence `a_1 = m_2` (`γ_1 = α_2`). Symmetrically, going West from `t`, `a_2 = m_1` (`γ_2 = α_1`). Therefore the South wedge at `t` is precisely the co-Bongartz cone `C^-_t = Δ(t, w_2, w_1)`. Since `C^-_t` is a single undivided cone of `Σ`, no wall of `𝒲_{≤ L}` can enter its interior, so `C^-_t ⊂ \overline{U_L}` with `w_2, w_1` on the two incident boundary edges; and since `θ ∈ U_L \ C^-_t`, the bottom edge `(w_2, w_1) ⊂ W(γ^-(t))` separates `t` from `θ` inside `U_L`, forcing `‖γ^-(t)‖_1 > L`. The South-chain statement is dual. ∎

---

## 6. Neighborhood `Hom`-vanishing and bi-infinite one-sided `Ext^1`-orthogonal tilting sequences

### Theorem 6.1 (Neighborhood `Hom`-vanishing and bi-infinite one-sided `Ext^1`-orthogonal sequence)

Let `A` be a basic rank-three `E`-finite, brick-infinite `k`-algebra (arbitrary characteristic) at a missing unit ray `θ ∈ S^2 \ Σ(A)` with non-functorially-finite torsion pair `(t, f) = (T_θ, F_θ)` (`W_θ = 0`). Define
```text
S_{down} := {U ∈ 2-psilt(A) : H^0(U) ∈ t},    S_{up} := {W ∈ 2-psilt(A) : H^{-1}(\nu W) ∈ f}.
```

1. **(Open-neighborhood `Hom`-vanishing and bisection cones):**
   - For every `U_0 ∈ S_{down}`, there exists an open neighborhood `𝒩(U_0) ⊂ S^2` of `θ` such that every `Z ∈ 2-psilt(A)` with `[Z] / ‖[Z]‖ ∈ 𝒩(U_0)` satisfies `Hom_{K^b}(Z, U_0[1]) = 0` and `cone([Z], [U_0]) ⊆ Σ(A)` (covered by finitely many cones of `Σ(A)`).
   - Dually, for every `W_0 ∈ S_{up}`, there exists an open neighborhood `𝒩'(W_0) ⊂ S^2` of `θ` such that every `Z ∈ 2-psilt(A)` with `[Z] / ‖[Z]‖ ∈ 𝒩'(W_0)` satisfies `Hom_{K^b}(W_0, Z[1]) = 0` and `cone([W_0], [Z]) ⊆ Σ(A)`.
   - For every `U_0 ∈ S_{down}` and `W_0 ∈ S_{up}`, `Hom_{K^b}(W_0, U_0[1]) = 0` and `cone([W_0], [U_0]) ⊆ Σ(A)`; in particular `S_{down} ∩ S_{up} = ∅` on `Σ(A)(1)` (since every ray has finite star).
2. **(Bi-infinite one-sided `Ext^1`-orthogonal tilting sequence):** Assuming quotient-minimality of `A`, passing to subsequences of the alternating stabilizing rays `U_i ∈ S_{up}` (`g(U_i) = ε([B_i] × [D_i])`) and `V_j ∈ S_{down}` (`g(V_j) = ε([B_{j+1}] × [D_j])`) of [Claim 196](../CLAIMS.md#196-primitive-cross-products-linear-jasso-bongartz-bounds-and-local-cohomological-linearity-at-a-rank-three-nonfinite-torsion-cut) produces a bi-infinite ordered sequence of indecomposable `1`-tilting modules
   ```text
   M(U_1) < M(U_2) < M(U_3) < ... < M(V_3) < M(V_2) < M(V_1)
   ```
   approaching `θ` from opposite wedges (`U_i` in `{⟨-, a⟩ > 0, ⟨-, c⟩ > 0}`, `V_j` in `{⟨-, a⟩ < 0, ⟨-, c⟩ < 0}`) such that for **every** pair `X < Y` in this sequence:
   ```text
   Ext^1_A(X, Y) = 0,    Ext^1_A(Y, X) ≠ 0,    dim_k Hom_A(X, Y) = g(X)^T C_A g(Y),    cone(g(X), g(Y)) ⊆ Σ(A).
   ```

**Proof.**

**(1)** Let `U_0 ∈ S_{down}`, so `M_0 := H^0(U_0) ∈ t = T_θ`. Since `W_θ = 0`, every nonzero quotient `M_0 ↠ Q ≠ 0` satisfies `θ(Q) > 0`. Because `M_0` is finite-dimensional, the set of dimension vectors of nonzero quotients of `M_0` is finite, so `ε_0 := min_{M_0 ↠ Q ≠ 0} θ(Q) > 0`. Choose an open neighborhood `𝒩(U_0) ⊂ S^2` of `θ` such that `w(Q) > 0` for all `w ∈ 𝒩(U_0)` and all nonzero quotients `M_0 ↠ Q ≠ 0`. For any `Z ∈ 2-psilt(A)` with `[Z]/‖[Z]‖ ∈ 𝒩(U_0)`, we have `M_0 ∈ T_{[Z]}(A) ⊆ \overline{T}_{[Z]}(A) = ^⊥ H^{-1}(\nu Z)` by Yurikusa's theorem, so `D Hom_{K^b}(Z, U_0[1]) ≅ Hom_A(H^0(U_0), H^{-1}(\nu Z)) = 0`. Applying [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite) (Theorem C of [`2026-11-10-232840`](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)) gives `cone([Z], [U_0]) ⊆ Σ(A)`. The statement for `W_0 ∈ S_{up}` is dual via `H^{-1}(\nu W_0) ∈ f = F_θ` and `F_{[Z]}(A) ⊆ \overline{F}_{[Z]}(A) = H^0(Z)^⊥`. For any `U_0 ∈ S_{down}` and `W_0 ∈ S_{up}`, `Hom_A(H^0(U_0), H^{-1}(\nu W_0)) = 0` directly because `H^0(U_0) ∈ t` and `H^{-1}(\nu W_0) ∈ f`. If `U_0 ∈ S_{down} ∩ S_{up}`, then for all `Z` near `θ` both `Hom(Z, U_0[1]) = 0` and `Hom(U_0, Z[1]) = 0`, placing infinitely many rays in `Star(U_0)`, contradicting [Claim 175](../CLAIMS.md#175-arbitrary-field-rank-two-demonet-theorem-planar-slice-completeness-and-purely-transcendental-rigidity).

**(2)** By [`2026-11-18-184731`](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md), the stabilizing ray `U_i` of `{B_i, D_i}` satisfies `t ⊆ \overline{T}_{g(U_i)} = ^⊥ H^{-1}(\nu U_i)` (so `H^{-1}(\nu U_i) ∈ f`, i.e., `U_i ∈ S_{up}`) and `g(U_i)/‖g(U_i)‖ → θ`, while `V_j` stabilizing `{B_{j+1}, D_j}` satisfies `f ⊆ \overline{F}_{g(V_j)} = H^0(V_j)^⊥` (so `H^0(V_j) ∈ t`, i.e., `V_j ∈ S_{down}`) and `g(V_j)/‖g(V_j)‖ → θ`. By (1), `Hom(U_i, V_j[1]) = 0` for all `i, j`; for each fixed `U_i`, all sufficiently large `j` satisfy `Hom(U_i, U_j[1]) = 0` and (by finite star of `U_i`) `Hom(U_j, U_i[1]) ≠ 0` and `Hom(V_j, U_i[1]) ≠ 0`; dually for each fixed `V_i`, all sufficiently large `j` satisfy `Hom(V_j, V_i[1]) = 0` and `Hom(V_i, V_j[1]) ≠ 0`. Passing inductively to subsequences yields the stated bi-infinite ordered sequence, and Theorem 1.2(2) identifies `Hom_{K^b}(X, Y[1]) = Ext^1_A(M(X), M(Y))` and `dim Hom_A(M(X), M(Y)) = g(X)^T C_A g(Y)` whenever `Ext^1_A(M(X), M(Y)) = 0`. ∎

---

## Diagnostic remarks on Question F and noncommutative central generators (non-claim notes)

1. **Question F (`Σ_Fib` local patch tests):** In disposable Z3 probes of the `P_6` (`6`-cone) and `P_{big2} = P_6 ∪ Star(0, 1, 0) ∪ Star(1, 1, 0)` (`10`-cone) patches of `Σ_Fib` ([`2026-11-22-101203`](2026-11-22-101203-three-dimensional-pisot-and-fibonacci-jasso-fans-and-unimodular-identities.md)), terminating the tunnel wall `W(1, 0, 1)` (`z = 0`) inside the patch was `UNSAT` even without `SC-c` and without nonnegative exchange (`x + y ≤ 5` on `P_6`; `‖v‖_1 ≤ 5` on `P_{big2}`). Inspection of the boundary stars showed this UNSAT is caused by the exterior star rigidity of the boundary vertices `(1, 1, 1)` and `(1, 1, -1)` (whose exterior cones force the interior pair `((0, 1, 0), (1, 0, 0))` along `z = 0`); dropping boundary Jasso immediately makes crossing `z = 0` `SAT` (`10` cones). Thus `P_6` / `P_{big2}` UNSAT is a local boundary-pinning effect of `Σ_Fib`, not a general proof of Question F.
2. **Late missing weight at `(3, 3)` with cross-map:** In an exact `𝔽_{10007}` mutation-closure probe of `(3, 3)` two-spoke orthants with nonscalar leaves and one-way `K → H` cross-map, `C = k[J_3]`, `R_1` acting by `J_3 → e_{2,0}`, `R_2 = k[J_3]`, `W_{12} = k·E_{2,0}` has positive definite `q_{T_O}` and produces `39` closed cones / `27` rays covering simplex area `0.987847` before hitting its first missing weight at `(x, y, z) = (4, 5, 2)` (`sum = 11`).

## Canonical implications

- Adds [Claim 200](../CLAIMS.md#200-quotient-minimal-1-tilting-collapse-farkas-cartan-asymmetry-sharp-cartan-tits-bounds-and-two-sided-reverse-hom-annihilation-in-rank-three) and [Claim 201](../CLAIMS.md#201-wall-slope-confinement-relative-simple-triangularity-vertex-pair-identities-corner-cone-locking-and-bi-infinite-ext-orthogonal-tilting-sequences-in-rank-three) to `threads/brick-semibrick-bicompact/CLAIMS.md`.
- Updates `LEDGER.md`, `ACTIVE.md`, and `coordination/antigravity-664cbd6d.md`.
