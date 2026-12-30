# Rank-three combinatorial g-fan litmus test: counterexamples with SC-c and with exact Jasso reduction

Date: 2026-11-22
Thread: `brick-semibrick-bicompact`
Status: proved/agent (not yet independently audited or owner-checked)

## 1. Motivation and summary

By Claim 175 and Claim 176, any counterexample to Demonet's conjecture (`E`-finite implies brick-finite) in rank `3` over an arbitrary field `k` has a two-term silting fan `Σ(A) ⊊ ℝ³` that is unimodular, simplicial, open and locally finite away from `0` (finite stars), refines the `8` coordinate orthants, obeys nonnegative exchange `v + v' = a w₁ + b w₂` (`a, b ∈ ℤ_{≥0}`) across every wall, satisfies `c`-vector sign coherence (`SC-c`), has acyclic Hasse quiver with unique source `cone(e₁,e₂,e₃)` and unique sink `cone(-e₁,-e₂,-e₃)`, covers all of `ℤ³` and every rational plane finitely, and satisfies Jasso's `τ`-tilting reduction (`Σ(A)/ℝv = Σ(B_v)` is a genuine rank-`2` `g`-fan with `C⁻_v/ℝv = -(C⁺_v/ℝv)` and hereditary `SC-c`) at every ray `v`.

To test whether purely combinatorial fan axioms already force completeness in `ℝ³`, we resolve three progressively sharper versions of the rank-`3` litmus test:

1. **Ambient `SC-c` + rational-plane completeness (`Σ_7`, Theorem A — REFUTED):** Starting from the `14`-cone `A_3` `g`-fan of `k(2 → 1 → 3)`, the periodic period-`6` edge-subdivision word `LLLRRR` produces an explicit infinite fan `Σ_7 = ℝ³ \ ℝ_{>0} u_0` missing a single cubic irrational ray `u_0` over `ℚ(cos 2π/7)` with `ℚ`-linearly independent coordinates. It satisfies unimodularity, orthant containment, nonnegative exchange (`a + b ≤ 3`), finite stars (`deg ≤ 7`), ambient `SC-c`, acyclic Hasse quiver with unique source/sink, finite connected convex stability walls `W(β)` for every non-simple `c`-vector `β`, `ℤ³ ⊆ Σ_7`, and finite coverage of every rational plane. Its exact algebraic defect is failure of **hereditary `SC-c` / Jasso reduction** (`C⁻_v/ℝv = -(C⁺_v/ℝv)`) at one period-`3` ray family, where a wall incident to `v` carries `c`-vector `α₁ - α₂ ∈ ℕ³` (ambiently positive, yet `(1, -1)` in the rank-`2` Jasso basis `(α₁, α₂)`).
2. **Nested single-edge subdivisions with Jasso reduction (Theorem B — OBSTRUCTED):** No nested sequence of single-edge subdivisions `T₀ ⊃ T₁ ⊃ …` can satisfy unimodularity, nonnegative exchange, `SC-c`, and Jasso reduction at every ray while keeping all stars finite.
3. **Full Jasso reduction / hereditary `SC-c` at every ray (`Σ_Fib`, Theorem C — REFUTED without rational-plane completeness):** Using paired Jasso-repair subdivisions starting from an explicit `52`-cone seed (`19` subdivisions of `k(2 → 1 → 3)`), a periodic `4`-subdivision `SL_3(ℤ)` Fibonacci tunnel produces an explicit infinite fan `Σ_Fib = ℝ³ \ ℝ_{>0}(φ, -1, -φ)` (`φ = (1+√5)/2`) that satisfies **every** axiom above **including exact Jasso reduction and hereditary `SC-c` at every single ray** (every quotient star `Σ_Fib/ℝv` is a genuine rank-`2` `τ`-tilting `g`-fan of degree `≤ 8`, and `≤ 7` throughout the tunnel), failing **only** rational-plane completeness (`u_0` lies on `x + z = 0`, where the single stability wall `W(1,0,1)` is infinite).

Thus:
- Ambient `g`-fan + `SC-c` + finite stars + rational-plane completeness do **not** force completeness in `ℝ³` (`Σ_7`);
- Full Jasso reduction + hereditary `SC-c` + finite stars + `ℤ³ ⊆ Σ` do **not** force completeness in `ℝ³` (`Σ_Fib`);
- The exact surviving combinatorial litmus test for rank `3` is whether **full Jasso reduction (hereditary `SC-c`) AND rational-plane completeness (finiteness of every stability wall `W(β)`) together** force completeness in `ℝ³`.

*(Remark on the simpler non-`SC-c` baseline `Σ_Pad`: subdividing `k(1 → 3 ← 2)` along `(u₃, u₄) → (1,1,-2)` and `(u₃, w₁) → (1,2,-2)` produces an active triangle iterating `(A, B, C) ↦ (B, C, A + B)` with `deg ≤ 6`, `a + b ≤ 3`, and unique missing ray `(1, ρ, -ρ²)` where `ρ³ = ρ + 1` is the plastic constant. It covers `ℤ³` and all rational planes finitely, but fails `SC-c` because the non-Perron eigenvalues of the Padovan matrix are complex conjugates, rotating the dual `c`-vectors.)*

---

## 2. General lemmas on unimodular edge subdivisions in `ℝ³`

Let `Σ` be a unimodular simplicial fan in `ℝ³` whose maximal cones are oriented with `|det(v₀, v₁, v₂)| = 1`. For a cone `T = cone(v₀, v₁, v₂)`, its dual `c`-vectors are the rows `c₀, c₁, c₂ ∈ ℤ³` of `[v₀, v₁, v₂]^{-1}`, so `⟨c_i, v_j⟩ = δ_{ij}`. Across an interior wall `W = cone(u, v)` shared by `T₁ = (u, v, w₁)` and `T₂ = (u, v, w₂)`, unimodularity gives `w₁ + w₂ = a u + b v` (`a, b ∈ ℤ`), and the dual bases satisfy
$$c_{T₂}(u) = c_{T₁}(u) + a c_{T₁}(w₁), \qquad c_{T₂}(v) = c_{T₁}(v) + b c_{T₁}(w₁), \qquad c_{T₂}(w₂) = -c_{T₁}(w₁).$$
We say `Σ` satisfies **nonnegative exchange** if `a, b ∈ ℤ_{≥0}` on every wall, and **`SC-c`** if every `c_i ∈ ℕ³ ∪ (-ℕ³)` (nonzero). Under `SC-c`, orient each wall `T₁ → T₂` when `c_{T₁}(w₁) ∈ ℕ³` (the Hasse quiver of `Σ`).

**Lemma 1 (Unimodular subdivision rules and convex links).**
1. *(No strict interior subdivision.)* Inserting a single interior ray `D = v₀ + v₁ + v₂` into a unimodular cone `(v₀, v₁, v₂)` always violates nonnegative exchange: across `(D, v₀)` the opposite vertices satisfy `v₁ + v₂ = D - v₀`, giving `b = -1 < 0`.
2. *(Edge subdivision criterion.)* Replacing the two cones `(u, v, w₁)` and `(u, v, w₂)` sharing wall `(u, v)` by four unimodular cones with new ray `D = p u + q v` (`p, q > 0`) preserves unimodularity iff `p = q = 1` (`D = u + v`), and preserves nonnegative exchange on both subwalls `(u, D)` and `(D, v)` iff `a = b ≥ 0`:
   $$w₁ + w₂ = a u + b v = (a - b) u + b(u + v) = a(u + v) + (b - a) v.$$
   When `a = b`, the new walls `(u, D)` and `(D, v)` have labels `(0, a)` and `(a, 0)`, the new interior walls `(D, w_i)` have label `(1, 0)` (since `u + v = 1·D + 0·w_i`), and on each boundary edge `(u, w_i)` (resp. `(v, w_i)`), replacing opposite vertex `v` (resp. `u`) by `D = u + v` increments the `u`-coefficient (resp. `v`-coefficient) of its wall label by `+1`.
3. *(New `c`-vector formula.)* Under `(u, v) → D = u + v` with `a = b`, the dual bases of the four child cones are:
   - `(u, D, w_i)`: `(c_{T_i}(u) - c_{T_i}(v),\; c_{T_i}(v),\; c_{T_i}(w_i))`;
   - `(D, v, w_i)`: `(c_{T_i}(u),\; c_{T_i}(v) - c_{T_i}(u),\; c_{T_i}(w_i))`.
   Because `c_{T₂}(u) - c_{T₂}(v) = (c_{T₁}(u) + a c_{T₁}(w₁)) - (c_{T₁}(v) + a c_{T₁}(w₁)) = c_{T₁}(u) - c_{T₁}(v)`, the unique new `c`-vector pair `±(c_{T₁}(u) - c_{T₁}(v))` is identical on both sides of `(u, v)`.

**Lemma 2 (Preservation of Hasse acyclicity and unique source/sink).**
Suppose `Σ` satisfies `SC-c` and its Hasse quiver is acyclic with unique source `C⁺` and unique sink `C⁻`. If an edge subdivision `(u, v) → D = u + v` (`a = b`) preserves `SC-c`, then the resulting fan `Σ'` also has an acyclic Hasse quiver with the exact same unique source `C⁺` and unique sink `C⁻` (provided neither `T₁` nor `T₂` is `C⁺` or `C⁻`, or more generally when `T₁ → T₂` splits into a `2×2` grid).

