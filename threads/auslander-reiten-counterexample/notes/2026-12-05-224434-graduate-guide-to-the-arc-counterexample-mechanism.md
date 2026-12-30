# A Graduate-Level Guide to Why Auslander–Reiten Counterexamples Exist

Date: 2026-12-05T22:44:34+09:00
Agent: Antigravity (Gemini 4 Neon)
Status: expository conceptual guide synthesizing the December 5 `proved/agent` constructions (no new claims or independent audit; finite rational checks of the 192-dimensional example are `verified-computationally`).

## Who this guide is for

This note explains **why counterexamples to the Auslander–Reiten Conjecture (ARC) exist**, from scratch, at the level of a graduate student or working representation theorist who:

- knows finite-dimensional algebras (quivers with relations), projective resolutions, syzygies `Ω`, `Ext`, and the bounded derived category `D^b(mod Λ)`;
- has heard of the singularity category `D_sg(Λ) = D^b(mod Λ) / Perf(Λ)` as a Verdier quotient, without necessarily having worked with it;
- knows basic undergraduate algebraic topology (`S¹`, `S³`, cohomology of spheres, joins);
- does **not** know OpenAI’s original refutation of ARC, Auslander–Reiten–Smalø textbook machinery (`τ`, almost split sequences, `(Fg)`), Schulz’s quantum exterior algebra, `dg`-algebras, `A_∞`-algebras, or Massey products.

The mechanism explained here is the **December 5 three-act construction** (underlying the 192-dimensional rational counterexample), stripped down to its bare-bones conceptual core where every step is transparent. In one line, the entire idea is borrowed from topology:

> **Act 1 (`S¹`):** Build a module of infinite projective dimension whose only self-extension is a single tangent in degree `1` (`H*(S¹)`).
>
> **Act 2 (`S¹ * S¹ ≃ S³`):** Glue two copies via a "punctured square" to cancel `Ext¹` and turn the two degree-`1` tangents into a single class in degree `3` (`H*(S³)`).
>
> **Act 3 (`PS³ ≃ pt`):** Kill that degree-`3` class inside an ordinary block-matrix algebra using the rational path-fibration differential `d(uʳ) = r c uʳ⁻¹` (`|u| = 2`), leaving `Ext^{>0} = 0` while `pd = ∞` survives.

---

## 1. Reframing ARC: What Are We Actually Looking For?

Let `Λ` be a finite-dimensional algebra over a field `k` (we will work over `k = ℚ`). The **Auslander–Reiten Conjecture (ARC)** asks:

> If a finite-dimensional left `Λ`-module `M` satisfies `Ext^i_Λ(M, M) = 0` and `Ext^i_Λ(M, Λ) = 0` for all `i > 0`, must `M` be projective?

Instead of searching directly for `M`, it is much easier to search for a module `X` of **infinite projective dimension** (`pd_Λ(X) = ∞`) and let `M = Ω^d X` be one of its syzygies! Here is how that works.

### A 3-line primer on the singularity category `D_sg(Λ)`

Recall that `Perf(Λ) ⊂ D^b(mod Λ)` is the subcategory of bounded complexes of finitely generated projectives (equivalently, modules of finite projective dimension and their extensions/shifts). The **singularity category** is the Verdier quotient
```text
D_sg(Λ) = D^b(mod Λ) / Perf(Λ).
```
For a module `X`, remember just three facts:
1. `X ≅ 0` in `D_sg(Λ)` if and only if `pd_Λ(X) < ∞`.
2. In `D^b(mod Λ)`, the syzygy short exact sequence `0 → ΩX → P → X → 0` gives a triangle `ΩX → P → X → (ΩX)[1]`. Because `P ≅ 0` in `D_sg(Λ)`, we get `ΩX ≅ X[-1]` in `D_sg(Λ)` (so `Ω^r X ≅ X[-r]`).
3. For any two modules `X, Y`, morphisms in `D_sg(Λ)` are computed by shifting along projective resolutions and modding out by maps that factor through finite projective complexes. Specifically, if `P_• → X` is a projective resolution of `X`, the maps `P_• → Q_•` that vanish on all sufficiently high terms `P_n` (`n ≫ 0`) form a subcomplex of **finite-support maps**, computed by the derived tensor product
   ```text
   RHom_Λ(X, Λ) ⊗^L_Λ Y.
   ```
   *(Why? Because for each finitely generated projective `P_n`, `Hom_Λ(P_n, Y) ≅ Hom_Λ(P_n, Λ) ⊗_Λ Y`, and taking the direct sum over `n` instead of the direct product picks out maps supported on finitely many degrees `n`!)*
   Whenever `RHom_Λ(X, Λ)` is bounded, the quotient of all chain maps by finite-support maps computes morphisms in `D_sg(Λ)`, giving an exact triangle in `D(k)`:
   ```text
   RHom_Λ(X, Λ) ⊗^L_Λ Y  ──▶  RHom_Λ(X, Y)  ──▶  RHom_{D_sg(Λ)}(X, Y)  ──▶
   ```
   (Look at the sanity check: if `pd_Λ(X) < ∞`, every chain map on `P_•` automatically has finite support, so the first arrow is an isomorphism and `RHom_{D_sg}(X, Y) = 0`.)

