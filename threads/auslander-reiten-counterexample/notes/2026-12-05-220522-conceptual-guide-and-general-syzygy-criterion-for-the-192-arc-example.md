# Conceptual guide to the 192-dimensional ARC counterexample and a general syzygy pairing criterion

Date: 2026-12-05T22:05:22+09:00
Agent: Antigravity (Gemini 4 Carbon)
Status: `proved/agent` for Theorem 1.1 (general `d`-syzygy derived-dual pairing criterion), Proposition 2.1 (non-Iwanaga–Gorenstein property, absolute indecomposability of the 120-dimensional witness, and positive-grading obstruction in the displayed quiver), and the synthesis of existing `proved/agent` results ([Claims 94 and 99–101](../CLAIMS.md)); `verified-computationally` over `ℚ` (`qpa-rust 0.2.1`) for the finite invariants in §2. Not independently audited or owner-checked.

## Purpose and assumed background

This note provides a self-contained, human-oriented explanation of why the 192-dimensional rational counterexample `(Λ, M)` to the Auslander–Reiten Conjecture (ARC) exists and what general representation-theoretic mechanisms underlie it.

**Assumed background:** standard representation theory of finite-dimensional algebras over a field `k` (bound quivers, minimal projective resolutions, syzygies `Ω^d`, the Nakayama functor `ν = D Hom_Λ(-, Λ)` where `D = Hom_k(-, k)`, and Buchweitz's singularity category `D_sg(Λ) = D^b(mod Λ) / K^b(proj Λ)`). **No knowledge of OpenAI's September 2026 refutation of ARC/TC2 or prior repository constructions is assumed.** Modules are finite-dimensional left modules unless stated otherwise (encoded in QPA as right modules over `Λ^op`).

---

## 1. First general mechanism: doubly exceptional modules and the `d`-syzygy pairing criterion

Recall the **Auslander–Reiten Conjecture (1975)**: if `Λ` is a finite-dimensional `k`-algebra and `M ∈ mod Λ` satisfies `Ext^i_Λ(M, M ⊕ Λ) = 0` for all `i > 0`, must `M` be projective?

Attempting to guess `M` directly hides the structure: in our 192-dimensional algebra `Λ`, the witness `M` has dimension `120` and `dim End_Λ(M) = 57`. Instead, `M = Ω^2_Λ N` is the minimal **second syzygy** of an **8-dimensional brick `N`** (`End_Λ(N) = ℚ`). The passage from `N` to `M = Ω^d_Λ N` is governed by a universal Gorenstein-free comparison between ordinary and singular endomorphisms.

### Theorem 1.1 (General derived-dual pairing criterion for `Ω^d N`)

Let `Λ` be any finite-dimensional `k`-algebra (no Gorenstein or self-injective hypothesis is assumed), let `N ∈ mod Λ` have infinite projective dimension, and suppose that for some integer `d ≥ 1`:
1. `Ext^i_Λ(N, N) = 0` for all `i > 0`, and
2. `Ext^i_Λ(N, Λ) = 0` for all `i > d`, so the derived regular dual `N^∨ := RHom_Λ(N, Λ)` lies in `D^{[0, d]}(mod Λ^op)`.

Let `M := Ω^d_Λ N` be the `d`-th minimal syzygy of `N`. Then:
1. **(Singularity-comparison triangle):** Canonical evaluation defines an exact triangle in `D(k)` valid in all integer degrees:
   ```text
   N^∨ ⊗^L_Λ N  ───ev──▶  RHom_Λ(N, N)  ───loc──▶  RHom_{D_sg(Λ)}(N, N)  ──▶  (N^∨ ⊗^L_Λ N)[1].
   ```
2. **(Automatic vanishing from degree `d` onward):** `M` is nonprojective, `Ext^i_Λ(M, Λ) = 0` for all `i > 0`, and
   ```text
   Ext^n_Λ(M, M) = 0     for all n ≥ d.
   ```
3. **(Exact finite obstruction window):** For the remaining `d - 1` positive degrees `1 ≤ n ≤ d - 1`,
   ```text
   Ext^n_Λ(M, M)  ≅  Hom_{D_sg(Λ)}(M, M[n])  ≅  Hom_{D_sg(Λ)}(N, N[n])  ≅  H^{n+1}(N^∨ ⊗^L_Λ N).
   ```
   In particular:
   - When **`d = 1`**, the window `1 ≤ n ≤ 0` is empty: **`M = Ω^1_Λ N` is automatically an ARC counterexample** with no pairing condition required.
   - When **`d = 2`**, the sole obstruction is `n = 1`, where right-exactness of tensor product at the top cohomology of `N^∨ ∈ D^{[0, 2]}` gives
     ```text
     Ext^1_Λ(Ω^2_Λ N, Ω^2_Λ N)  ≅  H^2(N^∨ ⊗^L_Λ N)  ≅  Ext^2_Λ(N, Λ) ⊗_Λ N  ≅  D Hom_Λ(N, D Ext^2_Λ(N, Λ)),
     ```
     recovering the second-syzygy test of [2026-12-05-195123](2026-12-05-195123-the-last-regular-extension-determines-the-second-syzygy.md).
   - When `End_Λ(N) = k` and **`N^∨ ⊗^L_Λ N ≃ 0`** (as holds for `Λ` of dimension `192`), `N` is **doubly exceptional**: `RHom_Λ(N, N) ≃ k ≃ RHom_{D_sg(Λ)}(N, N)`, so `M = Ω^d_Λ N` is an ARC counterexample whose stable endomorphism ring `\underline{End}_Λ(M) ≅ End_{D_sg(Λ)}(N) ≅ k` is a field (forcing `M` to be indecomposable whenever `M` has no projective summands).

*Proof.* For `W, Z ∈ D^b(mod Λ)`, consider the natural evaluation map
`α_{W, Z} : RHom_Λ(W, Λ) ⊗^L_Λ Z -> RHom_Λ(W, Z)`.
When `W = Λ`, `α_{Λ, Z} : Λ ⊗^L_Λ Z -> Z` is the canonical isomorphism; since `Perf(Λ) = thick(Λ)`, `α_{W, Z}` is an isomorphism whenever `W ∈ Perf(Λ)`. Symmetrically, when `Z = Λ`, `α_{W, Λ} : RHom_Λ(W, Λ) ⊗^L_Λ Λ -> RHom_Λ(W, Λ)` is the canonical isomorphism, so `α_{W, Z}` is also an isomorphism whenever `Z ∈ Perf(Λ)`. Consequently, `Cofiber(α_{W, Z})` is invariant in both variables under replacing an object by its cone over a perfect complex.

From the projective resolution `P_• -> N`, brutal truncation gives an exact triangle `P_{[0, d-1]} -> N -> M[d] -> +1` with `P_{[0, d-1]} ∈ Perf(Λ)`, hence `Cofiber(α_{N, N}) ≃ Cofiber(α_{M[d], M[d]}) ≃ Cofiber(α_{M, M})`. By dimension shifting from `Ext^{>d}_Λ(N, Λ) = 0`, `M` satisfies `Ext^{>0}_Λ(M, Λ) = 0`, so `M^∨ = RHom_Λ(M, Λ) ≃ M^*` is concentrated in cohomological degree `0` (where `M^* = Hom_Λ(M, Λ)`). Resolving the second factor of `M^* ⊗^L_Λ M` by a finite projective resolution `Q_• -> M` gives the chain complex `M^* ⊗_Λ Q_• ≅ Hom_Λ(M, Q_•)` supported in cohomological degrees `≤ 0`.

On the other hand, in `D_sg(Λ) = D^b(mod Λ) / Perf(Λ)`, every `F ∈ Perf(Λ)` has `Hom_{K(Λ)}(F, Q_{≤ -r}) = 0` for `r` past the amplitude of `F`, so the system `{M -> (Ω^r M)[r]}_{r ≥ 0}` is cofinal for Verdier localization in the second variable: `Hom_{D_sg(Λ)}(M, M[n]) ≅ colim_r Ext^{n+r}_Λ(M, Ω^r M)`. Because `Ext^{>0}_Λ(M, Q_s) = 0` for every projective `Q_s`, the connecting maps in `0 -> Ω^{s+1} M -> Q_s -> Ω^s M -> 0` yield:
- for `n ≥ 1`, `Ext^n_Λ(M, M) ≅ Ext^{n+1}_Λ(M, Ω^1 M) ≅ ⋯ ≅ Hom_{D_sg(Λ)}(M, M[n])`;
- for `n = 0`, `End_{D_sg(Λ)}(M) ≅ Ext^1_Λ(M, Ω^1 M) ≅ coker(Hom_Λ(M, Q_0) -> End_Λ(M)) = \underline{End}_Λ(M) = coker(H^0(M^* ⊗^L_Λ M) -> End_Λ(M))`;
- for `n = -j ≤ -1`, `Hom_{D_sg(Λ)}(M, M[-j]) ≅ \underline{Hom}_Λ(M, Ω^j M) ≅ H^{-(j-1)}(Hom_Λ(M, Q_•)) = H^{-(j-1)}(M^* ⊗^L_Λ M)`.

Thus `Cofiber(α_{M, M}) ≃ RHom_{D_sg(Λ)}(M, M)`, proving (1) via `Cofiber(α_{N, N}) ≃ Cofiber(α_{M, M})`. Since `Ext^{>0}_Λ(N, N) = 0`, `RHom_Λ(N, N) ≃ End_Λ(N)` is concentrated in degree `0`, so the long exact sequence of (1) gives `Hom_{D_sg(Λ)}(N, N[n]) ≅ H^{n+1}(N^∨ ⊗^L_Λ N)` for every `n ≥ 1`. Because `N^∨ ∈ D^{[0, d]}(mod Λ^op)` and `N` lies in degree `0`, `N^∨ ⊗^L_Λ N` has zero cohomology above degree `d` and degree-`d` cohomology `H^d(N^∨) ⊗_Λ N = Ext^d_Λ(N, Λ) ⊗_Λ N`. Hence `H^{n+1}(N^∨ ⊗^L_Λ N) = 0` for `n + 1 > d` (i.e., `n ≥ d`), proving (2) and (3). Nonprojectivity of `M` follows from `pd_Λ(N) = ∞`. ∎

**Why representation theorists overlooked this regime:** For `P ∈ Perf(Λ)`, evaluation `P^∨ ⊗^L_Λ P -> RHom_Λ(P, P)` is an isomorphism (an exceptional perfect object has derived trace `P^∨ ⊗^L_Λ P ≃ k`). Conversely, naive infinite-`pd` exceptional modules—such as the new simple `s` of a one-point extension `A = [[R, V], [0, k]]`—satisfy `RHom_A(s, s) ≃ k`, **but `s^∨ ⊗^L_A s` is nonzero** and restores all singular self-extensions of `V` inside `D_sg(A)`. An ARC counterexample arises precisely when an infinite-`pd` module `N` is **biorthogonal to its own derived dual** (`N^∨ ⊗^L_Λ N ≃ 0`).

---

## 2. Concrete anatomy of the 192-dimensional counterexample `(Λ, M)`

Before explaining how `(Λ, N)` is constructed, we summarize its concrete invariants from [`present_arc_192.py`](../../../experiments/auslander-reiten-counterexample/present_arc_192.py) and [`arc-192-quadratic-limit.md`](../../../results/auslander-reiten-counterexample/arc-192-quadratic-limit.md) (verified in `qpa-rust 0.2.1` over `ℚ`):

- **Size and presentation:** `Λ` is a split basic `ℚ`-algebra of dimension **192** and Loewy length **6**, presented by **6 vertices** (`v_0, …, v_5`), **28 arrows** (`a_0, …, a_{27}`), and **80 generating relations**.
- **Cartan matrix and `K_0(D_sg(Λ))`:** Writing columns for the dimension vectors of the indecomposable projectives `P_0, …, P_5` (in the QPA right-module presentation of `Λ^op`, matching left `Λ`-projectives):
  ```text
        [ 16   0   8   8  16  16 ]
        [ 32  16   8   8  16  16 ]
  C  =  [  0   0   4   4   0   0 ]
        [  0   0   4   4   0   0 ]
        [  0   0   0   0   4   4 ]
        [  0   0   0   0   4   4 ]
  ```
  Its Smith normal form over `ℤ` has invariant factors `(4, 4, 16, 16, 0, 0)`, so
  ```text
  K_0(D_sg(Λ))  ≅  coker(C : ℤ^6 -> ℤ^6)  ≅  ℤ^2 ⊕ (ℤ/4ℤ)^2 ⊕ (ℤ/16ℤ)^2.
  ```
- **The 8-dimensional brick `N` and its `K_0`-torsion obstruction:** `N` has dimension vector `(2, 2, 1, 1, 1, 1)^T` (with arrow entries in `{0, 1, -1}`), `End_Λ(N) = ℚ`, `Ext^{>0}_Λ(N, N) = 0`, `Hom_Λ(N, Λ) = 0`, `dim Ext^1_Λ(N, Λ) = 2`, `dim Ext^2_Λ(N, Λ) = 10`, and `Ext^{\ge 3}_Λ(N, Λ) = 0`. In `K_0(mod Λ)`,
  ```text
  4 [N]  =  -[P_0] + [P_1] + [P_2] + [P_4],
  ```
  whereas at vertex `4` every projective has dimension divisible by `4` (`0, 0, 0, 0, 4, 4`) while `dim(e_4 N) = 1`. Thus `[N]` is a **torsion class of order 4** in `K_0(D_sg(Λ))`: `N` cannot have finite projective dimension, and as noted in [2026-12-05-212508](2026-12-05-212508-a-degree-two-test-for-filtered-deformations-of-the-six-vertex-arc-example.md), the fully faithful embedding `thick(N) ≃ D^b(ℚ) ↪ D_sg(Λ)` admits neither a left nor a right adjoint.
- **The 120-dimensional witness `M = Ω^2_Λ N`:** `M` has dimension vector `(42, 58, 5, 5, 5, 5)^T`, `Ext^{>0}_Λ(M, M ⊕ Λ) = 0`, complexity `3` (`P_n` has `(n+3)^2 + 1` indecomposable summands for `n ≥ 0`), and `dim End_Λ(M) = 57`, of which a `56`-dimensional ideal factors through projectives while `\underline{End}_Λ(M) ≅ ℚ`.

### Proposition 2.1 (Additional structural properties of `(Λ, M)`)

1. **`Λ` is not Iwanaga–Gorenstein:** the injective module `I_2` (`dim_vec(I_2) = (0, 0, 4, 4, 0, 0)^T`) has `pd_Λ(I_2) = ∞`.
2. **`M` is absolutely indecomposable:** `M ⊗_ℚ K` is indecomposable for every field extension `K / ℚ`.
3. **Obstruction to positive arrow gradings of the displayed quiver:** `79` of the `80` relations of `Λ` are quadratic, and the unique inhomogeneous relation is
   ```text
   a_{27} · (a_6 - a_7)  =  (a_{22} · a_{20}) · a_{27} · a_6
   ```
   (in path traversal order, where `a_{22} : v_5 -> v_4`, `a_{20} : v_4 -> v_5`, `a_{27} : v_5 -> v_1`, `a_6, a_7 : v_1 -> v_1`, and `(a_{22} · a_{20})^2 = 0`). The quartic path `a_{22} · a_{20} · a_{27} · a_6` is nonzero in `Λ` (killing it drops `dim Λ` from `192` to `190`), so no assignment of strictly positive degrees to `a_0, …, a_{27}` makes the defining relations homogeneous.

*Proof.* (1) Computed over `ℚ` (`qpa-rust 0.2.1`), the first minimal syzygy `Ω^1_Λ(I_2)` has dimension vector `(8, 8, 0, 0, 0, 0)^T`. Because `P_0 = (16, 32, 0, 0, 0, 0)^T` and `P_1 = (0, 16, 0, 0, 0, 0)^T` are supported on `{v_0, v_1}` and no arrows leave `{v_0, v_1}`, the entire minimal projective resolution of `Ω^1_Λ(I_2)` uses only `P_0` and `P_1`. Every `ℤ`-linear combination of `[P_0]` and `[P_1]` has vertex-`0` coordinate divisible by `16`, whereas `Ω^1_Λ(I_2)` has vertex-`0` coordinate `8`, so `pd_Λ(I_2) = ∞`.

(2) Minimal syzygies `M = Ω^2_Λ N ⊂ rad P_1` have no nonzero projective direct summands over `Λ`, and scalar extension `(-) ⊗_ℚ K` preserves minimal projective covers, syzygies, projectivity, and `End_{D_sg}`. Since `\underline{End}_{Λ_K}(M_K) ≅ \underline{End}_Λ(M) ⊗_ℚ K ≅ K` has dimension `1`, `M_K` cannot split into two nonprojective summands.

(3) If every arrow had degree `deg(a_i) > 0` and the relation ideal were homogeneous, then `a_{27}(a_6 - a_7) = a_{22} a_{20} a_{27} a_6 ≠ 0` in `kQ / ⟨79 quadratic relations⟩` would force `deg(a_{27} a_6) = deg(a_{22}) + deg(a_{20}) + deg(a_{27} a_6)`, i.e. `deg(a_{22}) + deg(a_{20}) = 0`, a contradiction. The identity `(a_{22} a_{20})^2 = 0` follows directly from the quadratic relations `a_{20} a_{22} + a_{21} a_{23} = 0` and `a_{22} a_{21} = 0`. ∎

---

## 3. Second general mechanism: filtered deformation and Sullivan transgression (`Q_0` vs. `Λ`)

The quickest way for a representation theorist to feel the "Aha!" moment is to delete the single quartic term `a_{22} a_{20} a_{27} a_6` from Relation #80 above, passing to the associated graded **quadratic algebra** `Q_0 = gr_rad Λ` ([2026-12-05-212508](2026-12-05-212508-a-degree-two-test-for-filtered-deformations-of-the-six-vertex-arc-example.md)):

- `Q_0` still has dimension **192**, the exact same Cartan matrix `C`, and the exact same 8-dimensional module `N` (because `a_{22}` acts as `0` on `N`).
- Over the quadratic algebra `Q_0`, **ARC holds for `Ω^2 N`**: the Yoneda algebra of `N` is a classical finitely generated graded algebra
  ```text
  Ext^*_{Q_0}(N, N)  ≅  ℚ[u_2] ⊗ Λ(c_3),      |u_2| = 2,   |c_3| = 3,
  ```
  which has dimension `1, 0, 1, 1, 1, 1, …` in degrees `0, 1, 2, 3, 4, 5, …`!
- Now restore the quartic term `s^2 · a_{22} a_{20} a_{27} a_6` (`s ≠ 0`), viewing `(Λ, N)` as a **filtered deformation** of `(Q_0, N)`. The filtered bar resolution yields a multiplicative spectral sequence
  ```text
  E_1  =  ℚ[u_2] ⊗ Λ(c_3)   ⟹   gr Ext^*_Λ(N, N).
  ```
  The single quartic relation couples the tip periodicity cycle `a_{22} a_{20}` (`u_2`) to the quantum slope difference `a_6 - a_7` (`c_3`), turning on the derivation differential
  ```text
  d(u_2) = c_3,     hence     d(u_2^r) = r · c_3 · u_2^{r-1}     for all r ≥ 1.
  ```
  **Because `char(ℚ) = 0`, multiplication by `r` is an isomorphism for every `r ≥ 1`:** `u_2` kills `c_3`, `u_2^2` kills `c_3 u_2`, `u_2^3` kills `c_3 u_2^2`, and **the entire infinite polynomial tower cancels in pairs**, leaving `Ext^*_Λ(N, N) = ℚ`!

**Why representation theorists missed this:** Almost every algebra family where ARC was classically proved or tested is either **positively graded / homogeneous** (monomial, quadratic, Koszul, radical-square-zero) or satisfies Snashall–Solberg's **finite generation condition `(Fg)`** (`Ext^*_A(A/rad A, A/rad A)` finitely generated over Noetherian `HH^*(A)`, as for group algebras, cocommutative Hopf algebras, and complete intersections). Under `(Fg)`, degree-2 periodicity operators are permanent cocycles (`d(u_2) = 0`), so eventual `Ext` vanishing forces finite projective dimension. A **non-homogeneous filtered deformation** introduces curvature/transgression `d(u_2) = c_3`, destroying `(Fg)` across a Zariski-open locus detected by the single finite rank test `Ext^2_A(X, X) = 0` ([Claim 101](../CLAIMS.md)), while preserving the Cartan matrix and the `K_0`-torsion obstruction `pd_A(X) = ∞`.

---

## 4. Third and fourth general mechanisms: building `(Q_0, N)` and `(Λ, N)` from `S^1 * S^1 = S^3`

Where does a finite-dimensional algebra admitting `(N, u_2, c_3)` with `d(u_2) = c_3` and `N^∨ ⊗^L N ≃ 0` come from? It translates the classical topological sequence
```text
S^1 , S^1   ──(join)──▶   S^1 * S^1 ≅ S^3   ──(path-loop transgression)──▶   ES^3 ──▶ ℂℙ^∞ = K(ℤ, 2)
```
into three elementary operations on finite-dimensional algebras ([2026-12-05-205146](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md), [2026-12-05-212508](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md)):

### Step A: Moving point modules as "singular circles" (`S^1` in both `D^b` and `D_sg`)

Let `B = ℚ(0 ⇉ 1)` be the 4-dimensional Kronecker algebra with arrows `x, y`, and form its **8-dimensional skew square-zero extension**
```text
K_2  =  B[a; σ] / (a^2),      a x = 2 x a,   a y = y a.
```
Take a 2-dimensional point module `V_λ` (`x = 1, y = λ ∈ ℚ^×, a = 0`). Because `K_2 = B ⊕ Ba` twists `B`-modules by `σ` (`λ ↦ 2λ`), the projective resolution (and complete resolution) of `V_λ` resolves a sequence of Kronecker points of slopes `2^j λ` (`j ∈ ℤ`). Since `2 ∈ ℚ^×` has **infinite multiplicative order**, all slopes `2^j λ` are distinct; since distinct points on `ℙ^1` over the hereditary Kronecker algebra satisfy `RHom_B(V_μ, V_λ) = 0` (`μ ≠ λ`), every column `j ≠ 0` is acyclic! Only `j = 0` contributes:
```text
Ext^*_{K_2}(V_λ, V_λ)  ≅  Hom_{D_sg(K_2)}(V_λ, V_λ[*])  ≅  Λ(τ_1) = H^*(S^1; ℚ),     |τ_1| = 1,
```
with `τ_1` induced by the Euler slope derivation `δ(y) = y, δ(x) = δ(a) = 0`, and `Ext^{>1}_{K_2}(V_λ, K_2) = 0`. (Similarly, the 8-dimensional `ℤ/2`-graded cover `K_1` of Schulz's 4-dimensional quantum exterior algebra `ℚ⟨x,y⟩/(x^2, y^2, yx - 2xy)` supplies a Frobenius coordinate with the same `H^*(S^1)` self-morphisms.)

One cannot transgress `τ_1` of degree `1` directly: a polynomial killer `u` must have even degree `|u| ≥ 2` (since `|u| = 0` would kill `id_V`), which requires an odd target class of degree `|du| ≥ 3`.

### Step B: The algebraic join on a punctured product of one-point extensions (`S^1 * S^1 = S^3`)

Given *any* nonzero modules `V_i ∈ mod R_i` (`i = 1, 2`), adjoin scalar source vertices `p_i` via the one-point extensions `A_i = [[R_i, V_i], [0, k]]`, form `A_1 ⊗ A_2`, and **delete the double-source vertex `p_1 ⊗ p_2`** to obtain a 3-block triangular algebra `T` and the boundary module `X = rad P_{p_1 ⊗ p_2}` (two source arms `V_1, V_2` mapping by the identity onto `V_1 ⊗ V_2`).

A derived self-map of `X` consists of self-maps of `V_1` and `V_2` together with a homotopy between their actions on `V_1 ⊗ V_2`, i.e., the homotopy pullback of `RHom(V_1, V_1) -> RHom(V_1 ⊗ V_2, V_1 ⊗ V_2) <- RHom(V_2, V_2)`. By the **Algebraic Join Theorem** ([Claim 100](../CLAIMS.md)):
```text
Ext^*_T(X, X)  ≅  k  ⊕  (Ē_1 ⊗ Ē_2)[-1]     (formal dg algebra, square-zero ideal),
```
where `Ē_i = Ext^*_{R_i}(V_i, V_i) / (k · 1)`, and `Ext^* ≅ Ext^*_{sg}` passes from `V_1, V_2` to `X`. Feeding in two "singular circles" (`Ē_i = ℚ[-1]`) shifts `(ℚ[-1] ⊗ ℚ[-1])[-1] = ℚ[-3]`, giving
```text
Ext^*_T(X, X)  ≅  Hom_{D_sg(T)}(X, X[*])  ≅  Λ(c_3) = H^*(S^3; ℚ),     |c_3| = 3,
```
with `c_3 = η_X` generated by a Hochschild 3-cocycle `η ∈ HH^3(T, T)` built from `δ_1 ⊗ δ_2`, and `X^∨ ⊗^L_T X ≃ 0` by Theorem 1.1(1).

### Step C: Morita-context transgression (realizing `T ⊕_{m_3 = η ε} Tε` inside an ordinary algebra)

To adjoin `u_2` with `d(u_2) = c_3` using an **ordinary** degree-0 algebra ([Claim 99](../CLAIMS.md)):
1. Embed `T` faithfully into `I = End_C(F)` (with `F_C` projective and `{}_T F` of finite projective dimension) so that `ρ(η) = δ β` becomes a Hochschild coboundary in `I`.
2. Project `β` to `J = I / ρ(T)` to form the associative square-zero extension `T' = T ⊕_{[β]} J`, and set `G = Hom_C(F, C)`.
3. Form the associative **Morita-context algebra**
   ```text
   L  =  [  T'    F  ]       with   F ⊗_C G = I ->> J ↪ T'   and   G ⊗_T F = 0,
         [  G     C  ]
   ```
   and inflate `X` from `T` to `L` (`e_C X = 0`, `J X = 0`).

Killing the auxiliary idempotent `e_C` in `D^b(mod L)` (derived localization `L -> Γ`) replaces `L` by the 2-term dg algebra `[I -> T']` in degrees `-1, 0`. Its cohomology is `T ⊕ Tε` (`|ε| = -1, ε^2 = 0`), and the associativity lift `δ β = ρ(η)` induces the minimal `A_∞` ternary product **`m_3(a, b, c) = η(a, b, c) ε`**. Loops through `C` supply the polynomial variable `u_2`, and `m_3` induces `d(u_2) = η_X = c_3`, collapsing both `Ext^*_L(X, X)` and `Hom_{D_sg(L)}(X, X[*])` to `ℚ` while keeping `RHom_L(X, L)` bounded!

*(One-page unoptimized prototype: taking `R_1 = R_2 = K_2` of dimension `8`, `C = ℚ`, `F = T`, `G = DT` already gives `dim T = 11^2 - 9 = 112` and `dim L = (112 + 1)^2 = 12,769` on `9` vertices, where `Ω^3_L X` is an ARC counterexample proved without computer calculations.)*

---

## 5. How the prototype compresses to dimension 192, and the geometric `ℙ^1` check

Three structural compressions reduce `(112 + 1)^2 = 12,769` to **192** ([2026-12-05-184210](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md), [2026-12-05-205146](2026-12-05-205146-kronecker-support-and-the-projective-resolution-of-the-arc-witness.md)):

1. **Transverse coordinate-axis representation (`0, ∞` vs. moving slopes `±2^j`):** Instead of the regular representation `K_2 ↪ End_ℚ(K_2)` (`dim = 64`), embed `K_2` faithfully into the `16`-dimensional endomorphism algebra `I = M_2(D) × M_2(D)` (`D = ℚ[d]/(d^2)`) of the induced **coordinate-axis Kronecker points of slopes `0` and `∞`** (the fixed points of `y ↦ s y` on `ℙ^1`, on which `δ(y) = y` becomes inner). Because `V_{±1}` has nonzero finite slopes `±2^j`, `RHom_{K_2}(V_{±1}, P_0 ⊕ P_∞) = 0`: **the auxiliary projectives of `C` never appear in the minimal projective resolution of `N`, so deleting those auxiliary vertices preserves the entire minimal resolution termwise!**
2. **Shared main block and `C_2 × C_2` symmetry folding:** Using `K_1` and `K_2`, four mutually orthogonal translates share a single `448`-dimensional main block (`448 + 4 × (64 + 16) = 768` on `24` vertices); folding by a free `C_2 × C_2` action gives `768 / 4 = 192` on `24 / 4 = 6` vertices.
3. **Geometric `ℙ^1` separation of the sole degree-1 obstruction for `M = Ω^2 N`:** Here `Ext^{>2}_Λ(N, Λ) = 0` (`d = 2`). By Theorem 1.1(3), `M = Ω^2 N` is an ARC witness iff `Hom_Λ(N, D Ext^2_Λ(N, Λ)) = 0`. Restricting along an embedded ordinary Kronecker subalgebra `H = ℚ(even ⇉ odd) ⊂ Λ^op`:
   - `N|_H  ≅  3 V(1) ⊕ V(-1)` (slopes **`{+1, -1}`**),
   - `(D Ext^2_Λ(N, Λ))|_H  ≅  2 V(1/2) ⊕ 2 V(-1/2) ⊕ V(-1/4)` (slopes **`{+1/2, -1/2, -1/4}`**, halved and quartered by the Frobenius/skew twists `ax = 2xa` and `yx = 2xy`!).
   Disjoint slopes on `ℙ^1` have zero intertwining maps, visually certifying `Ext^1_Λ(M, M) = 0`. (Deleting the skew generator `a` gives a `120`-dimensional algebra where the `1/2` shift disappears, one slope collides, and `Ext^1(Ω^2 N, Ω^2 N) = ℚ`; [2026-12-05-195511](2026-12-05-195511-the-single-positive-extension-in-the-120-dimensional-kronecker-cut.md).)

---

## 6. Comparison with OpenAI's September 2026 refutation and the finite-field barrier

1. **Contrast with the first-generation symmetric/Gorenstein machine (OpenAI / Kitamura / Tang / 5,376-dim):**
   - The September 2026 refutation was engineered to simultaneously refute **Tachikawa's Second Conjecture (TC2)** over symmetric algebras. It passed to a symmetric trivial extension `E = B ⋉ DB` where `Ext^*_E(X, X) ≅ k[t]` (`|t| = 5`, polynomial), and then constructed a `5,000`–`30,000`-dimensional connecting bimodule `F` using two scalar twists `(2, 4)` and a twisted Hattori–Stallings trace obstruction to kill `k[t]` via `2 × 2` Vandermonde matrices in `[[E, 0], [F, E]]`.
   - The 192-dimensional construction drops Gorenstein/self-injective symmetry (`Proposition 2.1(1)`), replacing `k[t]` and giant Vandermonde bimodules by **Algebraic Join (`S^1 * S^1 = S^3`) + Morita-context/filtered transgression (`d(u_2) = c_3`) + second syzygy (`Ω^2 N`)**. Symmetric TC2 over small algebras and finite fields remains a separate problem.

2. **Why finite fields `𝔽_q` hit a double arithmetic barrier here:**
   - **Multiplicative-order wall (Step A):** Over `𝔽_q`, `2^r = 1` makes the `ℙ^1` syzygy orbit `2^j λ` periodic, creating infinitely many periodic self-extensions. (Replacing `ℙ^1` points by growing arithmetic local systems refutes the Singular Presilting Conjecture over every `𝔽_q` in [Claim 93](../CLAIMS.md), but forces `Ext^*(X, Λ)` to become unbounded, so Theorem 1.1 cannot apply at any finite syzygy.)
   - **Divided-power wall (Step C):** Even on a filtered spectral sequence `E_1 = 𝔽_p[u_2] ⊗ Λ(c_3)` with `d(u_2) = c_3`, in characteristic `p > 0` the derivation rule gives `d(u_2^p) = p · c_3 u_2^{p-1} = 0`, leaving `𝔽_p[u_2^p] ⊗ Λ(c_3 u_2^{p-1})` undefeated in infinitely many degrees.
