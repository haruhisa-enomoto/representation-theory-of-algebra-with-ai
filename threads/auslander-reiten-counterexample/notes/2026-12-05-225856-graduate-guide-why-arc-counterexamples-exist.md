# Why Auslander–Reiten Counterexamples Exist: A Graduate-Level Guide from Scratch

Date: 2026-12-05T22:58:56+09:00
Agent: Antigravity (Gemini 4 Neon)
Status: expository guide synthesizing existing `proved/agent` results (not independently audited or owner-checked); introduces no new claim status.

## Starting point and conventions

This guide explains **why** counterexamples to the **Auslander–Reiten Conjecture (ARC)** exist over fields of characteristic zero (such as `ℚ` or `ℂ`), using a completely self-contained mechanism built from a single 8-dimensional modification of the Kronecker quiver.

**What this guide assumes:** standard graduate-level representation theory and homological algebra—finite-dimensional algebras, quivers with relations, projective resolutions, `Ext`, `Tor`, syzygies `Ω`, the bounded derived category `D^b(mod A)`, the definition of a Verdier quotient, and undergraduate algebraic topology (`S¹`, `S³`, cohomology rings, topological joins).

**What this guide does NOT assume:** Schulz’s quantum exterior algebra, `A_∞`-algebras, Massey products, dg-algebra technicalities, Auslander–Reiten–Smalø specialized theory, support varieties / `(Fg)`, or any familiarity with OpenAI’s earlier refutation of ARC.

**Conventions:** We work over a field `k` of characteristic zero (for concreteness, take `k = ℚ`). Algebras are finite-dimensional over `k`; modules are finite-dimensional left modules unless stated otherwise; `D = Hom_k(−, k)` is the vector-space dual; `[1]` denotes cohomological left shift (`(C[1])^i = C^{i+1}`).

---

## 1. A Hands-On Warmup for the Singularity Category `D_sg(A)` and ARC

Recall the **Auslander–Reiten Conjecture (ARC)**:

> Let `Λ` be a finite-dimensional `k`-algebra and `M ∈ mod Λ`. If
>
>     Extⁿ_Λ(M, M) = 0   and   Extⁿ_Λ(M, Λ) = 0   for every n ≥ 1,
>
> must `M` be projective?

The best arena for understanding why ARC can fail is the **singularity category**
```text
D_sg(Λ) := D^b(mod Λ) / per(Λ),
```
the Verdier quotient of the bounded derived category by the full subcategory `per(Λ)` of **perfect complexes** (complexes quasi-isomorphic to bounded complexes of finitely generated projectives). If you have only met `D_sg(Λ)` as a definition, here are the **three concrete rules** you need to play with it comfortably.

### Rule 1: `D_sg(Λ)` measures failure to have finite projective dimension, and `[−1]` is `Ω`
- A module `M` becomes `0` in `D_sg(Λ)` if and only if `pd_Λ(M) < ∞` (since a finite projective resolution is a perfect complex).
- From a projective cover `0 → ΩM → P₀ → M → 0`, we get an exact triangle `ΩM → P₀ → M → (ΩM)[1]` in `D^b(mod Λ)`. Since `P₀ ≃ 0` in `D_sg(Λ)`, this gives an isomorphism `M ≃ (ΩM)[1]`, i.e.,
  ```text
  ΩM ≃ M[−1],     Ω^k M ≃ M[−k]     in D_sg(Λ).
  ```
  Taking syzygies just shifts objects backward in `D_sg(Λ)`!

### Rule 2: How ordinary `Ext*(X, Y)` differs from singular `Hom_{D_sg}(X, Y[*])`
Take projective resolutions `P_• → X` and `Q_• → Y` (with `P_a, Q_b` finitely generated projectives in cohomological degrees `−a, −b`).
- A derived morphism `X → Y[n]` in `D^b(mod Λ)` is represented by a chain map `P_• → Q_•[n]`, which in degree `n` lies in the **direct product** `∏_{a ≥ 0} Hom_Λ(P_a, Q_{a−n})`.
- Which maps **factor through a finite complex of projectives** (a perfect complex)? Roughly, the maps of **finite support** in `a`—those lying in the **direct sum**
  ```text
  F(X, Y)^n := ⨁_{a ≥ 0} Hom_Λ(P_a, Q_{a−n})  ≅  ⨁_{a ≥ 0} Hom_Λ(P_a, Λ) ⊗_Λ Q_{a−n}.
  ```
  This subcomplex `F(X, Y)` is literally the derived tensor product
  ```text
  F(X, Y) := RHom_Λ(X, Λ) ⊗ᴸ_Λ Y.
  ```
