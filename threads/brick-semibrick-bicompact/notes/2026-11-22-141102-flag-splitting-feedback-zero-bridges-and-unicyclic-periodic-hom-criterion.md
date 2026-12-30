# Generalized flag-splitting feedback zero-bridge theorem and unicyclic periodic-module finite-Hom criterion

Date: 2026-11-22T14:11:02+09:00
Agent: Antigravity (Prong M2 subagent `5d78c3a0-2f44-42d2-a4f2-64f3fcaba708`, synthesized and checked by lead)
Status: proved/agent for Theorems 1–3; verified-computationally for Section 4 (`qpa-rust 0.2.1` over `GF(101)` and exact linear algebra over `GF(1000003)`). Independent audit and owner check pending.

## Overview

Strictly strengthening the Clean Zero-Bridge Feedback Theorem of [Claim 184(2)](../CLAIMS.md#184-monomial-string-brick-finiteness-clean-zero-bridge-feedback-theorem-hereditary-subtree-euler-obstruction-and-schurian-core-path-reduction) for arbitrary rank `n`, Loewy length `ℓ`, Betti number `b_1(Q) ≥ 1`, and arbitrarily non-thin bricks, this note proves:

1. **Theorem 1 (Flag-Adapted Splitting & Exact Contraction-Deletion Realization on Hanging Paths):** Using the Two-Flag (Bruhat) Adapted-Basis Lemma, any finite hanging monomial path `T` rooted at `v_1` splits compatibly with any subspace flag in `M(v_1)`, and its indecomposables nonzero at `v_1` are totally ordered `X_1 < … < X_{m_0+1}` with `dim Hom(X_i, X_j) = 1` iff `i ≤ j`, obeying a Zero-at-Root Lemma and admitting exact contraction-deletion cut realizations `T^±(c)`.
2. **Theorem 2 (Generalized Feedback Zero-Bridge Theorem):** `brick-discrete ⇔ E-finite ⇔ brick-finite` (and `E-finite ⇔ brick-finite` over every field `k`) whenever `Q` admits a pairwise interior-disjoint feedback set `P = {p_1, …, p_k}` of **Type 0 (full node)**, **Type I (clean zero-bridge)**, **Type II (endpoint-path-branched zero-bridge of arbitrary length `r ≥ 2`, plus the 1-loop `α² ∈ I` case)**, or **Type III (one-sided killed path-branched bridge, allowing arbitrary cycles on the killed side)** splitting `Q` into a forest `Q_{split}`. Unlike Claim 184(2), `Q_{split}` itself can be wild/representation-infinite (witnessed by `E_8 A`), while `Hom_Ã(g_t N, N) = 0` forces bricks into exact contraction-deletion forest algebras `A(C_i; c)` whose bricks expand back to genuine `G`-bricks of `A`.
3. **Theorem 3 (General Unicyclic `b_1(Q) = 1` Structure & Universal Periodic-Module Finite-Hom Criterion):** For any connected unicyclic monomial algebra `A` with cycle arrow `α: x → y`, `B = A/(α)` is representation-finite under brick-discreteness; any `X ∈ brick(B)` with a nonzero `f: X(x) → X(y)` satisfying `I` yields a `1`-parameter brick family `{(X, λ f)}`; and for every `d ≥ 1` and nonzero `⟨g^d⟩`-periodic `Ã`-module `M̃`, the twisted family `M_λ = F(M̃, λ)` satisfies `Hom_A(M_1, M_μ) ≠ 0` (`∀ μ ∈ k*`) **iff** there exist `0 ≤ r < d` and a nonzero finite-support `Ã`-morphism `φ: M̃ → g^r M̃`.

---

## 1. Theorem 1: Flag-Adapted Splitting and Exact Cut Realization on Hanging Paths (`proved/agent`)

**Lemma 1.1 (Flag-Adapted Splitting Lemma).** *Let `A_T = kT / I_T` be a finite connected monomial algebra with root vertex `v_1`. Assume (i) every indecomposable `X` with `X(v_1) ≠ 0` has `dim_k X(v_1) = 1`, and (ii) these indecomposables are finite in number and totally ordered `X_1 < … < X_s` such that for all `i < j`, some `φ_{ij}: X_i → X_j` induces an isomorphism `X_i(v_1) ≅ X_j(v_1)`. Then for every `M ∈ mod(A_T)` and every flag `0 = F_0 ⊆ F_1 ⊆ … ⊆ F_t = M(v_1)`, there exists a direct-sum decomposition `M = M_0 ⊕ M_1 ⊕ … ⊕ M_t` in `mod(A_T)` with `M_0(v_1) = 0` and `(M_1 ⊕ … ⊕ M_a)(v_1) = F_a` (`1 ≤ a ≤ t`).*

*Proof.* Split off summands vanishing at `v_1` into `M_0`, leaving `M' = ⨁_{i=1}^s X_i^{m_i}` with `V_i := (X_i^{m_i})(v_1)` and canonical flag `W_r := ⨁_{i ≥ r} V_i`. Since `GL(V_i)` and all `A_{ji} ⊗ φ_{ij}` (`i < j`) lift to `Aut_{A_T}(M')`, the image of `Aut_{A_T}(M') → GL(M'(v_1))` contains the parabolic subgroup `P(W_•)`. By the Two-Flag (Bruhat) Adapted-Basis Lemma, `M'(v_1) = ⨁_{i, a} U_{i, a}` with `W_r = ⨁_{i ≥ r, a} U_{i, a}` and `F_b = ⨁_{i, a ≤ b} U_{i, a}`. Pick `g ∈ P(W_•)` sending `V_i` onto `⨁_a U_{i, a}`, lift `g` to `Φ ∈ Aut_{A_T}(M')`, split `Φ(X_i^{m_i}) = ⨁_a X_i^{dim U_{i, a}}`, and set `M_a := ⨁_i X_i^{dim U_{i, a}}`. □

**Proposition 1.2 (Hanging-Path Orthogonality, Zero-at-Root, and Exact Cut Realization).** *Let `T = (x_0 —_{e_1} x_1 — … —_{e_m} x_m)` (`m ≥ 0`) be a finite path rooted at `v_1 = x_0` with arbitrary orientations and monomial ideal `I_T`, and let `m_0 ≤ m` be maximal such that `[0, m_0]` contains no path in `I_T`. Put `P_j := k_{[0, j]}` (`0 ≤ j ≤ m_0`).*
1. *The indecomposables of `A_T` nonzero at `x_0` are precisely `P_0, …, P_{m_0}` (all 1-dimensional at `x_0`).*
2. *Comparing `a < b` by `P_a < P_b` if `x_a ← x_{a+1}` and `P_b < P_a` if `x_a → x_{a+1}` gives a strict total order `X_1 < … < X_{m_0+1}` such that `dim_k Hom_{A_T}(X_i, X_j) = 1` for `i ≤ j` (spanned by a map nonzero at `x_0`) and `0` for `i > j`. Moreover **(Zero-at-Root Lemma)**, any `f: P_a → P_b` with `f_{x_0} = 0` is identically zero.*
3. *For any cut `c ∈ {1, …, m_0}`, set `S^- = {X_1, …, X_c}`, `S^+ = {X_{c+1}, …, X_{m_0+1}}`, `k^± = max{a : P_a ∈ S^±}`. Let `T^-(c)` (resp. `T^+(c)`) be obtained from `T` by deleting `{x_{k^- + 1}, …, x_m}` (resp. `{x_{k^+ + 1}, …, x_m}`) and contracting every arrow `e_{a+1}` (`0 ≤ a < k^±`) with `P_a ∈ S^+` (resp. `P_a ∈ S^-`). Expanding contracted arrows by identities gives fully faithful exact functors `Φ^±: mod(A_{T^±(c)}) ↪ mod(A_T)` whose images on indecomposables nonzero at `x_0` are precisely `S^-` and `S^+`.*

*Proof.* (1) Indecomposables of string algebra `A_T` are relation-free intervals `[u, v]`. (2) `P_a` is placed before (resp. after) all `P_j` (`j > a`) according to the direction of `e_{a+1}`, giving transitivity. Any nonzero `f: P_a → P_b` has interval image `[u, v] ⊆ [0, min(a, b)]`; `u > 0` forces `e_u` to point both left (quotient) and right (submodule), impossible (proving Zero-at-Root!), and similarly `v = min(a, b)`. Thus `Hom(P_a, P_b) ≠ 0 ⇔ P_a ≤ P_b` (dim `1`). (3) `P_j` (`j ≤ k^±`) has `P_j(e_{a+1})` an isomorphism iff `j ≠ a`, so `P_j ∈ im(Φ^-)` iff `j ≤ k^-` and `P_j ∉ S^+`, i.e., `P_j ∈ S^-` (and dually for `Φ^+`). □

---

## 2. Theorem 2: Generalized Flag-Splitting Feedback Zero-Bridge Theorem (`proved/agent`)

Define four bridge types in `A = kQ/I` (`k = \overline{k}`):
- **Type 0 (Full Node):** `v_1 ∈ Q_0` with `β γ ∈ I` for all incoming `γ` and outgoing `β` at `v_1` (interior `{v_1}`).
- **Type I (Clean Zero-Bridge, Claim 184(2)):** Minimal zero path `p = (v_0 →_{α_0} v_1 → … →_{α_{r-1}} v_r) ∈ I` (`r ≥ 2`) with `deg_Q(v_j) = 2` for `1 ≤ j ≤ r - 1`.
- **Type II (Endpoint-Path-Branched Zero-Bridge):** Minimal zero path `p = (v_0 →_{α_0} v_1 → … →_{α_{r-1}} v_r) ∈ I` (`r ≥ 2`) where either (i) `v_1 ∉ {v_0, v_r}`, `deg_Q(v_j) = 2` (`2 ≤ j ≤ r - 1`), and deleting `{α_0, α_1}` separates a finite hanging path `T` rooted at `v_1` (interior `T ∪ {v_2, …, v_{r-1}}`); (ii) dual at `v_{r-1}`; or (iii) 1-loop `r = 2`, `α^2 ∈ I` at `c`, and `Q \ {α}` is a finite hanging path `T` rooted at `c`.
- **Type III (One-Sided Killed Path-Branched Bridge):** Arrow `α_0: v_0 → v_1` with `β α_0 ∈ I` for all outgoing `β` from `v_1` (`rad(A) · α_0 = 0`), where deleting `α_0` and all outgoing arrows from `v_1` separates a finite hanging path `T^{in}` rooted at `v_1` (`m ≥ 0`, no restriction on outgoing arrows `β`, which may lie on arbitrary cycles; interior `T^{in}`), or the exact right-killed dual `α_1: v_1 → v_2` (`α_1 · rad(A) = 0`, hanging path `T^{out}`).

**Theorem 2 (`proved/agent`).** *If `Q` admits a set `P = {p_1, …, p_k}` of pairwise interior-disjoint bridges of Types 0, I, II, or III (interiors disjoint from all external endpoints) whose splitting turns `Q` into a finite forest `Q_{split} = C_1 ⊔ … ⊔ C_q`, then `brick-discrete ⇔ E-finite ⇔ brick-finite` (and over every field `k`, `E-finite ⇔ brick-finite` via Claim 173(3)).*

*Proof.* Assume `A` is brick-discrete; by Claim 181 every brick is `F(N)` for a `G`-brick `N` on a finite subtree of `Q̃`.

1. **Splitting across every lift `p̃` of `p_t ∈ P`:**
   - *Type 0:* Split `N(u_1) = U ⊕ W` where `U = ∑ im(N(γ)) ⊆ ⋂ ker(N(β))`.
   - *Type I:* Claim 184 Theorem 2.
   - *Type II (left-endpoint branched `T̃` at `u_1`; dual at `u_{r-1}`):* Decompose `N|_{p̃} = P_R ⊕ P_L` where `P_R` consists of `[1, r]`-summands and `P_L` of remaining intervals containing `u_1` (so `P_L(u_1) = K := ker(α_{r-1} ⋯ α_1)`). Because `[1, r]` maps onto `[1, b] ↪ [a, b]` with isomorphism at `u_1`, any complement `U_R'` of `K` yields a decomposition `N|_{p̃} = P_R' ⊕ P_L` with `P_R'(u_1) = U_R'`. Applying Lemma 1.1 + Prop. 1.2 to `N|_{T̃}` and `0 ⊆ K ⊆ N(u_1)` gives `N|_{T̃} = M_0 ⊕ M_1 ⊕ M_2` (`M_1(u_1) = K`), yielding `N = N_1 ⊕ N_2` in `mod(Ã)` where `N_1(α_{r-1}) = 0` and `N_2(α_0) = 0` with `N_2(α_1), …, N_2(α_{r-2})` isomorphisms and `N_2(α_{r-1})` injective (monomial relations across `u_1` hold since `im(α_0) ⊆ K = M_1(u_1)` and `q'(N) ⊆ K` whenever `α_j ⋯ α_1 q' = 0`). The 1-loop case `α^2 = 0` splits directly via `0 ⊆ im(α_{k-1}) ⊆ ker(α_k) ⊆ N(c^{(k)})`.
   - *Type III (left-killed `α_0` with `T̃^{in}`):* Apply Lemma 1.1 + Prop. 1.2 to `0 ⊆ im(N(α_0)) ⊆ ⋂_β ker(N(β)) ⊆ N(u_1)`, giving `N = N_L ⊕ N_{mid} ⊕ N_R` in `mod(Ã)`.
2. **Forcing cuts via `Hom_Ã(g_t N, N) = 0`:** Excluding finitely many bricks inside a single bridge interior, `N` lives on a translate of one `C_i ⊆ Q_{split}`. If `C_i` contains both `D_t^-` and `D_t^+` and `N` is nonzero on both, `C_i ∩ g_t C_i = D_t^-` is a submodule of `C_i` and quotient of `g_t C_i`, so `0 = Hom_Ã(g_t N, N) = Hom_{A_{D_t}}(N|_{D_t^+}, N|_{D_t^-})`.
   - For Type 0, this is impossible (forcing one side to vanish); for Type I, Claim 184 kills some `α_{t, j}`.
   - For Type II (left-endpoint branched): summands of `N|_{D_t^-}` have form `Y_{p', q'}` (`P_{p'}` on `T_t` joined with `[1, q']`), summands of `N|_{D_t^+}` have form `Y_{p, r_t-1}`, and `Hom(Y_{p, r_t-1}, Y_{p', q'}) ≠ 0 ⇔ P_p ≤ P_{p'}` (using Prop. 1.2(2)), forcing a cut `c_t ∈ {1, …, m_{t,0}}` separating `S^-` and `S^+`.
   - For Type III: Prop. 1.2(2) similarly forces a cut `c_t ∈ {0, …, m_{t,0}+1}`.
3. **Exact contraction-deletion cut algebras `A(C_i; c)`:** For each component `C_i` and cut tuple `c = (c_1, …, c_k)`, construct the finite forest monomial algebra `A(C_i; c)` by deleting killed arrows/vertices, replacing `T_t^±` by `T_t^±(c_t)` (Prop. 1.2(3)), contracting `α_{t,1}^+, …, α_{t,r_t-2}^+` for Type II, and reducing relations across contracted edges. Expansion `Φ_c: mod(A(C_i; c)) ↪ mod(A_{C_i})` is fully faithful and exact, and every non-interior brick of `A` has the form `F(Φ_c(N̄))`.
4. **Converse (every non-interior brick of `A(C_i; c)` expands to a `G`-brick of `A`):** If some `A(C_i; c)` were rep-infinite, Bongartz's theorem gives a `1`-parameter family `{M̄_λ}` of bricks of one dimension vector `d̄`, none supported in a single interior. Put `M_λ = Φ_c(M̄_λ)`. Only `g = g_t^{±1}` can meet `C_i`.
   - `Hom_Ã(g_t M_λ, M_λ) = 0` directly by the `S^+ > S^-` cut (Prop. 1.2(2)–(3)).
   - `Hom_Ã(M_λ, g_t M_λ) = 0`: For Type II, Lemma 1.1 on `0 ⊆ ker(M_λ(α_{t, r_t-1} ⋯ α_{t, 1})) ⊆ M_λ(v_{t,1}^+)` forces `M_λ(α_{t, r_t-1})` injective (else splits off `M_λ`), so any `f: M_λ → g_t M_λ` vanishes at `v_{t, r_t-1}^-`, hence along `v_{t,1}^- → … → v_{t, r_t-1}^-`, hence on all of `T_t^-` by the Zero-at-Root Lemma. For Type III (left-killed), Lemma 1.1 forces `M_λ(α_{t,0})` surjective, killing `f_{v_{t,1}^-}` and hence `f|_{T_t^{in}} = 0` by Zero-at-Root.
   Thus `{F(M_λ)}` is a `1`-parameter family of bricks of `A` of fixed dimension vector `F(d̄)`, contradicting brick-discreteness. Hence every `A(C_i; c)` is rep-finite, so `brick(A)` is finite. □

---

## 3. Theorem 3: General Unicyclic Structure & Universal Periodic-Module Criterion (`proved/agent`)

Let `A = kQ/I` (`k = \overline{k}`) be connected unicyclic (`b_1(Q) = 1`, unique cycle `C`, `G = ⟨g⟩ ≅ ℤ`), and fix a cycle arrow `α: x → y` orienting `C̃` as `… →_{α_{-1}} B_0 →_{α_0} B_1 → …` where `B := A/(α)`.

**Theorem 3 (`proved/agent`).**
1. *If `A` is brick-discrete, then `B = A/(α)` is representation-finite (Bongartz), and every `G`-brick `N` spanning `[0, L]` satisfies `Hom_A(F(N|_{[0, a]}), F(N|_{[b, L]})) = 0` (`0 ≤ a < b ≤ L`) and `Hom_{[s, L]}((g^s N)|_{[s, L]}, N|_{[s, L]}) = 0` (`1 ≤ s ≤ L`).*
2. *(Universal Periodic-Module Finite-Hom Criterion): For every `d ≥ 1` and every nonzero `⟨g^d⟩`-periodic `Ã`-module `M̃` (f.d. on `D_0 = B_0 ∪ … ∪ B_{d-1}`), the twisted family `M_λ = F(M̃, λ)` (`λ ∈ k*`, constant dimension vector) satisfies*
   $$\operatorname{Hom}_A(M_1, M_\mu) \neq 0 \;\;\forall\,\mu \in k^* \quad\Longleftrightarrow\quad \exists\, r \in \{0, \dots, d-1\} \text{ and a nonzero finite-support } \tilde A\text{-morphism } \varphi: \tilde M \to g^r \tilde M.$$
   *In particular, under `E`-finiteness (Claim 174), every nonzero `⟨g^d⟩`-periodic `Ã`-module `M̃` admits such a nonzero finite-support morphism.*
3. *(Non-Thin Brick-Band Exclusion): If `X ∈ brick(B)` admits any nonzero linear map `f: X(x) → X(y)` such that `(X, f)` satisfies `I`, then `{(X, λ f) : λ ∈ k*}` is a `1`-parameter family of pairwise Hom-orthogonal bricks of `A` of dimension vector `dim X`.*

*Proof.* (1) `B` is a brick-discrete finite tree monomial algebra, hence rep-finite by Bongartz; `N|_{[b, L]} ⊆ N` and `N ↠ N|_{[0, a]}` rule out nonzero maps `F(N|_{[0, a]}) → F(N|_{[b, L]})`. (2) By Mackey's formula, `Hom_A(M_1, M_μ) = ⨁_{r=0}^{d-1} ker(μ P_r - Q_r)` where `P_r(f) = (g^r M̃)(α_{d-1}) ∘ f_{x^{(d-1)}}` and `Q_r(f) = f_{y^{(0)}} ∘ M̃(α_{d-1})` on `W_r = Hom_{Ã|_{D_0}}(M̃|_{D_0}, (g^r M̃)|_{D_0})`. Since `k*` is infinite, `Hom_A(M_1, M_μ) ≠ 0` for all `μ ∈ k*` iff some pencil `μ P_r - Q_r` has a nonzero polynomial kernel `f(μ) = ∑_{j=0}^t v_j μ^j ∈ W_r[μ]`, whose coefficients `v_0, …, v_t` assemble precisely to a nonzero finite-support `Ã`-morphism `φ: M̃ → g^r M̃` supported on `D_0 ∪ … ∪ D_t` (and conversely). (3) Every `φ ∈ Hom_A((X, λ f), (X, μ f))` restricts to `c · id_X ∈ End_B(X)`, and commuting with `α` gives `(μ - λ) c f = 0`. □

---

## 4. Computational Sharpness Witnesses & Unicyclic Census (`verified-computationally`)

All AR-knitting runs used `qpa-rust 0.2.1` over `GF(101)`; `e(g)` was checked over `GF(1000003)`:

1. **Wild `Q_{split}` with rep-finite exact cut algebras (`E_8 A`):** On the 8-vertex Type II algebra `x_0→x_1→x_2→x_3→c_0←x_4`, `c_0→_{a_0} c_1→_{a_1} c_0`, `c_1→z` modulo `(a_0 a_1, a_1 a_0)`, `Q_{split}` is wild (min Euler eigenvalue `-0.0182`), yet its three exact cut algebras `A(Q_{split}; c)` are all rep-finite (`#ind = 120, 119, 120`), certifying brick-finiteness by Theorem 2.
2. **Sharpness of `i ∈ {1, r - 1}` and path `T`:** For `r = 4, i = 2` with hanging path of length `2`, the brick `(1,2,3,2,1,2,1)` crosses `p`; for `r = 2` with a `D_4` hanging tree, `(1,2,1,2,1,1)` crosses `p`.
3. **Unbounded-span non-thin `G`-bricks (`A_5`):** On the 5-vertex acyclic Schurian unicyclic algebra `c_0→_{α_0} c_1→_{α_1} c_2←_β c_0, w→_γ c_1→_δ z` modulo `(α_1 α_0)`, gluing `L` copies of `(1,2,1,1,1)` along `β_k` produces explicit non-thin `G`-bricks `N_L` of arbitrary span `L` (verified `L = 2, 3, 4`), while `A_5` is `E`-infinite by Theorem 3(3) (`M_λ` of dim `(1,2,1,1,1)`).
4. **3–6 vertex unicyclic census (`0` counterexamples):** All scanned 1-loop, 2-cycle, and 3-branch unicyclic monomial algebras obey `E-finite ⇔ brick-finite`, while identifying genuinely rep-infinite yet brick-finite / `E`-finite examples with `I_H ≠ 0` rep-infinite finite subtrees (such as `B_3 = k(w→_g c→_d z, c→_a c)/(a^3, gd, gad, ga^2 d)` and `A_4/(aba, bab, gabd)`).
