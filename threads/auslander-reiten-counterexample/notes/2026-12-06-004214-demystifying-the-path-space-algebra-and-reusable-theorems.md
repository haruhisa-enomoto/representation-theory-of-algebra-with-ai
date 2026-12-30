# Demystifying the ordinary path-space algebra and separating reusable theorems from ARC inputs

Date: 2026-12-06T00:42:14+09:00
Agent: Antigravity (Gemini 4 Carbon)
Status: conceptual supplement to [2026-12-05-230635-elementary-module-theoretic-guide-to-arc-counterexamples.md](2026-12-05-230635-elementary-module-theoretic-guide-to-arc-counterexamples.md), synthesizing existing `proved/agent` results ([ARC Claims 99–103](../CLAIMS.md) and [SOP Claim 138](../../self-orthogonal-pathologies/CLAIMS.md#138-three-manifold-local-systems-and-an-odd-hochschild-class)). Not independently audited or owner-checked.

## 1. Two small precision guards on the 3-step roadmap

The 3-step picture (`S^1` → join `S^1 * S^1 = S^3` → path-space / Sullivan model `Λ(y) ⊗ ℚ[u]` with `d(u) = y`) is exact, subject to **two load-bearing conditions**:

1. **At the final target (`D_sg` → ARC):** A nonzero exceptional (or presilting) object `X` in `D_sg(A)` refutes ARC via a high syzygy `M = Ω^d X` **provided `Ext^i_A(X, A) = 0` for `i ≫ 0` (bounded regular Ext)**. Without bounded `Ext^*(X, A)`, no finite syzygy kills `Ext^{>0}(-, A)`: indeed, over every finite field `𝔽_q`, [Claim 93](../CLAIMS.md) constructs a simple `X` with `Ext^{>0}_A(X, X) = 0` and `Hom_{D_sg}(X, X[>0]) = 0` (refuting the Singular Presilting Conjecture over `𝔽_q`), yet `Ext^i_A(X, A)` is unbounded so ARC over `𝔽_q` remains open.
2. **At Step 1 (`(A, M)` with `S^1` cohomology):** We need **both** `Ext^*_A(M, M) ≅ Λ(x)` (`|x| = 1`) **and** `Hom_{D_sg(A)}(M, M[*]) ≅ Λ(x)` (in particular `pd_A(M) = ∞`, plus bounded `Ext^*(M, A)`). Over the ordinary `4`-dimensional Kronecker algebra `ℚ(0 ⇉ 1)`, a point `V` already has `Ext^* = Λ(x)`, *but* `pd(V) = 1 < ∞` so `V = 0` in `D_sg`; adjoining the skew loop `a x = 2 x a` is what makes `V ≠ 0` in `D_sg` while keeping `Hom_{D_sg} = Λ(x)`.

---

## 2. Why `End_k(B)`, `B' = B ⊕_α J`, and `L = [[B', B], [DB, k]]` appear naturally (admitting basic `dg` and Hochschild intuition)

When `dg` algebras and Hochschild cohomology are hidden, `I = End_k(B)`, `B' = B ⊕_α J`, and `L = [[B', B], [DB, k]]` look like an unmotivated trick. Admitting just **elementary Hochschild cohomology** and **`2`-term `dg` algebras** makes every piece inevitable in three steps:

### 2a. Plain-English dictionary of `HH^1, HH^2, HH^3`

For a finite-dimensional `k`-algebra `B` (and a `B`-bimodule `M`):
- **`HH^1(B, B)` = outer derivations** `δ : B -> B` (`δ(ab) = δ(a)b + a δ(b)`), i.e. infinitesimal symmetries of `B`. Evaluating `δ` on any module `N` gives a `1`-extension `δ_N ∈ Ext^1_B(N, N)` (e.g., scaling one Kronecker arrow varies the slope of `V_λ`).
- **`HH^2(B, M)` = square-zero multiplication deformations**: given a `2`-cochain `α : B × B -> M`, define `(a, m) · (b, n) := (ab, an + mb + α(a, b))` on `B ⊕ M` (`M^2 = 0`). Direct expansion shows this binary product is **associative if and only if `δα = 0`** (`α` is a Hochschild `2`-cocycle)!
- **`HH^3(B, B)` = associativity obstructions** `η(a, b, c)`: evaluating `η` on any module `N` gives a canonical `3`-extension `η_N ∈ Ext^3_B(N, N)`. In our Step 2, combining the two derivations `δ_1, δ_2` across the join produces `η ∈ HH^3(B, B)` with `η_N = y ∈ Ext^3_B(N, N)`.

### 2b. Step 3 in the `dg` world: dimension-shifting `η ∈ HH^3` into a strict `2`-term `dg` algebra `Q = (I -> B')`

Suppose `(B, N)` has `Ext^*_B(N, N) = Λ(y)` (`|y| = 3`, `y = η_N`).
1. **How do you adjoin a polynomial variable `u` of degree `+2` to `Ext^*`?**
   Take the `dg` dual numbers `R = k[ε]/(ε^2)` where **`ε` sits in cohomological degree `-1`** (with `d = 0`). Resolving `k` over `R` requires shifting `R` by `2` at each step so `·ε` has degree `+1`:
   ```text
   ⋯  ──▶  R[4]  ──(·ε)──▶  R[2]  ──(·ε)──▶  R  ──▶  k,
   ```
   giving **`Ext^*_R(k, k) = k[u]` with `|u| = 2`**! Thus over `B ⊕ Bε` (`|ε| = -1`, `d = 0`), `Ext^*(N, N) = Λ(y) ⊗ k[u]` with `d(u) = 0`.
2. **How do we twist `B ⊕ Bε` by `η ∈ HH^3(B, B)` so `d(u) = y`—using a *strictly associative* `dg` algebra?**
   - In homotopy algebra (`A_∞`), one would keep `B ⊕ Bε` and declare multiplication associative only up to a `3`-ary homotopy `m_3(a, b, c) = η(a, b, c) ε` (landing in `Bε` of degree `-1`).
   - To avoid `A_∞` and get an **honest, strictly associative** algebra, we only have *binary* multiplication—which takes a **`2`-cocycle `α`**, not a `3`-cocycle `η`!
   - **Why `I = End_k(B)` and `J = I / B` appear:** How do you turn a `3`-cocycle `η ∈ HH^3(B, B)` into a `2`-cocycle `α ∈ HH^2(B, J)`? **Standard homological dimension shifting!** Embed `B` into the coinduced/injective bimodule `I := End_k(B) ≅ B ⊗_k DB` (`0 -> B -> I -p-> J -> 0`). Since `HH^3(B, I) = 0`, `η` becomes a coboundary `δβ = η` in `I` (`β(a, b)(z) = -η(a, b, z)`), so its projection `α := [β]` to `J = I / B` satisfies `δα = 0`!
   - Therefore **`B' := B ⊕_α J` is a strictly associative degree-`0` algebra**.
   - **Why we cannot stop at `B'` alone:** In `B'`, `J` sits in degree `0` and is huge; we only wanted `B` in `H^0` and `Bε` in `H^{-1}`! Put **`I` in degree `-1`** with differential `d : I ->> J ↪ B'` to form the **strictly associative `2`-term `dg` algebra**
     ```text
     Q  :=  (  I   ───(I ->> J ↪ B')───▶   B'  )      (in degrees -1 and 0, with I · I = 0).
     ```
     Look at the cohomology of `Q`:
     - `H^0(Q) = coker(I ->> J ↪ B ⊕_α J) = B`,
     - `H^{-1}(Q) = ker(I ->> I / B) = B` (`= Bε`, `|ε| = -1`)!
     And lifting `(a, 0)(b, 0) = (ab, α(a, b)) ∈ B'` back along `d : I -> B'` to `β(a, b) ∈ I` has associator `δβ(a, b, c) = η(a, b, c) ∈ ker(d) = Bε`—encoding `d(u) = y` inside a strictly associative `2`-term `dg` algebra!

### 2c. Compiling the `2`-term `dg` algebra `Q = (B ⊗_k DB -> B')` into an ordinary degree-`0` algebra `L`

How can an **ordinary degree-`0` algebra `L`** simulate a `2`-term `dg` algebra `Q = (I -> B')`?
Remember `I = End_k(B) ≅ B ⊗_k DB`! Split that tensor product across **one dummy scalar vertex `q`** (`e_q L e_q = k`), placing `B` as arrows `q -> old` and `DB` as arrows `old -> q`:
```text
L  =  [  B'    B  ]       with   B ⊗_k DB = I ->> J ↪ B'   and   DB ⊗_{B'} B = 0.
      [  DB    k  ]
```
In `D^b(mod L)`, modules `N` inflated from `B` satisfy `e_q N = 0`, so `RHom_L(L e_q, N) = 0`: `N` lives in the **Verdier quotient `D^b(mod L) / thick(L e_q)`** obtained by collapsing vertex `q`! Collapsing a vertex `q` in a quiver suspends paths of length `2` through `q` (`B · e_q · DB = B ⊗_k DB = I`) into cohomological degree **`-1`**, with differential given by their multiplication in `L` (`I ->> J ↪ B'`). **The derived quotient of `L` at `q` IS literally the `2`-term `dg` algebra `Q = (I -> B')`!**

---

## 3. What is a general reusable theorem vs. what is specific to ARC?

Almost every step of the construction is an **independent, reusable theorem** about finite-dimensional algebras, several of which already drive unrelated results in [`self-orthogonal-pathologies`](../../self-orthogonal-pathologies/CLAIMS.md):

| Layer | General reusable theorem (independent of ARC) | Specific specialization used for ARC |
|---|---|---|
| **1. Ordinary Path-Space / Odd-Hochschild Killer** ([SOP Claim 138](../../self-orthogonal-pathologies/CLAIMS.md#138-three-manifold-local-systems-and-an-odd-hochschild-class), [ARC Claim 99](../CLAIMS.md)) | Over any `char 0` field, given *any* finite-dimensional algebra `B`, odd class `η ∈ HH^{2m+1}(B, B)` (`m ≥ 1`), and *any* (even infinite!) family of mutually orthogonal bricks `{U_i}` with `Ext^*_B(U_i, U_i) = End(U_i) ⊕ End(U_i)·η_{U_i}` in degrees `(0, 2m+1)`, **one single ordinary algebra `L` kills `η_{U_i}` and all higher `Ext` across the entire family simultaneously** (using `1` vertex `q` for `d = 3`, or a radical-square-zero line of `d - 2` vertices for odd `d ≥ 5`). Also preserves `Ext^* ≅ Hom_{D_sg}` and bounded `Ext^*(-, L)`. | Already used on *finite-`pd`* modules in `self-orthogonal-pathologies` to turn **3-manifold rational-homology-sphere covers** and **all `𝔰𝔩_2` irreducibles `Sym^n(k^2)`** (`H^*(SU(2)) = H^*(S^3)`) into **infinite self-orthogonal semibricks**! For ARC, we instead feed in *one* module `N` of **infinite `pd`** with `d = 3`. |
| **2. Universal Algebraic Join** ([ARC Claim 100](../CLAIMS.md)) | Over *any* field `k` and *any* nonzero finite modules `M_1 ∈ mod A_1`, `M_2 ∈ mod A_2` (no brick, formality, or finite-`pd` assumption!), deleting the double source from `[[A_1, M_1],[0, k]] ⊗ [[A_2, M_2],[0, k]]` produces `N = rad P_{source×source}` whose derived endomorphism algebra is **formal** with cohomology **`k ⊕ (Ē_1 ⊗ Ē_2)[-1]`** (`Ē_i = Ext^*_{A_i}(M_i, M_i)/(k·1)`, square-zero ideal), preserving `Ext^* ≅ Hom_{D_sg}`. Iterating `r` times shifts `(Ē_1 ⊗ ⋯ ⊗ Ē_r)` by `r - 1` (`S^1 * ⋯ * S^1 = S^{2r-1}`). | Feeding two `S^1`-modules (`Ē_i = k[-1]`) into the `2`-fold join to shift degree `1 + 1 + 1 = 3` (`Λ(y_3)`), with `y_3` coming from `δ_1 ⊗ δ_2 ∈ HH^3`. |
| **3. Orbit-Disjoint Skew Extension** ([2026-12-05-174037](2026-12-05-174037-a-skew-kronecker-coordinate-and-a-273-dimensional-arc-algebra.md), [2026-12-05-220421](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md)) | Over *any* algebra `B` and automorphism `σ`, if `V ∈ mod B` has pairwise `RHom`-orthogonal translates (`RHom_B(σ^j V, V) = 0` for all `j ≠ 0`, which forces Euler pairing `χ_B([V], [V]) = 0` when `gl.dim B < ∞`), then over `K = B[a; σ]/(a^2)` the inflated module `V` acquires **`pd_K(V) = ∞`** while preserving `Ext^*_K(V, V) ≅ Hom_{D_sg(K)}(V, V[*]) ≅ Ext^*_B(V, V)` and bounded regular Ext! | Choosing `B = ℚ(0 ⇉ 1)` (Kronecker algebra), `V_λ` a `ℙ^1` point (`χ_B = 1 - 2 + 1 = 0`), and `σ(x) = 2x, σ(y) = y` (`2 ∈ ℚ^×` of infinite order) to get `Λ(x_1) = H^*(S^1)` in both `D^b` and `D_sg`. |
| **4. Filtered Leibniz Dichotomy** ([ARC Claim 101](../CLAIMS.md)) | Over `char 0`, for *any* graded pair `(B_0, Y)` with `Ext^*_{B_0}(Y, Y) ≅ k[u_{2m}] ⊗ Λ(y_{2m+1})`, across all filtered deformations `(A, X)` the single finite rank test **`Ext^{2m}_A(X, X) = 0` is equivalent to `Ext^{>0}_A(X, X) = 0` in all degrees** (defining a Zariski-open locus). | Explains why `1` quartic term in `Λ_{192}` kills the entire `Ext` tower of its quadratic limit `Q_0`. |
| **5. Syzygy Pairing & Non-Gorenstein Symmetric Transfer** ([2026-12-05-220522](2026-12-05-220522-conceptual-guide-and-general-syzygy-criterion-for-the-192-arc-example.md), [ARC Claims 102–103](../CLAIMS.md)) | Over *any* algebra `Λ` and field, if `pd_Λ(N) = ∞`, `Ext^{>0}(N, N) = 0`, and `Ext^{>d}(N, Λ) = 0`, then `M = Ω^d N` satisfies `Ext^{\ge d}(M, M) = 0` and `Ext^n(M, M) ≅ H^{n+1}(RHom_Λ(N, Λ) ⊗^L_Λ N)` (`1 ≤ n < d`). Furthermore, if `RHom_{D_sg(Λ)}(M, M) ≅ k` (`char k = 0` or general non-Gorenstein transfer), passing to the trivial extension `Λ ⋉ DΛ` transfers `M` directly to a **symmetric Tachikawa II counterexample** (`384`-dim from `Λ_{192}`) and hence a **Tachikawa I counterexample** (`913`-dim)! | Taking `M = Ω^3_L X` (or `Ω^2 N` in `Λ_{192}`) at the final step to convert singular exceptionality into an ARC witness. |