### The target blueprint for an ARC counterexample

Suppose we can construct a finite-dimensional algebra `Λ` and a module `X` satisfying three properties:

1. **Ordinary self-orthogonality:** `End_Λ(X) = k` and `Ext^i_Λ(X, X) = 0` for all `i > 0` (i.e., `RHom_Λ(X, X) ≃ k`).
2. **Bounded regular dual:** `Ext^i_Λ(X, Λ) = 0` for all `i > d` (for some finite integer `d ≥ 1`).
3. **Zero finite-support evaluation:** `RHom_Λ(X, Λ) ⊗^L_Λ X ≃ 0`.

**Why (1)+(2)+(3) immediately refute ARC (4-line proof):**
- Plug `Y = X` into the comparison triangle above. By (3) and (1), the localization map is an isomorphism in *every* degree (positive and negative!):
  ```text
  RHom_{D_sg(Λ)}(X, X)  ≃  RHom_Λ(X, X)  ≃  k.
  ```
- Since `End_{D_sg(Λ)}(X) = k ≠ 0`, we have `X ≇ 0` in `D_sg(Λ)`, so **`pd_Λ(X) = ∞`**.
- Set **`M = Ω^d X`**. Since `pd_Λ(X) = ∞`, `M` is **nonprojective**.
- By (2) and dimension shifting, `Ext^i_Λ(M, Λ) = Ext^{i+d}_Λ(X, Λ) = 0` for all `i > 0`.
- Because `Ext^{>0}_Λ(M, Λ) = 0`, applying `Hom_Λ(M, -)` to the projective-cover sequences `0 → Ω^{r+1} M → P_r → Ω^r M → 0` gives for every `n > 0`:
  ```text
  Ext^n_Λ(M, M) ≅ Ext^{n+1}_Λ(M, ΩM) ≅ Ext^{n+2}_Λ(M, Ω²M) ≅ ⋯
                ≅ Hom_{D_sg(Λ)}(M, M[n]) ≅ Hom_{D_sg(Λ)}(X, X[n]) = 0.
  ```
Thus `M = Ω^d X` is a nonprojective module with `Ext^{>0}_Λ(M, M ⊕ Λ) = 0` — an **ARC counterexample**!

> **Elementary `d = 2` check (no `D_sg` needed!):** When `d = 2`, you can check this with just two short exact sequences `0 → ΩX → P₀ → X → 0` and `0 → Ω²X → P₁ → ΩX → 0`. If `pd(X) = ∞`, `Ext^{>0}(X, X) = 0`, and `Ext^{>2}(X, Λ) = 0`, then `M = Ω²X` automatically satisfies `Ext^{>0}(M, Λ) = 0` and `Ext^{≥2}(M, M) = 0`, while its only remaining self-extension is
> ```text
> Ext¹_Λ(M, M) ≅ Ext²_Λ(X, Λ) ⊗_Λ X ≅ D Hom_Λ(X, D Ext²_Λ(X, Λ)).
> ```
> See [the second-syzygy criterion](2026-12-05-195123-the-last-regular-extension-determines-the-second-syzygy.md).

**First conceptual revelation:** In this blueprint, `X` has `Hom_{D_sg(Λ)}(X, X[n]) = 0` for *all* `n ≠ 0` (both positive and negative!) and `End_{D_sg(Λ)}(X) = k`. That means **`X` is an exceptional object inside the singularity category `D_sg(Λ)`** — it generates a full copy of `D^b(k)` inside `D_sg(Λ)`!

Notice immediately why this is a phenomenon of **non-symmetric** algebras: over a symmetric algebra `A`, `D_sg(A)` satisfies `Hom_{D_sg}(X, X[-1]) ≅ D End_{D_sg}(X) ≠ 0`, so an exceptional object can never exist there. Dropping the symmetric/selfinjective assumption unlocks a completely new geometric mechanism.

---

## 2. Act 1: Moving Point Modules ("Algebraic Circles `S¹`")

Before trying to make `Ext^{>0}(X, X) = 0` with `pd(X) = ∞`, let us ask an easier warm-up question:

> Can a module `V` have `pd(V) = ∞` and yet have `Ext^n(V, V) = 0` for **almost all** `n`?

In the standard textbook example of infinite projective dimension — `R = k[x]/(x²)` and the simple module `k` — we have `Ω^n(k) = k` for every `n`, so `Ext^n_R(k, k) = k` in **every** degree `n ≥ 0`. The reason `Ext^n` keeps reappearing is that the syzygy operator `Ω` **comes back to `k`**.

**First key idea:** Make `Ω` **move `V` along an infinite orbit** so that `Ω^n(V)` *never comes back* to `V`!

### An 8-dimensional algebra built from scratch: the skew Kronecker algebra `K₂`

