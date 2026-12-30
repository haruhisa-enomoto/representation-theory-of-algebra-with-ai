# King GIT moduli spaces, prehomogeneous presentation spaces, representation varieties, and exact fan descent under E-finiteness

Date: 2026-11-22T12:50:02+09:00
Agent: Antigravity (Track B subagent `a97076bf-52e6-4dfc-a112-259ea3ef1003`, synthesized and checked by lead)
Status: proved/agent (with one explicit `K_3` degree-2 determinant check verified-computationally and proved symbolically in all characteristics). Independently audited with corrections. Owner check pending.

The independent audit restricts the rank-one wall description in Proposition 4.1 to the relative interior and specifies the domain of the generic-character corollary. [Audit and corrected statements](2026-11-22-135751-audit-of-e-finiteness-characterizations.md).

## Overview

Complementing [Claim 186](../CLAIMS.md#186-doubling-detects-e-finiteness-on-semi-invariants) (semi-invariant doubling and toric `SL`-quotients), this note establishes characteristic-free geometric, GIT moduli-space, prehomogeneous vector-space, representation-variety, scattering-diagram, and submodule-polytope characterizations of `E`-finiteness, together with exact descent of the two-term silting fan over arbitrary fields:

1. **King GIT moduli spaces, degree-1 semi-invariant saturation, and affineness (Section 1.1–1.2, `k = \overline{k}`, all characteristics):** `A` is `E`-finite `⇔` every `ℳ^{ss}_θ(A, d)` has `≤ 1` point `⇔` `dim ℳ^{ss}_θ(A, d) ≤ 0` `⇔` `dim ℳ^s_θ(A, d) ≤ 0` `⇔` `Krull dim R(A, d, θ) ≤ 1` `⇔` `R(A, d, θ)_{red} ∈ {k, k[c^{U(θ)}]}` (polynomial ring in one degree-1 generator) `⇔` `rep_A(d)^{ss}_θ` is a principal open `D(c^{U(θ)})` `⇔` `rep_A(d)^{ss}_θ` is an affine scheme.
2. **Exact Galois/inseparable descent of `Σ(A)` and arbitrary-field moduli distinction (Section 1.3, EVERY field `k`):** Unconditionally over every field `k`, `Σ(A) = ι^{-1}(Σ(A_{\overline{k}}))`. Consequently, `E`-finiteness over `k` is equivalent to `≤ 1` `S`-equivalence class in `W_θ(A, d)` and to `dim ℳ^{ss}_{ι(θ)}(A_{\overline{k}}, d) ≤ 0` for all `k`-rational weights `θ ∈ K_0(proj A)` — cleanly separated from geometric `E`-finiteness (`A_{\overline{k}}` `E`-finite) by `L⟨x, y; c⟩/(x, y)²` ([Claim 173](../CLAIMS.md#173-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields)(3)).
3. **Prehomogeneous presentation spaces and general `τ`-rigidity (Section 2, `k = \overline{k}`, all characteristics):** Smoothness of scheme-theoretic stabilizers yields `codim((Aut(P_0) × Aut(P_1)) · p) = dim_k Hom_{K^b}(C_p, C_p[1])` and `tr.deg_k k(Hom_A(P_1, P_0))^{Aut(P_0)×Aut(P_1)} = e([P_0] - [P_1])` in every characteristic, characterizing `E`-finiteness by prehomogeneity of `Hom_A(P_1, P_0)`, absence of nonconstant rational presentation invariants, `e(g) = 0`, and `τ`-rigidity of general cokernels (making every Plamondon generic character a presilting monomial).
4. **`rep_A(d)` / `Brick(A, d)` geometry, scattering diagrams, and brick submodule polytopes (Sections 3–4):** Every brick of *every* algebra is degeneration-minimal; `E`-finiteness is equivalent to open brick orbits, `≤ 1` brick orbit per irreducible component of `rep_A(d)`, `dim Brick(A, d) = dim GL(d) - 1`, and `Supp_{stab}(A) ∩ ℚ^n = Σ^{(n-1)}(A) ∩ ℚ^n`. Under `E`-finiteness, `rep_A(d)` is smooth/reduced at `B` iff `Ext¹(B, B) = 0`, and the brick submodule polytopes `{P(B) : [B] = d}` form a strict antichain under inclusion.

---

## 1. King GIT Moduli Spaces, Semi-Invariant Rings, Affineness, and Arbitrary-Field Descent

### 1.1 Characteristic-Free GIT Foundation (`k = \overline{k}`, All Characteristics)

Replace `A` by its basic Morita-equivalent presentation `A ≅ kQ / I` (`Q_0 = {1, …, n}`, `I` admissible). For `d ∈ ℤ_{≥ 0}^n`, `GL(d) = ∏_{i=1}^n GL_{d_i}(k)` acts on `rep_A(d)` by `(g · M)_a = g_{t(a)} M_a g_{s(a)}^{-1}`. For `θ ∈ ℤ^n`, set `χ_θ(g) := ∏_{i=1}^n det(g_i)^{-θ_i}`, and let `R(A, d, θ) := (k[rep_A(d)][z])^{GL(d)} = ⨁_{m ≥ 0} SI(A, d)_{mθ}` where `g · z = χ_θ(g) z`. For `p: P_1 → P_0` with `[P_0] - [P_1] = θ` and `θ(d) = 0`, `c^p(M) := det Hom_A(p, M) ∈ SI(A, d)_θ`.

In every characteristic:
1. By Haboush (1975) and Nagata (1963/64), `GL(d)` is geometrically reductive and `R(A, d, θ)` is a finitely generated `ℕ`-graded `k`-algebra. Since `0 ∈ \overline{GL(d) · M}` for every `M`, `(R_0)_{red} = k`, so `ℳ^{ss}_θ(A, d) := Proj R(A, d, θ)` is a projective `k`-scheme.
2. On `X = rep_A(d)`, for every homogeneous `f ∈ R_m` (`m ≥ 1`), `(k[X]_f)^{GL(d)} = R_{(f)}`, so `(π_* 𝒪_{X^{ss}})^{GL(d)} = 𝒪_{ℳ^{ss}_θ}` as sheaves on `ℳ^{ss}_θ(A, d)`, and `π: X^{ss}(χ_θ) → ℳ^{ss}_θ(A, d)` is a good universal categorical quotient (Seshadri 1977; Mumford–Fogarty–Kirwan).
3. By geometric reductivity on `k[rep_Q(d)][z] ↠ k[rep_A(d)][z]`, `rep_A(d)^{ss}(χ_θ) = rep_A(d) ∩ rep_Q(d)^{ss}(χ_θ)`, so Hilbert–Mumford / Kempf (1978) and King (1994) identify `ℳ^{ss}_θ(A, d)(k)` with `S`-equivalence classes of `θ`-semistable modules and `ℳ^s_θ(A, d)(k)` with isomorphism classes of `θ`-stable bricks.
4. `R(A, d, θ)_{red} ↪ R(rep_A(d)_{red}, θ)` is a finite purely inseparable integral extension, preserving Krull dimension and `dim Proj`.

### 1.2 Main Moduli, Semi-Invariant, and Affineness Theorem (`k = \overline{k}`, All Characteristics)

**Theorem 1.1 (`proved/agent`).** *Let `A` be a finite-dimensional algebra over an algebraically closed field `k` of arbitrary characteristic. The following are equivalent:*
1. *`A` is `E`-finite (`ℤ^n ⊆ Σ(A)`).*
2. *For all `θ ∈ ℤ^n` (or `ℚ^n`) and `d ∈ ℤ_{≥ 0}^n`, `|ℳ^{ss}_θ(A, d)(k)| ≤ 1`.*
3. *For all `θ ∈ ℤ^n` and `d ∈ ℤ_{≥ 0}^n`, `dim ℳ^{ss}_θ(A, d) ≤ 0` (equivalently `|ℳ^{ss}_θ(A, d)(k)| < ∞`).*
4. *For all `θ ∈ ℤ^n` and `d ∈ ℤ_{≥ 0}^n`, `|ℳ^s_θ(A, d)(k)| ≤ 1`.*
5. *For all `θ ∈ ℤ^n` and `d ∈ ℤ_{≥ 0}^n`, `dim ℳ^s_θ(A, d) ≤ 0`.*
6. *For all `θ ∈ ℤ^n` and `d ∈ ℤ_{≥ 0}^n`, `Krull dim R(A, d, θ) ≤ 1`.*
7. *For all `θ ∈ ℤ^n` and `d ∈ ℤ_{≥ 0}^n`, `R(A, d, θ)_{red}` (and `R(rep_A(d)_{red}, θ)`) is isomorphic as a graded `k`-algebra to either `k` (if `ℳ^{ss}_θ(A, d) = ∅`) or `k[c^{U(θ)}] ≅ k[t]` in one degree-1 generator (where `U(θ)` is the unique 2-term presilting complex with `g(U(θ)) = θ`).*
8. *For all `θ ∈ ℤ^n` and `d ∈ ℤ_{≥ 0}^n`, `dim_k (R(A, d, θ)_{red})_m ≤ 1` for all `m ≥ 0` (equivalently for `m ≫ 0`, equivalently `dim_k R(A, d, θ)_m = O(1)`).*
9. *For all `θ ∈ ℤ^n`, `d ∈ ℤ_{≥ 0}^n`, and every irreducible component `C ⊆ rep_A(d)_{red}`, `tr.deg_k Frac(R(C, θ)) ≤ 1`.*
10. *For all `θ ∈ ℤ^n` and `d ∈ ℤ_{≥ 0}^n`, `rep_A(d)^{ss}_θ` is a single principal open `D(f)` (`f = c^{U(θ)} ∈ SI(A, d)_θ` if `θ(d) = 0`, `f = 0` otherwise).*
11. *For all `θ ∈ ℤ^n` and `d ∈ ℤ_{≥ 0}^n`, `rep_A(d)^{ss}_θ` is an affine scheme (equivalently `rep_A(d)^{ss}_{θ, red}` is affine).*

*Proof.*
- `(1) ⇒ (2)`: Under `E`-finiteness, `θ ∈ relint C(U)` for a unique basic `U = ⨁_{i=1}^t U_i ∈ 2-psilt(A)`, and `W_θ(A) = J(U)` has `n - t` simple objects whose `K_0`-classes are `ℤ`-linearly independent (extending to a `2-smc` dual to a completion of `U`). Thus at most one `θ`-polystable module exists in dimension vector `d`, so `|ℳ^{ss}_θ(A, d)(k)| ≤ 1`.
- `(2) ⇒ (3) ⇒ (5)` and `(2) ⇒ (4) ⇒ (5)`: Immediate from Nullstellensatz.
- `(5) ⇒ (1)`: If `A` is `E`-infinite, [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength) gives `θ ∈ ℤ^n, d ∈ ℤ_{≥ 0}^n` with `|ℳ^s_θ(A, d)(k)| = ∞`, hence `dim ℳ^s_θ(A, d) ≥ 1`.
- `(3) ⇔ (6) ⇔ (9)`: Let `S := R(A, d, θ)_{red}`. If `Proj S = ∅`, `S = k` and `Krull dim S = 0`. If `Proj S ≠ ∅`, `S_+` is never a minimal prime of reduced `S`, so `Krull dim R = Krull dim S = dim Proj S + 1 = dim ℳ^{ss}_θ(A, d) + 1`. Since `GL(d)` is connected, geometric reductivity on `k[X_{red}][z] ↠ k[C][z]` gives `max_C tr.deg_k Frac(R(C, θ)) = Krull dim R(A, d, θ)`.
- `(1) ⇒ (7)`: When `ℳ^{ss}_θ(A, d) ≠ ∅`, `Proj S = Spec k` forces `S` to have a unique minimal prime, so `S` is a graded domain. For any `0 ≠ f ∈ S_m` (`m ≥ 1`), `D_+(f) = Spec S_{(f)} = Spec k` forces `S_{(f)} = k` (Zariski's lemma), so `dim_k S_m ≤ 1` for all `m ≥ 0`. Writing `θ = ∑ c_i g(U_i)` (`c_i ∈ ℤ_{>0}`) and `U(θ) := ⨁ U_i^{c_i}`, every `M ∈ W_θ(A, d) = J(U)` has `Hom_{K^b}(U(θ), M) = Hom_{K^b}(U(θ), M[1]) = 0`, so `c^{U(θ)}(M) ≠ 0`. Hence `\bar{c} ∈ S_1` is nonzero and `S = k[\bar{c}] ≅ k[t]` (identically for `R(rep_A(d)_{red}, θ)`).
- `(7) ⇒ (8)`: Each `nil(R)^j / nil(R)^{j+1}` is a finitely generated graded module over `R_{red} ∈ {k, k[t]}`, hence has bounded graded dimensions `O(1)`.
- `(8) ⇒ (6)`: Hilbert–Serre gives polynomial growth of degree `Krull dim R_{red} - 1`.
- `(1) ⇒ (10) ⇒ (11)`: For `θ(d) = 0`, `M ∈ W_θ(A) = J(U) ⇔ c^{U(θ)}(M) ≠ 0`, so `rep_A(d)^{ss}_θ = D(c^{U(θ)})` is principal open, hence affine.
- `(11) ⇒ (3)`: If `U := rep_A(d)^{ss}_θ = Spec B` is affine, then `B^{GL(d)} = H^0(U, 𝒪_U)^{GL(d)} = H^0(ℳ^{ss}_θ(A, d), 𝒪_{ℳ^{ss}_θ})` is finite-dimensional over `k` (projectivity of `ℳ^{ss}_θ`). By Haboush's geometric reductivity on affine `U = Spec B`, `B^{GL(d)}` separates distinct closed `GL(d)`-orbits in `U`, forcing `|ℳ^{ss}_θ(A, d)(k)| < ∞`. `□`

**Sharpness remarks:**
- For `A = k[x]/(x²)`, `d = 1, θ = 0`, `R(A, 1, 0) = (k[X]/(X²))[z]` has `dim_k R_m = 2` (showing `R_{red}` is required for `dim ≤ 1`).
- On `k K_3 = k(1 ⇶ 2)` at `d = (3, 3), θ = (1, -1)`, the alternating `3 × 3` pencil `(E_{12}-E_{21}, E_{13}-E_{31}, E_{23}-E_{32})` is strictly `θ`-stable in every characteristic, killed by every degree-1 semi-invariant `det(c_1 X_1 + c_2 X_2 + c_3 X_3) ∈ SI(K_3, (3, 3))_θ`, yet nonvanishing on `det([[X_1, X_2], [X_2, X_3]]) = +1 ∈ SI(K_3, (3, 3))_{2θ}` (`verified-computationally` and exact in every characteristic) — showing degree-1 saturation fails even for hereditary `E`-infinite algebras.

### 1.3 Exact Fan Descent and Arbitrary-Field Moduli Distinction

**Theorem 1.2 (Exact Galois/Inseparable Descent of `Σ(A)`, `proved/agent`, every field `k`).** *For any finite-dimensional algebra `A` over any field `k` and the canonical embedding `ι: K_0(proj A)_ℝ ↪ K_0(proj A_{\overline{k}})_ℝ`,*
$$\Sigma(A) \;=\; \iota^{-1}\bigl(\Sigma(A_{\overline{k}})\bigr).$$

*Proof.* `Σ(A) ⊆ ι^{-1}(Σ(A_{\overline{k}}))` is immediate from `Hom_{K^b}(U_{\overline{k}}, U_{\overline{k}}[1]) = Hom_{K^b}(U, U[1]) ⊗_k \overline{k}`. Conversely, suppose `ι(θ) ∈ relint C(U')` (`U' = ⨁ U'_i` basic 2-term presilting over `A_{\overline{k}}`, `ι(θ) = ∑ c_i [U'_i]`).
- *Step 1 (`\overline{k}/k^{perf}`):* `Aut_{k^{perf}}(\overline{k})` permutes `{U'_i}` preserving `c_i` on each orbit `O`. Over a finite Galois extension `E / k^{perf}`, each orbit sum `U'_O` descends to a minimal complex `U'_{O, E}` with `σ(U'_{O, E}) ≅ U'_{O, E}` (by Noether–Deuring on `T_2(A_E)` since `E ⊇ k^{perf}` preserves minimality). Putting `W_{1, O} := Res_{A_{k^{perf}}}^{A_E}(U'_{O, E})` and `W_1 := ⨁_O W_{1, O}`, `W_1 ⊗_{k^{perf}} E ≅ (U'_E)^{[E:k^{perf}]}`, so `Ind ⊣ Res` adjunction gives `Hom_{K^b}(W_1, W_1[1]) ≅ Hom_{K^b}((U'_E)^{[E:k^{perf}]}, U'_E[1]) = 0`, placing `ι_{k^{perf}}(θ) ∈ C(W_1)`.
- *Step 2 (`k^{perf}/k`):* Descend `W_{1, O}` to a finite purely inseparable `F / k` (`W_F = ⨁ W_{O, F}` presilting) and set `W_O := Res_A^{A_F}(W_{O, F})`, `W := ⨁ W_O`. Since `F ⊗_k F` is a local Artinian `F`-algebra of length `[F : k]` with unique simple `F`, tensoring a composition series with `W_F` filters `W ⊗_k F` by `[F : k]` degreewise-split copies of `W_F` in `K^b(proj A_F)`. Induction gives `Hom_{K^b}(W ⊗_k F, W_F[1]) = 0`, hence `Hom_{K^b}(W, W[1]) = 0` by adjunction, and `θ ∈ C(W) ⊆ Σ(A)`. `□`

**Corollary 1.3 (Arbitrary-Field Moduli Characterization, `proved/agent`).** *Over any field `k`:*
1. *`A` is `E`-finite over `k` `⇔` for all `θ ∈ K_0(proj A)` and `d ∈ K_0(mod A)`, there is at most one `S`-equivalence class in `W_θ(A, d)` `⇔` for all `k`-rational weights `θ ∈ K_0(proj A)` and all `d ∈ K_0(mod A_{\overline{k}})`, `dim ℳ^{ss}_{ι(θ)}(A_{\overline{k}}, d) ≤ 0` (equivalently `|ℳ^{ss}_{ι(θ)}(A_{\overline{k}}, d)(\overline{k})| ≤ 1`, or `dim ℳ^s_{ι(θ)} ≤ 0`).*
2. *`A` is geometrically `E`-finite (`A_{\overline{k}}` `E`-finite) `⇔` `dim ℳ^{ss}_θ(A_{\overline{k}}, d) ≤ 0` for all geometric weights `θ ∈ K_0(proj A_{\overline{k}})` and `d`. When `A` is split over `k` (or all `Z(End_A(S_i))/k` are purely inseparable), (1) and (2) coincide and `dim ℳ^{ss}_θ(A, d)_k ≤ 0` for all `θ, d` characterizes `E`-finiteness over `k`. For non-split `A = L⟨x, y; c⟩/(x, y)²` (Claim 173(3)), (1) holds while (2) fails at the non-Galois-invariant weight `θ = (1, -1)` where `ℳ^s_{(1,-1)}(A_{\overline{k}}, (1,1)) ≅ ℙ^1_{\overline{k}}`.*

*Proof.* `(1)`: `E`-finite `⇒` at most one `S`-equivalence class (`W_θ = J(U)` has linearly independent simple classes); converse uses Claim 158 (a dependent `θ`-stable semibrick produces two disjoint `θ`-polystable modules of equal class). For the second equivalence, `E`-finite implies `ι(θ) ∈ Σ(A_{\overline{k}})`, giving `|ℳ^{ss}_{ι(θ)}| ≤ 1`; conversely if `θ ∈ K_0(proj A) \ Σ(A)`, then `g := ι(θ) ∉ Σ(A_{\overline{k}})` by Theorem 1.2, and Claim 55 produces infinitely many `θ'`-stable `A_{\overline{k}}`-modules for `θ' = r g - e[A_{\overline{k}}] = ι(r θ - e[A])` (`r > 0, e ∈ ℤ`), giving `dim ℳ^s_{θ'} ≥ 1`. `(2)` follows from Theorem 1.1 and Claim 173(3). `□`

---

## 2. Prehomogeneous Projective-Presentation Spaces (All Characteristics)

Work over `k = \overline{k}` of arbitrary characteristic. For arbitrary `P_0, P_1 ∈ proj A` (common summands allowed), let `G := Aut_A(P_0) × Aut_A(P_1)` act on `Hom_A(P_1, P_0)` by `(f_0, f_1) · p = f_0 p f_1^{-1}`, and write `C_p := (P_1 →^p P_0) ∈ C^{[-1,0]}(proj A)`.

**Lemma 2.1 (`proved/agent`, all characteristics).** *For all `P_0, P_1 ∈ proj A` and `p ∈ Hom_A(P_1, P_0)`:*
1. *The scheme-theoretic stabilizer `G_p` is a nonempty principal open subscheme of the linear space `End_{C^b}(C_p)`, hence smooth and irreducible of dimension `dim_k End_{C^b}(C_p)`, and the orbit map `G → G · p` is separable.*
2. *`codim_{Hom_A(P_1, P_0)}((Aut_A(P_0) × Aut_A(P_1)) · p) = dim_k Hom_{K^b(proj A)}(C_p, C_p[1])`. In particular, `G · p` is dense open iff `C_p` is 2-term presilting.*

*Proof.* `G_p(R) = {(f_0, f_1) ∈ G(R) : f_0 p = p f_1}` is the intersection of the linear subspace `End_{C^b}(C_p) ⊗_k R` with the principal open `G(R)` containing `(id, id)`, hence smooth of dimension `dim_k End_{C^b}(C_p)`. The differential `Φ_p: End_A(P_0) × End_A(P_1) → Hom_A(P_1, P_0)`, `(f_0, f_1) ↦ f_0 p - p f_1`, has `ker Φ_p = End_{C^b}(C_p)` and `coker Φ_p = Hom_{K^b}(C_p, C_p[1])`. Since `dim(G · p) = dim G - dim(G_p)_{red} = dim G - dim G_p`, rank–nullity gives (2). `□`

**Theorem 2.2 (`proved/agent`, `k = \overline{k}`, all characteristics).** *Set `e([P_0] - [P_1]) := min_{p ∈ Hom_A(P_1, P_0)} dim_k Hom_{K^b}(C_p, C_p[1])` (independent of common summands of `P_0, P_1`).*
1. *(Rosenlicht transcendence degree):* `tr.deg_k k(Hom_A(P_1, P_0))^{Aut_A(P_0) × Aut_A(P_1)} = e([P_0] - [P_1])`.
2. *The following are equivalent:*
   - *(a) `A` is `E`-finite;*
   - *(b) For all `P_0, P_1 ∈ proj A` (equivalently with no common summand), `(Aut_A(P_0) × Aut_A(P_1), Hom_A(P_1, P_0))` is a prehomogeneous vector space (admits a dense open orbit);*
   - *(c) For all `P_0, P_1 ∈ proj A`, `k(Hom_A(P_1, P_0))^{Aut_A(P_0) × Aut_A(P_1)} = k`;*
   - *(d) `e(g) = 0` for all `g ∈ ℤ^n` (every Derksen–Fei canonical decomposition consists of `≤ n` rigid summands);*
   - *(e) For all `P_0, P_1 ∈ proj A`, the general cokernel `coker(p)` is `τ`-rigid (`Hom_A(coker(p), τ coker(p)) = 0`).*
3. *Under `E`-finiteness: every relative invariant of `Hom_A(P_1, P_0)` of character `χ` is unique up to scalar (`dim_k SI_χ ≤ 1`); for every `g ∈ ℤ^n` with `U(g) = ⨁ U_i^{c_i}`, the general module is `M(g) = ⨁ H^0(U_i)^{c_i}`, so every Plamondon generic character `CC(g)` is a presilting monomial `∏ CC(U_i)^{c_i}` (and `F_{M(g)} = ∏ F_{H^0(U_i)}^{c_i}`).*

*Proof.* Gaussian elimination on an invertible common-summand block shows independence of `e(g)` from common summands. Rosenlicht's theorem (valid in all characteristics) gives `tr.deg_k k(V)^G = min_p codim_V(G · p) = e([P_0] - [P_1])`, yielding `(1)` and `(a) ⇔ (b) ⇔ (c) ⇔ (d)`. For `(d) ⇔ (e)`: on the dense open locus minimizing `dim_k coker(p)`, decompose `C_p ≅ P(M) ⊕ Q[1] ⊕ (R →^{id} R)` where `P(M)` is the minimal presentation of `M = coker(p)`. Any nonzero `f: Q → M` lifts to `q: Q → P'_0`, yielding `\tilde{p}` with strictly smaller cokernel `M/im(f)`, contradiction; hence `Hom_A(Q, M) = 0` and `Hom_{K^b}(C_p, C_p[1]) ≅ Hom_{K^b}(P(M), P(M)[1]) ≅ D Hom_A(M, τ M)`. Part (3) follows directly from `k(V)^G = k` and the open orbit of `U(g)`. `□`

---

## 3. Representation-Variety `rep_A(d)` and `Brick(A, d)` Geometry (All Characteristics)

**Theorem 3.1 (`proved/agent`, `k = \overline{k}`, all characteristics).**
1. *(Universal degeneration-minimality of bricks):* For **every** finite-dimensional algebra `A` and every `B ∈ Brick(A, d)`, the orbit `GL(d) · B` is closed in `Brick(A, d)` and degeneration-minimal in `rep_A(d)` (`M ≤_{deg} B ⇒ M ≅ B`).
2. *(Characterizations of `E`-finiteness):* The following are equivalent:
   - *(0) `A` is `E`-finite;*
   - *(a) Every brick `B ∈ Brick(A, d)` has a Zariski-open `GL(d)`-orbit in `rep_A(d)`;*
   - *(b) Every irreducible component of every `rep_A(d)` contains at most one (equivalently finitely many) brick orbit(s);*
   - *(c) Every `Brick(A, d)` is a disjoint union of open (hence clopen) `GL(d)`-orbits (of dimension `dim GL(d) - 1`);*
   - *(d) For every `d` with `Brick(A, d) ≠ ∅`, `dim Brick(A, d) = dim GL(d) - 1`.*
   Under `E`-finiteness, each brick `B` lies on a unique irreducible component `C_B = \overline{GL(d) · B}` of dimension `dim GL(d) - 1` with `Brick(A, d) ∩ C_B = GL(d) · B`.
3. *(Smoothness and reducedness at bricks):* Under `E`-finiteness, for every brick `B ∈ Brick(A, d)`, `rep_A(d)_{red}` is smooth at `B`, while the scheme `rep_A(d)` is smooth at `B` `⇔` reduced at `B` `⇔` `Ext¹_A(B, B) = 0` (every non-rigid brick defines a non-reduced open-orbit component with normal space `Ext¹_A(B, B)`).

*Proof.* For every `M ∈ rep_A(d)`, `GL(d)_M = Aut_A(M)` is smooth of dimension `dim_k End_A(M)`, so `dim(GL(d) · M) = dim GL(d) - dim_k End_A(M) ≤ dim GL(d) - 1`, with equality iff `M ∈ Brick(A, d)`.
- (1) If `B ∈ \overline{GL(d) · M} \ (GL(d) · M)`, the boundary has dimension `< dim(GL(d) · M) ≤ dim GL(d) - 1 = dim(GL(d) · B)`, impossible.
- (2) `(a) ⇔ (c)` since `Brick(A, d)` is open in `rep_A(d)`; `(a) ⇒ (b)` by irreducibility; if a component `C` contains finitely many brick orbits `O_1, …, O_r`, then `C = \overline{Brick ∩ C} = ⋃ \overline{O_j}` forces `C = \overline{O_{j_0}}` of dim `dim GL(d) - 1`, hence `C = \overline{O_B}` for any `B ∈ C`, making `O_B` open in `rep_A(d)`. Finitely many brick orbits per component `⇔` brick-discreteness `⇔ E`-finite (Claim 158). `(c) ⇔ (d)` similarly identifies each component of `Brick(A, d)` of dimension `dim GL(d) - 1` with a single orbit.
- (3) By Voigt's Lemma (valid in all characteristics, since `GL(d)_B` is smooth), `dim_k T_B(rep_A(d)) = (dim GL(d) - 1) + dim_k Ext¹_A(B, B) = dim_B rep_A(d) + dim_k Ext¹_A(B, B)`. By `GL(d)`-homogeneity on the open orbit `O_B`, reducedness at `B` `⇔` smoothness at `B` `⇔` `Ext¹_A(B, B) = 0`. `□`

**Sharp boundary counterexamples:**
- `k K_2` shows degeneration-minimality of bricks holds universally and does NOT imply `E`-finiteness.
- `A = k⟨x, y⟩/(x, y)²` (`E`-finite local) has `rep_A(2)_{red}` irreducible of dim `3` with max `GL_2`-orbit dim `2` (`k(rep_A(2)_{red})^{GL_2} = k(t)`), showing open-orbit components of `rep_A(d)` is strictly stronger than `E`-finiteness (contrasting with Theorem 2.2 on `Hom_A(P_1, P_0)`).
- `k(1 ⇄ 2)/J²` (`E`-finite) has two brick orbits in `rep_A(1, 1)` on two different components, showing "per irreducible component" is necessary in (2)(b).

---

## 4. Scattering Diagrams, Semi-Invariant Cones, and Brick Submodule Polytopes

**Proposition 4.1 (Stability Scattering Support, `proved/agent`, every field `k`).** *Set `Supp_{stab}(A) := {θ ∈ ℝ^n : W_θ(A) ≠ 0}` (the support of Bridgeland's scattering diagram `Scat(A)` over `ℂ` or `𝔽_q`). Then `A` is `E`-finite `⇔` `Supp_{stab}(A) ∩ ℚ^n = Σ^{(n-1)}(A) ∩ ℚ^n`. Under `E`-finiteness, at every rational point `θ` in a codimension-1 cone `C(U)`, `W_θ = J(U) = Filt(B)` is supported on the single ray `ℤ_{>0}[B]` (though `Σ(A)` alone does not determine `1_{W_θ}`, as `k` vs. `k[x]/(x²)` shows).*

*Proof.* `(⇒)` Every `θ ∈ ℚ^n` lies in `relint C(U)` (`U ∈ 2-psilt(A)`), and `W_θ = J(U) = 0 ⇔ |U| = n ⇔ θ ∉ Σ^{(n-1)}(A)`. `(⇐)` Claim 55 gives `θ ∈ ℤ^n \ Σ(A)` with `W_θ ≠ 0` when `A` is `E`-infinite. `□`

**Theorem 4.2 (Semi-Invariant Cones & Brick Submodule Polytopes, `proved/agent`).** *For `M ∈ mod A`, set `Sub(M) := {[N] : N ⊆ M}` and `P(M) := conv(Sub(M)) ⊆ K_0(mod A)_ℝ`.*
1. *(`k = \overline{k}`, all characteristics): Under `E`-finiteness, `Σ(A, d) := {θ ∈ ℤ^n : SI(A, d)_{mθ} ≠ 0` for some `m ≥ 1}` is saturated in `ℤ^n` (`Σ(A, d) = {θ ∈ ℤ^n : c^{U(θ)}|_{rep_A(d)} ≠ 0}`), and `Σ_ℝ(C)` is a rational polyhedral cone on each irreducible component `C ⊆ rep_A(d)_{red}`.*
2. *(Every field `k`): `A` is `E`-finite `⇔` `dim(Θ_{B_1} ∩ Θ_{B_2}) ≤ n - 2` for all `B_1 ≇ B_2` with `[B_1] = [B_2]`. Under `E`-finiteness, for every brick `B`, `[0, [B]]` is a strictly exposed edge of `P(B)`, and `{P(B) : B ∈ brick(A), [B] = d}` is a **strict antichain under inclusion** (in particular `B ↦ P(B)` is injective). Over every infinite field `k`, injectivity of `B ↦ P(B)` (or the strict antichain property) is equivalent to `E`-finiteness.*

*Proof.* (1) Saturation is Theorem 1.1(7); on irreducible `C`, `Σ(C)` is a submonoid (hence `Σ_ℚ(C)` convex) and `Σ_ℝ(C) = ⋃_{M ∈ C} Θ_M` is a finite union of closed rational polyhedral cones, hence one rational polyhedral cone. (2) `dim(Θ_{B_1} ∩ Θ_{B_2}) ≤ n - 2` is Claim 182(5) (`⇒`) and Claim 174(4) (`⇐`, since `θ ∈ int(Θ_{B_1} ∩ Θ_{B_2})`). Under `E`-finiteness, Farkas's Lemma translates `dim Θ_B = n - 1` into strict exposure of `[0, [B]]`, and `P(B_1) ⊆ P(B_2)` forces `Θ_{B_2} ⊆ Θ_{B_1}`, hence `dim(Θ_{B_1} ∩ Θ_{B_2}) = n - 1`, so `B_1 ≅ B_2`. Over infinite `k`, Pigeonhole on `Sub(B_i)` for Claim 55's infinite brick family of one class `d` gives the converse. `□`