*Proof.* Without loss of generality `T₁ → T₂` (so `c_{T₁}(w₁) > 0`), and `c_{T₁}(u) - c_{T₁}(v) > 0` (the opposite case is symmetric). By Lemma 1(3), the four child cones `T_{1L} = (u, D, w₁)`, `T_{1R} = (D, v, w₁)`, `T_{2L} = (u, D, w₂)`, `T_{2R} = (D, v, w₂)` carry internal arrows `T_{1L} → T_{1R}`, `T_{2L} → T_{2R}`, `T_{1L} → T_{2L}`, `T_{1R} → T_{2R}` (a `4`-vertex DAG with unique local source `T_{1L}` and unique local sink `T_{2R}`), while every external boundary wall of `T₁ ∪ T₂` keeps its exact original `c`-vector and arrow direction. Contracting `{T_{1L}, T_{1R}} ↦ T₁` and `{T_{2L}, T_{2R}} ↦ T₂` maps any directed cycle of `Σ'` to a closed directed walk in `Σ`, which cannot stay inside `{T_{1L}, T_{1R}, T_{2L}, T_{2R}}` (a DAG), contradicting acyclicity of `Σ`. Moreover, in `T_{1L} = (u, D, w₁)` the external walls `(u, w₁)` and `(D, w₁)` carry `c(D) = c_{T₁}(v)` and `c(w₁) = c_{T₁}(w₁) > 0` (the wall `(u, w₁)` is opposite `D`). Since `T₁ ≠ C⁺`, `T₁` has at least one incoming wall, so at least one of `c_{T₁}(u), c_{T₁}(v)` is negative. Because `c_{T₁}(u) - c_{T₁}(v) > 0`, we cannot have `c_{T₁}(u) < 0` and `c_{T₁}(v) > 0`; therefore `c_{T₁}(v) < 0` holds automatically, giving `T_{1L}` an incoming arrow across `(u, w₁)`. Dually, since `T₂ ≠ C⁻`, `T_{2R}` inherits an outgoing arrow across `(v, w₂)`. Hence `C⁺` and `C⁻` remain the unique source and unique sink. □