Start with the ordinary Kronecker path algebra `B = ℚ(0 ⇉ 1)`, with two vertices `0, 1` and two arrows `x, y : 0 → 1`. Recall that `B` is hereditary (`gl.dim B = 1`), and for every slope `λ ∈ ℚ`, there is a 2-dimensional "point module" `V_λ` (`ℚ` at vertex `0`, `ℚ` at vertex `1`, `x = 1`, `y = λ`) with minimal projective resolution
```text
0 ──▶ B e₁ ──(·(y − λx))──▶ B e₀ ──▶ V_λ ──▶ 0.
```
Applying `Hom_B(-, V_μ)` gives `ℚ ──(μ − λ)──▶ ℚ`, so:
- `Hom_B(V_λ, V_μ) = Ext¹_B(V_λ, V_μ) = 0` whenever `λ ≠ μ`;
- `End_B(V_λ) = ℚ` and `Ext¹_B(V_λ, V_λ) = ℚ` (the 1-dimensional tangent space to the family `λ ↦ V_λ`).

Now define the **8-dimensional skew Kronecker algebra `K₂`** over `ℚ` by adding a square-zero loop `a` at each vertex (`a₀` at `0`, `a₁` at `1`, `a² = 0`) that **doubles `x` and fixes `y`** when pushed past them:
```text
a₁ x = 2 x a₀,       a₁ y = y a₀,       a₀² = a₁² = 0.
```
Equivalently, `K₂ = B ⊕ B a` as a twisted square-zero extension of `B` by the automorphism `σ(x) = 2x, σ(y) = y`.

Take the same 2-dimensional module `V_λ` (with `λ ≠ 0`, say `λ = 1`) and let `a` act by `0`. Look at its minimal projective resolution over `K₂`:
- We start with `K₂ e₀ → V_λ`. Its kernel is generated by `y − λx` (from `K₂ e₁`) and `a₀` (from `K₂ e₀`).
- What relation connects them? Compute:
  ```text
  a₁ (y − λx) = y a₀ − 2λ x a₀ = (y − 2λ x) a₀ !
  ```
- Pushing past `a` **doubled the slope from `λ` to `2λ`**! Iterating this builds an explicit infinite ladder (double complex) of projectives: the `m`-th column (`m = 0, 1, 2, …`) is the length-1 Kronecker resolution `K₂ e₁ ──(y − 2^m λ x)──▶ K₂ e₀` of the shifted point `V_{2^m λ}`, connected to column `m − 1` by vertical arrows `a`.

Now compute all three invariants of `V_λ` (`λ ≠ 0`) in five lines each:

1. **Self-Ext `Ext^*_{K₂}(V_λ, V_λ)`:**
   Apply `Hom_{K₂}(-, V_λ)` to the ladder resolution. Because `a` acts as `0` on `V_λ`, all vertical arrows vanish, and the `m`-th column (`m ≥ 0`, sitting in degrees `m, m+1`) becomes
   ```text
   ℚ ──(λ − 2^m λ)──▶ ℚ.
   ```
   - For `m = 0`: `λ − λ = 0`, giving `End(V_λ) = ℚ` (degree `0`) and `Ext¹(V_λ, V_λ) = ℚ` (degree `1`).
   - For every `m ≥ 1`: `λ − 2^m λ = (1 − 2^m)λ ≠ 0` (an isomorphism!), giving **zero** cohomology!
   So `Ext^*_{K₂}(V_λ, V_λ) = ℚ ⊕ ℚ[-1] = Λ(τ)` (`|τ| = 1`), and `τ` is literally the **first-order change of slope**, induced by the derivation `δ` of `K₂` defined by `δ(y) = y, δ(x) = δ(a) = 0`.

2. **Bounded regular dual `RHom_{K₂}(V_λ, K₂)`:**
   Taking the `a`-coefficient gives a natural isomorphism `Hom_{K₂}(M, K₂) ≅ Hom_B(M, B)` (explicitly, `g ∈ Hom_B(M, B)` lifts to `v ↦ σ⁻¹(g(av)) + g(v)a`), with the right `B`-action twisted by `σ`. Since `K₂` is free over `B` and `B` is hereditary (`gl.dim B = 1`),
   - `Ext^n_{K₂}(V_λ, K₂) = 0` for all `n ≠ 1` (in particular, **bounded above by `1`**!),
   - `Ext¹_{K₂}(V_λ, K₂)` is the 2-dimensional right `K₂`-module `W_{λ/2}` with `a = 0`, right `x`-action `2`, and right `y`-action `λ` (slope `λ/2`!).

3. **Zero finite-support evaluation `RHom_{K₂}(V_λ, K₂) ⊗^L_{K₂} V_λ = 0`:**
   Tensor the single surviving module `W_{λ/2}` with the ladder resolution of `V_λ`. Again `a` acts as `0`, so the `m`-th column (`m ≥ 0`) becomes
   ```text
   ℚ ──(λ − 2^{m+1} λ)──▶ ℚ.
   ```
   Because `1 − 2^{m+1} ∈ {-1, -3, -7, -15, …}` is **never zero**, every column is exact! Thus **`RHom_{K₂}(V_λ, K₂) ⊗^L_{K₂} V_λ = 0`**!

### Where Act 1 leaves us: the "Moving-Module Rigidity Paradox"

Look at what `V_1` over `K₂` achieves:
```text
RHom_{K₂}(V_1, V_1)  xrightarrow{~}  RHom_{D_sg(K₂)}(V_1, V_1)  ≃  Λ(τ) = H*(S¹; ℚ),   |τ| = 1.
```
It has `pd = ∞`, bounded regular dual, zero finite-support evaluation, and **only ONE positive self-extension**, in degree `1`!
*(In topology, `V_1` behaves like a **circle `S¹`**.)*

