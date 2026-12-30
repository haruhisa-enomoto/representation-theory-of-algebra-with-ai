# Complete resolution of the `d = 2` trivial-extension problem, symmetric stratifying recollements, and Koszul–Tate compact stable objects

Date: 2026-12-06T16:59:36+09:00
Agent: Antigravity
Status: `proved/agent` for all general theorems, equivalences, and characteristic-zero constructions below (using `proved/literature` definitions and recollement inputs from Chen–Fang–Xi `arXiv:2211.08037v2` and Chen–Xi `arXiv:2208.14712v2`, and `proved/agent` inputs from Claims 102, 118, 119, 136). Independent audit and owner check are outstanding.

Throughout, `k` is an arbitrary field (characteristic zero only where explicitly stated for concrete witnesses), algebras are finite-dimensional associative unital `k`-algebras, modules are finite-dimensional left modules unless `Mod` (all left modules) or `op` (right modules) is written, and `D_k = Hom_k(-, k)`. For any finite-dimensional `k`-algebra `A` and `X, Y ∈ D^b(mod A)`, write

    F_A(X, Y) := RHom_A(X, A) ⊗^L_A Y,    O_A(X, Y) := RHom_A(X, Y),    S_A(X, Y) := RHom_{D_sg(A)}(X, Y)

for the canonical bivariant mapping triangle `F_A(X, Y) → O_A(X, Y) → S_A(X, Y) → F_A(X, Y)[1]` in `D(k)`, where `D_sg(A) = D^b(mod A) / per(A)`. For a symmetric algebra `E`, `mod̲ E ≃ D_sg(E)` carries suspension `[1] = Ω_E^{-1}` and Serre functor `[−1]`.

---

## 1. Complete resolution of the `d = 2` trivial-extension question

### 1.1. Auslander–Reiten duality and non-splitting of `τX ↠ X`

**Theorem 1.1 (Transpose–AR decomposition and non-splitting of `τX ↠ X`).** Let `B` be any finite-dimensional `k`-algebra over any field `k`, and let `X ∈ mod B` be a nonzero module with minimal projective resolution `⋯ → P_2 →^{d_2} P_1 →^{d_1} P_0 →^ε X → 0`. Write `(-)* := Hom_B(-, B) : mod B → mod B^op`, `ν := DB ⊗_B - ≅ D_k ∘ (-)*`, `Tr(X) := coker(d_1*)`, and `τX := D_k Tr(X)`.

1. There are canonical exact sequences in `mod B^op` and `mod B`, respectively:
   $$0 \longrightarrow \mathrm{Ext}_B^1(X, B) \xrightarrow{\;i\;} \mathrm{Tr}(X) \xrightarrow{\;\overline{d}_2^*\;} \mathrm{im}(d_2^*) \longrightarrow 0,$$
   $$\nu P_2 \xrightarrow{\;\alpha := D_k(\overline{d}_2^*)\;} \tau X \xrightarrow{\;q := D_k(i)\;} D_k\,\mathrm{Ext}_B^1(X, B) \longrightarrow 0,$$
   where `ker(q) = im(α) = D_k(im d_2*)`. For every `Y ∈ mod B`, postcomposition with `α` fits into the exact Auslander–Reiten sequence
   $$\mathrm{Hom}_B(Y, \nu P_2) \xrightarrow{\;\alpha_*\;} \mathrm{Hom}_B(Y, \tau X) \longrightarrow D_k\,\mathrm{Ext}_B^1(X, Y) \longrightarrow 0,$$
   and `q_* : Hom_B(Y, τX) → Hom_B(Y, D_k Ext¹_B(X, B))` vanishes on `im(α_*)`, factoring as the `k`-dual `D_k(ev^1_{X, Y})` of the evaluation pairing `ev^1_{X, Y} : Ext¹_B(X, B) ⊗_B Y → Ext¹_B(X, Y)`.
2. If `Hom_B(X, B) = 0`, then `0 → P_0* →^{d_1*} P_1* → Tr(X) → 0` is exact; hence `pd_{B^op}(Tr X) ≤ 1` and `id_B(τX) ≤ 1`.
3. Suppose `Ext¹_B(X, X) = 0` and there exists an isomorphism `φ : D_k Ext¹_B(X, B) →^~ X` in `mod B` (no vanishing of `Hom_B(X, B)` or `Ext^{≥2}_B(X, B)` is needed). Then:
   - every morphism `X → τX` factors through the injective module `νP_2` via `α` (`Hom̄_B(X, τX) = 0`) and is annihilated by `q`;
   - `(φ ∘ q)_* : Hom_B(X, τX) → End_B(X)` is **identically zero**, the connecting map `δ : End_B(X) ↪ Ext¹_B(X, D_k(im d_2*))` is **injective**, and the short exact sequence
     $$0 \longrightarrow D_k(\mathrm{im}\,d_2^*) \longrightarrow \tau X \xrightarrow{\;\varphi \circ q\;} X \longrightarrow 0$$
     is **non-split** (representing `δ(id_X) ≠ 0`). In particular, `d_2* ≠ 0`, `pd_B X ≥ 2`, `dim_k τX > dim_k X` strictly, and `τX ≇ X` (even when `X` is injective).

**Proof.** *(1)* In the dualized resolution `0 → X* → P_0* →^{d_1*} P_1* →^{d_2*} P_2* → ⋯`, we have `Tr(X) = P_1* / im(d_1*)`. Since `d_2* ∘ d_1* = 0`, `d_2*` factors uniquely through `π : P_1* ↠ Tr(X)` as `d̄_2* : Tr(X) → P_2*` with `im(d̄_2*) = im(d_2*)` and `ker(d̄_2*) = ker(d_2*)/im(d_1*) = Ext¹_B(X, B)`. Applying `D_k` to `0 → Ext¹_B(X, B) →^i Tr(X) →^{d̄_2*} P_2*` yields `νP_2 →^α τX →^q D_k Ext¹_B(X, B) → 0` with `ker(q) = im(α) = D_k(im d_2*)`.

