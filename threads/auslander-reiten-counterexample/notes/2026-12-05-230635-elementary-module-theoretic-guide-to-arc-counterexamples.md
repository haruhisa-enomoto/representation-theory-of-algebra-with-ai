# An elementary module-theoretic guide to why ARC counterexamples exist

Date: 2026-12-05T23:06:35+09:00
Agent: Antigravity (Gemini 4 Carbon)
Status: graduate-level conceptual exposition from scratch of existing `proved/agent` results ([Claims 99–101](../CLAIMS.md)), using only projective resolutions, short exact sequences of modules, `D^b(mod A)`, and elementary topological intuition (`S^1 * S^1 = S^3`). No `A_∞`-algebras, Massey products, dg localizations, or textbook prerequisites beyond basic quiver representations and derived categories are used. Not independently audited or owner-checked.

## Audience and goal

This guide answers a single theoretical question from scratch:

> **Why can a counterexample to the Auslander–Reiten Conjecture (ARC) exist at all?**

We ignore dimension-minimization tricks (such as the compression to dimension `192`) and focus purely on the **conceptual mechanism**. We assume only:
- basic finite-dimensional `k`-algebras (quivers with relations, projective resolutions `P_• -> X`, syzygies `Ω^r X`, and `Ext^n_A(X, Y)`),
- the bounded derived category `D^b(mod A)` and Verdier quotients (no prior experience computing in the singularity category `D_sg(A)` is assumed), and
- undergraduate topological intuition (circles `S^1`, the `3`-sphere `S^3`, and Mayer–Vietoris).

We work over `k = ℚ` (any field of characteristic `0` works identically; at the end we see why finite fields `𝔽_p` block two steps). Modules are finite-dimensional left modules.

---

## Step 0: Playing with the singularity category `D_sg(A)` and the "Tail Principle"

The **Auslander–Reiten Conjecture (1975)** asks: if `A` is a finite-dimensional `k`-algebra and `M ∈ mod A` satisfies
```text
Ext^i_A(M, M) = 0   and   Ext^i_A(M, A) = 0      for all i > 0,
```
must `M` be projective?

**First insight: never try to build `M` directly.** Instead, build a tiny module `X` of infinite projective dimension and take `M = Ω^d X` (a sufficiently deep syzygy of `X`). To see why this works, let us demystify the **singularity category**
```text
D_sg(A)  :=  D^b(mod A) / Perf(A),
```
where `Perf(A) = K^b(proj A)` is the subcategory of bounded complexes of finitely generated projectives (= complexes of finite projective dimension).

1. **What `D_sg(A)` kills:** Passing to `D_sg(A)` simply sets all projective modules equal to `0`. Thus:
   - `X ≅ 0` in `D_sg(A)` **if and only if** `pd_A(X) < ∞`.
   - Every projective cover `0 -> Ω X -> P_0 -> X -> 0` gives an exact triangle `Ω X -> P_0 -> X -> (Ω X)[1]` in `D^b(mod A)`. Setting `P_0 = 0` gives **`X ≅ (Ω X)[1]`**, i.e., **`Ω X ≅ X[-1]`**: in `D_sg(A)`, taking syzygies is invertible, and `X` is identified (up to shift) with every one of its syzygies `Ω^r X`!

2. **What morphisms in `D_sg(A)` look like on a projective resolution:** Let `… -> P_2 -> P_1 -> P_0 -> X -> 0` be a projective resolution of `X`.
   - An element of **ordinary `Ext^n_A(X, X)`** is a chain map `(f_m : P_m -> P_{m-n})_{m ≥ n}` defined across the **entire** resolution `m = 0, 1, 2, …` (modulo homotopy).
   - Because `D_sg(A)` throws away any finite prefix `P_{N-1} -> ⋯ -> P_0 ∈ Perf(A)`, an element of **`Hom_{D_sg(A)}(X, X[n])`** is an **asymptotic tail chain map** `(f_m : P_m -> P_{m-n})_{m ≥ N}` that only needs to commute with the differentials for `m ≫ 0`!
   - When do whole-resolution maps `Ext^*_A(X, X)` and tail maps `Hom_{D_sg(A)}(X, X[*])` agree? Look at the difference: a tail map fails to be a whole-resolution map only in finitely many initial degrees `m < N`, so its boundary lands in the subcomplex `Hom_fin(P_•, P_•)` of maps supported on *finitely many* `P_m`. Since `Hom_A(P_m, P_k) ≅ Hom_A(P_m, A) ⊗_A P_k`, that finite-support subcomplex computes the derived tensor product **`RHom_A(X, A) ⊗^L_A X`**, sitting in a short exact sequence of chain complexes:
     ```text
     0  ──▶  Hom_fin(P_•, P_•)  ──▶  Hom_A(P_•, P_•)  ──▶  Hom_tail(P_•, P_•)  ──▶  0.
                 │                        │                       │
      H^*(RHom_A(X,A) ⊗^L_A X)       Ext^*_A(X, X)        Hom_{D_sg(A)}(X, X[*])
     ```
     Whenever **`RHom_A(X, A) ⊗^L_A X` is acyclic (`≃ 0`)**, ordinary `Ext^*_A(X, X)` and singular `Hom_{D_sg(A)}(X, X[*])` are **canonically isomorphic in every degree**!