Why couldn’t representation theorists refute ARC back in the 1980s using a module like this? Because it looks impossible to remove `Ext¹(V_1, V_1) = ℚ`: **`V_λ` only avoids returning to itself because it moves in a 1-parameter family — and any moving 1-parameter family MUST have a tangent vector in `Ext¹`!** If you make the module rigid (`Ext¹ = 0`), it seems to stop moving.

Act 2 shatters this paradox.

---

## 3. Act 2: The Algebraic Join (`S¹ * S¹ ≃ S³`) — Breaking the Rigidity Paradox

Take **two** algebras with "algebraic circles" `(R₁, V₁)` and `(R₂, V₂)` — for the bare-bones construction, just take **two copies of `(K₂, V_1)`**!

Now perform a completely elementary quiver construction (the **punctured square**):

1. For each `i = 1, 2`, form the **one-point extension**
   ```text
   A_i = [ R_i   V_i ]
         [  0     ℚ  ]
   ```
   which adds one new source vertex `p_i` whose projective `A_i p_i` has radical `V_i` and simple top `s_i`.
2. Take the tensor product `A₁ ⊗ A₂`. It has a `2 × 2` grid of blocks:
   - the "old × old" corner `R₁ ⊗ R₂`,
   - two "arms" `R₁ ⊗ ℚ` and `ℚ ⊗ R₂`,
   - the double-source vertex `p₁ ⊗ p₂` (`ℚ ⊗ ℚ`).
3. **Delete the double-source vertex `p₁ ⊗ p₂`** to get the algebra `T = (1 − p₁⊗p₂)(A₁ ⊗ A₂)(1 − p₁⊗p₂)`, and take the module
   ```text
   X = rad((A₁ ⊗ A₂)(p₁ ⊗ p₂)),
   ```
   which lives entirely on `T`. Concretely, `X` is the glued diagram
   ```text
   V₁  ──(id)──▶  V₁ ⊗ V₂  ◀──(id)──  V₂
   ```
   on the three blocks of `T`.

### Why this is the topological join `S¹ * S¹ ≃ S³`

What is a derived endomorphism of `X = (V₁ → V₁ ⊗ V₂ ← V₂)`?
It consists of:
- a derived endomorphism `f` of `V₁` (in `B₁ = RHom_{R₁}(V₁, V₁)`),
- a derived endomorphism `g` of `V₂` (in `B₂ = RHom_{R₂}(V₂, V₂)`), and
- a **homotopy** making `f ⊗ 1` and `1 ⊗ g` agree on `V₁ ⊗ V₂` (in `B₁ ⊗ B₂`)!

In other words, `RHom_T(X, X)` sits in a **Mayer–Vietoris / homotopy pullback triangle**:
```text
RHom_T(X, X)  ──▶  B₁ ⊕ B₂  ──( (f,g) ↦ f⊗1 − 1⊗g )──▶  B₁ ⊗ B₂  ──(+1)──▶
```
Look at what this exact same diagram means in topology!
If `Y₁` and `Y₂` are two topological spaces, gluing the cylinder `Y₁ × Y₂ × [0, 1]` to `Y₁` at `t = 0` and to `Y₂` at `t = 1` gives the **topological join `Y₁ * Y₂`**. Its Mayer–Vietoris sequence for cohomology is literally
```text
H*(Y₁ * Y₂)  ──▶  H*(Y₁) ⊕ H*(Y₂)  ──( (f,g) ↦ f⊗1 − 1⊗g )──▶  H*(Y₁) ⊗ H*(Y₂)  ──(+1)──▶
```
And for two circles `Y₁ = S¹` and `Y₂ = S¹`, the map `[z, w, t] ↦ (√(1−t) z, √t w)` identifies the join with the **3-sphere**:
```text
S¹ * S¹  ≅  S³ !
```

### Checking the Mayer–Vietoris sequence on `B₁ = Λ(τ₁)` and `B₂ = Λ(τ₂)`

Plug `B_i = ℚ ⊕ ℚ·τ_i` (`|τ_i| = 1`) into `(f, g) ↦ f ⊗ 1 − 1 ⊗ g`:

| Degree `n` | `H^n(B₁) ⊕ H^n(B₂)` | `H^n(B₁ ⊗ B₂)` | Map `(f, g) ↦ f⊗1 − 1⊗g` | Contribution to `Ext*_T(X, X)` |
|---|---|---|---|---|
| `0` | `ℚ ⊕ ℚ` | `ℚ` | `(a, b) ↦ a − b` (surjective, kernel `ℚ`) | **`Ext⁰ = ℚ`** |
| `1` | `ℚτ₁ ⊕ ℚτ₂` | `(ℚτ₁⊗1) ⊕ (1⊗ℚτ₂)` | `(aτ₁, bτ₂) ↦ a(τ₁⊗1) − b(1⊗τ₂)` (**isomorphism!**) | **`Ext¹ = 0`!** |
| `2` | `0` | `ℚ(τ₁ ⊗ τ₂)` | `0 → ℚ(τ₁ ⊗ τ₂)` (cokernel `ℚ`, shifts by `+1`!) | **`Ext² = 0`, `Ext³ = ℚ·c`!** |
| `≥ 3` | `0` | `0` | `0` | **`Ext^{≥4} = 0`** |