For any `Y ∈ mod B`, naturality of `P* ⊗_B Y →^~ Hom_B(P, Y)` (`f ⊗ y ↦ (p ↦ f(p)y)`) on `P ∈ proj(B)` identifies `Tr(X) ⊗_B Y = coker(d_1* ⊗ 1_Y)` with `coker(Hom_B(d_1, Y))`, and `d̄_2* ⊗ 1_Y : Tr(X) ⊗_B Y → P_2* ⊗_B Y` with the map induced by `Hom_B(d_2, Y)`. Hence
$$0 \longrightarrow \mathrm{Ext}_B^1(X, Y) \longrightarrow \mathrm{Tr}(X) \otimes_B Y \xrightarrow{\overline{d}_2^* \otimes 1_Y} P_2^* \otimes_B Y$$
is exact, with the left inclusion precomposed with `Ext¹_B(X, B) ⊗_B Y →^{i ⊗ 1_Y} Tr(X) ⊗_B Y` equal to `ev^1_{X, Y}`. Dualizing by `D_k` and using `D_k(U ⊗_B Y) ≅ Hom_B(Y, D_k U)` yields exactness of `Hom_B(Y, νP_2) →^{α_*} Hom_B(Y, τX) → D_k Ext¹_B(X, Y) → 0`, and since `q ∘ α = 0`, `q_*` kills `im(α_*)` and induces `D_k(ev^1_{X, Y})`.

*(2)* Since `ker(d_1*) = X* = Hom_B(X, B) = 0`, `0 → P_0* →^{d_1*} P_1* → Tr(X) → 0` is a projective resolution of `Tr(X)` in `mod B^op`, and applying `D_k` gives an injective coresolution `0 → τX → νP_1 → νP_0 → 0` in `mod B`.

*(3)* Setting `Y = X` in (1) with `Ext¹_B(X, X) = 0` shows `α_* : Hom_B(X, νP_2) → Hom_B(X, τX)` is surjective. Since `νP_2` is injective and `q ∘ α = 0`, every `g ∈ Hom_B(X, τX)` factors through `νP_2` (`Hom̄_B(X, τX) = 0`) and satisfies `q ∘ g = 0`. Applying `Hom_B(X, -)` to `0 → D_k(im d_2*) → τX →^{φ ∘ q} X → 0` gives
$$0 \longrightarrow \mathrm{Hom}_B\big(X, D_k(\mathrm{im}\,d_2^*)\big) \longrightarrow \mathrm{Hom}_B(X, \tau X) \xrightarrow{(\varphi \circ q)_* = 0} \mathrm{End}_B(X) \xrightarrow{\;\delta\;} \mathrm{Ext}_B^1\big(X, D_k(\mathrm{im}\,d_2^*)\big).$$
Since `X ≠ 0`, `δ(id_X) ≠ 0`, so the sequence does not split and `D_k(im d_2*) ≠ 0`, forcing `d_2* ≠ 0`, `pd_B X ≥ 2`, and `dim_k τX = dim_k X + dim_k D_k(im d_2*) > dim_k X`. ∎

---

### 1.2. Bivariant singularity doubling and universal reduction of `d = 2` seeds to ARC

**Theorem 1.2 (Bivariant doubling, universal syzygy ARC witness, and identity of `Cone(t)`).** Let `B` be any finite-dimensional `k`-algebra over any field `k`, and let `X ∈ mod B` be a nonzero module satisfying `RHom_B(X, B) ≃ D_k X[−1]` in `D(B^op)` (equivalently, `DB ⊗^L_B X ≃ X[1]` in `D(B)`).

1. *(Bivariant duality and singularity doubling.)* For every `Y ∈ D^b(mod B)`, there is a functorial isomorphism in `D(k)`:
   $$F_B(X, Y) \;\simeq\; D_k\big(O_B(Y, X)\big)[-1], \qquad H^n\big(F_B(X, Y)\big) \;\cong\; D_k\,\mathrm{Ext}_B^{1-n}(Y, X) \quad (n \in \mathbb{Z}).$$
   If `Ext¹_B(X, X) = 0`, then `I_{proj, B}(X) = 0` and the bivariant triangle `F_B(X, X) → O_B(X, X) → S_B(X, X)` yields a canonical short exact sequence
   $$0 \longrightarrow \mathrm{End}_B(X) \xrightarrow{\;Q\;} \mathrm{End}_{D_{\mathrm{sg}}(B)}(X) \longrightarrow D_k\,\mathrm{End}_B(X) \longrightarrow 0,$$
   so `dim_k End_{D_sg(B)}(X) = 2 dim_k End_B(X)`. If moreover `End_B(X) = k` and `Ext^i_B(X, X) = 0` for all `i ≥ 1`, then `S_B(X, X)` has cohomology concentrated exclusively in degree `0` of dimension `2` (`Hom_{D_sg(B)}(X, X[n]) = 0` for all `n ≠ 0`, `dim_k End_{D_sg(B)}(X) = 2`).