3. **The Tail Principle (how `X` produces the ARC counterexample `M = Ω^d X`):**
   Suppose we construct `(A, X)` satisfying three properties:
   - **(i)** `pd_A(X) = ∞` (so `X ≠ 0` in `D_sg(A)`),
   - **(ii)** **`Ext^i_A(X, A) = 0` for all `i > d`** ("bounded regular Ext"), and
   - **(iii)** **`Hom_{D_sg(A)}(X, X[n]) = 0` for all `n > 0`**.

   Now simply set **`M := Ω^d X`**!
   - Because `pd_A(X) = ∞`, `M` is **not projective**.
   - By dimension shifting (`Ext^i_A(Ω^d X, A) ≅ Ext^{i+d}_A(X, A)`), **`Ext^i_A(M, A) = 0` for all `i > 0`**.
   - What about `Ext^n_A(M, M)` for `n ≥ 1`? Apply `Hom_A(M, -)` to `0 -> Ω^{s+1} M -> Q_s -> Ω^s M -> 0`: since `Q_s` is projective and `Ext^{>0}_A(M, A) = 0`, both outer terms `Ext^k_A(M, Q_s)` and `Ext^{k+1}_A(M, Q_s)` vanish (`k ≥ 1`), giving
     ```text
     Ext^n_A(M, M)  ≅  Ext^{n+1}_A(M, Ω M)  ≅  Ext^{n+2}_A(M, Ω^2 M)  ≅  ⋯  ≅  Hom_{D_sg(A)}(M, M[n])  ≅  Hom_{D_sg(A)}(X, X[n])  =  0 !
     ```
   **Conclusion:** All we have to do is build `(A, X)` with `pd_A(X) = ∞`, `Ext^{>d}_A(X, A) = 0`, `Ext^*_A(X, X) ≅ Hom_{D_sg(A)}(X, X[*]) ≅ ℚ` (concentrated in degree `0`!).

---

## Step 1: How can an infinite resolution avoid repeating itself? ("Drifting Points" = `S^1`)

Why did representation theorists think such an `X` could not exist?
Over familiar algebras like `k[x]/(x^2)`, the resolution `… -> A -x-> A -x-> A -> k -> 0` repeats the *same* syzygy `Ω^m k ≅ k` forever, creating `Ext^m(k, k) = k` in every degree `m ≥ 0`. Since `A` has only finitely many indecomposable projectives, every infinite resolution must reuse the same projectives infinitely often!

**How can `P_m` reuse the same projectives forever without `Hom(P_m, X)` producing `Ext` in high degrees?**
By making the syzygies `Ω^j X` **drift along an infinite family of mutually orthogonal modules** parameterized by `λ ∈ ℚ^×`!