---

## 3. Theorem A: The heptagonal `LLLRRR` fan `Σ_7`

### 3.1. Starting fan `Σ(k(2 → 1 → 3))`

Let `A = k(2 → 1 → 3)` (arrows `2 → 1 → 3`). Its `9` indecomposable two-term presilting `g`-vectors are
$$e₁=(1,0,0),\; e₂=(0,1,0),\; e₃=(0,0,1),\; -e₁,\; -e₂,\; -e₃,\; S₁=(1,0,-1),\; S₂=(-1,1,0),\; M_{21}=(0,1,-1),$$
spanning the `14`-cone `g`-fan `Σ_0`:
- `(e₁, e₂, e₃)`, `(e₁, e₂, S₁)`, `(e₁, e₃, -e₂)`, `(e₁, -e₂, S₁)`, `(e₂, e₃, S₂)`, `(e₂, S₁, M_{21})`, `(e₂, S₂, M_{21})`,
- `(e₃, -e₁, -e₂)`, `(e₃, -e₁, S₂)`, `(-e₁, -e₂, -e₃)`, `(-e₁, -e₃, S₂)`, `(-e₂, -e₃, S₁)`, `(-e₃, S₁, M_{21})`, `(-e₃, S₂, M_{21})`.

Every cone of `Σ_0` is unimodular, lies in a single orthant, satisfies `SC-c`, and has nonnegative wall labels `(a, b) ∈ {(0,0), (0,1), (1,1)}`.

Focus on the active cone `T_0 = (A_0, B_0, C_0)` where
$$A_0 = -e₃ = (0,0,-1), \qquad B_0 = S₂ = (-1,1,0), \qquad C_0 = M_{21} = (0,1,-1).$$
Its `3` edge wall labels in `Σ_0` are:
- `(A_0, B_0)`: `C_0 + (-e₁) = (-1,1,-1) = 1·A_0 + 1·B_0` ⇒ label `(1, 1)`;
- `(B_0, C_0)`: `A_0 + e₂ = (0,1,-1) = 0·B_0 + 1·C_0` ⇒ label `(0, 1)`;
- `(C_0, A_0)`: `B_0 + S₁ = (0,1,-1) = 1·C_0 + 0·A_0` ⇒ label `(1, 0)`.

Its dual `c`-vectors (rows of `[A_0, B_0, C_0]^{-1}`) are
$$c(A_0) = (-1,-1,-1) = -a_0, \qquad c(B_0) = (-1,0,0) = -b_0, \qquad c(C_0) = (1,1,0) = +c_0,$$
which satisfy `a_0 ≥ c_0 ≥ b_0 ≥ 0` coordinatewise.

### 3.2. The recurrent `S_1` wall-label state and `LLLRRR` iteration

For any ordered triangle `(v_0, v_1, v_2)` whose edges `(v_0, v_1), (v_1, v_2), (v_2, v_0)` carry wall labels `S_1 = ((1,1), (0,1), (1,0))`, subdividing `(v_0, v_1)` with `D = v_0 + v_1` preserves nonnegative exchange by Lemma 1(2) and produces two child triangles **both** in state `S_1`:
- **Move `L`:** `(v_0, v_1, v_2) ↦ (v_2, v_0, D)`, column matrix `L = [[0,1,1],[0,0,1],[1,0,0]]` (`det L = +1`). Check labels: `(v_2, v_0)` updates `(1,0) ↦ (1,1)`; `(v_0, D)` has `(0,1)`; `(D, v_2)` has `(1,0)`.
- **Move `R`:** `(v_0, v_1, v_2) ↦ (v_1, v_2, D)`, column matrix `R = [[0,0,1],[1,0,1],[0,1,0]]` (`det R = +1`). Check labels: `(v_1, v_2)` updates `(0,1) ↦ (1,1)`; `(v_2, D)` has `(0,1)`; `(D, v_1)` has `(1,0)`.

Define `Σ_7` as the union of all frozen cones obtained by iterating the periodic word `W = LLLRRR` infinitely many times starting from `T_0 ⊂ Σ_0`.

### 3.3. Exact proofs of all properties of `Σ_7`