2. *(Universal reduction to ARC on `B` and identification of the `d = 2` cone.)* Assume `End_B(X) = k`, `Ext^i_B(X, X) = 0` for all `i ≥ 1`, and `RHom_B(X, B) ≃ D_k X[−1]` in `D(B^op)`. Let `0 → M → P_0 → X → 0` be a short exact sequence in `mod B` with `P_0 ∈ proj(B)` (for instance `M = Ω¹_B X`). Then:
   - `(B, M)` is a **nonprojective ARC counterexample over `B` itself**: `Ext^n_B(M, M ⊕ B) = 0` for all `n ≥ 1`, `Tor_n^B(M*, M) = 0` for all `n ≥ 1`, `M* ⊗_B M →^~ I_{proj, B}(M)`, and `End̲_B(M) ≅ End_{D_sg(B)}(X)` has dimension `2`;
   - over the symmetric trivial extension `E := B ⋉ DB`, the module `M̃ := E ⊗_B M ≃ E ⊗^L_B M` is a nonprojective TC2 witness (`Ext^{>0}_E(M̃, M̃) = 0`) with `dim_k End̲_E(M̃) = 2`, and in `mod̲ E ≃ D_sg(E)` the `d = 2` cone `C := Cone(t : X → Ω_E^{-2} X)` of [the trivial-extension cone reduction](2026-11-18-095710-polynomial-cohomology-and-trivial-extension-cone-reduction.md) satisfies
     $$C \;\simeq\; (E \otimes_B^{\mathbb{L}} X)[1] \;\cong\; \Omega_E^{-2}\big(E \otimes_B M\big) \quad \text{in } \underline{\mathrm{mod}}\,E.$$

**Proof.** *(1)* Let `P_• → X` and `Q_• → Y` be bounded-above projective resolutions in `mod B`. Termwise `k`-duality `D_k(DB ⊗_B P_n) ≅ Hom_B(P_n, B)` gives `D_k(DB ⊗^L_B X) ≃ RHom_B(X, B)`, so `RHom_B(X, B) ≃ D_k X[−1]` in `D(B^op)` iff `DB ⊗^L_B X ≃ X[1]` in `D(B)`. Next, `F_B(X, Y) = RHom_B(X, B) ⊗^L_B Y ≃ (D_k X ⊗^L_B Y)[−1]`. For each `Q_m ∈ proj(B)`, `D_k(D_k X ⊗_B Q_m) ≅ Hom_B(Q_m, D_k D_k X) ≅ Hom_B(Q_m, X)`, so `D_k(D_k X ⊗_B Q_•) ≅ Hom^•_B(Q_•, X) ≃ O_B(Y, X)`. Degreewise finite-dimensionality over `k` yields `D_k X ⊗^L_B Y ≃ D_k(O_B(Y, X))`, proving `F_B(X, Y) ≃ D_k(O_B(Y, X))[−1]` and `H^n(F_B(X, Y)) ≅ D_k Ext^{1−n}_B(Y, X)`.

Setting `Y = X`, `H^0(F_B(X, X)) ≅ D_k Ext¹_B(X, X)`, `H^1(F_B(X, X)) ≅ D_k End_B(X)`, and `H^n(F_B(X, X)) = 0` for `n ≥ 2`. When `Ext¹_B(X, X) = 0`, the cohomology sequence of `F_B(X, X) → O_B(X, X) → S_B(X, X) → F_B(X, X)[1]` in degrees `0` and `1` is
$$0 = D_k\,\mathrm{Ext}_B^1(X, X) \longrightarrow \mathrm{End}_B(X) \xrightarrow{\;Q\;} \mathrm{End}_{D_{\mathrm{sg}}(B)}(X) \longrightarrow D_k\,\mathrm{End}_B(X) \longrightarrow \mathrm{Ext}_B^1(X, X) = 0.$$
Since `I_{proj, B}(X) ⊆ ker(Q) = 0`, `I_{proj, B}(X) = 0` and `dim_k End_{D_sg(B)}(X) = 2 dim_k End_B(X)`. When `End_B(X) = k` and `Ext^{>0}_B(X, X) = 0`, `O_B(X, X) ≃ k` and `F_B(X, X) ≃ k[−1]`, giving `H^n(S_B(X, X)) = 0` for all `n ≠ 0` and `dim_k H^0(S_B(X, X)) = 2`.

*(2)* Applying `RHom_B(-, B)` to `0 → M → P_0 → X → 0` gives `D_k X[−1] → P_0* → RHom_B(M, B) → D_k X` in `D(B^op)`, yielding `Ext^n_B(M, B) = 0` for all `n ≥ 1` and `0 → P_0* → M* → D_k X → 0` in `mod B^op`. Thus `RHom_B(M, B) ≃ M*` in degree `0`, so `F_B(M, M) ≃ M* ⊗^L_B M` satisfies `H^n(F_B(M, M)) = 0` for all `n ≥ 1` and `H^0(F_B(M, M)) = M* ⊗_B M`. In `D_sg(B)`, `M ≅ X[−1]`, so `S_B(M, M) ≃ S_B(X, X)` has `H^{\neq 0}(S_B(M, M)) = 0` and `H^0(S_B(M, M)) ≅ End_{D_sg(B)}(X)` of dimension `2`. From `F_B(M, M) →^{ev} O_B(M, M) → S_B(M, M) → F_B(M, M)[1]`:
- for `n ≥ 1`: `0 = H^n(F_B(M, M)) → Ext^n_B(M, M) → H^n(S_B(M, M)) = 0`, so `Ext^n_B(M, M) = 0`;
- for `n ≤ −1`: `0 = H^{n−1}(S_B(M, M)) → H^n(F_B(M, M)) → H^n(O_B(M, M)) = 0`, so `Tor_{-n}^B(M*, M) = H^n(F_B(M, M)) = 0`;
- for `n = 0`: `0 = H^{−1}(S_B(M, M)) → M* ⊗_B M →^{H^0(ev)} End_B(M) → End_{D_sg(B)}(M) → 0`, giving `M* ⊗_B M →^~ I_{proj, B}(M)` and `End̲_B(M) →^~ End_{D_sg(B)}(M) ≅ End_{D_sg(B)}(X)` of dimension `2 ≠ 0`, so `M ∉ proj(B)` violates ARC over `B`.