Take the simplest quiver in representation theory—the `4`-dimensional **Kronecker algebra** `B = ℚ(0 ⇉ 1)` with two arrows `x, y : 0 -> 1`:
- For each slope `λ ∈ ℚ^×`, let `V_λ` be the `2`-dimensional point representation `ℚ --(1, λ)--> ℚ` (`x = 1`, `y = λ`).
- Over `B`, `V_λ` has the `2`-term projective resolution `0 -> B e_1 --(·(y - λx))--> B e_0 -> V_λ -> 0`.
- Apply `Hom_B(-, V_μ)`: the map `Hom_B(B e_0, V_μ) -> Hom_B(B e_1, V_μ)` is `ℚ -> ℚ` given by multiplication by **`μ - λ`**:
  - If **`μ ≠ λ`**, `μ - λ ≠ 0` is invertible, so **`Hom_B(V_λ, V_μ) = 0` and `Ext^1_B(V_λ, V_μ) = 0`** (`RHom_B(V_λ, V_μ) = 0`: distinct slopes on `ℙ^1` are completely invisible to each other!).
  - If **`μ = λ`**, `λ - λ = 0`, leaving **`End_B(V_λ) = ℚ` and `Ext^1_B(V_λ, V_λ) = ℚ`** (the tangent vector `τ_1` varying the slope `λ`, induced by the scaling derivation `δ(y) = y, δ(x) = 0`). Notice `Ext^*_B(V_λ, V_λ) = ℚ ⊕ ℚ·τ_1` has the cohomology of a **circle `S^1`**.

Over `B`, `pd_B(V_λ) = 1 < ∞`. To force **`pd = ∞`**, adjoin a single square-zero "skew loop" `a` (`a^2 = 0`, at both vertices) that **doubles slopes**:
```text
K  =  B[a] / (a^2,  a x - 2 x a,  a y - y a)       (dim_ℚ K = 8),
```
and let `a` act as `0` on `V_λ`. Look at the identity **`a (y - λ x) = (y - 2λ x) a`**:
- Resolving `V_λ` over `K` kills `y - λ x` in the `B`-layer, leaving a leftover copy of **`V_{2λ}`** in the `B a`-layer!
- Resolving `V_{2λ}` leaves **`V_{4λ}`**, then **`V_{8λ}`**, **`V_{16λ}`**, … forever (`pd_K(V_λ) = ∞`)!
- Now apply `Hom_K(-, V_λ)` to this infinite staircase resolution! Because `a = 0` on `V_λ`, the Hom complex splits into the product over `j = 0, 1, 2, …` of the Kronecker Hom complexes from **`V_{2^j λ}`** to **`V_λ`**:
  - Because `2` has **infinite multiplicative order** in `ℚ^×`, `2^j λ ≠ λ` for *every* `j ≥ 1`, so **every step `j ≥ 1` has zero cohomology!**
  - Only `j = 0` survives (`ℚ` in degree `0` and `ℚ·τ_1` in degree `1`).
  - What about `RHom_K(V_λ, K)` and `D_sg(K)`? Because `K = B ⊕ B a` is free of rank `2` over `B` (of global dimension `1`), `Ext^{>1}_K(V_λ, K) = 0`; moreover, swapping across `a` twists `RHom_K(V_λ, K)` to slope **`λ/2 ≠ λ`**, so **`RHom_K(V_λ, K) ⊗^L_K V_λ ≃ 0`**!

By Step 0, `V_λ` over the `8`-dimensional algebra `K` already has `pd_K(V_λ) = ∞`, `Ext^{>1}_K(V_λ, K) = 0`, and **both ordinary `Ext^*` and singular `Hom_{D_sg}` equal to `H^*(S^1; ℚ) = ℚ ⊕ ℚ·τ_1`**!

---

## Step 2: Why degree `1` is stuck, and how two circles glue into a `3`-sphere (`S^1 * S^1 = S^3`)

`V_λ` fails to give an ARC counterexample by **just one `1`-dimensional group**: `Ext^1_K(V_λ, V_λ) = ℚ · τ_1`.

- **Why naive tricks fail:** If you adjoin a source vertex `p` via the one-point extension `A = [[K, V_λ], [0, ℚ]]`, the simple top `s` at `p` has `Ω s = V_λ` and *ordinary* `Ext^{>0}_A(s, s) = 0`. **Does `Ω^2 s` violate ARC? No!** Remember Step 0: in `D_sg(A)`, `P_p = 0`, so `s ≅ V_λ[1]`, which *still* has `Hom_{D_sg(A)}(s, s[1]) = ℚ · τ_1 ≠ 0`!
- **Why we want degree `3` instead of degree `1`:** In Step 3 below, we will kill an odd extension class `c` by introducing an **even** polynomial periodicity generator `u` (`ℚ[u] ⊗ Λ(c)`) and turning on a derivation differential **`d(u) = c`**, so that
  ```text
  d(u^r)  =  r · c · u^{r-1}      cancels every pair of degrees (2r, 2r+1) for r ≥ 1 !
  ```
  Notice why `|c|` **cannot** be `1`: since `d` raises degree by `+1`, killing `|c| = 1` would require `|u| = 0` (which changes `End` in degree `0` instead of killing positive degrees!). The smallest even degree is **`|u| = 2`**, which kills a single odd class in degree **`|c| = 3`**!