**Theorem A.** *The fan `Σ_7` satisfies:*
1. *(Unimodularity, orthants, nonnegative exchange, and bounded wall multiplicities.)* Every maximal cone of `Σ_7` is unimodular and contained in a single coordinate orthant. Every wall satisfies `w₁ + w₂ = a u + b v` with `a, b ∈ ℤ_{≥0}` and `a + b ≤ 3` (precisely `(a, b) ∈ {(0,0),(0,1),(0,2),(0,3),(1,1),(1,2)}` up to order).
2. *(Eternal ambient `SC-c`.)* Every cone of `Σ_7` satisfies `SC-c`.
3. *(Acyclic Hasse quiver.)* The dual graph oriented by `c`-vector signs is acyclic with unique source `cone(e₁,e₂,e₃)` and unique sink `cone(-e₁,-e₂,-e₃)`.
4. *(Finite stars and bounded vertex degrees.)* Every ray created at step `s` is permanently frozen within `≤ 4` steps, with degree `≤ 7`. Every frozen ray has degree in `{4, 5, 6, 7}` with quotient-star self-intersection sequence `b` in `{(0,0,0,0), (0,0,1,1,1), (0,0,1,2,1,2), (0,0,1,2,2,1,3)}`.
5. *(Unique cubic irrational missing ray, `ℤ³ ⊆ Σ_7`, and rational-plane completeness.)* `Σ_7 = ℝ³ \ ℝ_{>0} u_0`, where
   $$u_0 = (-\lambda_1,\; 2\lambda_1 - 1,\; -(\lambda_1^2 - 3\lambda_1 + 1)) \approx (-0.327985,\; 0.591009,\; -0.736976) \cdot \|u_0\|,$$
   and `λ₁ ≈ 5.048917` is the largest root of `λ³ - 6λ² + 5λ - 1 = 0`, satisfying `1/λ_k = 2 + 2 cos(2kπ/7)` (`k = 1, 2, 3`). Since `λ³ - 6λ² + 5λ - 1` is irreducible over `ℚ` and the coordinate change from `(1, λ₁, λ₁²)` to `u_0` has determinant `+1`, the three coordinates of `u_0` are `ℚ`-linearly independent. Consequently, `ℤ³ ⊆ Σ_7`, every rational plane in `ℝ³` is covered by finitely many cones of `Σ_7`, and every non-simple positive `c`-vector wall `W(β)` is a finite connected convex cone in `β^⊥` (at most `4` walls per non-simple `β`).
6. *(Exact failure of Jasso reduction / hereditary `SC-c`.)* At every ray `v` created at step `s ≡ 2 (mod 3)` (together with `M_{21} = (0,1,-1)` at `s = -1`), the quotient fan `Σ_7 / ℝv` fails Jasso reduction `C⁻_v / ℝv = -(C⁺_v / ℝv)`: in the `C⁺_v` basis `(e₁, e₂)` of `ℤ³/ℤv`, its `5` rays are `(1,0), (0,1), (-1,0), (0,-1), (-1,-1)`, splitting the third quadrant `C⁻_v/ℝv`. Equivalently, the wall `(v, D)` carries ambiently positive `c`-vector `α₁ - α₂ ∈ ℕ³`, which is `(1, -1) ∉ ±ℕ²` in the rank-`2` Jasso basis `(α₁, α₂)` of `C⁺_v`. Every other ray (`s ≢ 2 mod 3`) satisfies exact Jasso reduction.

*Proof.*
- **(1) and (4):** By the `S_1` invariance of `L` and `R`, every subdivision occurs along a `(1,1)` edge strictly inside `T_0` (which lies in orthant `(-,+,-)`), preserving unimodularity, orthant containment, and nonnegative exchange. Tracking the `6` steps of one `LLLRRR` block on `(v_0, v_1, v_2)` shows that `v_0, v_1, v_2` are all dropped from the active triangle within one block: specifically, the period-`6` column matrix is
  $$M = L^3 R^3 = \begin{pmatrix} 2 & 2 & 3 \\ 1 & 2 & 2 \\ 1 & 1 & 2 \end{pmatrix}, \qquad \det M = +1,$$
  which has strictly positive entries. Hence every vertex of `T_k` becomes permanently frozen in `≤ 4` steps (no later subdivision touches it), so stars are finite and the frozen vertex star types and wall labels `(a, b)` are periodic with period `6`. Direct inspection of one period (verified through `10` full periods = `60` subdivisions, `134` cones) gives `deg(v) ≤ 7`, the four `b`-sequences above, and `a + b ≤ 3` everywhere.
