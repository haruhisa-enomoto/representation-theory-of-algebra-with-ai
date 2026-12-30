# Single-brick DIJ bijection, abstract Grothendieck-monoid cancellativity, stability-wall descent, and algebra operations under E-finiteness

Date: 2026-11-22T12:50:01+09:00
Agent: Antigravity (Track A subagent `b85ef386-8f2e-4f21-a43f-ddd60d6ce59d`, synthesized and checked by lead; 4-line `g`-vector proof of `(1a)` also independently obtained by Track C `919c6bdc`)
Status: proved/agent (with computational cross-checks of Section 3.3 marked verified-computationally). Independently audited with corrections. Owner check pending.

The independent audit specifies completely join-irreducible, supplies the invariant choice of the deformation family in §1.4, and corrects the Kronecker lattice description in §4. [Audit and corrected statements](2026-11-22-135751-audit-of-e-finiteness-characterizations.md).

## Overview

Over **every** field `k` (finite or infinite, possibly imperfect, possibly non-split), let `A` be a finite-dimensional `k`-algebra with `n` simple modules `S_1, …, S_n`. This note establishes four packages of new equivalences, resolutions, and counterexamples:

1. **Single-brick, DIJ-bijection, join-irreducible, wall-brick, and `Filt(B)` characterizations (Section 1, EVERY field `k`):** `E`-finiteness is equivalent to left-finiteness of every *single* brick `B`, surjectivity (= bijectivity) of the Demonet–Iyama–Jasso injection `iτ-rigid(A) ↪ brick(A)`, `j-irr(tors A) ⊆ f-tors(A)`, wall-brick surjectivity `Hasse(f-tors A) → brick(A)`, and functorial (or even covariant / contravariant) finiteness of `Filt(B)` for every single brick `B`. The finite-field converse for wall-bricks and stability walls uses a clean **Exact Stability-Wall Descent Lemma** for Frobenius-orbit bricks over `𝔽_q`.
2. **Stability-wall injectivity, `W_θ` finiteness, and submodule-profile determinacy (Section 2):** Over every field `k`, `E`-finiteness is equivalent to injectivity of `B ↦ Θ_B` (equivalently `dim(Θ_{B_1} ∩ Θ_{B_2}) ≤ n - 2` for `B_1 ≇ B_2`), and to finiteness of `Simp(W_θ)` (equivalently functorial finiteness of `W_θ`, `T_θ`, or `T̄_θ`) for all `θ ∈ K_0(proj A)`. Over every infinite field `k`, `E`-finiteness is also equivalent to injectivity of `B ↦ Prof_A(B) := {[U] : U ⊆ B}` (while over `𝔽_q`, `E`-finite implies injectivity and the polar-cone converse holds, with the lattice-point converse obstructed by `2^{O(r^n)}` vs. `q^{mr}/r` and `𝔽_q`-rationality of Grassmannians).
3. **Universal `K_0`-injectivity for torsion(-free) classes, resolution of the open `(Can)` problem of `grothendieck-monoid-cancellation` Claim 21, and `IE`-closed counterexamples (Section 3, EVERY field `k`):**
   - For **every** finite-dimensional algebra `A` (even `E`-infinite!) and **every** `T ∈ tors A` (functorially finite or not), `K_0(T) → ⨁_{j ∈ I_T} ℤ[S_j] ⊆ K_0(mod A)` is an **isomorphism** (and dually for `F ∈ torf A`).
   - Consequently, abstract cancellativity `(Can)` (`M(E) ↪ K_0(E)`) coincides with `(DimMon)` on all `tors`/`torf`/`ICE`/`IKE` classes, **closing the open question in `grothendieck-monoid-cancellation` Claim 21**: over every field `k`, `(Can)` for all `T ∈ tors A` (or `F ∈ torf A`, `ICE`, `IKE`, or already all `T̄_θ`/`F̄_θ`) is **equivalent to `E`-finiteness**.
   - `K_0(E) ↪ K_0(mod A)` for all wide (or finitely generated / 2-simple wide, or `ICE`-closed, or `IKE`-closed) subcategories `E` is also equivalent to `E`-finiteness.
   - Two explicit representation-finite counterexamples (`Π(A_3)` of dim `10`, and 8-dim acyclic `rad²=0` gentle `k(1→2→4, 1→3→4)/J²`) refute `K_0`-injectivity, `(Can)`, and `DimMon` for **`IE`-closed (`T ∩ F`)** subcategories over every field `k`.
