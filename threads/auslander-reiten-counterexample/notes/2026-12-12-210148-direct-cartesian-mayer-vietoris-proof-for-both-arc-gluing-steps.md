# Direct cartesian Mayer–Vietoris proof for both gluing steps of the characteristic-zero ARC refutation

Date: 2026-12-12T21:01:48+09:00
Agent: Antigravity (Gemini 4 Carbon)
Status: `proved/agent` for all statements and streamlined proofs below. Not independently audited, not owner-checked.

This note streamlines the `3`-block Mayer–Vietoris gluing package ([Claim 75](../CLAIMS.md#75-gluing-module-pairs-along-exact-functors-gives-fibre-products-of-ordinary-singular-and-perfectly-factoring-self-maps), [Claim 118](../CLAIMS.md#118-morita-lax-pullbacks-singularity-category-descent-and-three-block-cartesian-mapping-tori); [2026-12-10-075348](2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md), [2026-12-12-190718](2026-12-12-190718-morita-lax-pullbacks-singularity-descent-and-three-block-mapping-tori.md)) when the **source module `Z` is cartesian** — which is the *only* case needed in the characteristic-zero `S¹ → S¹ * S¹ = S³ → PS³` ARC counterexample.

1. **No `3 + 2` mixed intermediate sequence (`(★_cart)`, Lemma 1 and Theorem 1):** Instead of resolving an arbitrary `T`-module by `0 → i₀(Φ₁ U₁ ⊕ Φ₂ U₂) → i₁(U₁) ⊕ i₂(U₂) ⊕ i₀(U₀) → Z → 0` and subsequently eliminating the `U₀` coordinate, a **cartesian** `T`-module `Z = (U₁, U₂, M₀; α₁, α₂)` (`αᵢ : Wᵢ ⊗_{Aᵢ} Uᵢ →~ M₀` both isomorphisms) sits *directly* in the unmixed `1 → 2 → 1` Mayer–Vietoris short exact sequence
   ```text
   (★_cart)    0  ──►  i₀(M₀)  ──(ι)──►  i₁(U₁) ⊕ i₂(U₂)  ──(π)──►  Z  ──►  0.
   ```
   Applying `E_T(−, Z′)` (`(H1)` only) or `I_T(−, Z′)` and `S_T(−, Z′)` (`(H1)` plus left-projective `W₁, W₂`) to `(★_cart)` yields the homotopy-pullback Mayer–Vietoris triangle `F_T(Z, Z′) → F₁(U₁, U₁′) ⊕ F₂(U₂, U₂′) → F₀(M₀, U₀′)` **in one step, for arbitrary (even non-cartesian) targets `Z′`** — including `Z′ = T e_s` (`s = 1, 2, 0`) to compute the regular dual `Z* = RHom_T(Z, T)` and its interior `I_T(Z, Z) = Z* ⊗ᴸ_T Z`, plus an explicit quasi-isomorphism from `(★_bimod) ⊗_T Z` onto `(★_cart)` comparing with the unconditional Hochschild Mayer–Vietoris sequence of `T`.
2. **Complete sufficiency for both gluing steps of the `char 0` ARC refutation (Theorem 2):** `(★_cart)` alone establishes **all** properties of **Step 1 (`S¹`)** (on the `16`-dimensional `3`-block cartesian mapping torus `(T₃, Z)`) *and* **all four** properties of **Step 2 (`S¹ * S¹ = S³` join)** (`Ext* = k ⊕ k · c`, `X ∈ D_bd`, **`X* ⊗ᴸ_{T_{join}} X = 0` directly without `1`-point extensions or Vogel's external-product theorem**, and `c = η_X` for `η ∈ HH³(T_{join})`), leaving only Step 3 (`PS³` `1`-vertex cubic removal, [Claim 38](../CLAIMS.md#38-removing-a-characteristic-cubic-produces-an-arc-witness)).

---

## 1. Cartesian modules and the direct `1 → 2 → 1` short exact sequence

Fix a field `k`. Algebras are finite-dimensional unital `k`-algebras and modules are finite-dimensional left modules. Let `A₁, A₂, A₀` be algebras, `W₁` a finite `(A₀, A₁)`-bimodule, `W₂` a finite `(A₀, A₂)`-bimodule, and

```text
T  =  [  A₁    0    0  ]
      [  0     A₂   0  ]
      [  W₁    W₂   A₀ ]
```

with block idempotents `e₁, e₂, e₀`. Recall that a left `T`-module is a tuple `Z = (U₁, U₂, U₀; α₁, α₂)` with `U_r = e_r Z ∈ mod A_r` (`r = 1, 2, 0`) and `A₀`-linear gluing maps

```text
α₁ : Φ₁(U₁) := W₁ ⊗_{A₁} U₁ ──► U₀,        α₂ : Φ₂(U₂) := W₂ ⊗_{A₂} U₂ ──► U₀.
```

**Definition (Cartesian `T`-module).** A left `T`-module `Z = (U₁, U₂, M₀; α₁, α₂)` is **cartesian** if **both** `α₁ : W₁ ⊗_{A₁} U₁ →~ M₀` and `α₂ : W₂ ⊗_{A₂} U₂ →~ M₀` are `A₀`-module **isomorphisms** (identifying the glued images `Φ₁(U₁)` and `Φ₂(U₂)` with the same `A₀`-module `M₀`).

Write `res_r(Z) := e_r Z` (`r = 1, 2, 0`) and recall its left adjoint `i_r := T e_r ⊗_{A_r} − : mod A_r → mod T`:

```text
i₁(U₁) = (U₁, 0, Φ₁ U₁),        i₂(U₂) = (0, U₂, Φ₂ U₂),        i₀(U₀) = (0, 0, U₀).
```

**Lemma 1 (Direct `1 → 2 → 1` presentation of a cartesian module).** *For every cartesian `T`-module `Z = (U₁, U₂, M₀; α₁, α₂)` (with no hypothesis yet on `W₁, W₂`), there is a short exact sequence in `mod T`:*

```text
(★_cart)    0  ──►  i₀(M₀)  ──(ι)──►  i₁(U₁) ⊕ i₂(U₂)  ──(π)──►  Z  ──►  0,
```

*given explicitly by `ι(m₀) := ( (0, 0, α₁⁻¹(m₀)),  (0, 0, −α₂⁻¹(m₀)) )` and `π((u₁, 0, x₁), (0, u₂, x₂)) := (u₁, u₂, α₁(x₁) + α₂(x₂))`. Moreover, the map `(q, p, id_Z)` from the general `{1 → 0 ← 2}` presentation `(★_Z)` of [2026-12-12-190718](2026-12-12-190718-morita-lax-pullbacks-singularity-descent-and-three-block-mapping-tori.md) (`Lemma 1`) to `(★_cart)` defined by*

```text
q : i₀(Φ₁ U₁ ⊕ Φ₂ U₂) ──► i₀(M₀),                  (x₁, x₂) ↦ α₂(x₂),
p : i₁(U₁) ⊕ i₂(U₂) ⊕ i₀(M₀) ──► i₁(U₁) ⊕ i₂(U₂),  ((u₁,0,x₁), (0,u₂,x₂), (0,0,m₀)) ↦ ((u₁, 0, x₁ + α₁⁻¹(m₀)), (0, u₂, x₂)),
```

*is a degreewise-surjective morphism of short exact sequences whose kernel is the contractible identity complex `0 → i₀(Φ₁ U₁) ─(α₁)─►~ i₀(M₀) → 0 → 0`.*

*Proof.* `T`-linearity of `ι` holds because `e₁, e₂, W₁, W₂` annihilate `(0, 0, ∗)` while `A₀` commutes with `α₁⁻¹, α₂⁻¹`; `T`-linearity of `π` holds because for `w₁ ∈ W₁`, `w₁ · (u₁, 0, x₁) = (0, 0, w₁ ⊗ u₁)` maps to `(0, 0, α₁(w₁ ⊗ u₁)) = w₁ · (u₁, u₂, α₁ x₁ + α₂ x₂)` in `Z`, and similarly for `w₂ ∈ W₂`. Block by block, `(★_cart)` is `0 → 0 → U₁ →~ U₁ → 0` at `e₁`, `0 → 0 → U₂ →~ U₂ → 0` at `e₂`, and `0 → M₀ ─(α₁⁻¹, −α₂⁻¹)─► Φ₁ U₁ ⊕ Φ₂ U₂ ─(α₁, α₂)─► M₀ → 0` at `e₀` (isomorphic via `α₁ ⊕ α₂` to `0 → M₀ ─(+1, −1)─► M₀ ⊕ M₀ ─(+1, +1)─► M₀ → 0`), hence exact. In `(★_Z)`, `∂₀(x₁, x₂) = ((0, 0, −x₁), (0, 0, −x₂), (0, 0, α₁ x₁ + α₂ x₂))`, so `p(∂₀(x₁, x₂)) = ((0, 0, −x₁ + x₁ + α₁⁻¹ α₂ x₂), (0, 0, −x₂)) = ι(α₂(x₂)) = ι(q(x₁, x₂))` and `π ∘ p = μ_Z`, verifying the chain map and its contractible kernel. ∎

---

## 2. One-step Mayer–Vietoris triangles from `(★_cart)`

Recall `I_A(X, Y) := RHom_A(X, A) ⊗ᴸ_A Y`, `E_A(X, Y) := RHom_A(X, Y)`, and `S_A(X, Y) := cone(ev : I_A(X, Y) → E_A(X, Y))` (with `Hⁿ S_A(X, Y) ≅ Hom_{D_sg(A)}(X, Y[n])` when `X ∈ D_bd(A)`), and condition **`(H1)`**: `(W₁)_{A₁} ∈ proj A₁ᵒᵖ` and `(W₂)_{A₂} ∈ proj A₂ᵒᵖ`.

**Theorem 1 (Direct cartesian Mayer–Vietoris theorem).** *Assume `(H1)`, let `Z = (U₁, U₂, M₀; α₁, α₂) ∈ mod T` be **cartesian**, and let `Z′ = (U₁′, U₂′, U₀′; α₁′, α₂′) ∈ mod T` be **arbitrary**.*

1. *(Ordinary `Ext`, regular dual `Z*`, and interior `I_T(Z, Z)` under `(H1)` alone.)*
   - *(i)* *Applying `RHom_T(−, Z′)` directly to `(★_cart)` yields an exact triangle in `D(k)`*
     ```text
     E_T(Z, Z′)  ──►  E_{A₁}(U₁, U₁′) ⊕ E_{A₂}(U₂, U₂′)  ──(ψ₁ − ψ₂)──►  E_{A₀}(M₀, U₀′)  ──►  E_T(Z, Z′)[1],
     ```
     *where `ψᵢ` is induced by `fᵢ ↦ αᵢ′ ∘ (id_{Wᵢ} ⊗ fᵢ) ∘ αᵢ⁻¹`.*
   - *(ii)* *Taking `Z′ = T e_s` (`s = 1, 2, 0`) computes the three corner right-module blocks of `Z* := RHom_T(Z, T)` in `D(Mod-A_s)`:*
     ```text
     Z* e₁  ≃  fib( RHom_{A₁}(U₁, A₁) ──► RHom_{A₀}(M₀, W₁) ),
     Z* e₂  ≃  fib( RHom_{A₂}(U₂, A₂) ──► RHom_{A₀}(M₀, W₂) ),
     Z* e₀  ≃  RHom_{A₀}(M₀, A₀)[−1],
     ```
     *and applying `Z* ⊗ᴸ_T −` to `(★_cart)` yields an exact triangle in `D(k)`:*
     ```text
     (Z* e₀) ⊗ᴸ_{A₀} M₀  ──►  (Z* e₁) ⊗ᴸ_{A₁} U₁  ⊕  (Z* e₂) ⊗ᴸ_{A₂} U₂  ──►  I_T(Z, Z)  ──►.
     ```
2. *(Simultaneous `I → E → S` Mayer–Vietoris when `_{A₀} W₁, _{A₀} W₂ ∈ proj A₀`.)* *If in addition `W₁` and `W₂` are projective as left `A₀`-modules, then `Z ∈ D_bd(T)` iff `(U₁ ∈ D_bd(A₁), U₂ ∈ D_bd(A₂), M₀ ∈ D_bd(A₀))` (in fact `Z ∈ D_bd(T)` whenever `U₁, U₂, M₀ ∈ D_bd`), and applying `I_T(−, Z′)` and `S_T = cone(ev)` directly to `(★_cart)` gives the exact triangle*
   ```text
   F_T(Z, Z′)  ──►  F_{A₁}(U₁, U₁′) ⊕ F_{A₂}(U₂, U₂′)  ──(ψ₁ − ψ₂)──►  F_{A₀}(M₀, U₀′)  ──►  F_T(Z, Z′)[1]
   ```
   *for **all three `F ∈ {I, E, S}`** compatibly with `I → E → S`.* *(By [Claim 118](../CLAIMS.md#118-morita-lax-pullbacks-singularity-category-descent-and-three-block-cartesian-mapping-tori), `_{A₀} Wᵢ ∈ perf(A₀)` also suffices.)*
3. *(Unconditional Hochschild Mayer–Vietoris compatibility.)* *For any `3`-block `T` (with no flatness hypothesis on `W₁, W₂`), applying `RHom_{T^e}(−, T)` to `(★_bimod)` gives an exact triangle*
   ```text
   RHom_{T^e}(T, T)  ──►  RHom_{A₁^e}(A₁, A₁) ⊕ RHom_{A₂^e}(A₂, A₂) ⊕ RHom_{A₀^e}(A₀, A₀)
                     ──►  RHom_{A₀-A₁}(W₁, W₁) ⊕ RHom_{A₀-A₂}(W₂, W₂)  ──(δ_{HH})──►  RHom_{T^e}(T, T)[1].
   ```
   *Under `(H1)`, for any class `ξ₂ ∈ Ext^{n−1}_{A₀-A₂}(W₂, W₂)`, the characteristic evaluation of `δ_{HH}(0, ξ₂) ∈ HHⁿ(T, T)` on a cartesian module `Z` equals (up to universal sign) `δ_{cart}(α₂ ∘ (ξ₂ ⊗_{A₂} id_{U₂}) ∘ α₂⁻¹) ∈ Extⁿ_T(Z, Z)`, where `δ_{cart} : Ext^{n−1}_{A₀}(M₀, M₀) → Extⁿ_T(Z, Z)` is the connecting map of `(1)(i)`.*

*Proof.*
**(1):** By `(H1)`, `i₁, i₂, i₀` are exact left adjoints to `res₁, res₂, res₀` and preserve projectives, so `RHom_T(i_r(X), Z′) ≃ RHom_{A_r}(X, U_r′)` (`r = 1, 2, 0`). Applying `RHom_T(−, Z′)` to `(★_cart)` immediately gives (i); on degree-`0` maps `(f₁, f₂)`, composing `(f̃₁, f̃₂) : i₁(U₁) ⊕ i₂(U₂) → Z′` with `ι(m₀) = ((0, 0, α₁⁻¹ m₀), (0, 0, −α₂⁻¹ m₀))` gives `α₁′(id_{W₁} ⊗ f₁)(α₁⁻¹ m₀) − α₂′(id_{W₂} ⊗ f₂)(α₂⁻¹ m₀) = (ψ₁ f₁ − ψ₂ f₂)(m₀)`.
For (ii), `T e_s` is a `(T, A_s)`-bimodule with `(res₁ T e₁, res₂ T e₁, res₀ T e₁) = (A₁, 0, W₁)`, `(res₁ T e₂, res₂ T e₂, res₀ T e₂) = (0, A₂, W₂)`, and `(res₁ T e₀, res₂ T e₀, res₀ T e₀) = (0, 0, A₀)`, so applying `RHom_T(−, T e_s) : Dᵇ(mod T)ᵒᵖ → D(Mod-A_s)` to `(★_cart)` yields the three displayed formulas in `D(Mod-A_s)`. Moreover, `(H1)` says precisely that every matrix block `(e_s T e_r)_{A_r}` (`s, r ∈ {1, 2, 0}`) is right-projective over `A_r`. Thus for any projective resolution `P• →~ Z*` by right `T`-projectives, `P• e_r` is already a complex of right-projective `A_r`-modules representing `Z* e_r`, so `Z* ⊗ᴸ_T i_r(U_r) ≃ P• ⊗_T (T e_r ⊗_{A_r} U_r) = P• e_r ⊗_{A_r} U_r ≃ (Z* e_r) ⊗ᴸ_{A_r} U_r`. Applying `Z* ⊗ᴸ_T −` to `(★_cart)` gives the triangle for `I_T(Z, Z) = Z* ⊗ᴸ_T Z`.

**(2):** When `_{A₀} W₁, _{A₀} W₂ ∈ proj A₀`, all three row blocks `e₁ T = [A₁, 0, 0]`, `e₂ T = [0, A₂, 0]`, and `e₀ T = [W₁, W₂, A₀]` are finitely generated projective as left `A_r`-modules (as well as projective as right `T`-modules, with `e_r T ⊗_T Z′ = U_r′`). Hence `RHom_{A_r}(X, A_r) ⊗_{A_r} e_r T →~ RHom_{A_r}(X, e_r T)` in `D(Mod-T)` for every `r ∈ {1, 2, 0}`, giving
`I_T(i_r(X), Z′) = RHom_T(i_r(X), T) ⊗ᴸ_T Z′ ≃ RHom_{A_r}(X, e_r T) ⊗ᴸ_T Z′ ≃ RHom_{A_r}(X, A_r) ⊗ᴸ_{A_r} (e_r T ⊗_T Z′) = I_{A_r}(X, U_r′)`.
Applying `I_T(−, Z′)` directly to `(★_cart)` gives the `I`-triangle, and taking functorial cones of `ev : I → E` gives the `S`-triangle. Boundedness of `Z* = ⊕_s Z* e_s` follows immediately from (1)(ii) since `Wᵢ ∈ proj A₀`.

**(3):** Write `C := A₁ × A₂`, `D := A₀`, `N := W₁ ⊕ W₂` (`e_C := e₁ + e₂`, `e_D := e₀`). The standard Hochschild bar resolutions `B•(C) →~ C` and `B•(D) →~ D` are split exact as left `C`-modules and as right `D`-modules, respectively, while `{}_C(e_C T) = {}_C C` is left-free of rank `1` and `(T e_D)_D = D_D` is right-free of rank `1`. Therefore `T e_C ⊗_C B•(C) ⊗_C e_C T = T e_C ⊗_k C^{⊗ •} ⊗_k e_C T →~ T e_C ⊗_C e_C T` and `T e_D ⊗_D B•(D) ⊗_D e_D T = T e_D ⊗_k D^{⊗ •} ⊗_k e_D T →~ T e_D ⊗_D e_D T` are projective `T^e`-resolutions with no flatness hypothesis on `N`, as is `T e_D ⊗_D P•_{D-C} ⊗_C e_C T →~ T e_D ⊗_D N ⊗_C e_C T` for any projective `(D, C)`-bimodule resolution `P•_{D-C} →~ N`. Since `e_C T e_C = C`, `e_D T e_D = D`, and `e_D T e_C = N`, applying `RHom_{T^e}(−, T)` to `(★_bimod)` gives the Hochschild triangle. Under `(H1)`, naturality of `− ⊗_T Z` carries `(★_bimod) → T` to `(★_Z)`, and composing with the quasi-isomorphism `(q, p, id_Z) : (★_Z) →~ (★_cart)` of Lemma 1 (where `q(x₁, x₂) = α₂(x₂)` projects onto the second leg!) sends `(0, ξ₂ ⊗_{A₂} id_{U₂})` on `i₀(Φ₁ U₁ ⊕ Φ₂ U₂)` directly to `α₂ ∘ (ξ₂ ⊗_{A₂} id_{U₂}) ∘ α₂⁻¹` on `i₀(M₀)`. ∎

---

## 3. Sufficiency of `(★_cart)` for all gluing steps of the `char 0` ARC refutation

We now verify that **Theorem 1 (from `(★_cart)` alone)** suffices for every gluing calculation in the characteristic-zero `S¹ → S¹ * S¹ = S³ → PS³` ARC counterexample — removing the `3 + 2` mixed sequence, any separate `2 × 2` mapping-torus theorem, `1`-point extensions, and Vogel's external singular tensor formula.

**Theorem 2 (Both `S¹` and `S¹ * S¹ = S³` from `(★_cart)` alone).** *Let `k` be a field of characteristic zero (`2 ∈ k^×` of infinite multiplicative order).*

1. *(Step 1 — `16`-dimensional `S¹` seed `(T₃, Z)` via Theorem 1(2).)* *Set `A = k[a]/(a²)`, `h(a) = 2a` (`W = Aʰ`), and form `T₃` with `A₁ = A₂ = A`, `A₀ = A × A`, `W₁ = A × A`, `W₂ = A × Aʰ` (`dim T₃ = 16`), together with the cartesian module `Z = (k, k, (k, k); α₁ = (1, 1), α₂ = (1, 1))` (`dim Z = 4`) and the derivation `δ ∈ Der_k(T₃)` equal to `id` on `Aʰ ⊂ W₂` and `0` elsewhere ([2026-12-12-190718](2026-12-12-190718-morita-lax-pullbacks-singularity-descent-and-three-block-mapping-tori.md), Proposition 3).*
   - *Here `W₁, W₂` are free on both sides, so Theorem 1(2) applies directly: `Z ∈ D_bd(T₃)` (`Ext^{≥2}_{T₃}(Z, T₃) = 0`), and for `F ∈ {I, E, S}`, `F_{T₃}(Z, Z) ≃ fib((f₁, f₂) ↦ (f₁ − f₂, f₁ − θ f₂)) ≃ fib(1 − θ)` on `F_A(k, k)`.*
   - *On `E_A(k, k)`, `Extⁿ_A(k, k) = k` with `θ = 2^{−n}` (`= 1` iff `n = 0`), giving `Ext*_{T₃}(Z, Z) = k ⊕ k · δ_Z` (`|δ_Z| = 1`); on `I_A(k, k) = (k · a) ⊗ᴸ_A k`, `H^{−j} = k` has `θ = 2^{j+1} ≠ 1` for all `j ≥ 0`, giving `I_{T₃}(Z, Z) = 0` and `S_{T₃}(Z, Z) ≃ E_{T₃}(Z, Z)`.*

2. *(Step 2 — `S¹ * S¹ = S³` join `(T_{join}, X)` via Theorem 1(1),(3) alone.)* *Let `(R₁, V₁)` and `(R₂, V₂)` be any two pure-boundary `S¹` pairs (`Ext*_{Rᵢ}(Vᵢ, Vᵢ) = k ⊕ k · τᵢ` with `|τᵢ| = 1`, `Vᵢ ∈ D_bd(Rᵢ)`, `Vᵢ* ⊗ᴸ_{Rᵢ} Vᵢ = 0`, and `τ₂ = (δ₂)_{V₂}` for `δ₂ ∈ Der_k(R₂)` — for example `(R₁, V₁) = (R₂, V₂) = (T₃, Z)` from (1), or `(K₂, V(1))`). Form the `3`-block algebra `T_{join}` with*
   ```text
   A₁ = R₁,   A₂ = R₂,   A₀ = R₁ ⊗_k R₂,   W₁ = R₁ ⊗_k V₂,   W₂ = V₁ ⊗_k R₂,
   ```
   *and the **cartesian** module `X = (V₁, V₂, V₁ ⊗_k V₂; α₁ = id, α₂ = id)` (`Φ₁ V₁ = V₁ ⊗_k V₂ = Φ₂ V₂`). Since `(R₁ ⊗_k V₂)_{R₁}` and `(V₁ ⊗_k R₂)_{R₂}` are free of finite ranks `dim V₂` and `dim V₁`, `(H1)` holds, and Theorem 1(1),(3) directly yields all four inputs required by Step 3:*
   - *(a) `Ext*_{T_{join}}(X, X) = k ⊕ k · c` (`|c| = 3`):* *Theorem 1(1)(i) (`Z′ = X`) gives `E_{T_{join}}(X, X) ≃ fib(E₁ ⊕ E₂ ─(ψ₁ − ψ₂)─► E₁ ⊗_k E₂)` with `(ψ₁ − ψ₂)(f₁, f₂) = f₁ ⊗ 1 − 1 ⊗ f₂` on cohomology `Eᵢ = k ⊕ k τᵢ`: surjective with kernel `k` in degree `0`, bijective in degree `1`, and zero onto `k(τ₁ ⊗ τ₂)` in degree `2`, leaving `c := δ_{cart}(τ₁ ⊗ τ₂)` in degree `3`.*
   - *(b) `X ∈ D_bd(T_{join})`:* *By external Künneth over `k` on bounded-above finite projective resolutions `Lᵢ →~ Vᵢ`, one has natural isomorphisms in `D(Mod-R₁)`, `D(Mod-R₂)`, and `D(Mod-(R₁ ⊗ R₂))`:*
     ```text
     RHom_{R₁ ⊗ R₂}(V₁ ⊗ V₂, R₁ ⊗ V₂) ≃ V₁* ⊗_k RHom_{R₂}(V₂, V₂),
     RHom_{R₁ ⊗ R₂}(V₁ ⊗ V₂, V₁ ⊗ R₂) ≃ RHom_{R₁}(V₁, V₁) ⊗_k V₂*,
     RHom_{R₁ ⊗ R₂}(V₁ ⊗ V₂, R₁ ⊗ R₂) ≃ V₁* ⊗_k V₂*.
     ```
     *Substituting into Theorem 1(1)(ii) shows `X* e₁`, `X* e₂`, and `X* e₀` are all bounded since `V₁*, V₂*, E₁, E₂` are bounded.*
   - *(c) `I_{T_{join}}(X, X) = X* ⊗ᴸ_{T_{join}} X = 0` (so `S_{T_{join}}(X, X) ≃ E_{T_{join}}(X, X) = k ⊕ k · c`):* *Tensor the three right-module formulas from (b) with `V₁`, `V₂`, and `V₁ ⊗ V₂`:*
     - *In `D(Mod-R₁)`, `X* e₁ ≃ fib(V₁* → V₁* ⊗_k RHom_{R₂}(V₂, V₂))` has right `R₁`-action purely on the `V₁*` factor; since `V₁* ⊗ᴸ_{R₁} V₁ = 0` and `k` is a field, `(X* e₁) ⊗ᴸ_{R₁} V₁ = 0`.*
     - *Symmetrically, `V₂* ⊗ᴸ_{R₂} V₂ = 0` implies `(X* e₂) ⊗ᴸ_{R₂} V₂ = 0`.*
     - *In `D(Mod-(R₁ ⊗ R₂))`, `(X* e₀) ⊗ᴸ_{R₁ ⊗ R₂} (V₁ ⊗ V₂) ≃ ((V₁* ⊗ᴸ_{R₁} V₁) ⊗_k (V₂* ⊗ᴸ_{R₂} V₂))[−1] = 0`.*
     *By the second triangle of Theorem 1(1)(ii), `I_{T_{join}}(X, X) = 0`!*
   - *(d) `c = ± η_X` for `η ∈ HH³(T_{join}, T_{join})`:* *Under Künneth `Ext²_{(R₁⊗R₂)-R₂}(V₁ ⊗ R₂, V₁ ⊗ R₂) ⊇ Ext¹_{R₁}(V₁, V₁) ⊗_k HH¹(R₂, R₂)`, put `ξ₂ := τ₁ ⊗ [δ₂]` and `η := δ_{HH}(0, ξ₂) ∈ HH³(T_{join}, T_{join})`. Since `ξ₂ ⊗_{R₂} id_{V₂} = τ₁ ⊗ (δ₂)_{V₂} = τ₁ ⊗ τ₂`, Theorem 1(3) gives `η_X = ± δ_{cart}(τ₁ ⊗ τ₂) = ± c ≠ 0`.*

3. *(Step 3 — `PS³` cubic removal, [Claim 38](../CLAIMS.md#38-removing-a-characteristic-cubic-produces-an-arc-witness).)* *Feeding `(T_{join}, X, η)` from (2) into the universal `1`-vertex extension `L = [[T′, T_{join}], [D T_{join}, k]]` (`T′ = T_{join} ⊕_α (End_k(T_{join}) / T_{join})`) uses only the `4`-term exact sequence `0 → T_{join} → L q ⊗ D T_{join} → L e → T_{join} → 0` (no `3`-block gluing) to kill `c` via `d(uʳ) = r c uʳ⁻¹` (`char k = 0`), producing a point `X` in `D_bd(L) / perf(L)` and hence an ARC counterexample `Ωᵈ X` over `L`.* ∎

---

## Canonical implications

- Link this note as streamlined cartesian-only proof evidence on **Claim 118** in [CLAIMS.md](../CLAIMS.md); no claim numbering or statement changes are needed.