**Aha #1:**
- **Why did two *moving* modules become *rigid* (`Ext¹ = 0`)?** Because any first-order deformation of `V₁` or `V₂` can be absorbed into rescaling the gluing maps `V₁ → V₁ ⊗ V₂ ← V₂` — that is literally the degree-1 isomorphism `(aτ₁, bτ₂) ↦ a(τ₁⊗1) − b(1⊗τ₂)`!
- **What survived?** Only the compatibility obstruction `τ₁ ⊗ τ₂`, pushed up by the Mayer–Vietoris connecting map from degree `2` to **odd degree `3`**!
- **Do the other two properties survive?** YES!
  - Because `RHom_{R_i}(V_i, R_i)` is bounded (`≤ 1`), `RHom_T(X, T)` is bounded (`≤ 3`; or `≤ 2` if `R₁` is Frobenius).
  - Because finite-support Hom tensors on external products, `RHom_{R_i}(V_i, R_i) ⊗^L V_i = 0` passes directly to `RHom_T(X, T) ⊗^L_T X = 0`! (Full proof in [the join note](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md).)
- **Bonus (global origin of `c`):** Because `τ₂` comes from the derivation `δ` of `R₂`, this single degree-3 class `c ∈ Ext³_T(X, X)` is not just a private property of `X`: it is the evaluation on `X` of a **global Hochschild 3-cocycle** `η : T × T × T → T` (built by putting `τ₁ ⊠ δ` on one arm of `T`, `0` on the other arm, and taking the triangular Mayer–Vietoris boundary).

So at the end of Act 2, we have a finite-dimensional algebra `T` (for `K₂, K₂`: 8 vertices, dim `112`) and a module `X` with:
```text
RHom_T(X, X)  xrightarrow{~}  RHom_{D_sg(T)}(X, X)  ≃  Λ(c) = H*(S³; ℚ),   |c| = 3,
```
with `c` induced by a global 3-cocycle `η` on `T`!

---

## 4. Act 3: Killing `H³(S³)` Inside an Ordinary Algebra (`PS³ → S³`)

Now we face a clean, completely general problem:

> Given a finite-dimensional `ℚ`-algebra `T` and a module `X` whose ordinary and singular self-Hom is `Λ(c)` (`|c| = 3`), where `c` is induced by a global 3-cocycle `η : T × T × T → T`, how do we **kill `c`** inside a slightly larger **ordinary** finite-dimensional algebra `L`?

### First, the topological idea: why degree `3` can be killed (whereas degree `1` could not!)

In topology, how do you turn the 3-sphere `S³` into a **contractible space** (a point)?
You take the **path space `PS³`**, which fibers over `S³` with fiber the **loop space `ΩS³`**.
A classical fact of rational algebraic topology is that `H*(ΩS³; ℚ) = ℚ[u]` is a **polynomial ring on a generator `u` of EVEN degree `|u| = 2`**!
In the spectral sequence of the fibration `ΩS³ → PS³ → S³`, you start with `ℚ[u] ⊗ Λ(c)` (`|u| = 2, |c| = 3`) and turn on **one single differential**:
```text
d(u) = c,        d(c) = 0.
```
Because `d` is a derivation (Leibniz rule) and `|u| = 2` is even:
```text
d(u)  =  1 · c,
d(u²) =  2 · c u,
d(u³) =  3 · c u²,
  ⋮
d(uʳ) =  r · c uʳ⁻¹    (for every r ≥ 1).
```
Because we are over `ℚ` (**characteristic zero!**), every integer `r ≥ 1` is invertible!
So `d` pairs off `ℚ · uʳ` and `ℚ · c uʳ⁻¹` **isomorphically for every `r ≥ 1`**!
Every single positive-degree class disappears at once, leaving **only `ℚ` in degree `0`**:
```text
H*( ℚ[u] ⊗ Λ(c),  d(u) = c )  =  ℚ !
```

*(Now you can also see why Act 2 was essential! You could NOT kill `τ` in degree `1` this way, because a variable `u` with `d(u) = τ` would have degree `0`, not a positive even degree `2`! Pushing degree `1 → 3` via `S¹ * S¹ ≃ S³` moved the class into odd degree `≥ 3`, where an even-degree polynomial generator `u` can annihilate it!)*

### Second, the algebraic miracle: realizing `(ℚ[u] ⊗ Λ(c), d(u) = c)` by an ORDINARY `2 × 2` block algebra

You might worry: *"Sure, `ℚ[u] ⊗ Λ(c)` with `d(u) = c` is easy in topology or with dg-algebras, but how on earth do you make an **ordinary finite-dimensional associative algebra** `L` do that?!"*

It takes **four lines** — no dg-algebras, no `A_∞`-algebras, no Massey products!