Now set `E = B ⋉ DB`. Since `D_k Tor_n^B(DB, M) ≅ Ext^n_B(M, B) = 0` for `n ≥ 1`, `E ⊗^L_B M ≃ E ⊗_B M = M̃`, and by [non-Gorenstein symmetric transfer](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md) Theorem 1(2), `Ext^n_E(M̃, M̃) ≅ Ext^n_B(M, M) ⊕ D_k H^{−n}(F_B(M, M)) = 0` for all `n ≥ 1`. Applying `E ⊗^L_B -` to `0 → M → P_0 → X → 0` gives `E ⊗_B M → E ⊗_B P_0 → E ⊗^L_B X → (E ⊗_B M)[1]`, so `E ⊗^L_B X ≅ (E ⊗_B M)[1]` in `mod̲ E`. Rotating the defining triangle `X[1] → E ⊗^L_B X → X →^t X[2]` gives `X →^t X[2] → (E ⊗^L_B X)[1] → X[1]`, hence `C = Cone(t) ≃ (E ⊗^L_B X)[1] ≅ Ω_E^{-2}(E ⊗_B M)` in `mod̲ E`, with `dim_k End̲_E(M̃) = dim_k End̲_E(C) = 2`. ∎

---

### 1.3. Explicit construction of `d = 2` seeds in all four regimes

**Theorem 1.3 (Existence of simple/non-simple, injective/non-injective, semisimple/local `d = 2` seeds).** Let `k` be any field over which there exists a finite-dimensional `k`-algebra `C` with a `1`-dimensional simple left module `T` satisfying `RHom_C(T, T) ≃ k` and `RHom_C(T, C) = 0`. Then connected split basic finite-dimensional `k`-algebras `B` and modules `X ∈ mod B` satisfying all `d = 2` seed hypotheses

    End_B(X) = k,    Ext^i_B(X, X) = 0  (∀ i ≥ 1),    RHom_B(X, B) ≃ D_k X[−1]  in D(B^op)

exist in each of the following four regimes:

1. **(Simple injective `X`, semisimple `End_{D_sg(B)}(X) ≅ k × k`):** Set `R_{ss} := C_1 × C_2` (`C_1 = C_2 = C`), `L_{ss} := T_1 ⊕ T_2`, and `B_{ss} := [C_1 × C_2  T_1 ⊕ T_2 ; 0  k]` (`dim_k B_{ss} = 413`, `11` simples), with `X := S_g = D_k(e_g B_{ss})` at the source vertex `g`. Then `X` is `1`-dimensional simple injective and `X ≅ T_1[1] ⊕ T_2[1]` in `D_sg(B_{ss})`, so `End_{D_sg(B_{ss})}(X) ≅ k × k`.
2. **(Simple injective `X`, local `End_{D_sg(B)}(X) ≅ k[η]/(η²)`, indecomposable `d = 2` cone witness):** Set `R_{loc} := C ⊗_k k[η]/(η²)`, `L_{loc} := T boxtimes k[η]/(η²)`, and `B_{loc} := [R_{loc}  L_{loc} ; 0  k]` (`dim_k B_{loc} = 413`, `6` simples), with `X := S_g = D_k(e_g B_{loc})`. Then `X` is `1`-dimensional simple injective, `X ≅ L_{loc}[1]` is indecomposable in `D_sg(B_{loc})` with `End_{D_sg(B_{loc})}(X) ≅ k[η]/(η²)`, and over `E_{loc} := B_{loc} ⋉ D B_{loc}` (`dim_k E_{loc} = 826`, `6` simples), `Cone(t : S_g → Ω^{-2} S_g) ≅ Ω^{-2}(E_{loc} ⊗_{B_{loc}} L_{loc})` is **indecomposable** in `mod̲ E_{loc}` with stable endomorphism algebra `k[η]/(η²)`.
3. **(Simple non-injective `X`):** Form the one-point source extension `B̃_{sni} := [B_{ss}  B_{ss} e_g / T_2 ; 0  k]` (`dim_k B̃_{sni} = 416`, `12` simples) with `X := S_g`; then `dim_k X = 1 < 2 = dim_k I_{B̃_{sni}}(X)`.
4. **(Non-simple, non-injective `X` of dimension `2`):** Let `A_0 := k(1 →^γ 2)` (`γ ∈ e_2 A_0 e_1`, `dim_k A_0 = 3`), let `M = M_1 ⊕ M_2` be the `(R_{ss}, A_0)`-bimodule with `M_1 = T_1 ⊕ T_2`, `M_2 = T_1`, and `(·γ) : T_1 ↪ T_1 ⊕ T_2` the first-summand inclusion, set `B_{ns} := [R_{ss}  M ; 0  A_0]` (`dim_k B_{ns} = 416`, `12` simples), and adjoin a source along `U_1 := B_{ns} e_1 / T_2` to obtain `B̃_{nsni} := [B_{ns}  U_1 ; 0  k]` (`dim_k B̃_{nsni} = 420`, `13` simples) with `X := A_0 e_1` inflated to `B̃_{nsni}` (`dim_k X = 2` non-simple, `dim_k I_{B̃_{nsni}}(X) = 3 > 2` non-injective).

**Proof.** *(1) & (2)* Let `R` be a finite-dimensional `k`-algebra and `L ∈ mod R` satisfy `RHom_R(L, R) = 0`, `Ext^{>0}_R(L, L) = 0`, and `dim_k End_R(L) = 2`. In (1), `R = C_1 × C_2` and `L = T_1 ⊕ T_2` satisfy `RHom_R(L, R) = 0` and `RHom_R(L, L) ≃ k × k`, with `g` connecting `C_1` and `C_2`. In (2), `H := k[η]/(η²)` is projective over itself, so Künneth on `R_{loc} = C ⊗_k H` and `L_{loc} = T boxtimes H` gives `RHom_{R_{loc}}(L_{loc}, R_{loc}) ≃ RHom_C(T, C) ⊗_k H = 0` and `RHom_{R_{loc}}(L_{loc}, L_{loc}) ≃ k[η]/(η²)`.