- **(2) Eternal `SC-c` (exact 3-line induction):** Let the active triangle `(v_0, v_1, v_2)` at the start of an `LLLRRR` block have dual `c`-vectors `(-a, -b, +c)` with `a, b, c ∈ ℕ³` satisfying `a ≥ c ≥ b ≥ 0` coordinatewise (verified above for `T_0`: `a_0 = (1,1,1) ≥ c_0 = (1,1,0) ≥ b_0 = (1,0,0)`). By Lemma 1(3), move `L: (v_0, v_1, v_2) ↦ (v_2, v_0, D)` acts on dual `c`-vectors by `(c_0, c_1, c_2) ↦ (c_2, c_0 - c_1, c_1)` and move `R: (v_0, v_1, v_2) ↦ (v_1, v_2, D)` acts by `(c_0, c_1, c_2) ↦ (c_1 - c_0, c_2, c_0)`. Stepping through `LLLRRR`:
  - Step 0 (`L`): `(-a, -b, c)`, new `c_0 - c_1 = -(a - b) ≤ 0` ⇒ `(c, -(a - b), -b)`;
  - Step 1 (`L`): `(c, -(a - b), -b)`, new `c_0 - c_1 = +(a - b + c) ≥ 0` ⇒ `(-b, +(a - b + c), -(a - b))`;
  - Step 2 (`L`): `(-b, +(a - b + c), -(a - b))`, new `c_0 - c_1 = -(a + c) ≤ 0` ⇒ `(-(a - b), -(a + c), +(a - b + c))`;
  - Step 3 (`R`): `(-(a - b), -(a + c), +(a - b + c))`, new `c_1 - c_0 = -(b + c) ≤ 0` ⇒ `(-(b + c), +(a - b + c), -(a - b))`;
  - Step 4 (`R`): `(-(b + c), +(a - b + c), -(a - b))`, new `c_1 - c_0 = +(a + 2c) ≥ 0` ⇒ `(+(a + 2c), -(a - b), -(b + c))`;
  - Step 5 (`R`): `(+(a + 2c), -(a - b), -(b + c))`, new `c_1 - c_0 = -(2a - b + 2c) ≤ 0` ⇒ `(-(2a - b + 2c), -(b + c), +(a + 2c))`.
  Set `a' = 2a - b + 2c`, `b' = b + c`, `c' = a + 2c`. In nonnegative coordinates `u = a - c ≥ 0`, `v = c - b ≥ 0`, `w = b ≥ 0`:
  $$a' - c' = a - b = u + v \ge 0, \qquad c' - b' = a + c - b = u + 2v + w \ge 0, \qquad b' = v + 2w \ge 0.$$
  Thus `a' ≥ c' ≥ b' ≥ 0` holds identically at the end of every block, and all `6` new `c`-vector pairs `±(a-b), ±(a-b+c), ±(a+c), ±(b+c), ±(a+2c), ±(2a-b+2c)` lie in `±ℕ³ \ {0}`. Hence `SC-c` holds for every cone at every step `k ≥ 0`.
- **(3):** `Σ_0` is a genuine `g`-fan (acyclic with unique source/sink); each subdivision is an `SC-c` edge subdivision away from `C⁺` and `C⁻`, so Lemma 2 gives (3) for all finite stages and hence for `Σ_7`.
- **(5):** The characteristic polynomial of `M` is `χ_M(λ) = λ³ - 6λ² + 5λ - 1`. Its values at `±1` are `-1` and `-13`, so `χ_M` is irreducible over `ℚ`. Setting `μ = 1/λ` gives `μ³ - 5μ² + 6μ - 1 = 0`, and substituting `μ = s + 2` gives `s³ + s² - 2s - 1 = 0`, the minimal polynomial of `2 cos(2π/7)`, whose roots are `2 cos(2kπ/7)` (`k = 1, 2, 3`). Hence all three eigenvalues of `M` are real and positive: `λ₁ ≈ 5.048917 > 1 > λ₂ ≈ 0.643104 > λ₃ ≈ 0.307979 > 0`. Since `M` has strictly positive entries, Perron–Frobenius implies `⋂_{k≥0} T_k = ℝ_{>0} u_0` where `u_0 = G_0 v_1`, `G_0 = [A_0, B_0, C_0]`, and `v_1 = (λ₁² - 4λ₁ + 2, λ₁, λ₁ - 1)^T` satisfies `M v_1 = λ₁ v_1`. Multiplying out gives `u_0 = (-λ₁, 2λ₁ - 1, -(λ₁² - 3λ₁ + 1))^T`. The transition matrix from `(1, λ₁, λ₁²)` to the three coordinates of `u_0` is `[[0,-1,0],[-1,2,0],[-1,3,-1]]` of determinant `+1`, so the coordinates of `u_0` are `ℚ`-linearly independent. Thus no nonzero rational vector or rational plane contains `u_0`; by compactness of `S² ∩ H` for any rational plane `H` and openness of `Σ_7 \ {0}`, every rational plane is covered by finitely many cones of `Σ_7`. Since every `c`-vector of `T_k` grows exponentially (`(M^{-1})^T` has Perron eigenvalue `1/λ₃ ≈ 3.247`), each positive `c`-vector `β` occurs in only finitely many walls, and direct check of one period shows `W(β)` is connected and convex (`≤ 4` walls for every non-simple `β`).
- **(6):** At step `0` (and every step `s ≡ 0 mod 3`), the subdivided edge `(v_0, v_1)` has **same-sign** `c`-vectors (`(-a, -b)` at `s ≡ 0 mod 6`, and `(+(a+2c), +(a-b+c))` or `(-(a-b), -(a+c))` at `s ≡ 3 mod 6`), so `T_s` is the local sink `C⁻_{v_2}` (resp. local source `C⁺_{v_2}`) of `v_2`. Subdividing `(v_0, v_1)` splits `C⁻_{v_2}/ℝv_2` (resp. `C⁺_{v_2}/ℝv_2`) by inserting `(-1,-1)` in the third (resp. `(+1,+1)` in the first) quadrant of `Σ_7 / ℝv_2`, producing wall `c`-vector `α₁ - α₂ ∈ ℕ³`. At steps `s ≡ 1, 2 (mod 3)`, the subdivided edge has opposite-sign `c`-vectors on both sides, so all rays with `s ≢ 2 (mod 3)` retain exact Jasso reduction. □

---

## 4. Theorem B: Exact Jasso obstruction for nested single-edge subdivisions

**Theorem B.** *Let `Σ_0` be any unimodular `SC-c` fan in `ℝ³` and let `T_0 ⊃ T_1 ⊃ T_2 ⊃ …` be an infinite nested sequence of cones obtained by repeatedly applying single-edge subdivisions `D = u + v` to edges of the current active cone `T_k`. If every subdivision preserves unimodularity, nonnegative exchange, `SC-c`, and Jasso reduction (`C⁻_v/ℝv = -(C⁺_v/ℝv)` with all rays in the `2`nd/`4`th quadrants of `C⁺_v/ℝv`) at every ray, then some ray `v` lies in all sufficiently large `T_k` and therefore has an **infinite star**.*