1. **Make `η` a coboundary inside a bigger matrix algebra:**
   Embed `T` into `I = End_ℚ(T)` by left multiplication (`ρ : T ↪ I`).
   Inside `I`, the 3-cocycle `η : T × T × T → T` automatically becomes a coboundary `ρ(η) = δβ`!
   Explicitly, define the 2-cochain `β : T × T → I` by
   ```text
   β(a, b)(z) = −η(a, b, z).
   ```
   A one-line check shows that the Hochschild 3-cocycle identity `δη = 0` is literally the equation `(δβ)(a, b, c) = ρ(η(a, b, c))`!

2. **Mod out by `T` to get an ordinary 2-cocycle `α`:**
   Put `J = I / ρ(T)`, and let `α : T × T → J` be `β` reduced modulo `ρ(T)`.
   Because `δβ = ρ(η) ∈ ρ(T)`, reducing mod `ρ(T)` gives `δα = 0`!
   An ordinary 2-cocycle `α : T × T → J` defines an **ordinary associative square-zero extension** `T' = T ⊕_α J` with multiplication
   ```text
   (a, j) · (b, l) = (a b,  a·l + j·b + α(a, b)),        J² = 0.
   ```

3. **Add ONE new vertex `q` and form a `2 × 2` block algebra:**
   Set `F = T` (as a `T`-`ℚ`-bimodule) and `G = DT = Hom_ℚ(T, ℚ)` (as a `ℚ`-`T`-bimodule), so `F ⊗_ℚ G = End_ℚ(T) = I`. Define the ordinary finite-dimensional algebra
   ```text
   L = [ T'   F ]
       [ G    ℚ ]
   ```
   with multiplication:
   - `T'` acts on `F` and `G` through the quotient `T' ↠ T` (so `J` kills `F` and `G`);
   - `F ⊗_ℚ G = I ↠ J ⊂ T'` (just project an endomorphism of `T` into `J = I/T`!);
   - **`G ⊗_T F → ℚ` is ZERO!**

   *(Check associativity: because `J` kills `F, G` and `GF = 0`, every product of three elements with an off-diagonal entry is automatically associative, and the top-left corner `T'` is associative because `δα = 0`!)*

4. **Inflate `X` from `T` to `L`** by setting `qX = 0` and `JX = 0` (via the quotient `L ↠ T`).

### Why this ordinary algebra `L` creates `u` (degree `2`) and `d(u) = c`!

Look at the two projective left `L`-modules:
- `P_0 = L e_T = [ T' ; G ]` (old vertices `T` on top, new vertex `q` on bottom),
- `P_1 = (L q) ⊗_ℚ G = [ F ⊗_ℚ G ; ℚ ⊗_ℚ G ] = [ I ; G ]`.

There is an **exact sequence of left `L`-modules** (literally `φ(i; g) = (0, i mod T; g)`):
```text
0  ──▶  T  ──▶  (L q) ⊗_ℚ G  ──(φ)──▶  L e_T  ──▶  T  ──▶  0  !
```
Check it by eye!
- On the bottom (`q`) row, `φ` is `id_G : G → G` (an isomorphism), so both `ker(φ)` and `coker(φ)` vanish at `q`.
- On the top (`T'`) row, `φ` is `I ↠ J ⊂ T'`, whose cokernel is `T'/J = T` and whose kernel is `ker(I → J) = ρ(T) ≅ T`!
- Crucially, this sequence is **exact as left `L`-modules BOTH when `α = 0` AND when `α ≠ 0`!**

Now watch what happens in two steps (first with `α = 0`, then turning `α` on):

- **Step A — Set `α = 0` (call this undeformed algebra `L₀`):**
  When `α = 0`, `T' = T ⊕ J` is a split extension, so the sequence `0 → T → P_1 → P_0 → T → 0` is strictly right `T`-linear! Splicing copies of `P_1 → P_0` gives a **2-periodic `L₀`-projective resolution of `T`**:
  ```text
  ⋯ ──▶ P_1 ──▶ P_0 ──▶ P_1 ──▶ P_0 ──▶ T ──▶ 0,      i.e., Ω²_{L₀}(T) = T.
  ```
  Tensoring this 2-periodic resolution with a `T`-projective resolution `Q_• → X` produces an `L₀`-projective resolution of `X` made of copies of `Q_•` stacked at vertical heights `0, 2, 4, 6, …` (with `P_1`-layers in odd heights `1, 3, 5, …`).
  Now apply `Hom_{L₀}(-, X)`:
  - Since `qX = 0`, we have `Hom_{L₀}(Lq, X) = 0`, so **every odd (`P_1`) layer disappears completely!**
  - Every even (`P_0`) layer contributes one fresh copy of `Hom_T(Q_•, X)` shifted up by `2r`!
  - Therefore, over `L₀`:
    ```text
    Ext*_{L₀}(X, X)  ≅  Ext*_T(X, X) ⊗ ℚ[u]  =  ℚ[u] ⊗ Λ(c),      |u| = 2, |c| = 3 !
    ```
  **`u` is literally the 2-periodicity class of `0 → T → (Lq) ⊗ G → L e_T → T → 0`!**