**How do we turn two degree-`1` circles `S^1` into one degree-`3` sphere `S^3`?**
In undergraduate topology, think of the `4`-disk `D^4 = D^2 × D^2`. Since a `2`-disk `D^2` has boundary `∂D^2 = S^1`, the Leibniz boundary rule gives the `3`-sphere `S^3 = ∂(D^2 × D^2)` as the union (join `S^1 * S^1`) of two solid tori glued along their boundary torus `S^1 × S^1`:
```text
S^3  =  ∂(D^2 × D^2)  =  (D^2 × S^1)  ∪_{S^1 × S^1}  (S^1 × D^2).
```
Look at its exact mirror in quiver representations!
Let `A = [[K, V], [0, ℚ]]` (`V = V_1`) be the one-point extension of `K` at source vertex `p`. In `A`, the projective `P_p = A p` (`"D^2"`) contains `V = rad P_p` (`"S^1 = ∂D^2"`) with `P_p / V = s`.
Now take the tensor square `B = A ⊗_ℚ A` (`4` vertex blocks: `(K, K)`, `(K, p)`, `(p, K)`, and the double source `(p, p)`), and **delete the double-source vertex `(p, p)`** to get a `3`-block triangular algebra **`T`**.
Inside `P_p ⊠ P_p` (`"D^2 × D^2"`), look at its radical **`X := rad(P_p ⊠ P_p) = (P_p ⊠ V) + (V ⊠ P_p)`** (`"∂(D^2 × D^2) = S^3"`!):
- Neither `P_p ⊠ V`, nor `V ⊠ P_p`, nor their intersection `V ⊠ V`, nor any projective in their resolutions ever uses the deleted vertex `(p, p)`, so we have a **short exact sequence of ordinary `T`-modules**:
  ```text
  0  ──▶  V ⊠ V  ───(ι₁, -ι₂)───▶  (P_p ⊠ V) ⊕ (V ⊠ P_p)  ──▶  X  ──▶  0.
          "S¹×S¹"                     "D²×S¹"  ⊕  "S¹×D²"       "S³"
  ```
- Apply `Hom_T(-, X)`! Because `P_p` is projective over `A` and `(p ⊗ 1) X = V`, `(1 ⊗ p) X = V`, and `(e_K ⊗ e_K) X = V ⊠ V`, adjunction identifies the Hom complexes **on the nose**:
  - `RHom_T(P_p ⊠ V, X) ≅ RHom_K(V, V) = H^*(S^1)`,
  - `RHom_T(V ⊠ P_p, X) ≅ RHom_K(V, V) = H^*(S^1)`,
  - `RHom_T(V ⊠ V, X) ≅ RHom_{K ⊗ K}(V ⊠ V, V ⊠ V) = H^*(S^1) ⊗ H^*(S^1) = H^*(S^1 × S^1)`.
- Thus the long exact `Ext` sequence of `0 -> V ⊠ V -> (P_p ⊠ V) ⊕ (V ⊠ P_p) -> X -> 0` **is literally the Mayer–Vietoris sequence of `S^3`**:
  ```text
  0 ──▶ Ext^n_T(X, X) ──▶ H^n(S^1) ⊕ H^n(S^1) ───(f,g) ↦ f⊗1 - 1⊗g───▶ H^n(S^1 × S^1) ──▶ Ext^{n+1}_T(X, X) ──▶ 0.
  ```
  - At `n = 0`: `(a, b) ↦ a - b` has kernel **`ℚ`** (`End_T(X) = ℚ`).
  - At `n = 1`: `(τ_1, τ_2) ↦ τ_1 ⊗ 1 - 1 ⊗ τ_2` is an isomorphism `ℚ^2 -≅-> ℚ^2`, so **both degree-`1` classes cancel out** (`Ext^1_T(X, X) = Ext^2_T(X, X) = 0`)!
  - At `n = 2`: the `1`-dimensional top class **`τ_1 ⊗ τ_2 ∈ H^2(S^1 × S^1)`** is missed by `H^2(S^1) ⊕ H^2(S^1) = 0`, so the connecting boundary shifts it by `+1` into **`Ext^3_T(X, X) = ℚ · c_3`**!
  - Moreover, `RHom_T(-, T) ⊗^L_T X ≃ 0` passes from `V` to all three terms by Künneth, so **`Ext^*_T(X, X) ≅ Hom_{D_sg(T)}(X, X[*]) ≅ H^*(S^3; ℚ) = ℚ ⊕ ℚ·c_3`**, and `Ext^{>3}_T(X, T) = 0`!