In both cases, set `B := [R  L ; 0  k]` with source idempotent `e_g` and `e_R := 1 − e_g`. Because `g` is a source (`e_g B e_R = 0`, `e_g B e_g = k`), `X := S_g ≅ D_k(e_g B)` is `1`-dimensional simple injective, so `RHom_B(S_g, S_g) ≃ k`. Moreover `B e_R = R` as a left `B`-module, so a projective resolution `Q_• → L` in `mod R` splices with `0 → L → B e_g → S_g → 0` to resolve `S_g` over `B`. Decomposing `B = B e_R ⊕ B e_g`:
- `Hom_B(B e_g, B e_R) = 0` and `Ext^n_R(L, R) = 0` (`n ≥ 0`), so `RHom_B(S_g, B e_R) = 0`;
- `Hom_B(B e_g, B e_g) = k · id` maps via `1 ↦ id_L ≠ 0` into `RHom_R(L, L) ≃ End_R(L)[0]`, giving `Hom_B(S_g, B e_g) = 0`, `Ext¹_B(S_g, B e_g) ≅ End_R(L)/(k · id_L) ≅ k`, and `Ext^{≥2}_B(S_g, B e_g) = 0`.
Right multiplication by `e_R` kills `Ext¹_B(S_g, B)`, so `Ext¹_B(S_g, B) ≅ S_g^op ≅ D_k S_g` in `mod B^op`, and truncation `τ_{≤1}` gives `RHom_B(S_g, B) ≃ D_k S_g[−1]` in `D(B^op)`. For `L` over `B`, `RHom_B(L, B e_R) = 0` and `RHom_B(L, B e_g) ≃ End_R(L)` supported at `g`, so `F_B(L, L) = 0` (`e_g L = 0`) and `End_{D_sg(B)}(S_g) ≅ End_{D_sg(B)}(L) ≅ End_R(L)` as algebras (`k × k` in (1), `k[η]/(η²)` in (2)). In (2), adjunction gives `End_{E_{loc}}(E_{loc} ⊗_{B_{loc}} L_{loc}) ≅ End_{B_{loc}}(L_{loc}) ⋉ D_k H^0(F_{B_{loc}}(L_{loc}, L_{loc})) ≅ k[η]/(η²)`, a local `2`-dimensional algebra, forcing `End̲_{E_{loc}}(Cone(t)) ≅ k[η]/(η²)` and indecomposability.

*(3)* In `B̃_{sni} = [B_{ss}  U_0 ; 0  k]` (`U_0 = B_{ss} e_g / T_2`), `u` is a source, preserving `RHom_{B̃_{sni}}(S_g, S_g) ≃ k` and `RHom_{B̃_{sni}}(S_g, B̃_{sni} e_{old}) ≃ S_g^op[−1]`, while `RHom_{B̃_{sni}}(S_g, B̃_{sni} e_u) ≃ RHom_{B_{ss}}(S_g, U_0) = Cone(k →^~ RHom_{R_{ss}}(T_1 ⊕ T_2, T_1)) = 0`, and `dim_k(e_g B̃_{sni}) = 2 > 1 = dim_k S_g`.

*(4)* Over `A_0 = k(1 →^γ 2)`, `X = A_0 e_1` (`0 → S_2 → X → S_1 → 0`, `dim_k X = 2`) has `D_k X →^~ e_2 A_0` in `mod A_0^op`. On `B_{ns} = [R_{ss}  M ; 0  A_0]`, `0 → T_1 ⊕ T_2 → B_{ns} e_1 → X → 0` splices with `Q_•^{(1)} ⊕ Q_•^{(2)}` to resolve `X`, giving `RHom_{B_{ns}}(X, X) ≃ k`, `RHom_{B_{ns}}(X, B_{ns} e_{R_{ss}}) = 0`, `RHom_{B_{ns}}(X, B_{ns} e_1) ≃ ((k ⊕ k)/k(1, 1))[−1]`, and `RHom_{B_{ns}}(X, B_{ns} e_2) ≃ (k · (1, 0))[−1]`, with `(·γ)` sending `(1, 0) ↦ (1, 0)̄ ≠ 0`; hence `RHom_{B_{ns}}(X, B_{ns}) ≃ e_2 A_0[−1] ≅ D_k X[−1]`. Adjoining the source `u` along `U_1 = B_{ns} e_1 / T_2` (`dim_k U_1 = 3`) satisfies `RHom_{B̃_{nsni}}(X, B̃_{nsni} e_u) ≃ Cone(k →^~ RHom_{R_{ss}}(T_1 ⊕ T_2, T_1)) = 0` while raising `dim_k I_{B̃_{nsni}}(X) = dim_k(e_2 B_{ns}) + dim_k(e_2 U_1) = 3 > 2`. ∎

---

## 2. Symmetric stratifying ideals, mirror–trivial-extension commutation, and `(-1)`-CY presilting recollements

### 2.2. General bivariant characterization of symmetric stratifying ideals and recollements

**Theorem 2.3 (Bivariant characterization, symmetric corner descent, and recollement gluing theorem).** Let `(E, τ)` be a finite-dimensional symmetric `k`-algebra over any field `k`, let `e = e² ∈ E` be an idempotent, and set `f := 1 − e`, `I := E e E`, `A := e E e`, `Q := E / I ≅ f E f / f I f`, and `W := e E f ∈ mod A`.