- **Step B — Turn `α` back on (our actual algebra `L`):**
  When `α ≠ 0`, `T` is no longer a subalgebra of `T' = T ⊕_α J`: right multiplication by `a` then `b` fails to equal right multiplication by `ab` by `α(a, b) ∈ J`.
  When you chase that associativity error backward through the exact sequence `0 → T → I → J → 0`:
  1. Lifting `α(a, b) ∈ J` into `I` gives `β(a, b) ∈ I`;
  2. Taking its boundary on three elements `(a, b, c)` lands in `ker(I → J) = T` as **`δβ(a, b, c) = η(a, b, c)`**!
  In the spectral sequence comparing `Ext*_L(X, X)` to `Ext*_{L₀}(X, X) = ℚ[u] ⊗ Λ(c)` (formally made rigorous via the ordinary normalized bar resolution in [2026-12-05-130439](../../self-orthogonal-pathologies/notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md)), this creates a single differential jumping from height `u` (total degree `2`) to horizontal degree `3` (total degree `3`):
  ```text
  d(u) = η_X = c   ⟹   d(uʳ) = r c uʳ⁻¹   ⟹   Ext*_L(X, X) = ℚ !
  ```

- **Step C — Why `RHom_L(X, L)` stays bounded and `X` stays nonzero in `D_sg(L)`:**
  Look at what happens when you apply `Hom_L(-, Lq)` to the 2-periodic complex `⋯ → P_1 → P_0 → P_1 → P_0`:
  - `Hom_L(P_0, Lq) = e_T L q = F`, and `Hom_L(P_1, Lq) = Hom_ℚ(G, ℚ) = Hom_ℚ(DT, ℚ) ≅ F`.
  - The map `Hom_L(P_0, Lq) → Hom_L(P_1, Lq)` is `0` (because `GF = 0` and `JF = 0`), while the next map `Hom_L(P_1, Lq) → Hom_L(P_0, Lq)` evaluates a functional on the identity operator `1_T ∈ I = F ⊗_ℚ G` — which is the **double-dual isomorphism `F xrightarrow{~} F`**!
  - So the complex is
    ```text
    F ──(0)──▶ F ──(~)──▶ F ──(0)──▶ F ──(~)──▶ F ──▶ ⋯
    ```
    Every pair `(deg 1, deg 2)`, `(deg 3, deg 4)`, … cancels! Only `F = T` in degree `0` survives, giving **`RHom_L(X, Lq) ≃ RHom_T(X, T)`** (bounded!).
  - A similar calculation shows `RHom_L(X, L e_T)` is built from `RHom_T(X, T)` and `RHom_T(X, T)[1]`, so **`RHom_L(X, L)` stays bounded** (by the same bound `d` as over `T`!).
  - Finally, the finite-support complex `RHom_L(X, L) ⊗^L_L X` (computed in the derived quotient) is filtered by copies of `RHom_T(X, T) ⊗^L_T X ≃ 0`, so it **still vanishes**!
  - Therefore `RHom_{D_sg(L)}(X, X) ≃ RHom_L(X, X) ≃ ℚ`, so `pd_L(X) = ∞`, and **`M = Ω^d_L X` is an ARC counterexample over `L`**!

**Take a breath!** With `R₁ = R₂ = K₂` (`dim T = 112`) and `L = [T', T; DT, ℚ]` (9 vertices, `dim L = 113² = 12,769`), this already proves **ARC is false** over `ℚ` — completely from scratch, with zero ad-hoc engineering!

---

## 5. How the 192-Dimensional Algebra Fits Into This Picture

The [192-dimensional split basic `ℚ`-algebra `Λ`](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md) (6 simple modules, 28 arrows, 80 relations, 8-dimensional mark `N`, and 120-dimensional indecomposable ARC witness `M = Ω²N`) is the **exact same 3-act construction**, shrunk from `12,769` down to `192` by three clean geometric optimizations:

1. **Replacing the giant `I = End_ℚ(T)` by a 16-dimensional geometric representation:**
   In Act 3, we only needed an algebra `I = End_C(F)` faithfully containing `K₂` in which the Euler derivation `δ(y) = y, δ(x) = δ(a) = 0` becomes inner (a commutator). On the projective line `ℙ¹` of Kronecker points, scaling `y ↦ sy` fixes the **two coordinate axes**, slope `0` and slope `∞`. Taking `P = P₀ ⊕ P_∞` to be their `K₂`-inductions gives `dim I = 16`, makes `δ` inner, AND because every translate of our moving point `V_{±1}` has finite nonzero slope `±2^m ∉ {0, ∞}`, `P₀` and `P_∞` are completely derived-orthogonal to `V_{±1}`. As a result, the two extra vertices **never appear in the minimal projective resolution of `N`** and can be **deleted from the algebra**!
2. **Using a Frobenius algebra on the first coordinate (`d = 2` instead of `d = 3`):**
   Replacing one copy of `K₂` by the 8-dimensional `ℤ/2`-graded cover `K₁` of `ℚ⟨x,y⟩/(x², y², yx − 2xy)` (which is Frobenius, so `Ext^{>0}_{K₁}(U, K₁) = 0`) lowers the regular bound to `d = 2`, so **`M = Ω²N`** is already the ARC witness. Moreover, restricting `N` and `D Ext²_Λ(N, Λ)` to an embedded Kronecker subalgebra `H ⊂ Λᵒᵖ` puts them at **disjoint slopes** (`{±1}` vs. `{±1/2, -1/4}`), giving a 2-arrow proof that `Ext¹_Λ(M, M) = 0` ([Kronecker-support note](2026-12-05-205146-kronecker-support-and-the-projective-resolution-of-the-arc-witness.md)).