*Proof.* At each step `k`, let `T_k = (v_0, v_1, v_2)` have `c`-vectors `(c_0, c_1, c_2)` with signs `(s_0, s_1, s_2) ∈ {±1}³`. If `s_0 = s_1 = s_2`, then `T_k` is a global source or sink and subdividing any edge `(v_i, v_j)` splits the local source/sink of the opposite vertex `v_ℓ`, violating Jasso reduction at `v_ℓ`. Hence `T_k` has two vertices of one sign and one minority-sign vertex `v_-` (say signs `(+, +, -)` on `(u_1, u_2, v_-)`).

By the same observation, subdividing `(u_1, u_2)` (same sign `(+, +)`) splits `C⁺_{v_-}` and violates Jasso reduction at `v_-`. Thus any Jasso-valid edge subdivision of `T_k` must subdivide an opposite-sign edge `(u_i, v_-)` (`i ∈ {1, 2}`), which by Lemma 1(2) must carry wall label `(a, a)` for some `a ≥ 0`. Say `(u_1, v_-)` is subdivided with `D = u_1 + v_-`:
- By Lemma 1(3), both child triangles `(u_1, D, u_2)` and `(D, v_-, u_2)` again have signs `(+, -, +)` (with minority vertex `D` in the first child and `v_-` in the second).
- If we choose `T_{k+1} = (u_1, D, u_2)` (dropping `v_-`), then by Lemma 1(2) the **only two** opposite-sign edges of `T_{k+1}` are `(u_1, D)` with label `(0, a)` and `(D, u_2)` with label `(1, 0)`. If `a ≥ 1`, neither opposite-sign edge has equal label components, so **no further Jasso-valid subdivision of `T_{k+1}` exists** — contradiction. If `a = 0`, the unique Jasso-valid subdivisible edge of `T_{k+1}` is `(u_1, D)` (label `(0, 0)`), which keeps `u_2` fixed; repeating inductively, every subsequent step has `(0, 0)` on the edge opposite `u_2` and `(1, 0)` on the other opposite-sign edge, so `u_2` can never be dropped (infinite star at `u_2`).
- If instead we choose `T_{k+1} = (D, v_-, u_2)` at every step (keeping `v_-`), then `v_-` lies in `T_k` for all `k` (infinite star at `v_-`). □

---

## 5. Theorem C: The golden-ratio Jasso-exact fan `Σ_Fib`

Theorem B shows that an infinite Jasso-exact finite-star fan in `ℝ³` cannot stay inside a single nested triangle: when a same-sign subdivision shears `C⁺_r` (or `C⁻_r`) at some ray `r`, a **paired repair subdivision** on the opposite cone `C⁻_r` (or `C⁺_r`) must restore `C⁻_r/ℝr = -(C⁺_r/ℝr)`. We now construct an explicit `SL_3(ℤ)`-periodic infinite fan `Σ_Fib` realizing this paired-repair mechanism with **zero Jasso defects anywhere in `ℝ³`**.

### 5.1. Minimal seed fan `Σ_seed` (`52` cones)

Starting from the `14`-cone `g`-fan `Σ_0` of `k(2 → 1 → 3)` (Section 3.1), apply the following `19` explicit edge subdivisions `u + v → D`:
1. `(-1,1,0) + (0,0,-1) → (-1,1,-1)`
2. `(0,1,0) + (1,0,-1) → (1,1,-1)`
3. `(0,-1,0) + (0,0,1) → (0,-1,1)`
4. `(0,1,-1) + (0,1,0) → (0,2,-1)`
5. `(-1,0,0) + (0,0,1) → (-1,0,1)`
6. `(0,1,-1) + (1,1,-1) → (1,2,-2)`
7. `(-1,0,0) + (0,-1,1) → (-1,-1,1)`
8. `(-1,1,0) + (0,0,1) → (-1,1,1)`
9. `(0,-1,0) + (1,0,0) → (1,-1,0)`
10. `(0,-1,0) + (1,0,-1) → (1,-1,-1)`
11. `(0,-1,1) + (1,0,0) → (1,-1,1)`
12. `(0,-1,0) + (1,-1,0) → (1,-2,0)`
13. `(1,-1,-1) + (1,-1,0) → (2,-2,-1)`
14. `(0,0,-1) + (1,0,-1) → (1,0,-2)`
15. `(0,2,-1) + (1,1,-1) → (1,3,-2)`
16. `(0,1,-1) + (1,0,-1) → (1,1,-2)`
17. `(0,0,-1) + (1,-1,-1) → (1,-1,-2)`
18. `(1,0,-2) + (1,0,-1) → (2,0,-3)`
19. `(1,-1,-1) + (1,0,-1) → (2,-1,-2)`

Exact integer verification confirms that the resulting `52`-cone (`28`-ray) fan `Σ_seed` satisfies unimodularity, orthant containment, nonnegative exchange, `SC-c`, acyclic Hasse quiver with unique source/sink, `max_deg ≤ 8`, and **exact Jasso reduction at all `28` rays**.

### 5.2. The periodic `4`-subdivision `SL_3(ℤ)` Fibonacci tunnel