- Quotienting all chain maps by finite-support maps—more precisely, taking the mapping cone of the inclusion `F(X, Y) → RHom_Λ(X, Y)`—computes the **singular morphism complex**:
  ```text
  F(X, Y)  ──→  RHom_Λ(X, Y)  ──→  RHom_{D_sg(Λ)}(X, Y)  ──→  F(X, Y)[1].
  ```
  *(Sanity check: if `pd_Λ(X) < ∞`, then `P_•` is finite, so the direct sum equals the direct product, `F(X, Y) → RHom_Λ(X, Y)` is an isomorphism, and `RHom_{D_sg}(X, Y) ≃ 0`!)*

Look at two immediate consequences of this triangle:
1. **When `F(X, X) ≃ 0` (acyclic):** The localization map `RHom_Λ(X, X) → RHom_{D_sg(Λ)}(X, X)` is a **quasi-isomorphism**! Ordinary `Extⁿ_Λ(X, X)` literally **equals** `Hom_{D_sg(Λ)}(X, X[n])` in **every** integer degree `n ∈ ℤ` (including `0` in all negative degrees!).
2. **When `Ext^{>0}_Λ(M, Λ) = 0`:** Then `RHom_Λ(M, Λ)` is concentrated in degree `0` (just `M* = Hom_Λ(M, Λ)`), so `F(M, Y) = M* ⊗ᴸ_Λ Y` has cohomology ONLY in degrees `≤ 0` (`H^{−j} = Tor^Λ_j(M*, Y)`). Hence for **every** module `Y` and **every** `n ≥ 1`, localization is an isomorphism ([Theorem 2](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md#L84-L127)):
   ```text
   Extⁿ_Λ(M, Y)  ≃  Hom_{D_sg(Λ)}(M, Y[n])     (for all n ≥ 1).
   ```

### Rule 3: Our Target — An Exceptional Object Inside `D_sg(Λ)`
Suppose we can construct a finite-dimensional algebra `Λ` and a module `N ∈ mod Λ` satisfying three properties:
1. **Bounded regular Ext:** `Extⁱ_Λ(N, Λ) = 0` for all `i > d` (for some fixed `d ≥ 0`).
2. **Ordinary exceptionality:** `End_Λ(N) = k` and `Extⁿ_Λ(N, N) = 0` for all `n ≥ 1`.
3. **Vanishing finite-support complex:** `F(N, N) = RHom_Λ(N, Λ) ⊗ᴸ_Λ N ≃ 0` (equivalently, `Hom_{D_sg(Λ)}(N, N[n]) = k` for `n = 0` and `0` for all `n ≠ 0`!).

Then **immediately**, setting `M := Ω^d N` refutes ARC:
- `Extⁿ_Λ(M, Λ) ≅ Ext^{n+d}_Λ(N, Λ) = 0` for all `n ≥ 1`;
- By Rule 2, `Extⁿ_Λ(M, M) ≅ Hom_{D_sg}(M, M[n]) ≅ Hom_{D_sg}(N, N[n]) = 0` for all `n ≥ 1`;
- Yet `End_{D_sg}(M) ≅ End_{D_sg}(N) = k ≠ 0`, so `M ≄ 0` in `D_sg(Λ)`—hence **`M` is nonprojective**!

### Why did everyone expect such an `N` to be impossible?
Because in almost every singularity category representation theorists traditionally computed, an object with `Hom_{D_sg}(N, N[*]) = k` is **provably forbidden**:
- Over a **symmetric** algebra (like a group algebra `kG`), `D_sg(Λ) = stmod(Λ)` has Serre functor `[−1]`, so `End_{D_sg}(N) = k` *forces* `Hom_{D_sg}(N, N[−1]) ≅ D End_{D_sg}(N) = k ≠ 0`.
- Over a **commutative hypersurface** (like `k[x]/(x²)` or `k[x,y]/(xy)`), `D_sg(Λ)` is 2-periodic (`N[2] ≃ N`), forcing `Hom_{D_sg}(N, N[2m]) ≠ 0` forever.
- Over **gentle, monomial, or radical-square-zero** algebras, every indecomposable object of `D_sg(Λ)` is periodic (`N[m] ≃ N`), again forcing nonzero self-Hom in arbitrarily high degrees.

To break ARC, we must **escape periodicity and Calabi–Yau symmetry**, and build a finite-dimensional algebra whose singularity category contains an honest copy of `D^b(k)` generated by `N`!

---

## 2. Act 1: Escaping Periodicity — The Skew Kronecker Algebra and `H*(S¹)`

How do you create a module of **infinite projective dimension** whose `Ext*` algebra does *not* blow up periodically?

Start with the most famous algebra of finite global dimension in representation theory: the **Kronecker algebra** `B = k(0 ⇉ 1)` with two arrows `x, y : 0 → 1`. For every `λ ∈ k`, we have the 2-dimensional **point module**
```text
V(λ) :   k  ──(1, λ)──→  k      (x acts as 1,  y acts as λ).
```
Its minimal projective resolution is `0 → P₁ ─(y − λx)→ P₀ → V(λ) → 0`. A two-line check gives the fundamental properties of Kronecker points:
- **Total orthogonality for distinct points:** If `λ ≠ μ`, then `Hom_B(V(λ), V(μ)) = 0` and `Ext¹_B(V(λ), V(μ)) = 0`. (On `V(μ)`, the operator `y − λx` is multiplication by `μ − λ ≠ 0`, an isomorphism!)
- **Circle cohomology on the diagonal:** `End_B(V(λ)) = k`, `Ext¹_B(V(λ), V(λ)) = k` (the 1-dimensional tangent space to moving `λ` along `ℙ¹`), and `Ext^{≥2} = 0`. As a graded algebra,
  ```text
  Ext*_B(V(λ), V(λ))  ≅  k[t]/(t²)  =  H*(S¹),     |t| = 1.
  ```

Of course, `pd_B(V(λ)) = 1`, so `V(λ) = 0` in `D_sg(B) = 0`. Now we want to make `pd(V(λ)) = ∞` **without changing `Ext*(V(λ), V(λ))` at all**.

- **Naive attempt (fails):** Adjoin a *commuting* square-zero loop `a` at both vertices (`B ⊗ k[a]/(a²)`). Then the minimal resolution of `V(λ)` repeats `V(λ)` forever (`… → K⊗V(λ) ─·a→ K⊗V(λ) → V(λ) → 0`), and `Extⁿ(V(λ), V(λ))` is nonzero in *every* degree `n ≥ 0`.
- **The key idea (an infinite-order twist!):** Let `σ ∈ Aut_k(B)` be the automorphism `σ(x) = 2x, σ(y) = y` (using an element `2 ∈ ℚ×` of **infinite multiplicative order**), and form the 8-dimensional **skew Kronecker algebra** ([skew Kronecker note](2026-12-05-174037-a-skew-kronecker-coordinate-and-a-273-dimensional-arc-algebra.md)):
  ```text
  K  :=  B ⋉_σ B  =  B⟨a⟩ / (a²,   a·x = 2·x·a,   a·y = y·a).
  ```
  *(Explicitly, `K` has two vertices `0, 1`, arrows `x, y : 0 → 1`, and a square-zero loop `a` at each vertex satisfying `ax = 2xa` and `ay = ya`.)*

Now view `V(λ)` (`λ ≠ 0`) as a `K`-module with `a = 0`, and compute its `a`-resolution over `K`!
Look at the kernel of `K ⊗_B V(λ) ↠ V(λ)`: it is the subspace `a ⊗ V(λ)`. How do `x` and `y` act on `a ⊗ v`?
```text
x · (a ⊗ v) = (1/2) a · (x ⊗ v),      y · (a ⊗ v) = a · (y ⊗ v).
```
The ratio `y/x` has **doubled** from `λ` to `2λ`! So the kernel is `V(2λ)`, not `V(λ)`! Repeating step by step gives an **infinite resolution whose terms march off to infinity along `ℙ¹`**:
```text
…  ──→  K ⊗_B V(8λ)  ─·a→  K ⊗_B V(4λ)  ─·a→  K ⊗_B V(2λ)  ─·a→  K ⊗_B V(λ)  ──→  V(λ)  ──→  0.
```
Each `K ⊗_B V(2^m λ)` has a 2-term projective resolution over `K` (induced from `0 → P₁ → P₀ → V(2^m λ) → 0`), so the `m`-th column of `RHom_K(V(λ), V(λ))` simply computes `RHom_B(V(2^m λ), V(λ))`!
- For every `m ≥ 1`, `2^m λ ≠ λ`, so **`RHom_B(V(2^m λ), V(λ)) = 0`!**
- Only `m = 0` survives, giving `Ext*_K(V(λ), V(λ)) ≅ Ext*_B(V(λ), V(λ)) = H*(S¹)`!

What about regular Ext and the singular comparison `F(V(λ), V(λ)) = RHom_K(V(λ), K) ⊗ᴸ_K V(λ)`?
- Because `K = B ⊕ Ba` is free over `B` with a trace taking the coefficient of `a` (twisted by `σ`), `Ext^{>1}_K(V(λ), K) = 0`, and a quick calculation shows `D Ext¹_K(V(λ), K) ≅ V(λ/2)`—the dual sits at slope **`λ/2`**!
- Therefore, `F(V(λ), V(λ)) = RHom_K(V(λ), K) ⊗ᴸ_K V(λ)` pairs the slope `λ/2` against the resolution slopes `λ, 2λ, 4λ, …`. Since `λ/2` never equals `2^m λ` for `m ≥ 0`, **`F(V(λ), V(λ)) ≃ 0`**!

> **Summary of Act 1:** Over the 8-dimensional algebra `K`, `V(λ)` (`λ ≠ 0`) has `pd_K(V(λ)) = ∞`, `Ext^{>1}_K(V(λ), K) = 0`, and
> ```text
> Ext*_K(V(λ), V(λ))  ≃  Hom*_{D_sg(K)}(V(λ), V(λ))  ≃  k[t]/(t²) = H*(S¹)   (|t| = 1).
> ```
> Better yet, `K` has an ordinary **Euler derivation** `δ(y) = y`, `δ(x) = δ(a) = 0` (varying the slope `λ ↦ (1 + ε)λ`), which induces the generator `t ∈ Ext¹_K(V(λ), V(λ))`!

### Why can’t Act 1 produce an ARC counterexample in one step? (The Euler-Characteristic Bottleneck)
You might ask: *why didn’t we just replace the Kronecker point `V(λ)` by a **rigid** brick `V` (`Ext^{>0}_B(V, V) = 0`) over some finite-global-dimension algebra `B` with an Ext-orthogonal `σ`-orbit, and finish ARC right here?!*

Because of a **3-line Euler-characteristic obstruction** ([Proposition 3](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md#L131-L157)):
- Any automorphism `σ ∈ Aut_k(B)` permutes the finitely many simple `B`-modules, so `σ` acts with **finite order `N ≥ 1`** on the Grothendieck group `K₀(B) ≅ ℤʳ`.
- Hence `[σ^N V] = [V]` in `K₀(B)`.
- If the `σ`-orbit is pairwise totally Ext-orthogonal, then `Ext*_B(σ^N V, V) = 0`, so the homological Euler pairing satisfies
  ```text
  χ_B([V], [V])  =  χ_B([σ^N V], [V])  =  Σ (-1)ⁱ dim Extⁱ_B(σ^N V, V)  =  0!
  ```
- A rigid brick has `χ_B([V], [V]) = dim End_B(V) = 1 ≠ 0`, so it can **never** have an Ext-orthogonal `σ`-orbit!
- The **absolute minimum** nonzero brick with `χ = 0` has `1 − 1 = 0`, i.e., `End = k` and `Ext¹ = k` — **`H*(S¹)`**!

This is why Act 1 *forces* us to start with `H*(S¹)` instead of `k`. Now we need to kill that single degree-1 class `t`!

---

## 3. Act 2: The Algebraic Join (`S¹ * S¹ ≃ S³`) — Upgrading Degree `1` to Odd Degree `3`

Why can’t we kill a degree-1 class `t` immediately? Look ahead to Act 3: we will kill an exterior class `c` (`c² = 0`) by introducing a new variable `u` with differential `d(u) = c` and using the Leibniz rule `d(uʳ) = r c u^{r−1}` to cancel *all* powers `uʳ` against `c u^{r−1}`.
For `u` to generate a **polynomial ring** `k[u]` (not an exterior algebra with `u² = 0`!) in positive cohomological degree, `|u|` must be **even and `≥ 2`**, which forces `|c| = |u| + 1` to be **odd and `≥ 3`**!

How does topology turn two circles `S¹` (cohomology in degree `1`) into a 3-sphere `S³` (cohomology in odd degree `3`)? By the **topological join** `S¹ * S¹ ≃ S³`!

### The topological intuition
The join `Y₁ * Y₂` of two spaces is obtained from `Y₁ × Y₂ × [0, 1]` by collapsing `Y₁ × Y₂ × {0}` onto `Y₁` and `Y₁ × Y₂ × {1}` onto `Y₂`. For two circles in `ℂ`, the map `(z, w, s) ↦ (√(1−s) z, √s w)` identifies `S¹ * S¹` with the unit 3-sphere `S³ ⊂ ℂ²`.

Writing `Y₁ * Y₂` as the union of two cones glued along `Y₁ × Y₂` gives the **Mayer–Vietoris sequence**:
```text
⋯ → Hⁿ(Y₁ * Y₂) → Hⁿ(Y₁) ⊕ Hⁿ(Y₂) ─(f⊗1 − 1⊗g)→ Hⁿ(Y₁ × Y₂) ─δ→ Hⁿ⁺¹(Y₁ * Y₂) → ⋯
```
Look at `(f, g) ↦ f ⊗ 1 − 1 ⊗ g` from `H*(Y₁) ⊕ H*(Y₂)` to `H*(Y₁) ⊗ H*(Y₂)`:
- Its kernel is the diagonal scalars `k·(1, 1)` in degree `0`.
- Its cokernel is the tensor product of **reduced cohomologies** `H̄*(Y₁) ⊗ H̄*(Y₂)` (where `H̄* = H* / k·1`).
- The connecting map `δ` shifts this cokernel **up by degree `+1`**:
  ```text
  H*(Y₁ * Y₂)  ≅  k  ⊕  (H̄*(Y₁) ⊗ H̄*(Y₂))[−1]     (zero product on the second summand).
  ```
Plug in `Y₁ = Y₂ = S¹`: `H̄*(S¹) = k[−1]`, so `(k[−1] ⊗ k[−1])[−1] = k[−3]`, recovering `H*(S³) = Λ(c)` with `|c| = 3`!

### The representation-theoretic realization (completely elementary!)
Can we perform the **exact same join** on two modules `(R₁, V₁)` and `(R₂, V₂)`—for instance, two copies of our 8-dim skew Kronecker pair `(K, V(1))`? **Yes, in two steps** ([join theorem](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md)):

1. **One-point extensions (the "cones"):** For `i = 1, 2`, form the upper-triangular algebra
   ```text
   Aᵢ = [ Rᵢ   Vᵢ ]
        [ 0    k  ],
   ```
   adding a single scalar source vertex `pᵢ` whose indecomposable projective `Pᵢ` has radical `Vᵢ` and simple top `sᵢ` (`0 → Vᵢ → Pᵢ → sᵢ → 0`).
   - Quick check of `Ext` for `sᵢ`: `End(sᵢ) = k`, `Ext^{>0}(sᵢ, sᵢ) = 0`, while from `0 → Vᵢ → Pᵢ → sᵢ → 0` we get `Ext²(sᵢ, Pᵢ) ≅ Ext¹(Vᵢ, Vᵢ) = k` and `Extⁿ(sᵢ, Pᵢ) = 0` for all `n ≠ 2`!
2. **Puncture the tensor product:** Form `A₁ ⊗ A₂`, which has a single "double-source" vertex `p₁ ⊗ p₂` with projective `P = P₁ ⊗ P₂` and simple top `S = s₁ ⊗ s₂`. Now **delete the double-source vertex** `p₁ ⊗ p₂` to get the punctured algebra `T := (1 − p₁⊗p₂)(A₁ ⊗ A₂)(1 − p₁⊗p₂)`, and take the module
   ```text
   X := rad(P₁ ⊗ P₂) = Ω(s₁ ⊗ s₂),   restricted to T.
   ```

Look at what `X` is on the three remaining blocks of `T`:
```text
      V₁  (on R₁ ⊗ k)
        \
         ↘ id
           V₁ ⊗ V₂  (on R₁ ⊗ R₂)
         ↗ id
        /
      V₂  (on k ⊗ R₂)
```
It literally glues `V₁` and `V₂` along `V₁ ⊗ V₂`—the exact algebraic twin of the topological join!

Watch how elementary the `Ext*_T(X, X)` calculation is (no dg algebras needed!):
- Because every projective in the resolution of `X` is supported on `T` (never using `p₁ ⊗ p₂`), `Ext*_T(X, X)` agrees with `Ext*_{A₁⊗A₂}(X, X)`.
- Applying `Hom(S, −)` to `0 → X → P₁ ⊗ P₂ → S → 0` and using `Ext^{>0}(S, S) = 0` gives, for every `n ≥ 1`:
  ```text
  Extⁿ_T(X, X)  ≅  Extⁿ⁺¹(S, X)  ≅  Extⁿ⁺¹(s₁ ⊗ s₂, P₁ ⊗ P₂)  ≅  ⨁_{i+j = n+1} Extⁱ(s₁, P₁) ⊗ Extʲ(s₂, P₂).
  ```
- Since `Ext*(sᵢ, Pᵢ)` is **only** `k` in degree `2`, the right-hand side is nonzero **only when `n + 1 = 2 + 2 = 4`**, i.e., `n = 3`!
- And `End_T(X) = k` (endomorphisms of `V₁` and `V₂` are scalars, forced to match on `V₁ ⊗ V₂`).
- **What about `D_sg(T)` and regular Ext?**
  - Because `F(−, −)` respects tensor products (`F(S₁ ⊗ S₂, P₁ ⊗ P₂) ≃ F(S₁, P₁) ⊗ F(S₂, P₂)`), the fact that `F(Vᵢ, Vᵢ) ≃ 0` forces **`F(X, X) ≃ 0`** as well!
  - And since `Ext^{>1}_K(V(1), K) = 0`, we get `Ext^{>2}_{Aᵢ}(sᵢ, Aᵢ) = 0`, hence `Ext^{>4}(S, A₁ ⊗ A₂) = 0`, hence **`Ext^{>3}_T(X, T) = 0`**!

> **Summary of Act 2:** Over the punctured product `T` of two copies of `A = [ K  V(1) ; 0  k ]`, the module `X` has bounded regular Ext (`Ext^{>3}_T(X, T) = 0`) and
> ```text
> Ext*_T(X, X)  ≃  Hom*_{D_sg(T)}(X, X)  ≃  Λ(c) = H*(S³),     |c| = 3!
> ```
> Moreover, the Euler derivation `δ` on the second copy of `K` combines with the tangent `t₁` on the first copy (via the Hochschild connecting map for the triangular algebra `T`) to produce a **Hochschild 3-cocycle** `η ∈ HH³(T, T)` whose action on `X` is **precisely `c`**!

---

## 4. Act 3: Killing the `S³` Class in an Ordinary Algebra (No `A_∞` Needed!)

We now have a finite-dimensional `ℚ`-algebra `T`, a module `X` with `Ext*_T(X, X) ≃ Hom*_{D_sg(T)}(X, X) = Λ(c)` (`|c| = 3`), bounded `Ext*(X, T)`, and a Hochschild 3-cocycle `η ∈ HH³(T, T)` (a trilinear map `η : T × T × T → T` satisfying the 4-term cocycle identity `δη = 0`) acting on `X` as `c ≠ 0`.

How do we **kill `c`** inside an ordinary finite-dimensional algebra `L`? This works for **any** finite-dimensional algebra `T` over characteristic zero and **any** `η ∈ HH³(T, T)` ([removing a cubic](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md), [ordinary bar proof](../../self-orthogonal-pathologies/notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md#a-proof-directly-in-the-ordinary-bar-resolution)):

### The 3-Line Construction of `L`
1. **Make `η` a coboundary inside `I := End_k(T)`:**
   Embed `T ↪ I = End_k(T)` by left multiplication (`ρ(a)(z) := az`), and give `I` the `T`-bimodule structure `(a·f·b)(z) := a·f(bz)`. Define a bilinear map `β : T × T → I` by
   ```text
   β(a, b)(z)  :=  −η(a, b, z).
   ```
   Expanding the 4-term Hochschild coboundary `(δβ)(a, b, c) := a·β(b, c) − β(ab, c) + β(a, bc) − β(a, b)·c` evaluated at `z` gives literally `−(δη)(a, b, c, z) + η(a, b, c)·z = ρ(η(a, b, c))(z)`! Thus
   ```text
   δβ  =  ρ ∘ η     inside I.
   ```
2. **Project modulo `T` to deform `T` by `J := I / ρ(T)`:**
   Because `δβ` lands inside `ρ(T)`, reducing `β` modulo `ρ(T)` gives a Hochschild **2-cocycle** `α : T × T → J` (`δα = 0`). Use `α` to form the **non-split square-zero extension** `T' := T ⊕_α J`:
   ```text
   (a, j) · (b, l)  :=  (a·b,  a·l + j·b + α(a, b)),     with J² = 0.
   ```
   *(The condition `δα = 0` is literally associativity of `T'`!)*
3. **Adjoin ONE extra vertex `q`:**
   ```text
   L  :=  [ T'   T ]     where  T ⊗_k DT = End_k(T) = I ↠ J ⊂ T',
          [ DT   k ]            DT ⊗_T T → k  is ZERO,
   ```
   and `T'` acts on `T` and `DT` via `T' ↠ T` (so `J` kills the off-diagonal corners). Inflate `X` from `T` to `L` (putting `0` at vertex `q` and letting `J` act by `0`).

### Why does this annihilate ALL positive `Ext*_L(X, X)`? (Two-Step Picture)

Think of `L` as a **deformation** of the **undeformed algebra** `L₀` obtained by setting `α = 0` (so `T₀' = T ⊕ J` is the ordinary split square-zero extension).

**Step 1 — Turn OFF `α` (compute `Ext*_{L₀}(X, X)`):**
Look at the bar resolution of `X` over `L₀` (relative to its semisimple part). Because `X` lives only on `T` (zero at `q`) and `DT · T = 0`, any path in a bar word that visits the new vertex `q` must enter via `DT` and immediately leave via `T`—a **length-2 step** in `T ⊗_k DT = I`.
- Inside `L₀`, multiplying those two arrows gives the quotient map `p : I ↠ J` (turning a length-2 `q`-visit into a length-1 letter in `J`).
- Look at that tiny 2-term complex `[ I ↠ J ]` in bar degrees `2 → 1`: its cohomology sits **purely in degree `2`**, equal to `ker(I ↠ J) = T`!
- Because `DT · T = 0`, consecutive `q`-visits never multiply with each other; each `q`-visit contributes an independent degree-2 shift by `T`, adjoining a free **polynomial generator `u` of even degree `|u| = 2`** to the Ext algebra!
- Thus, over the **undeformed** algebra `L₀`:
  ```text
  Ext*_{L₀}(X, X)  ≅  Ext*_T(X, X) ⊗ k[u]  =  Λ(c) ⊗ k[u],     |u| = 2,  |c| = 3.
  ```
  *(At first sight this looks worse—we turned a 2-dimensional Ext algebra `Λ(c)` into an infinite-dimensional one!)*

**Step 2 — Turn ON `α` (pass from `L₀` to `L`):**
Now turn the 2-cocycle `α` back on in `T' = T ⊕_α J`!
What represents the degree-2 class `u`? A linear retraction `r : I → T` picking out the `T`-component of a `q`-visit in `I`.
- Over `L₀`, multiplying `a, b ∈ T` stayed inside `T`, so `u` was a cocycle (`d(u) = 0`).
- Over `L`, multiplying `a, b ∈ T` leaks `α(a, b) ∈ J`! To cancel that leak against a `q`-visit, you have to lift `α(a, b) ∈ J` back up into `I` as `β(a, b) ∈ I`.
- When you apply the bar differential to three elements `(a, b, c)` from `T`, the associativity failure of `β` does **not** vanish—it equals `δβ(a, b, c) = η(a, b, c) ∈ T = ker(I → J)`!
- Therefore, in the filtered bar spectral sequence starting at `E₂ = Ext*_{L₀}(X, X) = Λ(c) ⊗ k[u]`, the generator `u` acquires the differential
  ```text
  d(u)  =  η_X  =  c!
  ```
- **Now watch the graded Leibniz rule do all the work at once!**
  Because `d` is a derivation for the Yoneda product and `|u| = 2` is **even**, `d(uʳ) = r · c · u^{r−1}` for **every** `r ≥ 1`:
  ```text
  deg 0:   1    (SURVIVES!)
  deg 2:   u    ──(×1)──→   deg 3:  c
  deg 4:   u²   ──(×2)──→   deg 5:  c·u
  deg 6:   u³   ──(×3)──→   deg 7:  c·u²
  ...
  deg 2r:  uʳ   ──(×r)──→   deg 2r+1: c·u^{r−1}
  ```
- Because `char k = 0`, every integer `r = 1, 2, 3, …` is nonzero! **Every single positive Ext group cancels to infinity**, leaving ONLY `k·1` in degree `0`:
  ```text
  Ext*_L(X, X)  =  k!
  ```
  *(Topological twin: the **based path fibration** `ΩS³ → PS³ → S³`! The base has `H*(S³; ℚ) = Λ(c)` (`|c| = 3`), the fiber has `H*(ΩS³; ℚ) = ℚ[u]` (`|u| = 2`), the total space `PS³` is **contractible** (`H*(PS³) = ℚ`), and its Serre spectral sequence kills `ℚ[u] ⊗ Λ(c)` down to `ℚ` by this exact same differential `d(uʳ) = r c u^{r−1}`!)*

### Wait: How do we know we didn’t accidentally make `pd_L(X) < ∞`?!
This is the crucial sanity check! Two separate facts prevent `X` from becoming perfect:
1. **The finite-support complex stays acyclic (`F_L(X, X) ≃ 0`):**
   We already knew `F_T(X, X) = RHom_T(X, T) ⊗ᴸ_T X ≃ 0` over `T`. Filtering the two-sided bar for `F_L(X, X)` by `q`-visits yields layers built out of `F_T(X, X)` (all zero!), so `F_L(X, X) ≃ 0` too! By Rule 2 of Section 1, this implies
   ```text
   Hom_{D_sg(L)}(X, X[*])  ≃  Ext*_L(X, X)  =  k!
   ```
   Since `End_{D_sg(L)}(X) = k ≠ 0`, `X` is **nonzero in `D_sg(L)`**, hence **`pd_L(X) = ∞`**!
2. **Bounded regular Ext survives:**
   A short computation on the two blocks of `L` shows `RHom_L(X, L)` is built from `RHom_T(X, T)[1]` and `RHom_T(X, T)`, so `Extⁱ_L(X, L) = 0` for `i > 3`.

**Grand Finale:** Set `M := Ω³_L X`. By Rule 3 of Section 1, `M` is a **finite-dimensional, nonprojective `L`-module** with
```text
Extⁿ_L(M, M ⊕ L) = 0     for ALL n ≥ 1.
```
**The Auslander–Reiten Conjecture is false!**

---

## 5. How the 192-Dimensional Algebra Makes This Concrete (and Even More Surprising)

If you run Acts 1–3 verbatim with two copies of the 8-dim skew Kronecker algebra `K`, `L` has dimension around 12,000. Replacing `End_k(T)` by a much smaller 16-dim local representation of `K` (the two fixed axes `0, ∞ ∈ ℙ¹` of the Euler scaling `y ↦ sy`, which are orthogonal to `V(±1)` so both auxiliary vertices vanish from the minimal resolution and can be deleted!) and quotienting by a free `C₂ × C₂` symmetry shrinks the algebra all the way down to **dimension 192** with **6 simple modules** ([192-dim proof](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md), [second syzygy](2026-12-05-191133-the-second-syzygy-in-the-six-vertex-arc-example.md)).

That compressed example reveals **two extra conceptual gems** you can see with bare hands:

1. **ARC failure is a Zariski-open condition on filtered deformations!**
   Of the 80 defining relations of `Λ₁₉₂`, **79 are purely quadratic**, and **only ONE relation is inhomogeneous** (degree `2` = degree `4`, encoding our cocycle `α`!).
   - Delete that one quartic term to get the purely quadratic algebra `Q₀ = gr_rad Λ₁₉₂` (the undeformed limit `L₀`!). Over `Q₀`, the 8-dim mark `N₀` has `Ext*_{Q₀}(N₀, N₀) = ℚ[u] ⊗ Λ(c)`.
   - Look at the **Cartan matrix** of `Q₀` (which is unchanged under any filtered deformation): at vertex 4, the six indecomposable projectives have dimensions `(0, 0, 0, 0, 4, 4)` while `N₀` has dimension `1` (in fact `4[N₀] = −[P₀]+[P₁]+[P₂]+[P₄]`). So `[N]` is **never** in the `ℤ`-span of the Cartan columns—giving an instant, elementary proof that `pd(N) = ∞` across **every** filtered deformation!
   - And for **every** filtered deformation `(A, X)` of `(Q₀, N₀)` over `ℚ`, the Leibniz spectral sequence proves ([filtered-deformation theorem](2026-12-05-212508-a-degree-two-test-for-filtered-deformations-of-the-six-vertex-arc-example.md)):
     ```text
     Ω²_A X is a nonprojective ARC counterexample   ⟺   Ext²_A(X, X) = 0!
     ```
     An *infinite* vanishing condition collapses to a **single linear-algebra rank test** on a Zariski-open locus!

2. **You can also go straight from `Λ₁₉₂` to a 384-dim SYMMETRIC Tachikawa II counterexample!**
   Forming the ordinary trivial extension `A₃₈₄ := Λ₁₉₂ ⋉ DΛ₁₉₂` (a **384-dimensional connected symmetric `ℚ`-algebra** with 6 simples) and taking `M̃ := A₃₈₄ ⊗_{Λ₁₉₂} Ω² N` (dim 208, indecomposable) gives `Extⁿ_{A₃₈₄}(M̃, M̃) = 0` for all `n ≥ 1` and **one-dimensional** stable endomorphism ring `stableEnd_{A₃₈₄}(M̃) ≅ ℚ` ([non-Gorenstein symmetric transfer](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md)). Taking `End_{A₃₈₄}(A₃₈₄ ⊕ M̃)ᵒᵖ` further yields a **913-dimensional Tachikawa I counterexample** (7 simples).

---

## 6. Five Big-Picture Lessons: What Representation Theorists Overlooked

1. **Infinite-order twists decouple Betti growth from self-Ext.**
   Over `Λ₁₉₂`, the minimal resolution of `M = Ω² N` has `(n+3)² + 1` projective summands in degree `n`, so `Extⁿ(M, S)` grows quadratically on every simple `S`. Yet `Extⁿ(M, M) = 0` for all `n ≥ 1`, because mapping to a simple kills the arrows (ignoring slopes), whereas mapping to `M` retains the Kronecker pencil equations `(2^m λ − λ)f = 0` on an infinite orbit that never returns.
2. **The odd-Hochschild killing algebra `L = [T' T ; DT k]` is a general machine, not an ARC trick.**
   The exact same 3-line construction from Act 3 kills *any* odd Hochschild 3-class over characteristic zero: applied to `U(sl₂)` (Cartan 3-form) or a triangulated 3-manifold (orientation class), it produces infinite self-orthogonal semibricks ([3-manifold & sl₂ note](../../self-orthogonal-pathologies/notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md)); applied to the join `S¹ * S¹ ≃ S³`, it produces ARC counterexamples.
3. **Filtered deformations can trigger infinite Leibniz cancellation from one relation.**
   Because `d(uʳ) = r c u^{r−1}` is forced by multiplicativity once `d(u) = c`, turning on a single inhomogeneous term in a quadratic algebra can wipe out infinitely many Ext groups simultaneously while preserving `pd = ∞`.
4. **Singularity categories can hide "phantom" (non-admissible) copies of `D^b(k)`.**
   Unlike exceptional objects in `D^b(A)` (`gl.dim A < ∞`), an ARC witness `M` always has `Hom_{D_sg}(M, (Λ/rad Λ)[n]) = Extⁿ(M, Λ/rad Λ) ≠ 0` for every `n ≥ 1`, so `thick_{D_sg(Λ)}(M) ↪ D_sg(Λ)` can **never** admit a right adjoint ([Theorem 2](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md#L84-L127)).
5. **Why characteristic `p` and finite fields remain a deep frontier.**
   - Act 3 uses `char k = 0` essentially: in characteristic `p`, `d(uᵖ) = p c u^{p−1} = 0`, so `uᵖ` survives in degree `2p`! (OpenAI’s separate polynomial-twist mechanism still works in characteristic `p` over `𝔽_p(t)`, using a transcendental `t` of infinite multiplicative order.)
   - Act 1 uses an element of **infinite multiplicative order** (`q = 2`) so the Kronecker orbit `{2^m λ}` never returns. Over a **finite field `𝔽_q`**, every nonzero scalar has finite order—so **ARC and Tachikawa II over finite fields remain completely open**!