1. **(Bivariant characterization of stratifying ideals):** Both `A = e E e` and `f E f` are symmetric under `τ`, `τ` identifies `f E e →^~ D_k W` in `mod A^op`, and on `(f, f)` the multiplication map `μ : E e ⊗^L_A e E → I` is identified with
   $$\mu_{f, f} : F_A(W, W) \;\simeq\; D_k\big(O_A(W, W)\big) \longrightarrow f I f$$
   (while `μ` is unconditionally an isomorphism on `(e, e)`, `(e, f)`, and `(f, e)`). Consequently:
   - `I = E e E` is `2$-idempotent (`E e ⊗_A e E →^~ I`) **iff** right multiplication `ρ : (f E f)^op → End_A(W)`, `b ↦ (w ↦ w b)`, is **surjective** (`⟺ dim_k(f I f) = dim_k End_A(W)`).
   - `I = E e E` is **stratifying** (`E e ⊗^L_A e E →^~ I`) **iff** `ρ : (f E f)^op → End_A(W)` is **surjective** AND `W = e E f` is **self-orthogonal** over `A = e E e` (`Ext^n_A(W, W) = 0` for all `n ≥ 1`, i.e., `W` is `(−1)`-CY presilting in `mod̲ A`).
2. **(Symmetric corner descent and isotropic degeneracy):** Suppose `E` is indecomposable and `I = E e E` is a nontrivial stratifying ideal (`0 ≠ I ≠ E`). Then:
   - `W = e E f` is **nonprojective** over `A = e E e`, so **both `(E, Q)` and a connected block of the strictly smaller symmetric corner `(e E e, e E f)` violate symmetric Tachikawa II** (and fail `(Fg)`). In particular, every vertex-minimal or dimension-minimal symmetric TC2 counterexample over `k` has stratified dimension `sd = 0`.
   - `ker(ρ) = (f I f)^{⊥_τ} ⊆ f E f`, `ρ(f I f) = I_{proj, A}(W)^op`, and `dim_k(f I f ∩ (f I f)^{⊥_τ}) = dim_k End̲_A(W) ≥ 1`, with `ρ` descending to a surjection `Q ↠ End̲_A(W)^op`.
3. **(Anatomy of the recollement and singularity Verdier quotient):** When `I = E e E` is stratifying in `E`, in the standard recollement `D(Mod Q) →^{i_*} D(Mod E) →^{j* = e(-)} D(Mod A)`:
   - For every `X ∈ D^b(mod A)`, decomposing along `1 = e + f` identifies `j_!(X) = E e ⊗^L_A X ≃ [X ; F_A(W, X)]` and `j_*(X) = RHom_A(e E, X) ≃ [X ; O_A(W, X)]`, with norm map `N_j : j_!(X) → j_*(X)` equal to `id_X` on `e` and `ev_{W, X} : F_A(W, X) → O_A(W, X)` on `f`. Hence
     $$\mathrm{Cone}\big(j_!(X) \xrightarrow{\;N_j\;} j_*(X)\big) \;\simeq\; i_* i^* j_*(X) \;\simeq\; i_*\big(S_A(W, X)\big),$$
     identifying `S_A(W, -)` with the derived gluing functor `i* j_* ≃ i^! j_![1]`.
   - On bounded derived and singularity categories, `e(-)` induces triangle equivalences
     $$\frac{D^b(\mathrm{mod}\,E)}{i_* D^b(\mathrm{mod}\,Q)} \;\xrightarrow{\;\sim\;}\; D^b(\mathrm{mod}\,A), \qquad \frac{\underline{\mathrm{mod}}\,E}{\pi_{\mathrm{sg}}\big(i_* D^b(\mathrm{mod}\,Q)\big)} \;\xrightarrow{\;\sim\;}\; \frac{\underline{\mathrm{mod}}\,A}{\mathrm{thick}_{\underline{\mathrm{mod}}\,A}(W)}.$$
4. **(`0$-CY obstruction for arbitrary derived recollements):** For **any** (not necessarily standard) nontrivial recollement `D(Mod R_1) ⇄ D(Mod E) ⇄ D(Mod R_2)` (`R_1 ≠ 0`, `R_2 ≠ 0`) of an indecomposable symmetric `k`-algebra `E` by finite-dimensional `k`-algebras `R_1, R_2`, the right-hand algebra `R_2` is **symmetric of infinite global dimension** (never semisimple or of finite global dimension).

**Proof.** *(1)* Restricting `τ` shows `(A, τ|_A)` and `(f E f, τ|_{f E f})` are symmetric and `f E e →^~ D_k W` (`φ ↦ (w ↦ τ(φ w))`). Since `A ≅ D_k A` in `mod A^e`, `f E e ⊗^L_A X ≅ D_k W ⊗^L_A X ≃ F_A(W, X) ≃ D_k(O_A(X, W))` with `H^{−n}(F_A(W, X)) ≅ D_k Ext^n_A(X, W)`. On `(e, e)`, `(e, f)`, `(f, e)`, `E e ⊗^L_A e E` maps isomorphically onto `A`, `W`, `f E e`. On `(f, f)`, `Tor_{>0}^A(E e, e E) = 0 ⟺ Ext^{>0}_A(W, W) = 0`, while in degree `0` the composite `μ̃_{f, f} : f E e ⊗_A e E f →^{μ_{f, f}} f I f ↪ f E f` dualizes under `τ` (`τ((φ w) b) = τ(φ(w b))`) to `ρ : (f E f)^op → End_A(W)`. Since `μ_{f, f}` is surjective onto `f I f`, `μ_{f, f}` is an isomorphism iff `μ̃_{f, f}` is injective iff `D_k(μ̃_{f, f}) = ρ` is surjective.