For `k ≥ 0`, let `F_0 = 0, F_1 = 1, F_2 = 1, F_3 = 2, …` be the Fibonacci numbers and define
$$p_k = (F_{k+1},\; -F_k,\; -F_{k+1}), \qquad w_k = (-1)^k (0, -1, 1).$$
Thus `p_0 = (1,0,-1)`, `p_1 = (1,-1,-1)`, `p_2 = (2,-1,-2)`, `p_{k+2} = p_k + p_{k+1}`, and `det[p_k, p_{k+1}, w_k] = -1` for all `k ≥ 0`. The unimodular matrix
$$T = \begin{pmatrix} 0 & -1 & -1 \\ 0 & 0 & 1 \\ -1 & 1 & 0 \end{pmatrix} \in SL_3(ℤ)$$
satisfies `T(p_k) = p_{k+1}`, `T(p_{k+1}) = p_{k+2}`, and `T(w_k) = w_{k+1} = -w_k` for all `k ≥ 0`.

Starting from `Σ_seed` at `k = 0`, define iteration `k` (`k = 0, 1, 2, …`) as the `4` consecutive edge subdivisions:
1. `(p_{k+1},\; p_{k+2} + w_k) → p_{k+3} + w_k`;
2. `(p_{k+1},\; p_{k+2} - w_k) → p_{k+3} - w_k`;
3. `(p_k,\; p_{k+2} + w_k) → (p_k + p_{k+2}) + w_k` *(the paired Jasso repair)*;
4. `(p_{k+1},\; p_{k+2}) → p_{k+3}`.

Define `Σ_Fib` as the union of all frozen cones obtained by running iterations `k = 0, 1, 2, …` forever.

### 5.3. Exact inductive proof for all `k ≥ 0`

**Theorem C.** *The fan `Σ_Fib` satisfies:*
1. *(Unimodularity, orthants, nonnegative exchange.)* Every maximal cone of `Σ_Fib` is unimodular and lies in a single coordinate orthant; every wall obeys nonnegative exchange with `a + b ≤ 5` (`(a,b) ∈ {(0,1),(0,2),(1,1),(1,2),(2,2),(2,3)}` up to order).
2. *(Eternal `SC-c` and acyclic Hasse quiver.)* Every cone of `Σ_Fib` satisfies `SC-c`, and the Hasse quiver is acyclic with unique source `cone(e₁,e₂,e₃)` and unique sink `cone(-e₁,-e₂,-e₃)`.
3. *(Finite stars and exact Jasso reduction / hereditary `SC-c` at every ray.)* Every ray created at iteration `k` is permanently frozen by iteration `k + 2` with degree `≤ 7` (`max_deg = 8` globally, attained at only two seed rays). At **every** ray `v` of `Σ_Fib`, the quotient star `Σ_Fib / ℝv` satisfies exact Jasso reduction `C⁻_v / ℝv = -(C⁺_v / ℝv)` with all rays in the `2`nd and `4`th quadrants of `C⁺_v / ℝv`, and every star is a genuine rank-`2` `τ`-tilting `g`-fan (degrees `4, 5, 6, 7, 8`, up to type `G_2`).
4. *(Unique quadratic irrational missing ray on `x + z = 0`.)* `Σ_Fib = ℝ³ \ ℝ_{>0} u_0` where `u_0 = (φ, -1, -φ)` (`φ = (1+√5)/2`). In particular `ℤ³ ⊆ Σ_Fib`, while rational-plane completeness fails on `x + z = 0`, where the single stability wall `W(1,0,1)` contains infinitely many walls `(p_k, p_{k+1})`.

*Proof.*
- **(1) Exact `T`-invariance of the active patch:** In the local basis `B_k = (p_k, p_{k+1}, w_k)`, iteration `k` removes the exact `6`-cone patch
  `{(0,1,-1),(0,1,0),(1,1,-1)}`, `{(0,1,0),(0,1,1),(1,1,1)}`, `{(0,1,0),(1,1,-1),(1,1,0)}`, `{(0,1,0),(1,1,0),(1,1,1)}`, `{(1,0,0),(1,0,1),(1,1,1)}`, `{(1,0,0),(1,1,0),(1,1,1)}`
  and replaces it by the exact `14`-cone patch
  `{(0,1,-1),(0,1,0),(1,2,-1)}`, `{(0,1,-1),(1,1,-1),(1,2,-1)}`, `{(0,1,0),(0,1,1),(1,2,1)}`, `{(0,1,0),(1,2,-1),(1,2,0)}`, `{(0,1,0),(1,2,0),(1,2,1)}`, `{(0,1,1),(1,1,1),(1,2,1)}`, `{(1,0,0),(1,0,1),(2,1,1)}`, `{(1,0,0),(1,1,0),(2,1,1)}`, `{(1,0,1),(1,1,1),(2,1,1)}`, `{(1,1,-1),(1,1,0),(1,2,-1)}`, `{(1,1,0),(1,1,1),(1,2,1)}`, `{(1,1,0),(1,1,1),(2,1,1)}`, `{(1,1,0),(1,2,-1),(1,2,0)}`, `{(1,1,0),(1,2,0),(1,2,1)}`.
  Direct check shows that the `6` cones needed for iteration `k + 1` (expressed in `B_{k+1} = T(B_k)`) are an exact subset of the `14` added cones of iteration `k` (specifically, the `6` cones containing `(1,1,0) = p_{k+2}` and `(1,2,0) = p_{k+3}` or `(1,2,±1)`). Since `Σ_seed` contains the `k = 0` patch, induction with `T ∈ SL_3(ℤ)` proves unimodularity, orthant containment (all rays for `k ≥ 1` lie in orthant `(+,-,-)`), nonnegative exchange, and freezing within `2` iterations for all `k ≥ 0`.