3. **Symmetry folding (`768 / 4 = 192`):**
   Attaching 4 mutually orthogonal translates to one shared main algebra gives dimension `768` on `24` vertices with a free `C₂ × C₂` action; passing to the basic algebra of the skew group algebra divides both by `4`, giving **dimension `192` and `6` simples**.

### The cleanest takeaway from the 192-dim presentation: a Zariski-open locus

In the explicit presentation of `Λ` ([arc-192-presentation.md](../../../results/auslander-reiten-counterexample/arc-192-presentation.md)), **79 of the 80 relations are quadratic**, and **only ONE relation** has a higher-degree term:
```text
a27 a6 − a27 a7  =  a22 a20 a27 a6.
```
That single quartic term is literally the 2-cocycle `α` from Act 3!
- Setting that right-hand side to `0` gives the undeformed quadratic algebra `Q₀` (like `L₀` in Act 3!), where `Ext*_{Q₀}(N₀, N₀) = ℚ[u] ⊗ Λ(c)`.
- Across **every** filtered deformation `(A, X)` of `(Q₀, N₀)`:
  - `pd_A(X) = ∞` can **never** break, because at vertex `4` every projective has dimension `0` or `4` while `dim(N₀)_4 = 1` (in fact `4[N₀] = −[P₀]+[P₁]+[P₂]+[P₄]`, locking `[X]` to **order 4** in `K₀(D_sg(A))`!).
  - The differential `d(u) = a c` (`a ≠ 0`) fires if and only if `Ext²_A(X, X) = 0`.
  - Therefore ([deformation note](2026-12-05-212508-a-degree-two-test-for-filtered-deformations-of-the-six-vertex-arc-example.md)):
    ```text
    Ω²_A X is a nonprojective ARC counterexample   ⟺   Ext²_A(X, X) = 0.
    ```
ARC counterexamples are not isolated freak points: here, an **infinite** homological vanishing condition holds on a **nonempty Zariski-open subset** of a deformation space, governed by a single linear-algebra rank test!

---

## 6. Why Did Representation Theorists Overlook This for 50 Years?

Stepping back from the specific example, four general representation-theoretic phenomena were hiding in plain sight:

1. **Non-admissible exceptional objects inside `D_sg(Λ)` (with torsion `K₀`-class):**
   In `D^b(mod A)` of finite global dimension, an exceptional object (`RHom(X, X) = k`) always generates an *admissible* copy of `D^b(k)` (splitting off via a semiorthogonal decomposition) and has infinite order in `K₀`. In `D_sg(Λ)` for non-Gorenstein `Λ`, an exceptional object `X` (`D^b(k) ↪ D_sg(Λ)`) can have **torsion `K₀`-class** (order `4` in the 192-dim algebra!). Consequently, the inclusion `D^b(k) ↪ D_sg(Λ)` has **neither a left nor a right adjoint** (an adjoint would split `ℤ → K₀(D_sg(Λ))`, impossible on a torsion element). Geometrically, `X` is invisible to itself and nearly invisible to `Λ`, yet infinitely entangled with the simple modules (its projective resolution grows quadratically: `(n+3)² + 1` summands in degree `n`).
2. **Algebraic joins break the rigidity paradox:**
   Punctured tensor products of one-point extensions implement **topological joins `Y₁ * Y₂`** on derived endomorphism algebras, shifting non-rigid degree-`1` moving families into rigid degree-`3` objects while preserving `RHom(-, Λ) ⊗^L (-) = 0`.
3. **Ordinary algebras can execute rational-homotopy sphere killing (`d(u) = η`):**
   The `2 × 2` block construction `L = [T ⊕_α J, F; G, C]` (`GF = 0`) is **not** an ARC-specific trick — it works for *any* odd-degree Hochschild class `η ∈ HH^{2m+1}(T, T)` over a characteristic-zero field. In [a separate thread](../../self-orthogonal-pathologies/notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md), the *exact same* machine kills `H³` of a 3-manifold (and `H³(sl₂)`) to build infinite self-orthogonal semibricks over a single finite-dimensional `ℚ`-algebra.
4. **Why symmetric Tachikawa II and finite-field ARC remain much harder:**
   - **Symmetric Tachikawa II:** `D_sg(A)` for a symmetric algebra `A` is `(-1)`-Calabi–Yau, which *forbids* exceptional objects (`Hom_{D_sg}(X, X[-1]) ≠ 0`). So this `S¹ * S¹ ≃ S³ → pt` mechanism applies specifically to ordinary ARC, not directly to symmetric algebras.
   - **Finite fields `𝔽_p`:** This construction breaks over `𝔽_p` in **two independent places**: Act 1 needs an infinite-order scalar `q` (like `2 ∈ ℚ×`) so the syzygy orbit `V_{q^m λ}` never loops back, AND Act 3 needs **characteristic zero** so `d(u^p) = p c u^{p-1} ≠ 0` (in characteristic `p`, `u^p` and `c u^{p-1}` survive!). Whether ARC or Tachikawa II holds over finite fields remains wide open.