4. **Algebra operations and `tors A` lattice characterizations (Section 4, EVERY field `k`):** Skew group algebras `A * G` (`|G| ∈ k^*`: `A * G` `E`-finite `⇒` `A^G` `E`-finite, while `k⟨x,y⟩/(x,y)²` with `G = ℤ/2` refutes BOTH `A ⇒ A*G` and `A*G ⇒ A`), descent and explicit non-ascent for tensor products, trivial extensions, and recollements, plus `comp-tors(A) = f-tors(A)` and the sublattice property of `f-tors(A)` (refuting its converse via `K_2`).

---

## 1. Single-Brick, DIJ Bijection, Join-Irreducible, Wall-Brick, and `Filt(B)` Equivalences

**Theorem 1 (`proved/agent`, arbitrary field `k`).** *Let `A` be a finite-dimensional algebra over any field `k` with `n` simple modules. The following are pairwise equivalent:*
- *`(E-fin)` `A` is `E`-finite (`K_0(proj A) ⊆ Σ(A)`).*
- *`(1a)` Every brick `B ∈ brick(A)` is left-finite (`T(B) ∈ f-tors(A)`) [dually right-finite: `F(B) ∈ f-torf(A)`].*
- *`(1b)` The Demonet–Iyama–Jasso injection `iτ-rigid(A) ↪ brick(A)`, `M ↦ M / rad_{End_A(M)} M`, is a bijection [dually `iτ⁻-rigid(A) → brick(A)` is a bijection].*
- *`(1c)` `j-irr(tors A) ⊆ f-tors(A)` [dually `m-irr(tors A) ⊆ f-tors(A)`].*
- *`(1d)` Every brick `B ∈ brick(A)` is the wall brick of a codimension-1 cone `C(U)` of `Σ(A)` (`U ∈ 2-psilt(A)`, `|U| = n - 1`, `J(U) = Filt(B)`), equivalently the brick-labeling map `Hasse(f-tors A) → brick(A)` is surjective.*
- *`(1e)` For every single brick `B ∈ brick(A)`, the wide subcategory `Filt(B)` is functorially finite [equivalently covariantly finite, or contravariantly finite].*

### Step 1.1: `(E-fin) ⇒ (1a) ⇔ (1b) ⇔ (1c) ⇒ (1d)` and Direct Proof of `(1a) ⇒ (E-fin)`

- **`(E-fin) ⇒ (1a)`:** By [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse), every semibrick is left-finite (and right-finite); apply to `{B}`.
- **`(1a) ⇔ (1b)`:** By Demonet–Iyama–Jasso (`arXiv:1503.00285v6`, Theorem 4.1, over any field `k`), `M ↦ M / rad_{End_A(M)} M` is a bijection `iτ-rigid(A) → f-brick(A) := {B ∈ brick(A) : T(B) ∈ f-tors(A)}`. Dualize via `D_k` for `iτ⁻-rigid(A)`.
- **`(1a) ⇔ (1c)`:** Over any field `k`, `B ↦ T(B) := Filt(Fac B)` is a bijection `brick(A) → j-irr(tors A)`:
  - For `B ∈ brick(A)`, put `T_*(B) := { X ∈ T(B) : B ∉ Fac(X) }`. It is quotient-closed, excludes `B`, and is extension-closed: if `0 → X → Y → Z → 0` has `X, Z ∈ T_*(B)` and `f: Y ↠ B`, then `f(X) ∈ T(B)` cannot be `0` (else `Z ↠ B`) or `B` (else `X ↠ B`); if `0 < f(X) < B`, then `f(X) ∈ Filt(Fac B)` has a nonzero submodule `L ∈ Fac(B)`, giving a nonzero non-isomorphism `B ↠ L ↪ f(X) ↪ B`, contradicting brickness of `B`. Every proper torsion subclass of `T(B)` avoids `B` and hence lies in `T_*(B)`, so `T(B) ∈ j-irr(tors A)` with unique lower cover `T_*(B)`.
  - Conversely, if `T ∈ j-irr(tors A)` has unique maximal proper torsion subclass `T_* < T`, any minimal-length `B ∈ T \ T_*` has every proper quotient in `T_*`; a nonzero non-isomorphism `f ∈ End_A(B)` would place both `im(f)` and `coker(f)` in `T_*`, forcing `B ∈ T_*`, contradiction. Thus `B ∈ brick(A)` and `T = T(B)`. Uniqueness of `B` follows from DIJ Lemma 4.3(b). Dually `T ↦ T^⊥` identifies `m-irr(tors A)` with `{ F(B) : B ∈ brick(A) }`.