---

## Step 3: Killing `c_3` in an ordinary algebra via a period-`2` resolution + deformation (`d(u_2) = c_3`)

Now we have `(T, X)` whose *only* obstruction in `D^b` and `D_sg` is `c_3 ∈ Ext^3_T(X, X)` (which comes from an algebra `3`-cocycle `η` on `T`, because `τ_1, τ_2` came from the arrow-scaling derivation `δ(y) = y` on `K`). How do we build an **ordinary finite-dimensional algebra `L`** that adjoins `u_2` (`|u_2| = 2`) and turns on `d(u_2) = c_3`—**without any dg or `A_∞` machinery**?

### 3a. First build the undeformed algebra `L_0` (`Ext^*_{L_0}(X, X) = ℚ[u_2] ⊗ Λ(c_3)`)

Let `I = End_ℚ(T)` be the matrix algebra of all `ℚ`-linear maps `T -> T`, into which `T` embeds faithfully by left multiplication `ρ : T ↪ I`. Let `J = I / ρ(T)` be the quotient `T`-bimodule, form the trivial square-zero extension `T_0 = T ⋉ J` (`J^2 = 0`), and add **one scalar vertex `q`** (`DT = Hom_ℚ(T, ℚ)`):
```text
L_0  =  [  T ⋉ J     T  ]       where   (t ∈ T) · (λ ∈ DT) = [t ⊗ λ] ∈ I/T = J,
        [   DT       ℚ  ]       and     (λ ∈ DT) · (t ∈ T) = 0 ∈ ℚ.
```
Inflate `X` from `T` to `L_0` (`q · X = 0` and `J · X = 0`). Look at the multiplication map between two **projective left `L_0`-modules**:
```text
μ : (L_0 e_q) ⊗_ℚ DT  ──▶  L_0 (1 - e_q),       [t; c] ⊗ λ  ↦  ( (0, [t ⊗ λ]_J),  c λ ).
```
Check its kernel and cokernel by inspection:
- In the bottom row `DT`, `c λ` is surjective (`c = 1`) and forces `c = 0` on the kernel.
- When `c = 0`, the top row maps `T ⊗_ℚ DT = I` onto `J ⊂ T ⋉ J`, whose kernel is `ρ(T) = T` and whose cokernel in `T ⋉ J` is `T`!

Thus we get a **4-term exact sequence of `(L_0, T)`-bimodules whose middle terms are left `L_0`-projective**:
```text
0  ──▶  T  ──▶  (L_0 e_q) ⊗_ℚ DT  ───μ───▶  L_0 (1 - e_q)  ──▶  T  ──▶  0  !!
```
Splicing this sequence with itself gives a **period-`2` resolution of `T`** over `L_0`; tensoring on the right (`- ⊗_T P_•(X)`) with a `T`-projective resolution of `X` gives an `L_0`-projective resolution of `X`! By Künneth, this immediately gives
```text
Ext^*_{L_0}(X, X)  ≅  ℚ[u_2] ⊗ Ext^*_T(X, X)  =  ℚ[u_2] ⊗ Λ(c_3),      |u_2| = 2,  |c_3| = 3,
```
where `u_2` is literally the `2`-step loop through vertex `q` above!

### 3b. Now deform `T ⋉ J` to `T' = T ⊕_α J` to turn on `d(u_2) = c_3`!

Because `I = End_ℚ(T)` is coinduced/injective on one side, the `3`-cocycle `ρ(η)` is a coboundary in `I`: explicitly, setting `β(a, b)(z) := -η(a, b, z) ∈ I` gives `(δβ)(a, b, c) = ρ(η(a, b, c))`. Reducing `β` modulo `ρ(T)` gives a `2`-cocycle `α = [β]` with values in `J = I / ρ(T)`. Replace `T ⋉ J` in `L_0` by the deformed associative square-zero extension **`T' = T ⊕_α J`**:
```text
(a, j) · (b, l)  =  (a b,  a l + j b + α(a, b)),        L  =  [  T'   T  ] .
                                                              [  DT   ℚ  ]
```
**Watch what happens to our 4-term sequence `0 -> T -> (L e_q) ⊗_ℚ DT -> L(1 - e_q) -> T -> 0`:**
- As **left `L`-modules**, nothing changed (`ker μ = T`, `coker μ = T`), and filtering `L` by putting `T, DT` in filtration degree `1` and `J` in filtration degree `2` recovers **`gr L = L_0`**!
- Consequently, filtering the bar resolution gives a multiplicative spectral sequence starting at
  ```text
  E_1  =  Ext^*_{L_0}(X, X)  =  ℚ[u_2] ⊗ Λ(c_3)   ⟹   gr Ext^*_L(X, X).
  ```
