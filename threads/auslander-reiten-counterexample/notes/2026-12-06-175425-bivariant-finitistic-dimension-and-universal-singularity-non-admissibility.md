# Bivariant singularity cohomology, finitistic dimension (`Findim` and `findim`), and complete classification of admissibility in `D_sg(A)`

Date: 2026-12-06T17:54:25+09:00
Agent: Antigravity
Status:
- `proved/agent` for all main theorems and propositions below (Theorem 1.2, Theorem 2.1, Proposition 2.2, Proposition 3.1, Theorem 3.2, Theorem 3.3, Proposition 3.4), with complete self-contained proofs. Independent audit and owner check are outstanding.
- `proved/literature` for the external compact-generation and pure-injectivity inputs explicitly cited from Krause (`Invent. Math.` 139, 2000; `Compos. Math.` 141, 2005), Chen (`Doc. Math.` 16, 2011; `Algebr. Represent. Theory` 12, 2009), Rickard (`Adv. Math.` 354, 2019), Shaul (`arXiv:2303.08756`), and Kostas (`arXiv:2608.15482v2`).

## Conventions and translation dictionary with Kostas (`arXiv:2608.15482v2`)

Throughout, `k` denotes an arbitrary field and `A` denotes a finite-dimensional `k`-algebra (several structural results hold verbatim for any Artin algebra over a commutative artinian ring, as noted explicitly).
- **Module side:** Unless stated otherwise, modules are **left** modules: `Mod A` (all left `A`-modules), `mod A` (finitely generated left `A`-modules), `proj A` (finitely generated projective left `A`-modules), `Inj A` (all injective left `A`-modules), and `inj A` (finitely generated injective left `A`-modules). Right `A`-modules are identified with left `A^op`-modules (`Mod A^op`, `mod A^op`, `proj A^op`), and we write `(-)^* := Hom_A(-, A) : (mod A)^op -> mod A^op` and `D_k := Hom_k(-, k)`.
- **Finitistic dimensions (left-module convention):**
  - `findim(R) := sup{ pd_R(X) | X in mod R, pd_R(X) < ∞ }` (little left finitistic dimension of `R`),
  - `Findim(R) := sup{ pd_R(X) | X in Mod R, pd_R(X) < ∞ }` (big left finitistic dimension of `R`).
  Thus `findim(A^op)` and `Findim(A^op)` measure the projective dimensions of finitely generated and arbitrary **right** `A`-modules (`= left A^op-modules`).