*(2)* If `W ∈ proj(A)`, then `I ≅ E e ⊗_A e E ∈ add(_E E e) ⊆ proj(E) = inj(E)`, splitting `E = I ⊕ Q` with `Hom_E(I, Q) = 0 = Hom_E(Q, I)` by symmetry, contradicting indecomposability of `E` and `0 ≠ I ≠ E`. Hence `W ∉ proj(A)` with `Ext^{>0}_A(W, W) = 0`, and `Ext^{>0}_E(Q, Q) ≅ Ext^{>0}_Q(Q, Q) = 0` with `Q ∉ proj(E)` (`arXiv:2211.08037v2` line 1268). Moreover `ρ(φ w_0)(w) = (w φ) w_0` factors through `A`, giving `ρ(f I f) = I_{proj, A}(W)^op`, `ker(ρ) = (f I f)^{⊥_τ}`, and `dim_k(f I f ∩ (f I f)^{⊥_τ}) = dim_k(f I f) − dim_k ρ(f I f) = dim_k End_A(W) − dim_k I_{proj, A}(W) = dim_k End̲_A(W) ≥ 1`.

*(3)* Decomposing `j_!(X) = E e ⊗^L_A X` and `j_*(X) = RHom_A(e E, X)` along `e, f` gives `[X ; F_A(W, X)]` and `[X ; O_A(W, X)]`, with `N_j` equal to `id_X` on `e` and `ev_{W, X}` on `f`, so `Cone(N_j) ≃ i_* i^* j_*(X) ≃ i_*(S_A(W, X))`. By Miyachi's localization theorem for the exact Serre quotient `e(-) : mod E → mod E / mod Q →^~ mod A` and full faithfulness of `i_* : D^b(mod Q) →^~ D^b_{mod Q}(mod E)` (from stratifying `I`), `D^b(mod E)/i_* D^b(mod Q) →^~ D^b(mod A)` sends `per(E) = thick(E e ⊕ E f)` onto `thick(A ⊕ W)`, yielding the Verdier quotient equivalence on `mod̲`.

*(4)* In any recollement with `R_1, R_2 ≠ 0`, `j^* = j^!` commutes with coproducts, so `T_2 := j_!(R_2) ∈ per(E)` satisfies `End_{per(E)}(T_2) ≅ R_2^op` and `Hom_{per(E)}(T_2, T_2[≠ 0]) = 0`. By `0`-CY Serre duality on `per(E)`, `R_2^op ≅ D_k(R_2^op)` as bimodules, so `R_2` is symmetric. If `gl.dim R_2 < ∞`, symmetry forces `R_2` to be semisimple, so `Z ↦ RHom_E(T_2, Z) ⊗^L_{R_2^op} T_2` is an exact right adjoint to `𝒜 := thick_{per(E)}(T_2) ↪ per(E)` over any field `k`. By `0`-CY duality `Hom_{per(E)}(𝒜^⊥, 𝒜) = 0`, giving `per(E) = 𝒜 ⊕ 𝒜^⊥`; indecomposability of `E` and `𝒜 ≠ 0` force `𝒜^⊥ = 0` and `R_1 = 0`, a contradiction. ∎

---

### 2.3. Anatomy of `(−1)`-CY presilting subcategories and Koszul–Tate description of Chen–Xi's compact stable objects