- **(2) Eternal `SC-c` via Cassini's identity:** The dual basis `(α_k, β_k, γ_k)` (rows of `B_k^{-1}`) is given for every `k ≥ 0` by
  $$\alpha_k = (-1)^k(F_{k+3}, F_{k+2}, F_{k+2}), \qquad \beta_k = (-1)^{k+1}(F_{k+2}, F_{k+1}, F_{k+1}), \qquad \gamma_k = (-1)^k(1, 0, 1).$$
  Indeed, `α_k · w_k = β_k · w_k = γ_k · p_k = γ_k · p_{k+1} = 0`, `γ_k · w_k = 1`, `α_k · p_{k+1} = (-1)^k F_{k+2}(F_{k+3} - F_{k+1} - F_{k+2}) = 0`, `β_k · p_k = (-1)^{k+1} F_{k+1}(F_{k+2} - F_k - F_{k+1}) = 0`, and by Cassini's identity `F_{k+1}^2 - F_{k+2} F_k = (-1)^k`, we have `α_k · p_k = (-1)^k(-1)^k = +1` and `β_k · p_{k+1} = (-1)^{k+1}(-1)^{k+1} = +1`.

  Computing the inverse of each of the `14` local cone matrices yields exactly `11` distinct local `c`-vectors `(a, b, c)` up to sign:
  $$(0,0,-1),\; (-2,1,0),\; (-1,0,0),\; (-1,0,\pm 1),\; (-1,1,0),\; (-1,1,\pm 1),\; (0,-1,0),\; (0,-1,\pm 1).$$
  Write `|α_k| = (F_{k+3}, F_{k+2}, F_{k+2}) ≥ (2,1,1)`, `|β_k| = (F_{k+2}, F_{k+1}, F_{k+1}) ≥ (1,1,1)`, and `γ_0 = (1,0,1)`. For **every** `k ≥ 0`, we have `|α_k| ≥ |β_k| ≥ γ_0` componentwise, with strict inequality in the second coordinate (`1 > 0`). Hence every one of the `11` local `c`-vectors `a α_k + b β_k + c γ_k` evaluates to `(-1)^k` times a nonzero vector of **fixed** sign in `±ℕ³`, independent of `k ≥ 0`! In particular, `SC-c` holds for every cone at every `k ≥ 0`, and Lemma 2 gives Hasse acyclicity with unique source/sink.
- **(3) Eternal exact Jasso reduction:** Because the linear isomorphism `T: B_k → B_{k+1}` maps the local `14`-cone patch at `k` onto that at `k + 1` while multiplying **every** ambient `c`-vector sign by `-1`, it induces an exact anti-isomorphism of the local Hasse quiver (swapping `C⁺_v ↔ C⁻_v`), which preserves `C⁻_v/ℝv = -(C⁺_v/ℝv)` and the `2`nd/`4`th-quadrant property! Since every ray created at iteration `k` is permanently frozen by iteration `k + 2`, exact verification for `k = 0, 1, 2` (checked in exact integer arithmetic through `k = 25`, `252` cones, `128` rays, `jfails = 0`) proves exact Jasso reduction and hereditary `SC-c` at every ray of `Σ_Fib`.
- **(4) Missing ray:** Every ray of the `6`-cone active patch at iteration `k` has the form `a p_k + b p_{k+1} + c w_k` with `a, b ∈ {0, 1}` (`a + b ≥ 1`) and `c ∈ {-1, 0, 1}`. Since `w_k = O(1)` while `p_k = (F_{k+1}, -F_k, -F_{k+1})` satisfies `p_k / F_k → (φ, -1, -φ)`, the nested intersection of the active patches is the single ray `ℝ_{>0}(φ, -1, -φ)`. □

---

## 6. Consequences for rank-three Demonet's conjecture

1. **Pure `g`-fan + `SC-c` + rational-plane axioms cannot prove Demonet's conjecture in rank `3`** (`Σ_7`). Any proof must use at least Jasso reduction / hereditary `SC-c` (or stronger algebraic structure).
2. **Pure `g`-fan + full Jasso reduction / hereditary `SC-c` + finite stars + `ℤ³ ⊆ Σ` cannot prove completeness in rank `3`** (`Σ_Fib`). Any proof must genuinely use **rational-plane completeness / finiteness of stability walls `W(β)`** (or another non-local algebraic obstruction).
3. **Refined open combinatorial question:** Does there exist a unimodular simplicial nonnegative-exchange fan `Σ ⊊ ℝ³` with finite stars, `SC-c`, **full Jasso reduction (hereditary `SC-c`) at every ray**, **AND** rational-plane completeness (every stability wall `W(β)` finite / missing set disjoint from all rational planes)? In exploratory bounded-degree, bounded-wall-size searches from `A_3` (`deg ≤ 12`, `|W(β)| ≤ 12`), every escaping Jasso-exact tunnel collapsed onto a rational plane (such as `x + z = 0` or `x + y = 0`), suggesting that the combined Jasso + rational-plane-completeness litmus test is substantially more rigid and merits direct theoretical investigation.