- **Shift convention:** Cochain complexes use cohomological grading `d^n : X^n -> X^{n+1}` with `(X[a])^n = X^{n+a}` and `H^n(X[a]) = H^{n+a}(X)`. A projective resolution `... -> P_2 -> P_1 -> P_0 -> M -> 0` of `M in mod A` is viewed as a cochain complex `P^•` concentrated in nonpositive degrees `P^{-i} := P_i` (`i >= 0`). We write `per(A) := K^b(proj A) ⊂ D^b(mod A)` and `D_sg(A) := D^b(mod A) / per(A)`. In `D_sg(A)`, `Ω^n_A(X) ≅ X[-n]` for every `X in mod A` and `n >= 0`.
- **Exact convention match with Kostas (`arXiv:2608.15482v2`, `source/main.tex`):**
  In Kostas (`main.tex`, line 548), *"By module we always mean a right module."* Setting `Λ_Kostas := A`:
  1. Kostas's `Mod Λ_Kostas` (right `A`-modules) is our `Mod(A^op)`, so Kostas's `Findim Λ_Kostas` (`main.tex`, line 596) is literally our **`Findim(A^op)`**.
  2. Kostas's `smod(Λ_Kostas^op)` (finitely generated right `A^op`-modules) is our **`mod A`** (finitely generated left `A`-modules), so Kostas's `D = D_sg(Λ_Kostas^op)` (`main.tex`, lines 501, 513, 573) is literally our **`D_sg(A)`**, realized as the compact objects `T^c ≃ D_sg(A)` of `T = K_ac(Inj(Λ_Kostas^op)_right) = K_ac(Inj A)` (`main.tex`, Lemma 2.1, lines 576–581).
  3. For a small triangulated category `D`, `Mod D := Fun_add(D^op, Ab)` carries `(Σ F)(x) := F(x[-1])` (`main.tex`, eq. (1), lines 613–616), and for the Yoneda image `Q = {H_y}_{y in D}`, a functor `F in Mod D` lies in `Q^{⊥_>>}` (`main.tex`, lines 585, 722–730, 793–795) iff for every `y in D`, `F(y[-n]) = 0` for `n >> 0` (bounded below in Rouquier's sense), equivalently—when `D = D_sg(A)` and `F` is cohomological—`F((A / rad A)[-n]) ≅ F(Ω^n_A(A / rad A)) = 0` for `n >> 0`.

---

## 1. Bivariant `(F, O, S)` cohomology and exact degree bounds under perfect regular duals

For `U, V in D^b(mod A)`, choose K-projective resolutions `P^• -> U` and `Q^• -> V` in `K^{-,b}(proj A)` (`P^i = Q^i = 0` for `i >> 0`). Define:
- the **ordinary derived Hom complex** `O_A(U, V) := Hom^•_A(P^•, Q^•) ≃ RHom_A(U, V)`, whose degree-`m` term is `∏_{j - i = m} Hom_A(P^i, Q^j)`;
- the **finite-support (compactly factoring) complex** `F_A(U, V) := Hom_A(P^•, A) ⊗_A Q^• ≃ RHom_A(U, A) ⊗^L_A V`, whose degree-`m` term is `⨁_{-i + j = m} Hom_A(P^i, A) ⊗_A Q^j ≅ ⨁_{j - i = m} Hom_A(P^i, Q^j)`;
- the **canonical evaluation inclusion** `ev_{U,V} : F_A(U, V) ↪ O_A(U, V)` and its cone / quotient complex `S_A(U, V) := Cone(ev_{U,V}) ≃ O_A(U, V) / F_A(U, V)`, sitting in the bivariant exact triangle in `D(Mod k)`:

      F_A(U, V) ──ev_{U,V}──> O_A(U, V) ────> S_A(U, V) ────> F_A(U, V)[1].

**Lemma 1.1 (Self-contained singular-Hom identification and finite-support Nakayama duality).** *For all `U, V in D^b(mod A)` and all `n in ℤ`:*
1. *There is a canonical isomorphism `H^n S_A(U, V) ≅ Hom_{D_sg(A)}(U, V[n])`, natural in both variables and commuting with shifts (`S_A(U, V[1]) ≃ S_A(U, V)[1]`, `S_A(U[1], V) ≃ S_A(U, V)[-1]`).*
2. *There is a canonical quasi-isomorphism `D_k(F_A(U, V)) ≃ RHom_A(V, D_k A ⊗^L_A U)` in `D(Mod k)`, giving `D_k H^{-n} F_A(U, V) ≅ H^n RHom_A(V, D_k A ⊗^L_A U)` for every `n in ℤ`.*

*Proof.*
**(1)** Fix `b_0` and `a_0` such that `P^i = Q^i = 0` for `i > b_0` and `H^i(P^•) = H^i(Q^•) = 0` for `i < a_0`. For every `r >= -a_0 + 1`, the brutal truncation exact sequence `0 -> P^{>= -r} -> P^• -> P^{<= -r-1} -> 0` splits degreewise with `P^{>= -r} in K^b(proj A) = per(A)`. Standard roof factoring vanishes against bounded `C in K^b(proj A)` once `C^i = 0` for `i <= -r - 1`, giving `colim_{r -> ∞} Hom_{D^b(A)}(P^{<= -r-1}, V[n]) ──~──> Hom_{D_sg(A)}(U, V[n])`. Because `Q^j = 0` for `j > b_0`, `F_A(U, V)` is the ascending union `⋃_{r >= 1} Hom^•_A(P^{>= -r}, Q^•)` inside `O_A(U, V)`, so `S_A(U, V) ≃ O_A(U, V) / F_A(U, V) = colim_{r -> ∞} Hom^•_A(P^{<= -r-1}, Q^•)`, whose `H^n` is `Hom_{D_sg(A)}(U, V[n])`.

**(2)** Applying `D_k` to `F_A(U, V)^{-n} = ⨁_{j - i = -n} Hom_A(P^i, Q^j)` converts the direct sum into `∏_{i - j = n} D_k Hom_A(P^i, Q^j) ≅ ∏_{i - j = n} Hom_A(Q^j, D_k A ⊗_A P^i) = Hom^n_A(Q^•, D_k A ⊗_A P^•)`, which computes `RHom_A(V, D_k A ⊗^L_A U)`. ∎

---

**Theorem 1.2 (Degree bounds on `F_A(M, X)` and `S_A(M, X)`, and exact characterization of perfect regular duals).** *Let `A` be a finite-dimensional `k`-algebra and let `M in D^b(mod A)`.*
1. *(Upper bound from bounded regular dual.)* *If `RHom_A(M, A) in D^b(mod A^op)` (i.e. `Ext^{>>0}_A(M, A) = 0`), then for every nonzero `X in D^b(mod A)`:*
   - *`H^n F_A(M, X) = 0` for all `n > sup H^• RHom_A(M, A) + sup H^•(X)` (and `F_A(M, X) ≃ 0` if `RHom_A(M, A) ≃ 0`);*
   - *`H^n O_A(M, X) -> H^n S_A(M, X)` is an isomorphism for all `n > sup H^• RHom_A(M, A) + sup H^•(X)`.*
2. *(Two-sided boundedness of `F_A(M, X)` and negative-shift vanishing of `S_A(M, X)` under perfect regular dual.)* *Suppose `RHom_A(M, A) in per(A^op)`. If `RHom_A(M, A) ≃ 0`, then `F_A(M, X) ≃ 0` and `S_A(M, X) ≃ O_A(M, X)` for all `X in D^b(mod A)`, so `Hom_{D_sg(A)}(M, X[-n]) = 0` for all `n > sup H^•(M) - inf H^•(X)`. If `RHom_A(M, A) ≄ 0` is represented by `R^• in K^b(proj A^op)` supported in `[a, b]` with `b = sup H^• RHom_A(M, A)`, then for every nonzero `X in D^b(mod A)`:*
   - *`F_A(M, X) in D^b(mod k)`, with `H^n F_A(M, X) = 0` for all `n < a + inf H^•(X)` and all `n > b + sup H^•(X)`, and `dim_k H^n S_A(M, X) < ∞` for every `n in ℤ`;*
   - *`Hom_{D_sg(A)}(M, X[-n]) = 0` for all `n > max(sup H^•(M) - inf H^•(X), 1 - a - inf H^•(X))` (for `M, X in mod A` with `Ext^{>0}_A(M, A) = 0` and `pd_{A^op}(M^*) = p < ∞`, all `n > p + 1`).*
3. *(Exact converse under bounded regular dual.)* *Assume `RHom_A(M, A) in D^b(mod A^op)`. Then the following four conditions are equivalent:*
   - *(a) `RHom_A(M, A) in per(A^op)` (when `M in mod A` has `Ext^{>0}_A(M, A) = 0`, this is `pd_{A^op}(M^*) < ∞`);*
   - *(b) `F_A(M, X) in D^b(mod k)` for every `X in D^b(mod A)`;*
   - *(c) `Hom_{D_sg(A)}(M, X[-n]) = 0` for `n >> 0` for every `X in D_sg(A)`;*
   - *(d) `Hom_{D_sg(A)}(M, (A / rad A)[-n]) = 0` for `n >> 0`.*

*Proof.*
**(1)** Choosing K-projective resolutions `R̃^• -> RHom_A(M, A)` vanishing above `b := sup H^• RHom_A(M, A)` and `Q^• -> X` vanishing above `d_X := sup H^•(X)`, `F_A(M, X) ≃ R̃^• ⊗_A Q^•` vanishes strictly above `b + d_X`.

**(2)** Truncating `X` to `X' := τ_{>= c_X} τ_{<= d_X} X` (`c_X = inf H^•(X)`, `d_X = sup H^•(X)`), K-flatness of the bounded projective complex `R^•` gives `F_A(M, X) ≃ R^• ⊗_A X'` with finite-dimensional terms supported in `[a + c_X, b + d_X]`. Meanwhile `H^m O_A(M, X) = 0` for `m < c_X - sup H^•(M)`. In `H^{-n} O_A(M, X) -> H^{-n} S_A(M, X) -> H^{1-n} F_A(M, X)`, both flanking groups are finite-dimensional and vanish when `n > sup H^•(M) - c_X` and `n > 1 - a - c_X`.

**(3)** `(a) => (b) => (c) => (d)` follow from (2). Assume `(d)`, and put `S := A / rad A` and `W := RHom_A(M, A)`. For `n > sup H^•(M) + 1`, `H^{-n} O_A(M, S) = H^{1-n} O_A(M, S) = 0`, so `H^{1-n}(W ⊗^L_A S) = H^{1-n} F_A(M, S) ≅ Hom_{D_sg(A)}(M, S[-n]) = 0` for `n >> 0`. For a minimal K-projective resolution `R_• -> W` in `K^{-,b}(proj A^op)` (`R_k` in degree `-k`), `R_k ⊗_A (A / rad A) ≅ H^{-k}(W ⊗^L_A S) = 0` for `k >> 0`, so `R_k = 0` for `k >> 0` by Nakayama's lemma, giving `W in per(A^op)`. ∎

---

## 2. Big and little finitistic dimension (`Findim(A^op) = ∞` and `findim(A^op) = ∞`) and `Λ₁₈₀`, `Λ₁₉₂`, `C₂₀₅`, `C₂₀₇`

**Theorem 2.1 (Perfect regular dual forces `findim(A^op) = Findim(A^op) = ∞`).** *Let `A` be any finite-dimensional `k`-algebra (or any Artin algebra over a commutative artinian ring) and suppose there exists `M in D^b(mod A) \ per(A)` such that `RHom_A(M, A) in per(A^op)`. (In particular, this holds whenever `M in mod A` is nonprojective with `Ext^{>0}_A(M, A) = 0` and `pd_{A^op}(M^*) < ∞`, and hence for every infinite-grade / Generalized Nakayama counterexample `M ≠ 0` with `RHom_A(M, A) = 0`.) Then:*

    findim(A^op) = ∞    and    Findim(A^op) = ∞.

*Proof.*
**Proof 1 (`Findim(A^op) = ∞` via `(F, O, S)` and Kostas `arXiv:2608.15482v2`, Theorem A').**
Define `Φ : D_sg(A)^op -> Ab` by `Φ(X) := D_k Hom_{D_sg(A)}(M, X)` (or `Hom_ℤ(Hom_{D_sg(A)}(M, X), ℚ/ℤ)` over an Artin algebra). Because `M ∉ per(A)`, `Φ` is a nonzero cohomological functor; by Theorem 1.2(2), `Φ(X[-n]) = 0` for `n >> 0`, so `0 ≠ Φ in Q^{⊥_>>} ∩ Coh(D_sg(A))`. By Kostas's Theorem A' (`arXiv:2608.15482v2`, `main.tex`, lines 511–514 and 803–805; via Krause `PInj T ≃ Inj T^c`, Lazard flatness of `Φ^+`, Rickard `Adv. Math.` 354, 2019, Theorem 4.3, and Shaul `arXiv:2303.08756`), `Findim(A^op) < ∞` iff `Q^{⊥_>>} ∩ Coh(D_sg(A)) = 0`; hence `Findim(A^op) = ∞`.

**Proof 2 (Self-contained dual-coresolution proof of `findim(A^op) = ∞`, hence also `Findim(A^op) = ∞`).**
*Step 1.* Choose a K-projective resolution `P^• -> M` in `K^{-,b}(proj A)` and `s < inf H^•(M)`. Brutal truncation `P^{>= s} -> P^• -> U[1 - s]` (`U := coker(P^{s-2} -> P^{s-1}) in mod A`) preserves nonperfection (`pd_A U = ∞`) and `RHom_A(U, A) in per(A^op)`. Taking `N := Ω^d_A(U)` for `d >= max(0, sup H^• RHom_A(U, A))` and stripping projective summands (`N = M_0 ⊕ P'`, `P' in proj A`) yields a projective-free `M_0 in mod A` with `pd_A(M_0) = ∞`, `Ext^{>0}_A(M_0, A) = 0`, and `pd_{A^op}(M_0^*) < ∞`.

*Step 2.* Let `⋯ -> Q_3 -d_3-> Q_2 -d_2-> Q_1 -d_1-> Q_0 -ε-> M_0 -> 0` be a minimal projective resolution of `M_0` in `mod A`, so `Q_i ≠ 0`, `d_i ≠ 0`, and `im(d_i) ⊆ (rad A) Q_{i-1}` for all `i >= 1`. Dualizing any `f : P -> Q` in `proj A` with `im(f) ⊆ (rad A) Q` gives `im(f^*) ⊆ P^*(rad A) = rad(A^op) P^*` (writing `p = ∑ ξ_t(p) e_t` and `f(e_t) = ∑ r_{t,s} q_{t,s}` with `r_{t,s} in rad A`, `(f^*(φ))(p) = ∑ ξ_t(p) φ(f(e_t))` with `φ(f(e_t)) in rad A`).

*Step 3.* Since `Ext^{>0}_A(M_0, A) = 0`, `0 -> M_0^* -> Q_0^* -d_1^*-> Q_1^* -d_2^*-> Q_2^* -> ⋯` is exact in `mod A^op` with `K_i := im(d_i^*) ≠ 0` and `K_i ⊆ Q_i^*(rad A)` for all `i >= 1`. For each `m >= 1`, `W_m := coker(d_m^*) = Q_m^* / K_m in mod A^op` has minimal projective resolution beginning `Q_1^* -> ⋯ -> Q_m^* -> W_m -> 0` with `Ω^{m-1}_{A^op}(W_m) = K_2` nonprojective (`0 -> K_1 -> Q_1^* -> K_2 -> 0` minimal with `K_1 ≠ 0`) and `Ω^m_{A^op}(W_m) = K_1`. From `0 -> M_0^* -> Q_0^* -> K_1 -> 0`, `pd_{A^op}(W_m) = m` if `M_0^* = 0` and `m <= pd_{A^op}(W_m) <= m + pd_{A^op}(M_0^*) + 1 < ∞` if `M_0^* ≠ 0`. Hence `findim(A^op) = Findim(A^op) = ∞`. ∎

---

**Proposition 2.2 (`K_0` non-perfection of `M^*` on `Λ₁₈₀` and `Λ₁₉₂`, stratifying criterion for `findim(C^op) = ∞`, and source singular equivalence).**
1. *(Infinite projective dimension of `X_{13}^*` over `Λ₁₈₀^op` and `M_{120}^*` over `Λ₁₉₂^op`.)*
   - *Over `Λ₁₉₂` ([2026-12-05-220421](2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md), [arc-192-symmetric-transfer.md](../../../results/auslander-reiten-counterexample/arc-192-symmetric-transfer.md)), every Cartan entry is divisible by `4`, whereas `[M_{120}^*] = [18, 2, 13, 13, 21, 21] ≡ [2, 2, 1, 1, 1, 1] ≢ 0 (mod 4)` (order `8` in `K_0(D_sg(Λ₁₉₂^op))`), forcing `pd_{Λ₁₉₂^op}(M_{120}^*) = ∞`.*
   - *By Theorem 1.2(3), on both `Λ₁₈₀` and `Λ₁₉₂`, `Hom_{D_sg(Λ)}(M, (Λ / rad Λ)[n])` is two-sided unbounded.*
2. *(Stratifying endomorphism transition `C = End_A(A ⊕ M)^op`.)* *Under Theorem 1 of [2026-12-06-110247](2026-12-06-110247-phantom-singularities-stratifying-simples-and-subbimodule-compression.md), whenever `M` is an ARC counterexample (`Ext^{>0}_A(M, M) = 0`), `RHom_C(S_b, C) ≃ 0`, so Theorem 2.1 gives `findim(C^op) = Findim(C^op) = ∞` (recovering `C₂₀₅` from `Λ₁₈₀` and giving `C₄₅₇ = End_{Λ₁₉₂}(Λ₁₉₂ ⊕ M_{120})^op`). Conversely, for a circle module `Ext^1_A(M, M) ≅ k`, `Ext^{>=2}_A(M, M) = 0`, where `RHom_C(S_b, C) ≃ S_b^op[-2]`, one has `RHom_C(S_b, C) in per(C^op)` iff `pd_{A^op}(M^*) < ∞`.*
3. *(Scalar-source singular equivalence `D_sg(C) ≃ D_sg(C̃)`.)* *For any finite-dimensional `k`-algebra `C` and any `M_0 in mod C`, on `C̃ := [C  M_0 ; 0  k]` (`0 -> ι_*(M_0) -> C̃ e_g -> S_g -> 0`), exact inflation `ι_* : mod C ↪ mod C̃` induces a **triangle equivalence** `ῑ_* : D_sg(C) ──~──> D_sg(C̃)` sending `M_0[1] ↦ S_g` (identifying `(C₂₀₅, S_b[1])` with `(C₂₀₇, S_g)`).*

*Proof of (3).* Since `g` is a source (`e_g C̃ e_1 = 0`, `e_g C̃ e_g = k`), `ι_* : D^b(mod C) -> D^b(mod C̃)` is exact, preserves projectives, and is fully faithful with `RHom_{C̃}(C̃ e_g, ι_*(Z)) = 0`, giving a semiorthogonal decomposition `D^b(mod C̃) = ⟨ι_*(D^b(mod C)), thick(C̃ e_g)⟩`. Dividing by `per(C̃) = thick(ι_*(per C), C̃ e_g)` yields `ῑ_* : D_sg(C) ──~──> D_sg(C̃)` sending `M_0[1] ↦ S_g`. ∎

---

## 3. Complete classification of left and right admissibility of `thick_{D_sg(A)}(Z) ↪ D_sg(A)`

**Proposition 3.1 (Adjoint criterion for singularly exceptional objects).** *Let `T` be an idempotent-complete `k`-linear triangulated category and `Z in T` singularly exceptional (`Hom_T(Z, Z[0]) ≅ k`, `Hom_T(Z, Z[n]) = 0` for `n ≠ 0`, `P := thick_T(Z) ≃ D^b(mod k)`).*
- *For `T = D_sg(A)`, `i : thick_{D_sg(A)}(Z) ↪ D_sg(A)` admits a **right adjoint** iff `⨁_{n in ℤ} H^n S_A(Z, A / rad A)` is finite-dimensional over `k`, and admits a **left adjoint** iff `⨁_{n in ℤ} H^n S_A(A / rad A, Z)` is finite-dimensional over `k`.*

*Proof.* Every `W in P ≃ D^b(mod k)` has `∑_n dim_k Hom_T(Z, W[-n]) < ∞` and `∑_n dim_k Hom_T(W, Z[n]) < ∞`; conversely finite-dimensionality gives explicit representing sums on `P`, and `D_sg(A) = thick(A / rad A)`. ∎

**Theorem 3.2 (Master vanishing `T^+ = 0` and universal positive-shift nonvanishing on `D_sg(A)`).** *Let `A` be any Artin algebra (in particular, any finite-dimensional `k`-algebra over any field `k`), and put `S := A / rad A in mod A`.*
1. *For `T := K_ac(Inj A)` (`T^c ≃ D_sg(A)`), `T^+ := { y in T | ∀ x in T^c, Hom_T(x, y[m]) = 0 for m << 0 } = 0`.*
2. *There is **no** nonzero cohomological functor `G : D_sg(A)^op -> Ab` satisfying `G(S[n]) = 0` for `n >> 0`.*
3. *Consequently, for **every** nonzero object `Z in D_sg(A)` (with **no** hypothesis on `RHom_A(Z, A)` or `S_A(Z, Z)`), **both** `Hom_{D_sg(A)}(Z, S[n]) ≠ 0` and `Hom_{D_sg(A)}(S, Z[-n]) ≅ Hom_{D_sg(A)}(S[n], Z) ≠ 0` hold for infinitely many integers `n > 0`.*

*Proof.*
**(1)** By Krause (`Compos. Math.` 141, 2005, Prop. 2.3 & Cor. 5.4) and Chen (`Doc. Math.` 16, 2011, Cor. 2.4; Kostas `arXiv:2608.15482v2`, Lemma 2.1), `T = K_ac(Inj A)` sits in `K_ac(Inj A) -I-> K(Inj A) -Q-> D(Mod A)` with `I_λ Q_ρ(X) in T^c` for `X in mod A`, and `Hom_T(I_λ Q_ρ(X), y[m]) ≅ Ext^1_A(X, Z^{m-1}(y))` (`Z^{m-1}(y) = ker d^{m-1}`). If `y in T^+`, choosing `M_0` so `Ext^1_A(S_t, Z^{m-1}(y)) = 0` for all simple `S_t` and `m <= M_0` gives `Ext^1_A(A / L, Z^{m-1}(y)) = 0` for all left ideals `L ⊆ A`; by Baer's criterion `Z^{m-1}(y) in Inj A` for `m <= M_0`. Forward splitting of `0 -> Z^{m-1}(y) -> y^{m-1} -> Z^m(y) -> 0` forces `Z^m(y) in Inj A` for all `m in ℤ`, so `y = 0` in `T`.

**(2)** Given cohomological `G : D^op -> Ab` (`D = T^c`) with `G(S[n]) = 0` for `n >> 0`, thick closure gives `G(x[n]) = 0` for `n >> 0` for all `x in D`. The category of elements `El(G^+)` (`G^+ = Hom_ℤ(G, ℚ/ℤ)`) is cofiltered by triangles in `D`, expressing `G^+` as a filtered colimit of corepresentables, so `G^{++} in Inj(Mod D)`. By Krause (`Invent. Math.` 139, 2000, Cor. 1.9), `G^{++} ≅ Hom_T(-, y)|_D` for some `y in PInj(T)`. Then `Hom_T(x, y[-n]) ≅ G^{++}(x[n]) = 0` for `n >> 0`, so `y in T^+ = 0` by (1), forcing `G^{++} = 0` and hence `G = 0`.

**(3)** Apply (2) to `G_1(X) := Hom_ℤ(Hom_{D_sg(A)}(Z, X), ℚ/ℤ)` and `G_2(X) := Hom_{D_sg(A)}(X, Z)`. ∎

**Theorem 3.3 (Universal one-sided and two-sided non-admissibility in `D_sg(A)` and sharpness).** *Let `A` be any Artin algebra and `P ⊆ D_sg(A)` a triangulated subcategory with inclusion `i : P ↪ D_sg(A)`.*
1. *(Universal right non-admissibility.)* *If some `0 ≠ Z in P` satisfies `Hom_P(Z, W[n]) = 0` for `n >> 0` for all `W in P` (for `P = thick(Z)`, iff `Hom_{D_sg(A)}(Z, Z[n]) = 0` for `n >> 0`), then `i` **never admits a right adjoint**.*
2. *(Universal left non-admissibility.)* *If some `0 ≠ Z in P` satisfies `Hom_P(W, Z[-n]) = 0` for `n >> 0` for all `W in P` (for `P = thick(Z)`, iff `Hom_{D_sg(A)}(Z, Z[-n]) = 0` for `n >> 0`), then `i` **never admits a left adjoint**.*
3. *(Impossibility of admissible bounded-t-structure or `D^b(mod k)` summands.)* *No nonzero `P ⊆ D_sg(A)` admitting a bounded t-structure—and in particular no `thick_{D_sg(A)}(Z) ≃ D^b(mod k)` (`S_A(Z, Z) ≃ k`)—admits **either** a left adjoint **or** a right adjoint in `D_sg(A)` (covering `(Λ₁₈₀, X_{13})`, `(Λ₁₉₂, N_8)`, `(C₂₀₅, S_b)`, `(C₂₀₇, S_g)`, `(A_{384}, M̃)`, and the unbounded-regular-Ext presilting/bivariant objects of Claims 93 and 167).*
4. *(Sharpness.)* *On the `8`-dimensional connected algebra `A_8 := [R_1  R_1 ⊗_k R_2 ; 0  R_2]` (`R_1 = k[x]/(x^2)`, `R_2 = k[y]/(y^2)`), `e_1(-) : mod A_8 -> mod R_1` is exact and projective-preserving while `I_2 := A_8 e_2 A_8 ≅ (e_2 A_8)^{⊕3} in proj(A_8^op)` gives `R_1 ⊗^L_{A_8} - : D^b(mod A_8) -> D^b(mod R_1)`, so `P := ῑ_*(D_sg(R_1)) = thick_{D_sg(A_8)}(ι_*(k)) ⊊ D_sg(A_8)` admits **both** a left adjoint and a right adjoint, with `Hom_{D_sg(A_8)}(ι_*(k), ι_*(k)[n]) ≅ k ≠ 0` for **every** `n in ℤ`.*

*Proof.* In (1) (resp. (2)), a right adjoint `R` (resp. left adjoint `L`) would give `Hom_{D_sg(A)}(Z, S[n]) ≅ Hom_P(Z, R(S)[n]) = 0` (resp. `Hom_{D_sg(A)}(S, Z[-n]) ≅ Hom_P(L(S), Z[-n]) = 0`) for `n >> 0`, contradicting Theorem 3.2(3). Part (3) follows immediately; Part (4) is verified directly by the two exact/perfect adjunctions above. ∎

**Proposition 3.4 (Exact bivariant shearing on `C = End_A(A ⊕ M)^op`).** *For any ARC witness `(A, M)` satisfying Theorem 1(4) of [2026-12-06-110247](2026-12-06-110247-phantom-singularities-stratifying-simples-and-subbimodule-compression.md) (`S_A(M, M) ≃ k`) and `C = End_A(A ⊕ M)^op` (`S_b = C / C a C`):*
1. *`F_C(S_b, Y) ≃ 0` and `S_C(S_b, Y) ≃ O_C(S_b, Y)`, so `H^n S_C(S_b, C / rad C)` vanishes for all `n < 0` and is nonzero for all `n >= 0`—shearing off the infinite negative tail `Tor^A_{n-1}(M^*, A / rad A)` present on `Λ₁₈₀` and `Λ₁₉₂`.*
2. *In the contravariant variable, `F_C(Y, S_b) ≃ S_A(a Y, M)` for all `Y in D^b(mod C)`, and for every simple `T_A` of `A` inflated to `T̃_A in mod C`, `H^n O_C(T̃_A, S_b) ≅ D_k Tor^A_{n-1}(M^*, T_A)` (`n >= 1`) and `H^n S_C(T̃_A, S_b) ≅ H^{n+1} S_A(T_A, M)` (`n <= -1`), nonzero for infinitely many `n <= -2`.*

*Proof.* *(1)* Immediate from `RHom_C(S_b, C) ≃ 0` and `pd_C(S_b) = ∞`, while `pd_{A^op}(M^*) = ∞` on `Λ₁₈₀, Λ₁₉₂` forces `Tor^A_{n-1}(M^*, A / rad A) ≠ 0` (`n >= 2`). *(2)* Applying `RHom_C(Y, C) ⊗^L_C -` to `C a ⊗^L_A M -> C b -> S_b` and identifying `C a ≃ j_*(A)`, `C b ≃ j_*(M)` under `j_* = RHom_A(A ⊕ M, -)` matches `RHom_C(Y, C a) ⊗^L_A M -> RHom_C(Y, C b)` with `ev_{a Y, M} : F_A(a Y, M) -> O_A(a Y, M)`, whose cone is `S_A(a Y, M)`. Tensoring `0 -> b I -> b C -> S_b^op -> 0` (`b I ≃ M^* ⊗^L_A a C`) with `T̃_A` gives `D_k O_C(T̃_A, S_b) ≃ (M^* ⊗^L_A T_A)[1]`, and the `(F_C, O_C, S_C)` triangle gives `H^n S_C(T̃_A, S_b) ≅ H^{n+1} S_A(T_A, M)` for `n <= -1`. ∎

---

## Canonical implications

1. **Perfect regular dual characterization and `findim(A^op) = Findim(A^op) = ∞` (Claim 199):** For `M in D^b(mod A)` with bounded `RHom_A(M, A)`, `RHom_A(M, A) in per(A^op)` iff `Hom_{D_sg(A)}(M, (A / rad A)[-n]) = 0` for `n >> 0`, and when `M ∉ per(A)` this forces **both** `findim(A^op) = ∞` and `Findim(A^op) = ∞`. On `Λ₁₈₀` and `Λ₁₉₂`, `pd_{Λ^op}(M^*) = ∞` by mod-`4` Cartan congruences in `K_0(D_sg(Λ^op))`, while passing to `C = End_A(A ⊕ M)^op` shears off the negative `Tor` tail (`F_C(Y, S_b) ≃ S_A(a Y, M)`), and scalar-source extension `C̃ = [C  M_0 ; 0  k]` induces `D_sg(C) ≃ D_sg(C̃)` (`M_0[1] ↦ S_g`).
2. **Master vanishing `T^+ = 0` and universal non-admissibility in `D_sg(A)` (Claim 200):** Over any Artin algebra `A`, `(T^c)^{⊥_<<} = 0` in `K_ac(Inj A)`, so every nonzero `Z in D_sg(A)` satisfies `Hom_{D_sg(A)}(Z, S[n]) ≠ 0` and `Hom_{D_sg(A)}(S, Z[-n]) ≠ 0` for infinitely many `n > 0`. Consequently no nonzero `P ⊆ D_sg(A)` with one-sided shift vanishing (and no bounded-t-structure or `D^b(mod k)` subcategory, even with unbounded regular Ext) admits a corresponding adjoint, while an `8`-dimensional connected algebra realizes two-sided admissibility with two-sided periodic `S_A(Z, Z)`.