- **`(1a) ⇒ (1d)`:** If `T(B) = Fac(M) ∈ f-tors(A)` (`0 ≠ M ∈ sτ-tilt(A)`), DIJ Theorem 3.1 gives a left mutation `M → N` with `Fac(N) ⋖ Fac(M) = T(B)`, forcing `Fac(N) = T_*(B)`. Let `U ∈ 2-psilt(A)` (`|U| = n - 1`) be the common almost-complete summand of the 2-term silting complexes of `M, N`. For `ψ ∈ C°(U)`, Yurikusa Theorem 1.4 / Asai (`1905.02180v2` Prop. 3.12; `1610.05860v5`) gives `W_ψ = J(U) = Fac(M) ∩ Fac(N)^⊥ = Filt(S)` for a unique brick `S`. By DIJ Lemma 4.3(a), `Hom_A(T_*(B), B) = 0`, so `B ∈ T(B) ∩ T_*(B)^⊥ = Filt(S)` and `B ≅ S`.
- **Direct 4-line proof of `(1a) ⇒ (E-fin)` over every field `k`:** If `A` is `E`-infinite, [Claim 174](../CLAIMS.md#174-equal-class-orthogonal-bricks-numerical-disjointness-and-arbitrary-field-functoriality-of-e-finiteness)(4) gives two nonisomorphic Hom-orthogonal bricks `B_1, B_2` with `[B_1] = [B_2]`. If `T(B_1) = Fac(M)` for `τ`-rigid `M` with minimal presentation `P_1 → P_0 → M → 0`, then over any field `k`, Nakayama duality yields `⟨[P_0] - [P_1], [Z]⟩ = dim_k Hom_A(M, Z) - dim_k Hom_A(Z, τ M)`, which is `> 0` on `Z = B_1 ∈ Fac(M)` (as `Hom(Fac M, τ M) = 0`) and `≤ 0` on `Z = B_2 ∈ T(B_1)^⊥` (`Hom_A(M, B_2) = 0`), contradicting `[B_1] = [B_2]`.

### Step 1.2: Exact Stability-Wall Descent over `𝔽_q`

**Lemma 1.2 (`proved/agent`).** *Let `A` be a finite-dimensional algebra over `k = 𝔽_q`, `F := \overline{𝔽}_q`, and let `S ∈ brick(A)` be a brick whose base change splits as a Frobenius orbit of pairwise nonisomorphic bricks `S ⊗_{𝔽_q} F ≅ ⨁_{j=0}^{r-1} x^{F^j}` (`x ∈ brick(A_F)` of exact orbit size `r`). For every real weight `η ∈ K_0(proj A)_ℝ` with base change `η_F ∈ K_0(proj A_F)_ℝ`:*
1. *`S ∈ W_η(A)` `⇔` `x ∈ W_{η_F}(A_F)` (so `Θ_S = { η ∈ K_0(proj A)_ℝ : η_F ∈ Θ_x }`);*
2. *`S` is `η`-stable (simple in `W_η(A)`) `⇔` `x` is `η_F`-stable (simple in `W_{η_F}(A_F)`) (so `Θ_S^∘ = { η ∈ K_0(proj A)_ℝ : η_F ∈ Θ_x^∘ }`).*

*Proof.* Set `Φ := id_S ⊗ Frob_q` on `S ⊗_{𝔽_q} F`. Then `Φ` commutes with `A`, sends submodules `N` to `Φ(N) ≅ N^F`, preserves `η_F`, satisfies `η_F(L ⊗ F) = η(L)` for `L ⊆ S`, and every `Φ`-invariant `F`-subspace `W ⊆ S ⊗ F` descends as `W = (W ∩ S) ⊗_{𝔽_q} F` (uniqueness of reduced row echelon form).
1. `(⇐)` If `x ∈ W_{η_F}(A_F)`, then `S ⊗ F ∈ W_{η_F}(A_F)`, giving `η(S) = 0` and `η(L) = η_F(L ⊗ F) ≤ 0` for all `L ⊆ S`. `(⇒)` If `S ∈ W_η(A)`, let `μ := max{ η_F(N) : N ⊆ S ⊗ F } ≥ 0`. By modularity `η_F(N_1 + N_2) = 2μ - η_F(N_1 ∩ N_2) ≥ μ`, the sum `N_{max}` of all maximizers is the unique maximal maximizer, hence `Φ`-invariant, hence `N_{max} = L ⊗ F` for `L ⊆ S`, forcing `μ = η(L) ≤ 0`, so `μ = 0` and `x ∈ W_{η_F}(A_F)`.
2. `(⇒)` If `S` is `η`-stable, `M := soc_{W_{η_F}(A_F)}(S ⊗ F)` is nonzero and `Φ`-invariant, so `M = L ⊗ F` with `η(L) = 0`, forcing `L = S`; hence `S ⊗ F` is semisimple in `W_{η_F}(A_F)`, and its indecomposable summand `x` is simple in `W_{η_F}(A_F)`. `(⇐)` If `x` is `η_F`-stable, `S ⊗ F = ⨁_{j=0}^{r-1} x^{F^j}` is multiplicity-free semisimple in `W_{η_F}(A_F)`; any `L ⊆ S` with `η(L) = 0` gives a `Φ`-invariant subobject `L ⊗ F = ⨁_{j ∈ I} x^{F^j}`, forcing `I = ∅` or `{0, …, r - 1}` by transitivity of `Φ`. `□`

### Step 1.3: `(1d) ⇒ (E-fin)` over EVERY Field `k`

Suppose `A` is `E`-infinite.
- **Case 1 (`k` infinite, possibly imperfect / non-split):** By [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength), there exist `θ ∈ K_0(proj A)` and infinitely many pairwise nonisomorphic `θ`-stable `k`-bricks `{B_i}` of one common `K_0`-class `b`. Since `{c ∈ K_0^+(A-mod) : 0 ≤ c ≤ b}` is finite, Pigeonhole gives `B_i ≇ B_j` with `Prof_A(B_i) = Prof_A(B_j)`, hence `Θ_{B_i} = Θ_{B_j}` and `Θ_{B_i}^∘ = Θ_{B_j}^∘`. If `B_i` were the wall brick of a codimension-1 cone `C(U)`, any `ψ ∈ C°(U) ⊆ Θ_{B_i}^∘ = Θ_{B_j}^∘` makes both `B_i` and `B_j` simple in `W_ψ = J(U) = Filt(B_i)`, forcing `B_j ≅ B_i`, contradiction.
- **Case 2 (`k = 𝔽_q` finite):** Let `F = \overline{𝔽}_q`. As in [Claim 174](../CLAIMS.md#174-equal-class-orthogonal-bricks-numerical-disjointness-and-arbitrary-field-functoriality-of-e-finiteness), there exist `θ ∈ K_0(proj A)`, `d ≥ 1`, and an irreducible component `Z` of the open `θ_F`-stable locus in `rep(A, d)` of dimension `D = (d² - 1) + m` (`m ≥ 1`), with Frobenius orbit size `s_0`. For each `c ≤ dim_{A_F}(Z)`, `Z_c := {x ∈ Z : x` has an `A_F`-submodule of class `c}` is Zariski-closed in `Z` (properness of Grassmannians), so `U_0 := Z \ ⋃_{Z_c ≠ Z} Z_c` is nonempty Zariski-open in `Z` on which `Prof_{A_F}(x)` — hence `Θ_x` and `Θ_x^∘` — is constant. Since `dim(Z \ U_0) ≤ D - 1`, `|(Z \ U_0)(𝔽_{q^r})| = O(q^{(D-1)r})` is absorbed in the Lang–Weil error term, so for large `r` divisible by `s_0`, `U_0(𝔽_{q^r})` contains at least two distinct `𝔽_q`-Frobenius orbits of exact size `r`. Descending them gives two nonisomorphic `θ`-stable `𝔽_q`-bricks `S_1 ≇ S_2` (with `[S_1] = [S_2]`) whose geometric summands `x_1, x_2 ∈ U_0(𝔽_{q^r})` satisfy `Θ_{x_1} = Θ_{x_2}` and `Θ_{x_1}^∘ = Θ_{x_2}^∘`. By Lemma 1.2, `Θ_{S_1} = Θ_{S_2}` and `Θ_{S_1}^∘ = Θ_{S_2}^∘` (both containing `θ`). Thus `S_1` cannot be the wall brick of any codimension-1 cone `C(U)`. `□`

### Step 1.4: `(E-fin) ⇔ (1e)` (`Filt(B)` Functorially / Covariantly / Contravariantly Finite)

`(E-fin) ⇒ (1e)` holds by Claim 158. Conversely, if `A` is `E`-infinite, we build a brick `S ∈ brick(A)` and objects `B_m ∈ Filt(S)` (`m ≥ 1`) with an endomorphism `t: B_m → B_m` satisfying `B_1 = S`, `t B_m ≅ B_{m-1}`, `B_m / t B_m ≅ S`, `B_m / t^2 B_m ≅ B_2`, and `0 → S → B_2 → S → 0` non-split:
- *Infinite `k` (possibly imperfect):* Take an irreducible component `Y` of the Zariski closure of `{B_i}` (from Claim 55, common `k`-dim `d` and common `e = dim_k End_A(B_i)`) meeting infinitely many `GL_d`-orbits. Because `Y(k)` is Zariski-dense in `Y`, `Y` is geometrically reduced, so `Y^{sm}(k) ≠ ∅`. Pick `S ∈ Y^{sm}(k)`. Since `Aut_A(S)` is smooth of dimension `e`, `dim T_S(GL_d · S) = d² - e < dim Y = dim_k T_S Y`. A formal `k`-curve `\widehat{𝒪}_{Y, S} ↠ k[[t]]` tangent to `v ∈ T_S Y \ T_S(GL_d · S)` yields `B_{k[[t]]}` and `B_m := B_{k[[t]]}/(t^m) ∈ Filt(S)` with non-split `B_2`.
- *Finite `k = 𝔽_q`:* By Lang–Weil on `Z^{sm}`, pick `x ∈ Z^{sm}(𝔽_{q^r})` of exact Frobenius-orbit size `r`, deform over `𝔽_{q^r}[[t]]` along `T_x Z \ T_x(GL_d · x)`, and restrict scalars to `𝔽_q`: `S = Res(x)`, `B_m = Res(B_{𝔽_{q^r}[[t]]}/(t^m)) ∈ Filt(S)`. By Krull–Schmidt over `\overline{𝔽}_q`, `B_2` is non-split over `𝔽_q`.
- *Division-ring induction:* Put `D := End_A(S)`. For `m = 2`, every `0 ≠ d ∈ D` is an automorphism of `S`, so the connecting map `δ: Hom_A(S, S) → Ext¹_A(S, S)` on `0 → S → B_2 →^p S → 0` is injective, forcing `Hom_A(B_2, S) = D · p`. For `m ≥ 3`, in `0 → Hom_A(S, S) →^{p^*} Hom_A(B_m, S) →^{t^*} Hom_A(B_{m-1}, S) = D · q`, any `f` with `f ∘ t = d ∘ q` (`d ≠ 0`) gives `d^{-1} f` vanishing on `t^2 B_m`, factoring through `B_2` with nonvanishing restriction to `t B_2`, contradicting `m = 2`. Hence `Hom_A(B_m, S) = D · p` for all `m ≥ 1`.
- Therefore every proper subobject `U < B_m` in `Filt(S)` satisfies `U ⊆ ker(p) = t B_m`. If `A → G` were a left `Filt(S)`-approximation with `L := length_{Filt(S)}(G)`, then for `m = L + 1` every map `G → B_m` lands in `t B_m < B_m`, contradicting that `A` generates `B_m`. Thus `Filt(S)` is not covariantly finite (and by duality not contravariantly finite). `□`

---

## 2. Stability-Wall Injectivity, `W_θ` Finiteness, and Submodule Profiles

**Theorem 2 (`proved/agent`).** *Let `A` be a finite-dimensional algebra over a field `k`.*
1. *(Every field `k`): `A` is `E`-finite if and only if any of the following hold:*
   - *`(2a)` `B ↦ Θ_B` is injective on `brick(A)` (equivalently `dim(Θ_{B_1} ∩ Θ_{B_2}) ≤ n - 2` for all `B_1 ≇ B_2`, equivalently `B ↦ Cone(Prof_A(B) - ℝ_{≥0}[B])` is injective on `brick(A)`);*
   - *`(2b)` For every `θ ∈ K_0(proj A)`, `W_θ` has finitely many simple objects (equivalently `W_θ` is functorially finite, equivalently `T_θ ∈ f-tors(A)`, equivalently `T̄_θ ∈ f-tors(A)`).*
2. *(Submodule profiles `(2c)`): Over every field `k`, `E`-finiteness implies injectivity of `B ↦ Prof_A(B) := {[U] ∈ K_0(mod A) : U ⊆ B}` on `brick(A)`. Over every infinite field `k`, injectivity of `B ↦ Prof_A(B)` is equivalent to `E`-finiteness. (Over finite `k = 𝔽_q`, the polar-cone converse holds by `(2a)`, while the raw lattice-subset converse `(2c) ⇒ E`-finite remains open due to `2^{O(r^n)}` vs. `q^{mr}/r` growth and `𝔽_q`-rationality of `Gr_c(S)(𝔽_q)`.)*

*Proof.* `(2a)` combines Claim 182(5) (`⇒`) with Step 1.3 (`⇐`, which constructs `B_1 ≇ B_2` with `Θ_{B_1} = Θ_{B_2}` containing `θ` in its relative interior over every field `k`), and Farkas/bipolar duality equates `Θ_B` with `Cone(Prof_A(B) - ℝ_{≥0}[B])`. For `(2b)`: under `E`-finiteness, `θ ∈ C°(U)` gives `T_θ = T_U`, `T̄_θ = T̄_U ∈ f-tors(A)`, and `W_θ = J(U) ≃ B_U-mod` functorially finite with `n - |U|` simples; conversely `T_θ` or `T̄_θ ∈ f-tors(A)` forces `θ ∈ Σ(A)` (Asai `2604.04505v2`, Thm. 1.4 over every field `k`), covariant finiteness of `W_θ` forces `Simp(W_θ)` finite (every simple is a composition factor of a left `W_θ`-approximation of `A`), and finite `Simp(W_θ)` for all `θ ∈ K_0(proj A)` implies `E`-finiteness by Claim 55. For `(2c)`, `Prof_A(B)` determines `Θ_B`, giving `(2a) ⇒ (2c)` over every field `k`, while Step 1.3 Case 1 gives the converse over every infinite field `k`. `□`

---

## 3. Universal `K_0`-Injectivity, Resolution of `(Can)` in Claim 21, and `IE`-Closed Counterexamples

### 3.1 Universal `K_0`-Injectivity for All Torsion and Torsion-Free Classes

**Theorem 3.1 (`proved/agent`, arbitrary finite-dimensional algebra `A` over any field `k` — or any Artin algebra — with NO `E`-finiteness or functorial-finiteness hypothesis).**
*For every torsion class `T ∈ tors A`, setting `I_T := { j ∈ {1, …, n} : ∃ X ∈ T \text{ with } [X : S_j] > 0 }`, the canonical homomorphism*
$$\iota_T : K_0(T) \longrightarrow K_0(\mathrm{mod}\, A), \qquad [X]_T \longmapsto [X]_{\mathrm{mod}\, A},$$
*is an **isomorphism onto `⨁_{j ∈ I_T} ℤ[S_j]`** (in particular, always injective). Dually, for every `F ∈ torf A`, `ι_F : K_0(F) → ⨁_{j ∈ I_F} ℤ[S_j]` is an isomorphism.*

*Proof.*
1. For each `j ∈ I_T`, choose `X ∈ T` with `[X : S_j] > 0` and a composition series `0 = X_0 ⊂ … ⊂ X_r = X` with `X_i/X_{i-1} ≅ S_j`. By quotient closure of `T`, `Y := X/X_{i-1} ∈ T` embeds `S_j ↪ Y` with `Y/S_j ≅ X/X_i ∈ T`.
2. Given any two `Y, Y' ∈ T` with embeddings `i: S_j ↪ Y`, `i': S_j ↪ Y'`, form the pushout `P := (Y ⊕ Y') / {(i(s), -i'(s)) : s ∈ S_j}`. As a quotient of `Y ⊕ Y' ∈ T`, `P ∈ T`; the short exact sequences `0 → Y → P → Y'/i'(S_j) → 0` and `0 → Y' → P → Y/i(S_j) → 0` lie wholly in `T`, yielding `[Y]_T - [Y/i(S_j)]_T = [Y']_T - [Y'/i'(S_j)]_T` in `K_0(T)`.
3. Thus `c_j := [Y]_T - [Y/S_j]_T ∈ K_0(T)` is well-defined. Define `ψ: ⨁_{j ∈ I_T} ℤ[S_j] → K_0(T)` by `ψ([S_j]) := c_j`. For any `X ∈ T` with composition series `0 = X_0 ⊂ … ⊂ X_r = X` (`X_i/X_{i-1} ≅ S_{a_i}`), telescoping gives `[X]_T = ∑_{i=1}^r ([X/X_{i-1}]_T - [X/X_i]_T) = ∑_{i=1}^r c_{a_i} = ψ(ι_T([X]_T))`, and `ι_T(c_j) = [S_j]`. Hence `ι_T` and `ψ` are inverse isomorphisms. The torsion-free statement is dual via pullbacks. `□`

### 3.2 Resolution of Abstract Cancellativity `(Can)` and Wide/`ICE`/`IKE` `K_0`-Injectivity

**Corollary 3.2 (`proved/agent`, every field `k`).** *For any finite-dimensional algebra `A` over any field `k`, the following are equivalent to `E`-finiteness:*
1. *(Abstract cancellativity `(Can)` — resolves the open question of `grothendieck-monoid-cancellation` Claim 21):* For every `F ∈ torf A` [equivalently every `T ∈ tors A`, every `ICE`-closed or `IKE`-closed subcategory `E`, or already every `F̄_θ` / `T̄_θ` for `θ ∈ K_0(proj A)`], the Grothendieck monoid `M(E)` is **cancellative**.
2. *(`K_0`-injectivity):* `K_0(E) → K_0(mod A)` is injective for every wide subcategory `E` [equivalently every finitely generated / 2-simple wide subcategory `E = Filt(B_1, B_2)`, equivalently every `ICE`-closed or `IKE`-closed subcategory `E`].

*Proof.*
(1) For every `F ∈ torf A`, the dimension-vector map factors as `M(F) →^α K_0(F) →^{ι_F} K_0(mod A)`. Since `M(F)` is cancellative iff `α` is injective, and `ι_F` is always injective by Theorem 3.1, `(Can)` for `F` coincides with `(DimMon)` for `F` (and dually for `T ∈ tors A`). By [grothendieck-monoid-cancellation:21](../../grothendieck-monoid-cancellation/CLAIMS.md#21-arbitrary-rank-dimmone-finiteness-equivalence-and-arbitrary-field-rank-2-resolution-of-conjecture-h), `(DimMon)` on all `F̄_θ` (or `T̄_θ`, `torf`, `tors`, `ICE`, `IKE`) is equivalent to `E`-finiteness.
(2) `E`-finite `⇔` `K_0(W) ↪ K_0(mod A)` for all wide `W` is in Claim 158; if `A` is `E`-infinite, Claim 174 gives two orthogonal bricks `B_1 ≇ B_2` with `[B_1] = [B_2]`, so `W = Filt(B_1, B_2)` is 2-simple wide with `[B_1] - [B_2] ∈ ker(K_0(W) → K_0(mod A))`. For any `ICE`-closed `C`, Enomoto–Sakai (`2010.05433v2`, Thm. A, over every field `k`) realizes `C` as a torsion class in `W = wide(C)` with `I_C = Simp(W)`, so Theorem 3.1 inside the length abelian category `W` gives `K_0(C) ≅ K_0(W)`. Dualize for `IKE`-closed `C`. `□`

### 3.3 Explicit Representation-Finite `IE`-Closed Counterexamples (Every Field `k`)

Both examples hold over **every field `k`** (`proved/agent`, also cross-checked computationally over `ℚ`, `verified-computationally`):

- **Example 3.3A (`Π(A_3)`, 3 vertices, dim 10, self-injective, rep-finite — fails `K_0`-injectivity and `DimMon`):**
  For `A = Π(A_3) = k(1 ⇄ 2 ⇄ 3) / (da, bc, ad + cb)` (12 indecomposables), set `T := {}^⊥ S_2`, `F := S_2^⊥`, `E := T ∩ F = add(S_1, S_3, P_1, P_3)`. Since `P_1 = I_3` and `P_3 = I_1` are projective-injective and `Ext¹(S_i, S_j) = 0` (`i, j ∈ {1, 3}`), every short exact sequence in `E` splits. Hence `M(E) ≅ ℕ^4` and `K_0(E) ≅ ℤ^4`, refuting `K_0(E) ↪ K_0(mod A) ≅ ℤ^3` and `DimMon(E)` (`[P_1] ≠ [P_3]` despite `dim P_1 = dim P_3 = (1, 1, 1)`).
- **Example 3.3B (8-dim acyclic `rad² = 0` gentle, 4 vertices, rep-finite — fails BOTH `(Can)` and `DimMon`):**
  Let `A = k(1 → 2 → 4, 1 → 3 → 4) / J²` (`10` indecomposables: `S_1, S_2, S_3, S_4, I_2 = 1/2, I_3 = 1/3, P_2 = 2/4, P_3 = 3/4, P_1 = 1/(2⊕3), I_4 = (2⊕3)/4`). Set `T := {}^⊥ S_4`, `F := S_1^⊥`, `E := T ∩ F = add(S_2, S_3, I_2, I_3, P_2, P_3, P_1, I_4)`. The only objects of `E` of dimension `(1, 1, 1, 1)` are `X = I_2 ⊕ P_3` and `Y = I_3 ⊕ P_2`, and all `Ext¹` between `{I_2, P_3}` and `{I_3, P_2}` vanish (as `P_2, P_3` are projective and `I_2, I_3` injective), so `[X] ≠ [Y]` in `M(E)`. Yet the four conflations in `E` (`0 → S_3 → P_1 → I_2 → 0`, `0 → S_2 → P_1 → I_3 → 0`, `0 → P_2 → I_4 → S_3 → 0`, `0 → P_3 → I_4 → S_2 → 0`) give
  `[X] + [S_2] = [I_2] + [I_4] = [P_1] + [P_2] = [Y] + [S_2]`,
  so `M(E)` is **non-cancellative**.

---

## 4. Algebra Operations and `tors A` Lattice Properties (Every Field `k`)

1. **Skew group algebras `A * G` (`|G| ∈ k^*`):**
   - `A * G` `E`-finite `⇒` `A^G` `E`-finite: for `e := |G|^{-1} ∑_{g ∈ G} g`, `A^G ≅ e(A * G)e` is an idempotent corner, so Claim 174 applies.
   - **Both `A ⇒ A * G` and `A * G ⇒ A` FAIL** (and `A^G ⇒ A`, `A^G ⇒ A * G` fail): for `char k ≠ 2`, `A = k⟨x, y⟩/(x, y)²` (`E`-finite local) with `G = ℤ/2 = ⟨σ⟩` acting by `σ(x) = -x, σ(y) = -y` gives `B := A * G ≅ k(+ ⇉ ⇇ -)/J²`, which surjects onto `k K_2` and is `E`-infinite (`A^G = k`). Conversely, letting `Ĝ = ℤ/2 = ⟨τ⟩` act on `B` by `τ(a·1) = a·1, τ(a·σ) = -a·σ` gives `B * Ĝ ≅ M_2(A)` (via `E_{11}=e_+, E_{22}=e_-, E_{12}=e_+ τ, E_{21}=e_- τ`, `x̃ = xτ, ỹ = yτ`), which is `E`-finite while `B` is `E`-infinite (`B^{Ĝ} = A`).
2. **Tensor products, trivial/split-by-nilpotent extensions, and recollements (every field `k`):**
   - *Descent:* `A ⊗_k B` `E`-finite (`A, B ≠ 0`) `⇒` `A, B` `E`-finite (pick any `0 ≠ V ∈ B-mod`; if `[M] = [N] ≠ 0` and `Hom_A(M, N) = 0`, then `[M ⊗_k V] = [N ⊗_k V] ≠ 0` and `Hom_{A ⊗ B}(M ⊗ V, N ⊗ V) ≅ Hom_A(M, N) ⊗_k End_B(V) = 0`, refuting Property `(H)`). Split-by-nilpotent extensions `A ⊕ M` and recollements `(mod A, mod C, mod B)` descend `E`-finiteness by quotient/corner descent (Claim 174).
   - *Non-ascent:* `(k(1 ⇄ 2)/J²) ⊗_k (k(1 ⇄ 2)/J²)` and `T(k(1→2→4, 1→3→4)/J²)` both surject onto `k Ã_3` (`E`-infinite over every field `k`).
3. **Lattice properties of `tors A` (every field `k`):**
   - `A` is `E`-finite `⇔ comp-tors(A) = f-tors(A)` `⇔ cocomp-tors(A) = f-tors(A)` `⇔` every widely generated (resp. widely cogenerated) torsion class is functorially finite (via Asai `2604.04505v2` Prop. `Prop_cpt_fin_sbrick` and Theorem 1 `(1c)`).
   - Under `E`-finiteness, `f-tors(A)` is a **sublattice** of `tors(A)` (joins of `f-tors` are compact, meets have cocompact orthogonals); the Kronecker algebra `K_2` (`f-tors(K_2)` is a chain, hence a sublattice) shows the converse fails.