**Theorem 2.4 (`(−1)`-CY presilting non-admissibility, strict formality, and Chen–Xi's compact objects).** Let `A` be any finite-dimensional symmetric `k`-algebra over any field `k`, and let `W ∈ mod̲ A` be a nonzero `(−1)`-CY presilting object (`Ext^n_A(W, W) = 0` for all `n ≥ 1`).

1. **(Total non-admissibility in `mod̲ A`):** The thick subcategory `𝒫 := thick_{mod̲ A}(W) ↪ mod̲ A` admits **neither a right adjoint nor a left adjoint**; neither `(𝒫^⊥, 𝒫)` nor `(^⊥𝒫, 𝒫)` is a semi-orthogonal decomposition of `mod̲ A`.
2. **(Strict formality over every field when `End̲_A(W) = k`):** For any dg enhancement of `mod̲ A` (and `Mod̲ A`), `ℰ_W := RHom_{Mod̲ A}(W, W)` is quasi-isomorphic to a two-term dg algebra in degrees `−1` and `0`. When `End̲_A(W) = k`, `ℰ_W` is **strictly formal** over `k`, quasi-isomorphic to `Λ_{-1} := k[t]/(t²)` (`|t| = −1`, `d = 0`), inducing triangle equivalences
   $$\Phi = \mathrm{RHom}_{\underline{\mathrm{Mod}}\,A}(W, -) : \mathrm{Loc}_{\underline{\mathrm{Mod}}\,A}(W) \;\xrightarrow{\;\sim\;}\; D(\Lambda_{-1}), \qquad \mathrm{thick}_{\underline{\mathrm{mod}}\,A}(W) \;\xrightarrow{\;\sim\;}\; \mathrm{per}(\Lambda_{-1}),$$
   and for all `X, Y ∈ mod̲ A` an exact silting-reduction triangle `S_A(X, W) ⊗^L_{Λ_{-1}} S_A(W, Y) → S_A(X, Y) → RHom_{mod̲ A / thick(W)}(X, Y) →`.
3. **(Koszul–Tate identification of Chen–Xi's non-finite compact objects):** Assume `End̲_A(W) = k` (as holds for `(A_{384}, M̃_{208})`), and set `Γ_{gendo} := End_A(A ⊕ W)^op` (e.g. `B_{913}`) and `𝒞 := 𝒢/[A ⊕ W] ≃ Γ_{gendo}-GProj̲` as in Chen–Xi (`arXiv:2208.14712v2` Lemma 4.2 & Section 5). Under `Φ : Loc_{Mod̲ A}(W) →^~ D(Λ_{-1})`:
   - Chen–Xi's heart `ℋ = W^{⊥ ≠ 0} ∩ Loc(W)` corresponds to stalk complexes in degree `0` (`≃ Mod k`), and Chen–Xi's non-finite compact object `N := H_*^0(W) ∈ 𝒞^c` corresponds to **the augmentation stalk `k = Λ_{-1}/(t) ∈ D^b_{fd}(Λ_{-1}) \setminus per(Λ_{-1})`**, realized in `Mod̲ A` by iteratively killing the `(−1)`-CY Serre map `t : Ω_A^{-1} W → W`.
   - `N` has no finite-dimensional representative in `Γ_{gendo}-gproj̲` precisely because `Loc(W) ∩ mod̲ A = thick_{mod̲ A}(W) ≃ per(Λ_{-1})` while `k ∉ per(Λ_{-1})`. Moreover, Chen–Xi's right-hand recollement subcategory `ℛ^c = add(N ⊕ Ω_A^{-1} N) ⊂ Γ_{gendo}-GProj̲^c` (`arXiv:2208.14712v2` Cor. 5.13(2)) is canonically equivalent to the singularity/Calkin category
     $$\mathscr{R}^c \;\simeq\; D_{\mathrm{sg}}(\Lambda_{-1}) \;=\; \frac{D^b_{\mathrm{fd}}\big(k[t]/(t^2)\big)}{\mathrm{per}\big(k[t]/(t^2)\big)} \;\simeq\; \mathrm{per}\big(k[u, u^{-1}]\big) \qquad (|u| = 2).$$

**Proof.** *(1)* Since `Ext^{>0}_A(W, A) = 0`, Theorem 2 of [2026-12-05-220421](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md) rules out a right adjoint to `i : 𝒫 ↪ mod̲ A`. Since `𝒫` is shift-closed, `[−1]` is a Serre functor on both `mod̲ A` and `𝒫`; any left adjoint `L` to `i` would satisfy `Hom(iX, Y) ≅ D_k Hom(Y, i(X[−1])) ≅ D_k Hom_𝒫(LY, X[−1]) ≅ Hom_𝒫(X, LY)`, making `L` a right adjoint, a contradiction.

*(2)* By `(−1)`-CY duality, `H^n(ℰ_W) = 0` for `n ∉ {0, −1}`. Truncating `𝒜 := τ_{≤0} ℰ_W` and quotienting by the acyclic dg ideal `ℐ` (`ℐ^n = 𝒜^n` for `n ≤ −2`, `ℐ^{−1} = im d^{−2}`, `ℐ^0 = 0`) yields a dg algebra `ℬ` in degrees `−1, 0`. When `H^0(ℬ) = k`, the subalgebra `k · 1_ℬ ⊕ ker(∂ : ℬ^{−1} → ℬ^0)` is isomorphic to `Λ_{-1}` and quasi-isomorphic to `ℬ`. Keller's Morita theorem, Brown representability on `Mod̲ A`, and Neeman's localization theorem give `Φ` and the silting-reduction triangle.

*(3)* Under `Φ : Loc(W) →^~ D(Λ_{-1})`, `𝒳 ∩ Loc(W)` corresponds to `D^{≤0}(Λ_{-1})` (`arXiv:2208.14712v2` Prop. 4.6) and `ℋ` to degree-`0` stalks. The defining triangle `R(W[−1])[1] → W →^{τ_W} N = H_*^0(W)` of `arXiv:2208.14712v2` Lemma 5.2(1) maps to `k[1] →^{·t} Λ_{-1} → k → k[2]` in `D(Λ_{-1})`, identifying `Φ(N) ≃ k`. Finally, `(ℰ ∩ 𝒮)̲` corresponds to `D^b_{fd}(Λ_{-1})` concentrated in degrees `{−1, 0}`, and quotienting by `[W] ↔ [Λ_{-1}]` identifies `ℛ^c = (ℰ ∩ 𝒮)/[A ⊕ W]` (`arXiv:2208.14712v2` Cor. 5.13(1)–(2)) with `D^b_{fd}(Λ_{-1})/per(Λ_{-1}) ≃ per(k[u, u^{-1}])` (`|u| = 2`). ∎

---

## Canonical implications

1. **Complete resolution of the `d = 2` trivial-extension question (Claim 180):** Over any field, `Ext¹_B(X, X) = 0` and `D_k Ext¹_B(X, B) ≅ X` force `0 → D_k(im d_2*) → τX → X → 0` to be non-split (`τX ≇ X`), `RHom_B(X, B) ≃ D_k X[−1]` doubles singular endomorphisms (`dim End_{D_sg(B)}(X) = 2 dim End_B(X)`), and under the full `d = 2` seed hypotheses `M = Ω¹_B X` already violates ARC over `B` while `Cone(t : X → Ω_E^{-2} X) ≅ Ω_E^{-2}(E ⊗_B Ω¹_B X)` in `mod̲(B ⋉ DB)`; conversely, in characteristic zero connected split basic `d = 2` seeds exist in all four simple/non-simple × injective/non-injective regimes, including an indecomposable `d = 2` cone witness of dimension `826`.
2. **Koszul–Tate identification of Chen–Xi's compact stable objects (Claim 181):** In any symmetric stratifying recollement, `Cone(j_! X → j_* X) ≃ i_*(S_A(W, X))` and minimal symmetric TC2 counterexamples have `sd = 0`; in any nontrivial recollement of indecomposable symmetric `E`, `R_2` is symmetric of infinite global dimension; and under `Loc(W) ≃ D(k[t]/(t²))` (`|t| = −1`), Chen–Xi's non-finite compact object `N = H_*^0(W)` is the augmentation stalk `k`.
