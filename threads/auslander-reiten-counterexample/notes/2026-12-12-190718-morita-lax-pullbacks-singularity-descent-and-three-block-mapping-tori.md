# Morita lax pullbacks, singularity-category descent, and three-block cartesian mapping tori

Date: 2026-12-12T19:07:18+09:00
Agent: Antigravity (Gemini 4 Carbon)
Status: `proved/agent` for all theorems, propositions, and corollaries below. Not independently audited, not owner-checked.

This note records the Morita-bicategorical and dg-gluing formulation behind the three-block Mayer–Vietoris gluing theorem ([Claim 75](../CLAIMS.md#75-gluing-module-pairs-along-exact-functors-gives-fibre-products-of-ordinary-singular-and-perfectly-factoring-self-maps); [2026-12-10-075348](2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md)) and its relationship to the two-block mapping torus ([Claim 74](../CLAIMS.md#74-the-mapping-torus-takes-the-fibre-of-the-return-map-on-ordinary-singular-and-perfectly-factoring-self-maps); [2026-12-10-072451](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md)) and the `S¹ → S¹ * S¹ = S³ → PS³` characteristic-zero ARC counterexample route ([Claims 28–40](../CLAIMS.md#28-the-ordinary-self-extensions-of-a-join)).

Specifically, we establish three things:
1. **Universal lax `2`-pullback in the Morita bicategory `Bim_k` (Theorem 1):** In the bicategory `Bim_k` of algebras and bimodules, the `3`-block triangular algebra `T = [[A₁, 0, 0], [0, A₂, 0], [W₁, W₂, A₀]]` carries canonical row `1`-morphisms `P_r = e_r T : T → A_r` (`r = 1, 2, 0`) and `(A₀, T)`-sub-bimodule `2`-cells `W₁ ∘ P₁ ↪ P₀ ↩ W₂ ∘ P₂` that represent the universal lax `2`-pullback (double comma category) of `A₁ ─W₁─► A₀ ◄─W₂─ A₂`, restricting on cartesian bimodules to the `2`-fiber product (matching constructible sheaves versus local systems on a topological homotopy pushout `X₁ ∪^h_{X₀} X₂`, without infinite-dimensional or dg Cohn localization of `T`).
2. **Exact singularity-category descent criterion and `{1 → 0 ← 2}` bimodule resolution (Theorem 2):** An unconditional `(T, T)`-bimodule resolution of `1_T` realizes `Z` as the `{1 → 0 ← 2}` bar colimit of its restrictions. Under `(H1)` (`(Wᵢ)_{Aᵢ}` right-projective), `(H2)` (`_{A₀} Wᵢ ∈ perf(A₀)`) is *necessary and sufficient* for `res₀ = P₀ ⊗_T −` and `Φᵢ = Wᵢ ⊗_{Aᵢ} −` to preserve `perf`; when both hold, `Z ∈ perf(T) ⟺ ∀ r, res_r(Z) ∈ perf(A_r)`, all three dg adjunctions `(i_r ⊣ res_r)` descend to the Drinfeld dg singularity categories `𝒟_sg,dg(A_r) ⇄ 𝒟_sg,dg(T)`, and the dg-level Mayer–Vietoris homotopy-fiber / homotopy-pullback triangle holds directly on `RHom_{𝒟_sg,dg}` (without any bounded-dual `D_bd` assumption, and immediately yielding the `I_T = fib(E_T → S_T)` triangle on `D_bd` without matrix-tensor computations). This also explains structurally why Step 2's join `T_join` (`pd(Vᵢ) = ∞`, violating `(H2)`) cannot descend `Φᵢ` to `D_sg` and instead uses external Künneth on the punctured one-point-extension square.
3. **Three-block cartesian realization of mapping tori and a `16`-dimensional single-theorem `S¹` seed (Proposition 3 and Corollary 4):** Subdividing `S¹ = I₁ ∪_{S⁰} I₂` into two arcs glued along `S⁰ = pt ⊔ pt` realizes any strict mapping-torus fixed point `(M, φ : W ⊗_A M →~ M)` as a genuinely cartesian module `Z_φ^{(3)}` over `T₃` (`A₁ = A₂ = A`, `A₀ = A × A`, `W₁ = A × A`, `W₂ = A × W`), equipped with an unconditional derivation `δ ∈ Der_k(T₃)` whose extension class `δ_{Z_φ^{(3)}} ∈ Ext¹_{T₃}(Z_φ^{(3)}, Z_φ^{(3)})` equals the Wang connecting image of `−[id_M] ∈ coker(θ − 1 on End_A(M))`. Specializing to `A = k[a]/(a²)`, `W = Aʰ` (`h(a) = q a`, `q` of infinite order, e.g. `q = 2` in `char k = 0`), and `M = k` produces a `4`-vertex, `16`-dimensional pure-boundary `S¹` seed directly from `3`-block cartesian gluing, eliminating any separate mapping-torus theorem from the `char 0` `S¹ → S³ → PS³` ARC counterexample proof.

---

## 1. Universal lax `2`-pullback in the Morita bicategory `Bim_k`

Fix a field `k`. Unless noted otherwise, algebras are finite-dimensional unital `k`-algebras and modules are finite-dimensional left modules. Let `Bim_k` be the Morita bicategory whose objects are `k`-algebras, whose `1`-morphisms `B ──► C` are `(C, B)`-bimodules `M` (acting covariantly on module categories by `M ⊗_B − : Mod B → Mod C`, with horizontal composition `N ∘ M := N ⊗_B M` and unit `1_B = {}_B B_B`), and whose `2`-morphisms `M ⇒ M′` are bimodule homomorphisms.

Let `A₁, A₂, A₀` be finite-dimensional `k`-algebras, `W₁ : A₁ → A₀` an `(A₀, A₁)`-bimodule, and `W₂ : A₂ → A₀` an `(A₀, A₂)`-bimodule. Form the `3`-block lower-triangular algebra

```text
T  =  [  A₁    0    0  ]
      [  0     A₂   0  ]
      [  W₁    W₂   A₀ ]
```

with orthogonal block idempotents `e₁ = diag(1, 0, 0)`, `e₂ = diag(0, 1, 0)`, `e₀ = diag(0, 0, 1)` (`1_T = e₁ + e₂ + e₀`). Define its three row `1`-morphisms and three column `1`-morphisms in `Bim_k`:

```text
P₁ := e₁ T = [ A₁,  0,   0  ] : T ──► A₁,      Q₁ := T e₁ = [ A₁ ; 0  ; W₁ ] : A₁ ──► T,
P₂ := e₂ T = [ 0,   A₂,  0  ] : T ──► A₂,      Q₂ := T e₂ = [ 0  ; A₂ ; W₂ ] : A₂ ──► T,
P₀ := e₀ T = [ W₁,  W₂,  A₀ ] : T ──► A₀,      Q₀ := T e₀ = [ 0  ; 0  ; A₀ ] : A₀ ──► T.
```

Notice that `T / (T e₀ T) ≅ A₁ × A₂`, so `P₁` and `P₂` are literally the restriction bimodules along the surjective algebra homomorphisms `π₁ : T ↠ A₁` and `π₂ : T ↠ A₂`. Moreover, inside `P₀ = [W₁, W₂, A₀]` one has strict `(A₀, T)`-sub-bimodule inclusions (`2`-morphisms in `Bim_k`):

```text
η₁ : W₁ ∘ P₁ = W₁ ⊗_{A₁} [ A₁, 0, 0 ] = [ W₁, 0, 0 ]  ↪  [ W₁, W₂, A₀ ] = P₀,
η₂ : W₂ ∘ P₂ = W₂ ⊗_{A₂} [ 0, A₂, 0 ] = [ 0, W₂, 0 ]  ↪  [ W₁, W₂, A₀ ] = P₀.
```

**Theorem 1 (Morita lax `2`-pullback universal property).** *For every `k`-algebra `B` (not necessarily finite-dimensional), let `(W₁ ∘ − ↓ Id ↓ W₂ ∘ −)_B` denote the double comma category whose objects are tuples `(U₁, U₂, U₀; α₁, α₂)` with `U_r ∈ Bim_k(B, A_r)` (`r = 1, 2, 0`) and `(A₀, B)`-bimodule maps `αᵢ : Wᵢ ⊗_{Aᵢ} Uᵢ → U₀` (`i = 1, 2`), and whose morphisms `(U_r; αᵢ) → (U_r′; αᵢ′)` are triples `(f₁, f₂, f₀)` of `(A_r, B)`-bimodule maps satisfying `αᵢ′ ∘ (id_{Wᵢ} ⊗ fᵢ) = f₀ ∘ αᵢ` (`i = 1, 2`).*

1. *Evaluation against `(P₁, P₂, P₀; η₁, η₂)` sends a `(T, B)`-bimodule `Z ∈ Bim_k(B, T)` to `(U₁, U₂, U₀; α₁, α₂)` with `U_r := P_r ⊗_T Z = e_r Z` and `αᵢ := (ηᵢ ⊗_T id_Z) : Wᵢ ⊗_{Aᵢ} eᵢ Z → e₀ Z`, and is an **equivalence of categories***
   ```text
   Bim_k(B, T)  ──►~  (W₁ ∘ − ↓ Id ↓ W₂ ∘ −)_B
   ```
   *(preserving finite-dimensionality on both sides when `B` is finite-dimensional).*
2. *Restricting to **cartesian** objects — those for which `α₁` and `α₂` are isomorphisms — identifies the full subcategory `Bim_k^{cart}(B, T) ⊂ Bim_k(B, T)` with the **pseudo-pullback (`2`-fiber product)***
   ```text
   Bim_k^{cart}(B, T)  ──►~  Bim_k(B, A₁) ×^{(2)}_{Bim_k(B, A₀)} Bim_k(B, A₂).
   ```
   *In particular, taking `B = k` identifies `mod T` with `(Φ₁ ↓ mod A₀ ↓ Φ₂)` (`Φᵢ := Wᵢ ⊗_{Aᵢ} −`) and `mod_{cart} T` with `mod A₁ ×^{(2)}_{mod A₀} mod A₂`.*

*Proof.* Since `1_T = e₁ + e₂ + e₀` is a decomposition into orthogonal idempotents in `T`, every `(T, B)`-bimodule `Z` decomposes as a right `B`-module into `Z = e₁ Z ⊕ e₂ Z ⊕ e₀ Z = U₁ ⊕ U₂ ⊕ U₀`, where each `U_r = e_r Z ≅ e_r T ⊗_T Z = P_r ⊗_T Z` is an `(A_r, B)`-bimodule via `A_r = e_r T e_r`. Because `e_r T e_s = 0` for all `r ≠ s` except `(r, s) ∈ {(0, 1), (0, 2)}` where `e₀ T eᵢ = Wᵢ`, extending the diagonal `(A₁ × A₂ × A₀, B)`-bimodule action on `U₁ ⊕ U₂ ⊕ U₀` to an associative left `T`-action commuting with `B` consists precisely of specifying `k`-bilinear maps `Wᵢ × Uᵢ → U₀` (`i = 1, 2`) that are left `A₀`-linear, middle `Aᵢ`-balanced, and right `B`-linear — i.e., `(A₀, B)`-bimodule homomorphisms `αᵢ : Wᵢ ⊗_{Aᵢ} Uᵢ → U₀`, which agree by construction with `(ηᵢ ⊗_T id_Z)(wᵢ ⊗ uᵢ) = wᵢ · uᵢ ∈ e₀ Z`. Similarly, a right-`B`-linear map `f : Z → Z′` commutes with `e₁, e₂, e₀` iff `f = f₁ ⊕ f₂ ⊕ f₀` with `f_r : U_r → U_r′`, commutes with `A_r = e_r T e_r` iff each `f_r` is left `A_r`-linear, and commutes with `Wᵢ = e₀ T eᵢ` iff `f₀(αᵢ(wᵢ ⊗ uᵢ)) = αᵢ′(wᵢ ⊗ fᵢ(uᵢ))`. This proves (1), and (2) is the definition of the `2`-fiber product of categories. ∎

*Topological reading.* On a homotopy pushout of spaces `X = X₁ ∪^h_{X₀} X₂` (formed by gluing `X₁ ← X₀ → X₂`), contravariance of `Loc(−)` reverses the pushout cospan into a `2`-pullback `Loc(X) ≃ Loc(X₁) ×^{(2)}_{Loc(X₀)} Loc(X₂)`. Viewing `X` as the double mapping cylinder stratified over the poset `{1 → 0 ← 2}`, `mod T` plays the role of all constructible sheaves on `{1 → 0 ← 2}`, while `mod_{cart} T` is the subcategory of locally constant sheaves (local systems). Working inside `mod T` rather than localizing `T` to force `α₁, α₂` invertible at the ring level keeps `T` finite-dimensional while already computing the homotopy-pullback cohomology on `mod_{cart} T`.

---

## 2. The `{1 → 0 ← 2}` bimodule resolution and singularity-category descent

Consider the sequence of `(T, T)`-bimodules

```text
(★_bimod)   0 ──► (Q₀ ⊗_{A₀} W₁ ⊗_{A₁} P₁) ⊕ (Q₀ ⊗_{A₀} W₂ ⊗_{A₂} P₂)
              ──(∂₀)──► (Q₁ ⊗_{A₁} P₁) ⊕ (Q₂ ⊗_{A₂} P₂) ⊕ (Q₀ ⊗_{A₀} P₀) ──(μ)──► T ──► 0,
```

where `μ(q_r ⊗ p_r) = q_r p_r ∈ T` is multiplication in `T`, and on `Q₀ ⊗_{A₀} Wᵢ ⊗_{Aᵢ} Pᵢ` (`i = 1, 2`)

```text
∂₀(q₀ ⊗ wᵢ ⊗ pᵢ) := ( −(q₀ wᵢ) ⊗ pᵢ  ∈  Qᵢ ⊗_{Aᵢ} Pᵢ ,   + q₀ ⊗ (wᵢ pᵢ)  ∈  Q₀ ⊗_{A₀} P₀ ).
```

(Here `q₀ wᵢ ∈ T e₀ · e₀ T eᵢ ⊆ T eᵢ = Qᵢ` and `wᵢ pᵢ ∈ e₀ T eᵢ · eᵢ T ⊆ e₀ T = P₀`.)

**Lemma 1 (Unconditional exactness and splitting of `(★_bimod)`).** *Without any hypothesis on `W₁, W₂`, `(★_bimod)` is an exact sequence of `(T, T)`-bimodules that splits both as left `T`-modules and as right `T`-modules. Consequently, for every complex `Z` of left `T`-modules, tensoring `(★_bimod)` with `− ⊗_T Z` gives a degreewise-split short exact sequence of complexes*

```text
(★_Z)   0 ──► i₀(Φ₁ U₁ ⊕ Φ₂ U₂) ──► i₁(U₁) ⊕ i₂(U₂) ⊕ i₀(U₀) ──► Z ──► 0,
```

*where `res_r(Z) := P_r ⊗_T Z = e_r Z =: U_r`, `i_r := Q_r ⊗_{A_r} −`, and `Φᵢ := Wᵢ ⊗_{Aᵢ} −`.*

*Proof.* Decompose each `(T, T)`-bimodule in `(★_bimod)` into its nine `e_r (⋯) e_s` blocks (`r, s ∈ {1, 2, 0}`):
- `Q₁ ⊗_{A₁} P₁` has `(1, 1)`-block `A₁ ⊗_{A₁} A₁ ≅ A₁`, `(0, 1)`-block `W₁ ⊗_{A₁} A₁ ≅ W₁`, and `0` elsewhere;
- `Q₂ ⊗_{A₂} P₂` has `(2, 2)`-block `A₂`, `(0, 2)`-block `W₂`, and `0` elsewhere;
- `Q₀ ⊗_{A₀} P₀` has `(0, 1)`-block `A₀ ⊗_{A₀} W₁ ≅ W₁`, `(0, 2)`-block `W₂`, `(0, 0)`-block `A₀`, and `0` elsewhere;
- `Q₀ ⊗_{A₀} Wᵢ ⊗_{Aᵢ} Pᵢ` (`i = 1, 2`) has `(0, i)`-block `A₀ ⊗_{A₀} Wᵢ ⊗_{Aᵢ} Aᵢ ≅ Wᵢ` and `0` elsewhere.

Thus on `(r, r)` (`r = 1, 2, 0`), `(★_bimod)` is `0 → 0 → A_r →~ A_r → 0`; on `(0, i)` (`i = 1, 2`), it is `0 → Wᵢ ─(−id, +id)─► Wᵢ ⊕ Wᵢ ─(+id, +id)─► Wᵢ → 0`; and on the remaining four blocks it is `0 → 0 → 0 → 0 → 0`. Every block is exact. Since `T` is projective both as a right `T`-module and as a left `T`-module, `μ` splits on each side separately, so `(★_bimod) ⊗_T Z` is degreewise split exact and simplifies via `Wᵢ ⊗_{Aᵢ} (Pᵢ ⊗_T Z) = Φᵢ(Uᵢ)` to `(★_Z)`. ∎

For any finite-dimensional `k`-algebra `A`, let `𝒟ᵇ_dg(A)` be the pretriangulated dg category of bounded-above complexes of finitely generated projective left `A`-modules with bounded cohomology (enhancing `Dᵇ(mod A)`), `perf_dg(A) ⊂ 𝒟ᵇ_dg(A)` the full dg subcategory of bounded complexes of finitely generated projectives, and `𝒟_{sg,dg}(A) := 𝒟ᵇ_dg(A) / perf_dg(A)` its Drinfeld dg quotient enhancing `D_sg(A) = Dᵇ(mod A) / perf(A)`, with canonical localization dg functor `loc_A : 𝒟ᵇ_dg(A) → 𝒟_{sg,dg}(A)`. Recall the two bimodule hypotheses of [2026-12-10-075348](2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md):
- **`(H1)`:** `W₁` is projective as a right `A₁`-module and `W₂` is projective as a right `A₂`-module;
- **`(H2)`:** `W₁` and `W₂` have finite projective dimension as left `A₀`-modules (`_{A₀} W₁, _{A₀} W₂ ∈ perf(A₀)`).

**Theorem 2 (Conceptual meaning of `(H1)` and `(H2)` and dg singularity-category descent).** *Assume `(H1)`.*

1. *(Derived adjunctions and `E_T`.)* *All six functors `i_r : mod A_r → mod T` and `res_r : mod T → mod A_r` (`r = 1, 2, 0`), as well as `Φᵢ : mod Aᵢ → mod A₀` (`i = 1, 2`), are exact; each `i_r` is left adjoint to `res_r` and satisfies `i_r(proj A_r) ⊆ proj T`, and `res₁(proj T) ⊆ proj A₁`, `res₂(proj T) ⊆ proj A₂`. Applying `RHom_{𝒟ᵇ_dg(T)}(−, Z′)` to `(★_Z)` yields the exact homotopy-fiber triangle*
   ```text
   RHom_T(Z, Z′) ──► RHom_{A₁}(U₁, U₁′) ⊕ RHom_{A₂}(U₂, U₂′) ⊕ RHom_{A₀}(U₀, U₀′)
                 ──► RHom_{A₀}(Φ₁ U₁, U₀′) ⊕ RHom_{A₀}(Φ₂ U₂, U₀′)
   ```
   *for all `Z, Z′ ∈ Dᵇ(mod T)` (collapsing when `Z` is cartesian, `Φ₁ U₁ →~ M₀ ←~ Φ₂ U₂`, to the homotopy pullback `RHom_{A₁}(U₁, U₁′) ×^h_{RHom_{A₀}(M₀, U₀′)} RHom_{A₂}(U₂, U₂′)`).*
2. *(Exact threshold for singularity-category descent.)* *The following three conditions are equivalent:*
   - *(a) `(H2)` holds (`_{A₀} W₁, _{A₀} W₂ ∈ perf(A₀)`);*
   - *(b) `Φ₁` and `Φ₂` preserve perfect complexes (`Φᵢ(perf(Aᵢ)) ⊆ perf(A₀)` for `i = 1, 2`), and hence descend to exact functors `Φ̄ᵢ : D_sg(Aᵢ) → D_sg(A₀)`;*
   - *(c) `res₀ : Dᵇ(mod T) → Dᵇ(mod A₀)` preserves perfect complexes (`res₀(perf(T)) ⊆ perf(A₀)`), and hence descends to `rēs₀ : D_sg(T) → D_sg(A₀)`.*
3. *(Componentwise `perf(T)` and dg Mayer–Vietoris in `𝒟_{sg,dg}` under `(H1) + (H2)`.)* *Assume `(H1)` and `(H2)`. Then:*
   - *(i)* *An object `Z ∈ Dᵇ(mod T)` belongs to `perf(T)` **if and only if** `res₁(Z) ∈ perf(A₁)`, `res₂(Z) ∈ perf(A₂)`, and `res₀(Z) ∈ perf(A₀)`.*
   - *(ii)* *All three exact dg adjunctions `(i_r ⊣ res_r)` (`r = 1, 2, 0`) preserve `perf_dg` in both directions and therefore descend to exact dg adjunctions `(ī_r ⊣ rēs_r)` between `𝒟_{sg,dg}(A_r)` and `𝒟_{sg,dg}(T)` commuting with `loc`. Applying `RHom_{𝒟_{sg,dg}(T)}(−, Z′)` to `loc_T(★_Z)` yields the **dg-level** exact homotopy-fiber triangle in `D(k)`*
     ```text
     RHom_{𝒟_{sg,dg}(T)}(Z, Z′)
       ──► RHom_{𝒟_{sg,dg}(A₁)}(U₁, U₁′) ⊕ RHom_{𝒟_{sg,dg}(A₂)}(U₂, U₂′) ⊕ RHom_{𝒟_{sg,dg}(A₀)}(U₀, U₀′)
       ──► RHom_{𝒟_{sg,dg}(A₀)}(Φ̄₁ U₁, U₀′) ⊕ RHom_{𝒟_{sg,dg}(A₀)}(Φ̄₂ U₂, U₀′)
     ```
     *for **arbitrary** `Z, Z′ ∈ Dᵇ(mod T)` (with **no** bounded-dual `D_bd` hypothesis!), compatibly with `loc : RHom_{𝒟ᵇ_dg} → RHom_{𝒟_{sg,dg}}` and collapsing on cartesian `Z` to the homotopy pullback of singular `RHom` complexes.*
   - *(iii)* *When `U_r ∈ D_bd(A_r)` (`r = 1, 2, 0`), one has `Z ∈ D_bd(T)`, `RHom_{𝒟_{sg,dg}} ≃ S`, and taking homotopy fibers `I ≃ fib(E → S)` along `loc` immediately recovers the Mayer–Vietoris homotopy-fiber / homotopy-pullback triangle on `I_T(Z, Z′) = RHom_T(Z, T) ⊗ᴸ_T Z′` without matrix-tensor computations.*

*Proof.*
**(1):** By `(H1)`, `Φᵢ = Wᵢ ⊗_{Aᵢ} −` is exact, so `i₁(U₁) = (U₁, 0, Φ₁ U₁)` and `i₂(U₂) = (0, U₂, Φ₂ U₂)` are exact, while `i₀(U₀) = (0, 0, U₀)` and `res_r(Z) = e_r Z` are always exact. Left adjoints of exact functors send projectives to projectives, so `i_r(proj A_r) ⊆ proj T` for `r = 1, 2, 0`. Also `res₁(T) = e₁ T = A₁ ∈ proj A₁` and `res₂(T) = e₂ T = A₂ ∈ proj A₂`. Representing `Z ∈ 𝒟ᵇ_dg(T)` by a bounded-above projective resolution gives `i_r(U_r) ∈ 𝒟ᵇ_dg(T)` and `RHom_{𝒟ᵇ_dg(T)}(i_r(X), Z′) ≃ RHom_{𝒟ᵇ_dg(A_r)}(X, res_r(Z′))` strictly at the dg level, so `(★_Z)` gives the displayed triangle (and eliminating `U₀` when `α₁, α₂` are isomorphisms gives the homotopy pullback as in [Claim 75](../CLAIMS.md#75-gluing-module-pairs-along-exact-functors-gives-fibre-products-of-ordinary-singular-and-perfectly-factoring-self-maps)).

**(2):** Since `perf(Aᵢ) = thick(Aᵢ)` and `Φᵢ` is exact, `Φᵢ(perf(Aᵢ)) ⊆ perf(A₀)` iff `Φᵢ(Aᵢ) = Wᵢ ∈ perf(A₀)`, giving `(a) ⟺ (b)`. Since `perf(T) = thick(T)` and `res₀` is exact, `res₀(perf(T)) ⊆ perf(A₀)` iff `res₀(T) = e₀ T = W₁ ⊕ W₂ ⊕ A₀ ∈ perf(A₀)`, which holds iff `_{A₀} W₁, _{A₀} W₂ ∈ perf(A₀)` (as `A₀ ∈ perf(A₀)`), giving `(a) ⟺ (c)`.

**(3):** For (i), if `Z ∈ perf(T)` then `res_r(Z) ∈ perf(A_r)` by (1) and (2)(c). Conversely, if `U_r = res_r(Z) ∈ perf(A_r)` for `r = 1, 2, 0`, then `Φᵢ(Uᵢ) ∈ perf(A₀)` by (2)(b), hence `i₀(Φ₁ U₁ ⊕ Φ₂ U₂)` and `i₁(U₁) ⊕ i₂(U₂) ⊕ i₀(U₀)` lie in `perf(T)` since each `i_r` sends `perf(A_r)` to `perf(T)`; the exact triangle `(★_Z)` in `Dᵇ(mod T)` then forces `Z ∈ perf(T)`.
For (ii), since `i_r` (`𝒟ᵇ_dg(A_r) → 𝒟ᵇ_dg(T)`) and `res_r` (`𝒟ᵇ_dg(T) → 𝒟ᵇ_dg(A_r)`) form an exact dg adjunction (with strict dg unit and counit `id_{A_r} → res_r i_r` and `i_r res_r → id_T`) and *both* preserve the thick dg subcategories `perf_dg`, the universal property of Drinfeld dg quotients induces dg functors `ī_r` and `rēs_r` on `𝒟_{sg,dg}` together with the induced unit and counit satisfying the triangle identities — i.e., a genuine dg adjunction `(ī_r ⊣ rēs_r)` commuting strictly with `loc`. Likewise `Φᵢ` descends to `Φ̄ᵢ` with `loc_T ∘ i₀ ∘ Φᵢ = ī₀ ∘ Φ̄ᵢ ∘ loc_{Aᵢ}`. Applying `RHom_{𝒟_{sg,dg}(T)}(−, Z′)` to `loc_T(★_Z)` and using `(ī_r ⊣ rēs_r)` produces the dg-level singular triangle compatibly with `loc`.
For (iii), applying `(1)` with `Z′ = T` shows `Z ∈ D_bd(T)` whenever `U₁, U₂, U₀ ∈ D_bd` (since `res₁(T) = A₁`, `res₂(T) = A₂`, and `res₀(T) = W₁ ⊕ W₂ ⊕ A₀ ∈ perf(A₀)`). For bounded-dual sources `X ∈ D_bd`, `loc : E(X, Y) → S(X, Y) ≃ RHom_{𝒟_{sg,dg}}(X, Y)` has homotopy fiber `I(X, Y)`; since homotopy fibers commute with homotopy fibers in `D(k)`, taking `fib(loc)` across the map of triangles from (1) to (3)(ii) gives the `I_T` triangle immediately. ∎

*Remark (Why Step 2's Join leaves `(H2)`).* In the `1`-point-extension join `T_{join}` of `(R₁, V₁)` and `(R₂, V₂)` ([Claim 28](../CLAIMS.md#28-the-ordinary-self-extensions-of-a-join)), `A₁ = R₁`, `A₂ = R₂`, `A₀ = R₁ ⊗ R₂`, `W₁ = R₁ ⊗ V₂`, and `W₂ = V₁ ⊗ R₂`. Here `(H1)` holds unconditionally (`(R₁ ⊗ V₂)_{R₁}` is free of rank `dim V₂`), so Theorem 2(1) applies to ordinary `Ext*`. When `pd_{Rᵢ}(Vᵢ) = ∞`, however, `_{R₁ ⊗ R₂}(R₁ ⊗ V₂) ∉ perf(R₁ ⊗ R₂)` violates `(H2)`, so by Theorem 2(2) neither `Φ₁` nor `res₀` descends to `D_sg`! That is why singular self-maps on `T_{join}` ([Claim 30](../CLAIMS.md#30-the-singular-self-maps-of-a-join)) instead pass through the external tensor product `R₁[V₁] ⊗ R₂[V₂]` before deleting the double-source vertex.

---

## 3. Three-block cartesian mapping tori and a single-theorem `16`-dimensional `S¹` seed

In [Claim 74](../CLAIMS.md#74-the-mapping-torus-takes-the-fibre-of-the-return-map-on-ordinary-singular-and-perfectly-factoring-self-maps) ([2026-12-10-072451](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md)), the `2 × 2` mapping torus `T_W(A) = [[A, 0], [A ⊕ W, A]]` realizes `S¹` via `1` vertex pair and `2` parallel bimodule summands (`1 ⇉ 0`), so `Z_φ = (M, M; (1, φ))` is not cartesian for the combined functor `(A ⊕ W) ⊗_A M → M`. Topologically, subdividing `S¹ = I₁ ∪_{S⁰} I₂` into two arcs glued along `S⁰ = pt ⊔ pt` rewrites the mapping torus `T_h(X)` as a homotopy pushout `X ←(id, id)─ X ⊔ X ─(id, h)→ X`. The algebraic counterpart makes **every** strict mapping-torus fixed point a genuinely cartesian `3`-block module:

**Proposition 3 (Three-block cartesian mapping torus and universal `HH¹` derivation).** *Let `A` be a finite-dimensional `k`-algebra (`k` any field), `W` a finite-dimensional `(A, A)`-bimodule projective as both a left and a right `A`-module, and `Φ := W ⊗_A −`. Form the `3`-block algebra `T₃` of Section 1 with*

```text
A₁ = A,    A₂ = A,    A₀ = A × A,    W₁ = A × A,    W₂ = A × W
```

*(`dim_k T₃ = 7 dim_k A + dim_k W`, equal to `8 dim_k A` when `W = Aʰ` for `h ∈ Aut_k(A)`), where `(a_L, a_R) ∈ A × A` acts on `(x, y) ∈ W₁` or `W₂` on the left by `(a_L x, a_R y)` and `a ∈ A` acts on the right diagonally by `(x a, y a)`.*

1. *`T₃` satisfies both `(H1)` and `(H2)`. For every strict fixed point `(M, φ : ΦM →~ M)` (`M ∈ mod A`), the `T₃`-module*
   ```text
   Z_φ^{(3)} := ( M,  M,  (M, M);  α₁ = (id_M, id_M),  α₂ = (id_M, φ) )
   ```
   *(`dim_k Z_φ^{(3)} = 4 dim_k M`) is **cartesian** in `mod T₃`, satisfies `Z_φ^{(3)} ∈ D_bd(T₃) ⟺ M ∈ D_bd(A)`, and by direct specialization of `3`-block cartesian gluing ([Claim 75](../CLAIMS.md#75-gluing-module-pairs-along-exact-functors-gives-fibre-products-of-ordinary-singular-and-perfectly-factoring-self-maps)) satisfies for all `F ∈ {I, E, S}` compatibly with `I → E → S`:*
   ```text
   F_{T₃}(Z_φ^{(3)}, Z_φ^{(3)})  ≃  fib( θ − 1 : F_A(M, M) ──► F_A(M, M) ),
   ```
   *where `θ` is the return automorphism of [Claim 74](../CLAIMS.md#74-the-mapping-torus-takes-the-fibre-of-the-return-map-on-ordinary-singular-and-perfectly-factoring-self-maps) (`θ(f) = φ ∘ Φ(f) ∘ φ⁻¹` on `Ext*_A(M, M)`). In particular, `I_{T₃}(Z_φ^{(3)}, Z_φ^{(3)}) = 0` iff `1` is not an eigenvalue of `θ` on `H*(I_A(M, M))`.*
2. *Define the `k`-linear map `δ : T₃ → T₃` to be **`id_W` on the `W` summand of `W₂ = A × W` and `0` on every diagonal block (`A₁, A₂, A₀`), on `W₁`, and on the `A` summand of `W₂`**. Then `δ ∈ Der_k(T₃)` is an algebra derivation, and under the degree-`1` Wang exact sequence*
   ```text
   0 ──► coker(θ − 1 : End_A(M) → End_A(M)) ──► Ext¹_{T₃}(Z_φ^{(3)}, Z_φ^{(3)}) ──► ker(θ − 1 : Ext¹_A(M, M) → Ext¹_A(M, M)) ──► 0,
   ```
   *the Atiyah/characteristic extension class `δ_{Z_φ^{(3)}} ∈ Ext¹_{T₃}(Z_φ^{(3)}, Z_φ^{(3)})` lies in `coker(θ − 1)` and represents `±[id_M]`. In particular, **`δ_{Z_φ^{(3)}} ≠ 0` if and only if `id_M ∉ (θ − 1)(End_A(M))`** — which holds over every field whenever `End_A(M) / rad End_A(M) ≅ k` (e.g. `End_A(M) ≅ k`), and for every nonzero `M` when `char k = 0`.*

*Proof.*
**(1):** Right `A`-projectivity of `W₁ = A ⊕ A` and `W₂ = A ⊕ W` gives `(H1)`, and left `(A × A)`-projectivity of `W₁ = (A, 0) ⊕ (0, A)` and `W₂ = (A, 0) ⊕ (0, W)` gives `(H2)`. Since `Φ₁(M) = (M, M)` and `Φ₂(M) = (M, ΦM)`, both `α₁ = (1, 1)` and `α₂ = (1, φ)` are `(A × A)`-isomorphisms, so `Z := Z_φ^{(3)}` is cartesian. By [Claim 75](../CLAIMS.md#75-gluing-module-pairs-along-exact-functors-gives-fibre-products-of-ordinary-singular-and-perfectly-factoring-self-maps), `RHom_{T₃}(Z, T₃)` is built from shifts/fibers of `RHom_A(M, A)`, `RHom_{A × A}((M, M), A × A)`, and `RHom_{A × A}((M, M), Wᵢ)` (which reduces to `RHom_A(M, A)` and `RHom_A(M, W)` with `_A W ∈ proj A` and `M ≅ ΦM`), so `Z ∈ D_bd(T₃) ⟺ M ∈ D_bd(A)`. Moreover, Corollary 2 of [2026-12-10-075348](2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md) identifies `F_{T₃}(Z, Z)` (`F ∈ {I, E, S}`) with
`fib( ψ₁ − ψ₂ : F_A(M, M) ⊕ F_A(M, M) ──► F_{A × A}((M, M), (M, M)) = F_A(M, M) ⊕ F_A(M, M) )`,
where `ψ₁(f₁) = (f₁, f₁)` and `ψ₂(f₂) = (f₂, θ(f₂))`, so `(ψ₁ − ψ₂)(f₁, f₂) = (f₁ − f₂, f₁ − θ(f₂))`. Projecting onto the first coordinate `f₁ − f₂` is degreewise surjective with kernel `f₂ = f₁`, on which the second coordinate is `(1 − θ)(f₁) = −(θ − 1)(f₁)`, yielding `F_{T₃}(Z, Z) ≃ fib(θ − 1)`.

**(2):** Because `W₁` and `W₂` sit in the radical-square-zero lower-left block `(e₀ T₃)(e₁ + e₂)` and `δ` vanishes on all three diagonal blocks, the only products in `T₃` that can meet `im(δ)` are `(0, a_R) · (0, w) = (0, a_R w)` and `(0, w) · a₂ = (0, w a₂)` (`a_R, a₂ ∈ A`, `w ∈ W`), on which `δ((0, a_R)(0, w)) = (0, a_R w) = δ(0, a_R)(0, w) + (0, a_R) δ(0, w)` and `δ((0, w) a₂) = (0, w a₂) = δ(0, w) a₂ + (0, w) δ(a₂)`. Thus `δ ∈ Der_k(T₃)`.

On `Z = Z_φ^{(3)}`, the Yoneda `1`-extension `0 → Z → E_δ → Z → 0` representing `δ_Z` has underlying vector space `Z ⊕ Z` with action `t · (z, z′) = (t z + δ(t) z′, t z′)`. Since `δ = 0` on `A₁, A₂, A₀, W₁`, and the `A`-summand of `W₂`, `E_δ` restricts trivially to `(M ⊕ M, M ⊕ M, (M ⊕ M, M ⊕ M))` with `α₁^{E_δ} = (1 ⊕ 1, 1 ⊕ 1)` and `α₂^{E_δ} = (1 ⊕ 1, [[φ, φ], [0, φ]])` (so `δ_Z` restricts to `0` in `Ext¹_A(M, M)` at both top blocks and therefore lies in the subspace `coker(θ − 1 : End_A(M) → End_A(M))`). Any splitting of `0 → Z → E_δ → Z → 0` over `T₃` corresponds to unipotent `A`-automorphisms `[[1, f₁], [0, 1]]` at block `1`, `[[1, f₂], [0, 1]]` at block `2`, and `([[1, g_L], [0, 1]], [[1, g_R], [0, 1]])` at block `0` (`f₁, f₂, g_L, g_R ∈ End_A(M)`) intertwining the four gluing maps:
- intertwining `α₁ = (1, 1)` forces `g_L = f₁` and `g_R = f₁`;
- intertwining the first component `1` of `α₂` forces `g_L = f₂`, hence `f₁ = f₂ = g_L = g_R =: f ∈ End_A(M)`;
- intertwining the second component `[[φ, φ], [0, φ]]` vs. `[[φ, 0], [0, φ]]` of `α₂` reads `[[1, f], [0, 1]] [[φ, 0], [0, φ]] = [[φ, φ], [0, φ]] [[1, Φ(f)], [0, 1]]`, i.e.,
  `f ∘ φ = φ ∘ Φ(f) + φ   ⟺   f = θ(f) + id_M   ⟺   (θ − 1)(−f) = id_M`.

By standard `3`-block cohomology calculation this identifies `δ_Z` (up to sign) with `[id_M] ∈ coker(θ − 1)` and proves `δ_Z = 0 ⟺ id_M ∈ (θ − 1)(End_A(M))`. When `End_A(M) / rad End_A(M) ≅ k`, the algebra automorphism `θ` preserves `rad End_A(M)` and acts as `id_k` on the quotient `k`, so `(θ − 1)(End_A(M)) ⊆ rad End_A(M) ∌ id_M` over any field. When `char k = 0` and `M ≠ 0`, `id_M ∉ (θ − 1)(End_A(M))` holds unconditionally: if `θ(f) − f = id_M` in a finite-dimensional unital `k`-algebra `E⁰ = End_A(M)`, then `(θ − 1)(f) = 1` implies `θ(f^m) = (f + 1)^m = f^m + m f^{m−1} + ⋯`, forcing `1, f, f², …` to be `k`-linearly independent by induction on degree (`char k = 0`), contradicting `dim_k E⁰ < ∞`. ∎

**Corollary 4 (A `16`-dimensional pure-boundary `S¹` seed from `3`-block cartesian gluing alone).** *Let `k` be any field containing an element `q ∈ k^×` of infinite multiplicative order (for example `q = 2` over `ℚ` or any characteristic-zero field). Apply Proposition 3 to `A = k[a]/(a²)`, `h ∈ Aut_k(A)` given by `h(a) = q a` (`W = Aʰ`), and the `1`-dimensional trivial module `M = k` (`a · 1 = 0`, `φ = id_k`). Then `T₃` is a `4`-vertex, `16`-dimensional algebra and `Z := Z_{id_k}^{(3)}` is a `4`-dimensional cartesian module satisfying:*
1. *`Ext*_{T₃}(Z, Z) = k ⊕ k · δ_Z` in degrees `0` and `1` (`H*(S¹; k)`), with `δ ∈ Der_k(T₃)`;*
2. *`Extⁿ_{T₃}(Z, T₃) = 0` for all `n ≥ 2` (`Z ∈ D_bd(T₃)`);*
3. *`RHom_{T₃}(Z, T₃) ⊗ᴸ_{T₃} Z = 0`, so `RHom_{T₃}(Z, Z) →~ RHom_{sg, T₃}(Z, Z)` in all degrees `ℤ`.*

*Consequently, in characteristic zero, feeding two copies of `(T₃, Z)` into the `3`-block join (`dim T_{join} = 416`, `dim X = 24`) and the universal `1`-vertex cubic killer (`dim L = 417² = 173,889`) constructs a Type II ARC counterexample without using a separate mapping-torus theorem.*

*Proof.* Over `A = k[a]/(a²)` (`a` in internal weight `1`), `A` is self-injective (`Ext^{>0}_A(k, A) = 0`, giving `Ext^{≥2}_{T₃}(Z, T₃) = 0` from the `RHom(Z, T₃)` fiber decomposition since `W₁, W₂` are projective-injective over `A × A`). On `Extⁿ_A(k, k) ≅ k` (`n ≥ 0`), `θ` acts by `q^{−n}` (`= 1` iff `n = 0`), so Proposition 3(1)–(2) gives `Ext*_{T₃}(Z, Z) = k ⊕ k · δ_Z` (`|δ_Z| = 1`). On `I_A(k, k) = Hom_A(k, A) ⊗ᴸ_A k = (k · a) ⊗ᴸ_A k`, `H^{−j} I_A(k, k) = Tor^A_j(k · a, k) ≅ k` (`j ≥ 0`) sits in internal weight `1 + j ≥ 1`, so `θ` acts by `q^{j+1} ≠ 1` for every `j ≥ 0`; hence `θ − 1` is bijective on `H*(I_A(k, k))` and `I_{T₃}(Z, Z) = 0`. Feeding `(T₃, Z)` into [Claim 39](../CLAIMS.md#39-iterated-joins-of-circle-modules) ([2026-12-05-205146](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md)) gives the `char 0` ARC counterexample. ∎

---

## Canonical implications

- Add **Claim 118** to [CLAIMS.md](../CLAIMS.md) recording the Morita lax `2`-pullback universal property of `3`-block gluing, the equivalence between `(H2)`, componentwise `perf(T)`, and dg singularity-category descent, and the `3`-block cartesian mapping torus with its universal `HH¹` derivation and `16`-dimensional `S¹` seed.
- Add a link to this note in the `Joins, topological gluing, and pure-boundary contractions` bullet of [LEDGER.md](../LEDGER.md).
