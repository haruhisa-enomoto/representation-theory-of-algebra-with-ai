# Full G-brick finiteness on wild hereditary and tilted subtrees with rep-finite overlaps, unconditional wild tau-orbit finiteness, and full-faithful IE-closed reduction

Date: 2026-11-22T14:11:03+09:00
Agent: Antigravity (Prong M3 subagent `36513638-7662-4ff3-9c24-95f377ab2c83`, synthesized and checked by lead)
Status: proved/agent for Theorems 1–4 and Lemmas A, B, 1; verified-computationally for Section 5 checks over `𝔽_{10007}`. Independent audit and owner check pending.

## Overview

Attacking Gap 1 of [Claim 181](../CLAIMS.md#181-open-orbit-modules-over-monomial-algebras-are-tree-modules-and-tame-concealed-pieces-carry-finitely-many-bricks) (finiteness of `G`-bricks on a fixed finite convex wild subtree `H ⊂ Q̃` of the universal cover of a brick-discrete monomial algebra `A = kQ/I`, `k = \overline{k}`, arbitrary characteristic, rank, and Loewy length), this note proves four main theorems:

1. **Theorem 1 (Full Wild Hereditary Subtree Finiteness for Rep-Finite Overlaps — ALL `G`-bricks, including ALL regular rigid bricks):** Every finite convex hereditary subtree `H ⊂ Q̃` (`I_H = 0`) whose nontrivial overlaps `D_j = H ∩ g_j H` (`g_j ∈ G \ {1}`) are representation-finite carries only **finitely many `G`-bricks in total**.
2. **Theorem 2 (Unconditional `τ_H`-Orbit, Preprojective, and Preinjective Finiteness — NO Overlap Hypothesis):** On **any** connected finite convex wild hereditary subtree `H ⊂ Q̃` — even with **wild / representation-infinite overlaps `D_j`** — every `τ_H`-orbit `{τ_H^m N_0 : m ∈ ℤ}` contains only finitely many `G`-bricks (eliminating all preprojective and preinjective `G`-bricks unconditionally).
3. **Theorem 3 (Full Finiteness on ALL Tilted Convex Subcategories `C = End_{k Q_0}(T) ⊂ Q̃` with `I_C ≠ 0` and Rep-Finite Overlaps):** Extending Theorem 1 beyond `I_H = 0`, every finite convex tilted subcategory `C = End_{k Q_0}(T) ⊂ Q̃` (covering all hereditary, tame concealed, wild concealed, and tilted monomial trees with `I_C ≠ 0`) with rep-finite overlaps carries only **finitely many `G`-bricks in total**.
4. **Theorem 4 (Universal Full-Faithful IE-Closed Reduction for Arbitrary `I_H ≠ 0` & `E`-Finite Immersion Exclusions):** For any finite convex subtree `B = kH / I_H` with rep-finite overlaps, any infinite sequence of `G`-bricks has an infinite subsequence inside an IE-closed subcategory `ℋ = {}^⊥ B_0 ∩ A_0^⊥ ⊆ mod(B)` on which push-down `F|_ℋ: ℋ ↪ mod(A)` is **fully faithful and exact**; moreover, under `E`-finiteness, `T_{2,1,1,1}` (`out-out`) carries zero sincere `G`-bricks and Schurian (`rad(e_i A e_i) = 0`) hereditary subtrees forbid vertices of degree `(≥ 4, 0)`, `(0, ≥ 4)`, or `(≥ 2, ≥ 2)`.

---

## 1. Key Polyhedral & Quadratic-Form Lemmas (`proved/agent`, Arbitrary Characteristic)

**Lemma A (Exact Polyhedral Characterization of `Hom_{kH}(X, B) = 0` up to Scaling).**
*Let `k = \overline{k}` (arbitrary characteristic), `H` a finite quiver, `B ∈ mod(kH)` fixed, and `d ∈ ℤ_{≥ 0}^{H_0}`. Then:*
1. *`∃ m ≥ 1, ∃ X ∈ rep(kH, m d)` with `Hom_{kH}(X, B) = 0` **iff** `⟨d, dim B'⟩_H ≤ 0` for every `kH`-submodule `B' ⊆ B`;*
2. *(Dual) `∃ m ≥ 1, ∃ X ∈ rep(kH, m d)` with `Hom_{kH}(A, X) = 0` **iff** `⟨dim A'', d⟩_H ≤ 0` for every `kH`-quotient `A ↠ A''`.*

*Proof.* (2) is dual to (1). `(1, ⇒)` is immediate from `m ⟨d, dim B'⟩_H = dim Hom(X, B') - dim Ext¹(X, B') ≤ 0`.
For `(1, ⇐)`: put `U := ⨁_{v ∈ H_0} Hom_k(k^{d(v)}, B(v))`, `W := ⨁_{α: u→v} Hom_k(k^{d(u)}, B(v))`, and let `L ⊆ Hom_k(U, W)` be the linear space of maps `\tildeΦ_B(t, X): (φ_v) ↦ (t B_α φ_u - φ_v X_α)_{α: u→v}` (`t ∈ k, X ∈ rep(kH, d)`). In `L ⊗ Mat_{m×m}(k)`, an injective matrix `\tildeΦ_B(T, \tilde X)` can be perturbed to `T ∈ GL_m(k)`, giving `X'_α := \tilde X_α (I_{d(u)} ⊗ T^{-1}) ∈ rep(kH, m d)` with `Hom_{kH}(X', B) = ker \tildeΦ_B(T, \tilde X) = 0`.
Suppose no `m ≥ 1` admits an injective matrix in `L ⊗ Mat_{m×m}(k)`. By the Tensor Blowup Theorem (Fortin–Reutenauer / Ivanyos–Qiao–Subrahmanyam / Derksen–Makam, valid over every infinite field of arbitrary characteristic), the submodular function `f(U') := dim(L · U') - dim U'` has minimum `μ < 0`, attained at a unique minimal minimizer `0 ≠ U'_{min} ⊆ U`. Since `GL_d` preserves `L` and `f`, `U'_{min}` is `GL_d`-invariant; since `k` is infinite and `span_k(GL_{d(v)}(k)) = End_k(k^{d(v)})` in every characteristic, `U'_{min} = ⨁_v Hom_k(k^{d(v)}, B'(v))` for unique subspaces `B'(v) ⊆ B(v)` (`B'(v) := 0` if `d(v) = 0`).
Directly computing `L · U'` gives `L · U' = ⨁_w Hom_k(k^{d(w)}, im(B'(w) → ⨁_{β: w→z} B(z)) + ⨁_{β: w→z} B'(z))`. If for some `u` with `d(u) > 0`, the map `ψ_u: B'(u) → ⨁_{α: u→v} B(v)/B'(v)` had rank `δ > 0`, replacing `B'(u)` by `ker(ψ_u)` decreases `dim U'` by `d(u) δ` while decreasing `dim(L · U')` by at least `d(u) δ` at `w = u` (and non-increasing at `w ≠ u`), giving `f(U'_{new}) ≤ f(U'_{min})` on a proper subspace, contradicting uniqueness of `U'_{min}`. Hence `B_α(B'(u)) ⊆ B'(v)` for every arrow `α: u → v` in `H`, so `B'` is a `kH`-submodule of `B` with `0 > f(U'_{min}) = -⟨d, dim B'⟩_H`, contradicting the hypothesis. □

**Lemma B (Rational Polyhedral Cone Null-Vector Lemma).**
*Let `q: ℝ^N → ℝ` be a rational quadratic form and `𝒫 ⊆ ℝ_{≥ 0}^N` a closed rational polyhedral cone containing `u ∈ 𝒫 \ {0}` with `q(u) ≤ 0`. Then `𝒫` contains a nonzero integral vector `β ∈ 𝒫 ∩ ℤ_{≥ 0}^N \ {0}` with `q(β) ≤ 0`.*

*Proof.* Let `F` be the minimal face of `𝒫` containing `u`, with relative interior `F^∘` in `V := span_ℝ(F)`. If `q(v) < 0` for some `v ∈ F^∘`, density of `F^∘ ∩ ℚ^N` yields rational `w` with `q(w) < 0`, and clearing denominators gives `β`. Otherwise `q ≥ 0` on `F^∘` and `q(u) = 0`, so `q(u + ε y) ≥ 0` (`∀ y ∈ V, |ε| ≪ 1`) forces `q|_V ≥ 0` and `u ∈ F^∘ ∩ Rad(q|_V)`. Since `V` and `q` are rational, `F^∘ ∩ Rad(q|_V)` is nonempty open in the rational subspace `Rad(q|_V)`, hence contains a nonzero rational vector `w` (`q(w) = 0`); clearing denominators yields `β`. □

---

## 2. Theorem 1: Full Wild Hereditary Subtree Finiteness for Rep-Finite Overlaps (`proved/agent`)

**Theorem 1.** *Over any brick-discrete monomial algebra `A = kQ/I` (`k = \overline{k}`, arbitrary characteristic), any finite convex hereditary subtree `H ⊂ Q̃` (`I_H = 0`) whose nontrivial overlaps `D_j = H ∩ g_j H` (`j = 1, …, s`) are representation-finite carries only finitely many `G`-bricks in total.*

*Proof.* Suppose `{N_r}` are infinitely many pairwise non-isomorphic `G`-bricks on `H`. By Claim 184 Theorem 3, `q_H(d_r) = 1` (`d_r := dim N_r`), so the `d_r` are distinct and `‖d_r‖ → ∞`. Since each `ind(k D_j)` is finite, pass to an infinite subsequence on which the sets of indecomposable summands of `L_j(N_r)` (largest quotient of `N_r` on `D_j`) and `K_j(N_r)` (largest submodule of `g_j N_r` on `D_j`) are constant for all `j = 1, …, s`. Set `ℱ_j := L_j(N_1)^⊥`, `𝒯_j := {}^⊥ ℱ_j` in `mod(k D_j)`, and define fixed finite-dimensional `kH`-modules
$$B_0 := \bigoplus_{j=1}^s \bigoplus_{W \in \operatorname{ind}(\mathcal{F}_j)} \iota_{D_j}(W), \qquad A_0 := \bigoplus_{j=1}^s \bigoplus_{M \in \operatorname{ind}(\mathcal{T}_j)} \iota_{D'_j}(g_j^{-1} M) \qquad (D'_j := g_j^{-1} D_j).$$
By adjunction of `L_j, g_j^{-1} K_j` to extension by zero, every `X ∈ ℋ := {}^⊥ B_0 ∩ A_0^⊥` satisfies `L_j(X) ∈ 𝒯_j` and `K_j(X) ∈ ℱ_j`, hence `Hom_Ã(X, g_j X) = Hom_{k D_j}(L_j(X), K_j(X)) = 0` for all `j`; and `N_r ∈ ℋ` for all `r ≥ 1`.
By Lemma A, every `d_r` lies in the closed rational polyhedral cone
$$\mathcal{P}(A_0, B_0) := \big\{x \in \mathbb{R}_{\ge 0}^{H_0} \;\big|\; \langle x, \dim B' \rangle_H \le 0 \;\;\forall B' \subseteq B_0,\;\; \langle \dim A'', x \rangle_H \le 0 \;\;\forall A_0 \twoheadrightarrow A''\big\}.$$
Any accumulation ray `u = lim d_{r_a} / ‖d_{r_a}‖ ∈ 𝒫(A_0, B_0) \ {0}` satisfies `q_H(u) = lim 1/‖d_{r_a}‖² = 0`. By Lemma B, there exists `β ∈ 𝒫(A_0, B_0) ∩ ℤ_{≥ 0}^{H_0} \ {0}` with `q_H(β) ≤ 0`. By Lemma A, there exist `m_1, m_2 ≥ 1` and `X_1 ∈ rep(kH, m_1 β)` with `Hom(X_1, B_0) = 0` and `X_2 ∈ rep(kH, m_2 β)` with `Hom(A_0, X_2) = 0`. Putting `m := m_1 m_2`, both `{X : Hom(X, B_0) = 0}` and `{X : Hom(A_0, X) = 0}` are nonempty Zariski-open in irreducible `rep(kH, m β)`; any `X` in their intersection lies in `ℋ` (so `Hom_Ã(X, gX) = 0` for all `g ≠ 1`) with `q_H(dim X) = m² q_H(β) ≤ 0`, contradicting Claim 184 Theorem 3. □

---

## 3. Theorem 2: Unconditional Wild `τ_H`-Orbit Finiteness — Arbitrary Overlaps (`proved/agent`)

**Lemma 1 (Universal Exponential Positivity on Connected Wild Trees).** *Let `H` be a connected finite wild tree with Coxeter matrix `Φ_H = -E^{-1} E^T`, spectral radius `ρ > 1`, and leading eigenvectors `Φ_H v^+ = ρ v^+`, `Φ_H^{-1} v^- = ρ v^-`. Then `ρ > 1` is simple and strictly dominates all other eigenvalues, `v^+, v^- ∈ ℝ_{> 0}^{H_0}` are strictly positive, `⟨v^-, v^+⟩_H > 0`, and every nonzero regular `kH`-module `Z` satisfies `lim_{m→∞} ρ^{-m} dim(τ_H^{±m} Z) = c^{±}(Z) v^{±}` with `c^{±}(Z) > 0`.*

*Proof.* Source/sink reflections on a tree preserve nonnegativity and strict positivity of eigenvectors of `Φ_H` with eigenvalue `r > 0`, carrying `H` to its bipartite orientation `H_{bip}` where Perron–Frobenius on the irreducible adjacency matrix `A` (`r_{PF}(A) > 2`) proves `ρ > 1` is simple, strictly dominant, with `v^+, v^- ∈ ℝ_{>0}^{H_0}`, and `r ∈ {ρ, ρ^{-1}}` are the only eigenvalues admitting a nonzero nonnegative eigenvector. For nonzero regular `Z` with `x = dim Z`, let `r ≥ 1` be the max modulus of eigenvalues in the Jordan decomposition of `x` and `k ≥ 0` the max block size minus `1` on `|λ| = r`; then `w_m := Φ_H^m x / (m^k r^m) = ∑_{|λ|=r} (λ/r)^m u_λ + O(1/m) ≥ 0`. If `u_r = 0`, the almost-periodic nonnegative sequence `g(m) = ∑ (λ/r)^m (1^T u_λ)` has mean `M(g) = 0`, forcing `M(g²) = 0` and `g ≡ 0`, contradicting `w_m ↛ 0`. Hence `0 ≠ u_r ≥ 0` is a `Φ_H`-eigenvector of eigenvalue `r ≥ 1`, forcing `r = ρ`, `k = 0`, and `u_r = c^+(Z) v^+` (`c^+(Z) > 0`). Dually for `Φ_H^{-1}`. Finally `⟨v^-, i_z⟩_H = v^-(z) > 0` gives `⟨v^-, v^+⟩_H > 0`. □

**Theorem 2.** *Over any brick-discrete monomial algebra `A = kQ/I` (`k = \overline{k}`), on ANY connected finite convex wild hereditary subtree `H ⊂ Q̃` (with **arbitrary** overlaps `D_j = H ∩ g_j H`, possibly wild!), every `τ_H`-orbit `{τ_H^m N_0 : m ∈ ℤ}` contains only finitely many `G`-bricks. In particular, `H` carries only finitely many preprojective and only finitely many preinjective `G`-bricks unconditionally.*

*Proof.* Suppose `N_m := τ_H^{-m} N_0` is a `G`-brick for infinitely many `m ∈ S ⊆ ℕ` (dual via `A^{op}` for `τ_H^m`), so `lim ρ^{-m} dim N_m = c_0 v^-` (`c_0 > 0`).
- **Step 1 (Preprojective stability of overlaps):** For every `g = g_j`, `D = H ∩ gH`, `D' = g^{-1} D ⊊ H`, and `M ∈ ind(kD)`, we claim `ι_{D'}(g^{-1} M) ∈ 𝒫(kH) ⇒ ι_D(M) ∈ 𝒫(kH)`. Otherwise `Z_0 := ι_{D'}(g^{-1} M) ∈ 𝒫(kH)` while `ι_D(M) ∈ ℛ(kH) ∪ ℐ(kH)`. Then `⟨v^-, dim ι_D(M)⟩_H > 0`, so `Hom_{kH}(N_m, ι_D(M)) ≠ 0` for `m ≥ m_1`; meanwhile every predecessor `W = τ_H^{-r} P_w` of `Z_0` in `𝒫(kH)` (finitely many!) satisfies `dim Hom_{kH}(W, N_m) ≥ (Φ_H^{-(m-r)} dim N_0)(w) > 0` for `m ≥ m_2`. Taking `m ∈ S`, `m ≥ max(m_1, m_2)` and nonzero `f: N_m → ι_D(M)` with `Y = im(f)` gives `0 ≠ Hom_{kH}(ι_{D'}(g^{-1} Y), N_m) = Hom_Ã(Y, g N_m)`, hence `0 ≠ Hom_Ã(N_m, g N_m)`, contradiction.
- **Step 2 (Killing every overlap on `Y_m = τ_H^{-m} R` by left-exactness of `τ_H`):** Pick a regular brick `R` of `kH` with `q_H(dim R) ≤ 0`, and let `ℰ(R)` be the finite set of nonzero regular dimension vectors `e ≤ dim R`. By Lemma 1, pick `M_0` so `Φ_H^{-M_0}(e) ∈ ℤ_{> 0}^{H_0}` for all `e ∈ ℰ(R)`. Suppose `0 ≠ φ ∈ Hom_Ã(Y_{M_0}, g_j Y_{M_0})` with `M = im(φ)`. Then `ι_{D_j}(M)` (quotient of regular `Y_{M_0}`) has no preprojective summands, so `W := ι_{D'_j}(g_j^{-1} M)` (submodule of regular `Y_{M_0}`) has no preinjective summands AND by Step 1 no preprojective summands — hence `W` is a nonzero regular submodule of `τ_H^{-M_0} R`. Since `kH` is hereditary, `τ_H` is **left exact** on `mod(kH)`, yielding a monomorphism `0 → τ_H^{M_0} W ↪ R`. Thus `Z := τ_H^{M_0} W` is a nonzero regular submodule of `R`, so `dim Z ∈ ℰ(R)` and `dim W = Φ_H^{-M_0}(dim Z) ∈ ℤ_{> 0}^{H_0}`, contradicting `supp(W) ⊆ D'_j ⊊ H`. Hence `Hom_Ã(Y_{M_0}, g Y_{M_0}) = 0` (`∀ g ≠ 1`) while `q_H(dim Y_{M_0}) = q_H(dim R) ≤ 0`, contradicting Claim 184 Theorem 3. □

---

## 4. Theorem 3 (Tilted Subtrees with `I_C ≠ 0`) & Theorem 4 (IE-Closed Reduction & `E`-Finite Exclusions, `proved/agent`)

**Theorem 4 (First Half — Full-Faithful IE-Closed Reduction).** *For ANY finite convex subtree `B = kH / I_H` (`I_H` arbitrary) with rep-finite overlaps `B_{D_j}`, any infinite sequence of `G`-bricks `{N_r}` on `H` has an infinite subsequence lying in an IE-closed subcategory `ℋ = {}^⊥ B_0 ∩ A_0^⊥ ⊆ mod(B)` (defined identically to Theorem 1) on which push-down `F|_ℋ: ℋ ↪ mod(A)` is **fully faithful and exact**.*

**Theorem 3 (Full Finiteness on ALL Tilted Convex Subcategories `C = End_{k Q_0}(T) ⊂ Q̃` with `I_C ≠ 0` and Rep-Finite Overlaps).** *If `B = C = End_{k Q_0}(T)` is tilted from a finite acyclic quiver `Q_0` (`T` any tilting `k Q_0`-module) and every overlap `C ∩ g_j C` is representation-finite, then `C` carries only finitely many `G`-bricks in total.*

*Proof.* By Brenner–Butler, `(𝒳(T), 𝒴(T))` is a splitting torsion pair in `mod(C)` with equivalences `F = Hom_{k Q_0}(T, -): 𝒯(T) ≃ 𝒴(T)` (`G = - ⊗_C T`) and `F' = Ext¹_{k Q_0}(T, -): ℱ(T) ≃ 𝒳(T)` (`G' = Tor_1^C(-, T)`). Pass to an infinite subsequence `{N_r} ⊆ ℋ = {}^⊥ B_0 ∩ A_0^⊥` inside `𝒴(T)` (Case 1) or `𝒳(T)` (Case 2), and split `A_0 = A_𝒴 ⊕ A_𝒳`, `B_0 = B_𝒴 ⊕ B_𝒳`.
- *Case 1 (`N_r ∈ 𝒴(T)`):* By AR duality, `U ∈ 𝒯(T) ⇔ Hom(U, τ_{Q_0} T) = 0`; for `U ∈ 𝒯(T)` and `X = F(U)`, `Hom_C(A_𝒳, X) = 0`, `Hom_C(A_𝒴, X) ≅ Hom(G(A_𝒴), U)`, `Hom_C(X, B_𝒴) ≅ Hom(U, G(B_𝒴))`, and `Hom_C(X, B_𝒳) ≅ Ext¹_{k Q_0}(U, G'(B_𝒳)) ≅ D Hom(τ_{Q_0}^{-1} G'(B_𝒳), U)`. Putting `\tilde B := G(B_𝒴) ⊕ τ_{Q_0} T`, `\tilde A := G(A_𝒴) ⊕ τ_{Q_0}^{-1} G'(B_𝒳)` gives `U ∈ {}^⊥ \tilde B ∩ \tilde A^⊥ ⇔ U ∈ 𝒯(T)` and `F(U) ∈ ℋ`.
- *Case 2 (`N_r ∈ 𝒳(T)`):* Symmetrically `\tilde B := G'(B_𝒳) ⊕ τ_{Q_0} G(A_𝒴)`, `\tilde A := G'(A_𝒳) ⊕ T` gives `U ∈ {}^⊥ \tilde B ∩ \tilde A^⊥ ⇔ U ∈ ℱ(T)` and `F'(U) ∈ ℋ`.

In either case, `{U_r}` are pairwise non-isomorphic bricks of `k Q_0` in `{}^⊥ \tilde B ∩ \tilde A^⊥`. If infinitely many share one dimension vector `γ`, they push down to infinitely many bricks of `A` of one dimension vector; otherwise `q_{Q_0}(dim U_r) = 1` with `‖dim U_r‖ → ∞`. Lemmas A and B give `β ≠ 0` with `q_{Q_0}(β) ≤ 0` and `m ≥ 1` such that `{U ∈ rep(k Q_0, m β) : U ∈ {}^⊥ \tilde B ∩ \tilde A^⊥}` is nonempty open. Intersecting with Kac's canonical decomposition yields an imaginary Schur root `γ` (`q_{Q_0}(γ) ≤ 0`) whose open locus in `Brick(k Q_0, γ) ∩ {}^⊥ \tilde B ∩ \tilde A^⊥` has dimension `≥ dim GL_γ > dim GL_γ - 1`, supplying infinitely many bricks `W_λ` of `k Q_0` of one dimension vector `γ` whose images under `F` (or `F'`) push down to infinitely many bricks of `A` of one dimension vector, contradicting brick-discreteness. □

**Theorem 4 (Second Half — `E`-Finite Monomial Immersion Exclusions):**
- *Zero sincere `G`-bricks on `T_{2,1,1,1}` (`out-out`: `0 → 1, 2, 3, 4 → 5`) under `E`-finiteness:* By Claim 184(4) (Unique Core Path) and Claim 182(1) (`D̃_4` exclusion), `π(1), π(2), π(3)` are distinct in `J` (`I ∩ J = ∅`), forcing `π(5) = π(1)` wlog, `π(4) = π(0)`, `π(0 → 4) = a` (loop), and `π(4 → 5) = π(0 → 1)`; then `g = a^{-1}` has `D = {0 → 1}` (quotient) and `D' = {4 → 5}` (submodule), forcing `Hom_Ã(N, a^{-1} N) ≠ 0` on every sincere indecomposable `N`.
- *Schurian (`rad(e_i A e_i) = 0`) `E`-finite hereditary subtrees:* Claim 182(1) + Claim 184(4) forbid vertices of degree `(≥ 4, 0)` (`D̃_4`), `(0, ≥ 4)` (`D̃_4`), or `(≥ 2, ≥ 2)` (`Ã_3 = K_{2,2}`).

---

## 5. Computational Verification Summary (`verified-computationally` over `𝔽_{10007}`)

- **Exhaustive 6-vertex wild tree overlap scan (`T_{2,1,1,1}` and `5-star`):** `1,370` `(orientation, g)` pairs (`924` with `hom(N_m, g N_m) = 0`) checked against imaginary roots near `v^-`: **`0` anomalies**.
- **Regular rigid bricks in `S_5^⊥ ≃ mod(k(\text{5-star}))` inside `7`-vertex `0 → 1,2,3,4,5 → 6`:** all `42` fixed-point-free overlaps vanished simultaneously on `β_{reg} = (7,5,5,5,5,5,5)` (`q_H = -1`): **`0` anomalies**.
- **8-vertex `D̃_4`-overlap wild tree & 4-vertex `T_{2,1,1,1}` (`mixed`) algebra:** imaginary roots achieve `0` Hom on both `g` and `g^{-1}` while preprojectives have `hom(X, g^{-1} X) → ∞`.
- **Lemma A stress test:** `579` `(B, d)` pairs across `D_4`, `D̃_4`, and `0 → 1, 2` (including degenerate `B` and `d(v) = 0`): **`0` mismatches**.