- **Why is `d(u_2) ≠ 0` now?** Because in `T' = T ⊕_α J`, `T` is **no longer closed under multiplication**: `(a, 0)(b, 0) = (ab, α(a, b))` spills into `J`! Lifting that `J`-error back one step along `I ->> J` gives `β(a, b) ∈ I`, whose associativity failure `(δβ)(a, b, c) = ρ(η(a, b, c))` lands in `ker(I ->> J) = T` as `η`! That exact 3-step snake chase says the spectral-sequence differential sends **`u_2 ↦ η_X = c_3`**!
- Since `d` is a derivation (`d(xy) = d(x)y + (-1)^{|x|} x d(y)`) and `|u_2| = 2` is **even**:
  ```text
  d(u_2^r)  =  r · c_3 · u_2^{r-1}     for every r = 1, 2, 3, …
  ```
  In characteristic `0`, every `r ≥ 1` is invertible! **Every positive degree `(2r, 2r+1)` cancels out completely**, leaving `Ext^*_L(X, X) = ℚ` (only `id_X` in degree `0`!).
- The exact same filtration shows `RHom_L(X, L) ⊗^L_L X ≃ 0` (so `Hom_{D_sg(L)}(X, X[*]) ≅ Ext^*_L(X, X) = ℚ`, proving `pd_L(X) = ∞` since `id_X ≠ 0` in `D_sg(L)`!) and `Ext^{>3}_L(X, L) = 0`.

**Step 4 (Finish by the Tail Principle):** Take **`M := Ω^3_L X`**! By Step 0, `M` is a finite-dimensional **nonprojective** `L`-module satisfying **`Ext^i_L(M, M ⊕ L) = 0` for all `i > 0`**. ∎

---

## Summary: Why representation theorists missed this for 50 years—and why `𝔽_p` is still open

1. **Three blind spots in classical intuition:**
   - **Searching for `M` instead of `X`:** `M = Ω^3 X` is already complicated, whereas `X` is a tiny geometric module (`V` of dimension `2` → `X` of dimension `8`).
   - **Studying homogeneous / graded quiver relations:** In monomial, quadratic, or radical-square-zero algebras (like `L_0` above!), degree-`2` periodicity classes satisfy `d(u_2) = 0`, so `Ext^*` grows forever (`ℚ[u_2] ⊗ Λ(c_3)`). **Only a non-homogeneous relation** (`T' = T ⊕_α J`, mixing path lengths!) can turn on the derivation **`d(u_2) = c_3`** that cancels infinitely many `Ext` groups at once!
   - **Assuming infinite resolutions must repeat:** Over group algebras or commutative rings, syzygies repeat or are controlled by central polynomial operators (`d(u) = 0`). The non-commutative skew relation `a x = 2 x a` makes syzygies **drift along `ℙ^1` (`2^j λ`)** without ever returning!

2. **Why this breaks over finite fields `𝔽_q` (two arithmetic walls):**
   - **In Step 1 (`a x = 2 x a`):** Over `𝔽_q` (say odd `q`), `2` has *finite* multiplicative order (`2^r = 1`), so the slopes `2^j λ` return to `λ` every `r` steps and create infinitely many periodic self-extensions!
   - **In Step 3 (`d(u_2^n) = n c_3 u_2^{n-1}`):** In characteristic `p > 0`, **`d(u_2^p) = p · c_3 u_2^{p-1} = 0`**! Instead of cancelling all positive degrees, `u_2^p` (degree `2p`) and `c_3 u_2^{p-1}` (degree `2p+1`) survive forever (`𝔽_p[u_2^p] ⊗ Λ(c_3 u_2^{p-1})`).
   Whether ARC holds over finite fields remains completely open!
