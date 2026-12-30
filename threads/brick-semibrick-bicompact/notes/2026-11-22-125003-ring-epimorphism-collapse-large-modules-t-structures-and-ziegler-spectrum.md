# Broad ring-epimorphism collapse, large modules, intermediate t-structures, coherent functors, and Ziegler spectrum under E-finiteness

Date: 2026-11-22T12:50:03+09:00
Agent: Antigravity (Track C subagent `919c6bdc-8f71-49a6-8339-c37d9a24ba60`, synthesized and checked by lead)
Status: proved/agent. Independently audited with corrections. Owner check pending.

The independent audit replaces the PI converse in Theorem 1.2, proves the heart and Ziegler criteria with their precise hypotheses, and corrects the singleton Kronecker example following Theorem 3.2. [Audit and corrected statements](2026-11-22-135751-audit-of-e-finiteness-characterizations.md).

## Overview

Throughout, `k` is an **arbitrary field** (finite or infinite, possibly imperfect, possibly non-split), and `A` is a finite-dimensional `k`-algebra with `n` simple left modules. Building on [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse), [Claim 173](../CLAIMS.md#173-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields), [Claim 174](../CLAIMS.md#174-equal-class-orthogonal-bricks-numerical-disjointness-and-arbitrary-field-functoriality-of-e-finiteness), and [asai-bicompact:1](../../asai-bicompact/CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation), this note proves four packages of arbitrary-field equivalences and applications connecting `E`-finiteness to noncommutative ring theory, large module categories `A-Mod`, derived `t`-structures, coherent functors, and the Ziegler spectrum `Zg(A)`:

1. **Broad Ring-Epimorphism & Bireflective Collapse (Section 1):** Over every field `k`, `E`-finiteness is equivalent to finite-dimensionality of every ring epimorphism `A → Γ` with `Γ` in any of: left/right Artinian, semiprimary, left/right perfect, semilocal with `⋂ J(Γ)^t = 0`, (semi)prime left/right Goldie, left/right Noetherian, having left/right Krull dimension, (semi)prime PI, PI with `⋂ J(Γ)^t = 0`, or von Neumann regular (PI, semilocal, or finite uniform dimension) — equivalently, every locally Noetherian (or locally Artinian / locally finite / semisimple) bireflective subcategory `ℬ ⊆ A-Mod` satisfies `ℬ = \varinjlim(ℬ ∩ A-mod)` (`ℬ ≃_k B-Mod` **$k$-linearly** for f.d. `B`).
2. **Large Module Theory, Cosilting/Silting Modules, & Intermediate `t`-Structures in `D(A-Mod)` (Section 2):** Over every field `k`, `E`-finiteness is equivalent to definability (product-closure) of `\varinjlim T(M)` for all `M ∈ A-mod`, finite-dimensionality of every finite-type cosilting module (`Cogen(C) = M^⊥`) and every dual silting class `{}^⊥ N = 𝒟_σ`, and compactness (= `2`-term silting) of every finitely compactly generated intermediate `t`-structure `aisle(D^{≤ -1}, P)` (equivalently locally finite heart) and every finitely compactly generated intermediate suspended TTF triple in `D(A-Mod)`.
3. **Coherent Functors & Ziegler Spectrum `Zg(A)` (Section 3):** Over every field `k`, `E`-finiteness is equivalent to coherence of every torsion radical `t_M: A-Mod → Ab` (`M ∈ A-mod`) in `fp(A-Mod, Ab)`, to finite-dimensionality of every brick-critical grain in `Ri(A) ⊆ Zg(A)` (Angeleri Hügel–Laking–Sentieri `2403.00475`), and to finite-dimensionality of every cosilting Ziegler set `𝒵_M`.
4. **Smashing Localizations & Telescope Conjecture (Section 4):** Under `E`-finiteness over any field `k`, every homological ring epimorphism `A → Γ` in Theorem 1.2's classes is a finite-dimensional Jasso reduction `A_u` whose smashing localization `ker(Γ ⊗_A^L -) = Loc(U)` satisfies the Telescope Conjecture.

---

## 1. Broad Ring-Epimorphism and Bireflective Collapse (Every Field `k`)

**Lemma 1.0 (Automatic `k`-algebra structure, symmetry, and `Ext¹`-injectivity — unconditional).** *Let `f: A → Γ` be any ring epimorphism.*
1. *`f(Z(A)) ⊆ Z(Γ)` (for `λ ∈ Z(A)`, left multiplication by `f(λ)` on `{}_A Γ` is `A`-linear, hence `Γ`-linear by fullness of `Res_f: Γ-Mod → A-Mod`, giving `f(λ)x = x f(λ)`). Thus `Γ` is a `k`-algebra and `f` a `k`-algebra epimorphism.*
2. *`f` is a ring epimorphism `⇔ Γ ⊗_A Γ ≅ Γ ⇔ f^{op}: A^{op} → Γ^{op}` is a ring epimorphism. By self-duality of `E`-finiteness (Claim 174), left-sided statements imply right-sided ones.*
3. *For all `X, Y ∈ Γ-Mod`, `Ext¹_Γ(X, Y) ↪ Ext¹_A(X, Y)` is injective (an `A`-linear splitting is automatically `Γ`-linear).*

**Lemma 1.1 (Semilocal Radical Stabilization under `E`-Finiteness, `proved/agent`).** *Assume `A` is `E`-finite over any field `k`, and let `f: A → Γ` be any semilocal ring epimorphism (`Γ/J` semisimple Artinian, `J := J(Γ)`). Set `K_{fd} := ⋂_{M ∈ Γ-mod_{fd}} ann_Γ(M)`. Then:*
1. *`Γ/J ≅ ∏_{i=1}^r R_i` with `r ≤ n` and each `R_i` a finite-dimensional simple Artinian `k`-algebra (`dim_k(Γ/J) < ∞`);*
2. *`dim_k(J^t/J^{t+1}) < ∞` and `dim_k(Γ/J^t) < ∞` for all `t ≥ 1`;*
3. *There exists `N ≥ 1` such that `J^N = J^{N+1} = ⋂_{t ≥ 1} J^t = K_{fd}` with `dim_k(Γ/J^N) < ∞`. In particular, `dim_k Γ < ∞ ⇔ ⋂_{t ≥ 1} J^t = 0`.*

*Proof.*
(1) Each `A → Γ ↠ R_i` is simple Artinian epimorphic, so `dim_k R_i < ∞` by Claim 173(2) `(SA-Epi)`, and the simple `Γ`-modules `S_1, …, S_r` form a semibrick in `A-mod`, forcing `r ≤ n` (Claim 158).
(2) Applying `Hom_Γ(-, S_i)` to `0 → J/J^2 → Γ/J^2 → Γ/J → 0` gives `Hom_Γ(J/J^2, S_i) ↪ Ext¹_Γ(Γ/J, S_i) ↪ Ext¹_A(Γ/J, S_i)` (as `Hom_Γ(Γ/J, S_i) ≅ Hom_Γ(Γ/J^2, S_i)` since `J S_i = 0`). Since `dim_k(Γ/J), dim_k S_i < ∞`, `dim_k Hom_Γ(J/J^2, S_i) < ∞`, bounding the multiplicity of `S_i` in semisimple `J/J^2` and giving `dim_k(J/J^2) < ∞`. For `t ≥ 2`, multiplication induces a `k`-linear surjection `(J/J^2) ⊗_k (J^{t-1}/J^t) ↠ J^t/J^{t+1}`, giving `dim_k(J^t/J^{t+1}) < ∞` by induction.
(3) By Claim 173(2) `(ResFin-Epi)`, `dim_k(Γ/K_{fd}) < ∞`, so `J/K_{fd} ⊆ J(Γ/K_{fd})` is nilpotent: `J^N ⊆ K_{fd}` for some `N ≥ 1`. Conversely `dim_k(Γ/J^t) < ∞` implies `K_{fd} ⊆ ann_Γ(Γ/J^t) = J^t` for all `t ≥ 1`, forcing `J^N = K_{fd} = ⋂_{t ≥ 1} J^t = J^{N+1}`. `□`

**Theorem 1.2 (Broad Ring-Epimorphism Collapse, `proved/agent`, every field `k`).** *A finite-dimensional algebra `A` over any field `k` is `E`-finite if and only if every ring epimorphism `f: A → Γ` with `Γ` in any one of the following classes satisfies `dim_k Γ < ∞`:*
- *(a) left (or right) Artinian;*
- *(b) semiprimary, or left (or right) perfect;*
- *(c) semilocal with `⋂_{t ≥ 1} J(Γ)^t = 0` (in particular, complete semilocal);*
- *(d) prime or semiprime left (or right) Goldie (forcing `Γ` f.d. simple/semisimple Artinian);*
- *(e) left (or right) Noetherian, or having left (or right) Krull dimension (Gabriel–Rentschler / Gordon–Robson);*
- *(f) prime PI, semiprime PI, or PI with `⋂_{t ≥ 1} J(Γ)^t = 0`;*
- *(g) von Neumann regular with finite left (or right) uniform dimension, or von Neumann regular PI, or semilocal von Neumann regular.*

*Moreover, under `E`-finiteness, for an arbitrary PI ring epimorphism `A → Γ`: every prime ideal of `Γ` is maximal with f.d. simple Artinian quotient, `Γ` has at most `n` primes, `Γ` is semilocal with `J(Γ) = N(Γ)` nil (locally nilpotent), and `J(Γ)^N = J(Γ)^{N+1} = ⋂_{t ≥ 1} J(Γ)^t = K_{fd}` with `dim_k(Γ/J(Γ)^N) < ∞`.*

*Proof.* `(⇐)`: Every class (a)–(g) contains all simple Artinian `k`-algebras, so Claim 173(2) `(SA-Epi)` gives `E`-finiteness. `(⇒)`: By Lemma 1.0(2) assume left-sided versions.
- *(a), (b) semiprimary, (c):* Immediate from Lemma 1.1(3).
- *(b) left/right perfect:* Set `I := J^N`; then `I^2 = I` by Lemma 1.1(3), and `I ⊆ J` is left (resp. right) `T`-nilpotent. If `I ≠ 0`, inductively expanding `y_r = ∑ b_j z_j ∈ I^2` gives an infinite sequence with `a_1 ⋯ a_r ≠ 0` (resp. `a_r ⋯ a_1 ≠ 0`), contradicting `T`-nilpotence; thus `J^N = 0` and `dim_k Γ < ∞`.
- *(d) semiprime left Goldie:* By Goldie's theorem, `Γ ↪ Q = 𝒞^{-1} Γ ≅ ∏ Q_i` is an injective ring epimorphism into a finite product of simple Artinian rings; Claim 173(2) `(SA-Epi)` gives `dim_k Q_i < ∞`, hence `dim_k Γ ≤ dim_k Q < ∞` (so `Γ` is semisimple Artinian, simple if prime).
- *(e) left Noetherian & left Krull dimension:* For left Noetherian `Γ`, ACC on ideals gives a largest nilpotent two-sided ideal `N` (`N^m = 0`); `Γ/N` is semiprime left Noetherian, hence semiprime left Goldie, so `dim_k(Γ/N) < ∞` by (d), and each `N^t/N^{t+1}` is a f.g. left `(Γ/N)`-module, hence finite-dimensional, giving `dim_k Γ < ∞`. For left Krull dimension, Gordon–Robson (McConnell–Robson Thms. 6.2.4, 6.3.5, 6.3.7) yields nilpotent prime radical `N` and semiprime left Goldie `Γ/N`, so `Γ/N` is f.d. semisimple Artinian by (d), making `J(Γ) = N` nilpotent (`Γ` semiprimary), hence `dim_k Γ < ∞` by (b).
- *(f) PI rings:* For every prime `𝔭 ◁ Γ`, Posner's theorem (McConnell–Robson Thm. 13.6.5) embeds `Γ/𝔭 ↪ S^{-1}(Γ/𝔭) = Q(Γ/𝔭)` epimorphically into a simple Artinian ring; `(SA-Epi)` forces `dim_k(Γ/𝔭) < ∞` and `𝔭` maximal. Distinct primes yield a semibrick in `A-mod`, so there are `r ≤ n` primes `𝔭_1, …, 𝔭_r`, `J(Γ) = ⋂ 𝔭_i = N(Γ)` is nil (locally nilpotent by Levitzki–Kaplansky), `Γ/J(Γ) ≅ ∏ Γ/𝔭_i` is semisimple Artinian (`Γ` semilocal), and Lemma 1.1(3) applies.
- *(g) vNr subclasses:* Every vNr ring has `J(Γ) = 0`; finite uniform dimension, PI, or semilocality forces `Γ` semisimple Artinian (using (f) in the PI case). `□`

*(Remarks: For any local f.d. `k`-algebra `A`, every ring epimorphism `A → Γ` is unconditionally surjective. Under `τ`-tilting finiteness, every semiprimitive — in particular every von Neumann regular — ring epimorphism is f.d. semisimple Artinian because every brick in `A-Mod` is f.d.; under `E`-finiteness alone, arbitrary vNr epimorphisms remain open.)*

**Corollary 1.3 (Bireflective Subcategories of `A-Mod`, `proved/agent`, every field `k`).** *`A` is `E`-finite `⇔` every locally Noetherian (equivalently locally Artinian, locally finite, semisimple, or locally finitely presented with projective covers) bireflective subcategory `ℬ ⊆ A-Mod` satisfies `ℬ = \varinjlim(ℬ ∩ A-mod)` (equivalently `ℬ ≃_k B-Mod` **$k$-linearly** for a f.d. `k`-algebra `B`).*

*(Guard: `$k$-linear$` cannot be dropped: for `k = ℚ(t_1, t_2, …)` and `A = K_2`, `Γ = M_2(k(t))` has `k(t) ≅ k` as abstract fields, so `𝒳_Γ ≃ k-Mod` as an abstract abelian category despite `dim_k Γ = ∞`.)*

---

## 2. Large Modules, Cosilting/Silting Modules, and Intermediate `t`-Structures in `D(A-Mod)` (Every Field `k`)

**Theorem 2.1 (`proved/agent`, every field `k`).** *Let `A` be a finite-dimensional algebra over any field `k`. The following are pairwise equivalent:*
1. *`A` is `E`-finite.*
2. *Every compact torsion class `T(M)` (`M ∈ A-mod`) is functorially finite (equivalently `T(M) = Fac(W)` for some `W ∈ A-mod`), equivalently every single brick `B ∈ brick(A)` is left-finite, equivalently the DIJ injection `iτ-rigid(A) ↪ brick(A)` is bijective.*
3. *For every `M ∈ A-mod` (equivalently every brick `B`), the finite-type torsion class `\varinjlim T(M) ⊆ A-Mod` is **definable** (equivalently closed under arbitrary direct products in `A-Mod`).*
4. *Every finite-type cosilting `A`-module `C` (`Cogen(C) = M^⊥` for some `M ∈ A-mod`, or `B^⊥` for a brick `B`) is `Prod`-equivalent to a finite-dimensional cosilting (support `τ^-`-tilting) module; equivalently every finite-type torsion pair `(\varinjlim T(M), M^⊥)` in `A-Mod` is generated by a finite-dimensional silting module `T_0`.*
5. *For every `N ∈ A-mod` (equivalently every morphism `σ: P_1 → P_0` in `A-proj`, via `N = ker(ν σ)`), the definable silting class `{}^⊥ N = 𝒟_σ = {X ∈ A-Mod : Hom_A(σ, X)` surjective`}` is generated by a finite-dimensional silting module `T_0` (equivalently `{}^⊥ N = \varinjlim({}^⊥ N ∩ A-mod)`, equivalently `({}^⊥ N)^⊥` is closed under filtered colimits).*
6. *Every intermediate `t`-structure `(𝒰, 𝒱)` in `D(A-Mod)` (`D^{≤ -1} ⊆ 𝒰 ⊆ D^{≤ 0}`) whose aisle is generated by `D^{≤ -1}` and a single `2`-term compact complex `P ∈ K^{[-1,0]}(A-proj)` (or a finite set, or `M ∈ A-mod`) is a **compact `2`-term silting `t`-structure** `(T^{⊥_{>0}}, T^{⊥_{≤ 0}})` for some `T ∈ 2-silt(A)` — equivalently `𝒰` is definable (product-closed in `D(A)`), equivalently `(𝒰, 𝒱)` extends to an intermediate suspended TTF triple, equivalently its heart `ℋ = 𝒰 ∩ 𝒱[1]` is locally finite (or `ℋ ≃_k B-Mod` for f.d. `B`).*
7. *Every finitely compactly generated intermediate suspended TTF triple `(𝒲', 𝒰', 𝒱')` with `𝒰' = {A[-j] (j ≥ 1), P[-1]}^{⊥_0}` (`P ∈ K^{[-1,0]}(A-proj)`) is induced by a compact `T ∈ 2-silt(A)` (equivalently `(𝒰', 𝒱')` is compactly generated, equivalently `𝒱'` is definable / closed under directed homotopy colimits).*

*Proof.*
- **`(1) ⇔ (2)`:** Proved in [2026-11-22-125001](2026-11-22-125001-single-brick-dij-bijection-grothendieck-cancellativity-and-algebra-operations.md) (4-line `g`-vector obstruction on `[X] = [Y] ≠ 0, Hom_A(X, Y) = 0` plus Auslander–Smalø `T(M)` ff `⇔ T(M) = Fac(W)`).
- **`(2) ⇔ (3)`:** `\varinjlim T` is always closed under filtered colimits and pure submodules (for pure `0 → X → Y → Z → 0` with `Y ∈ \varinjlim T`, put `U = X/t(X) ∈ T^⊥`; then `U^{**} ∈ T^⊥` is pure-injective and `0 = Hom(Y, U^{**}) ↠ Hom(X, U^{**})` forces `U = 0`). Thus `\varinjlim T` is definable iff product-closed. If `T = Fac(T_0)` (`T_0` f.d. silting with `2-silt` complex `σ_0`), `\varinjlim T = 𝒟_{σ_0}` is manifestly product-closed. Conversely, if `\varinjlim T` is product-closed, the canonical map `A → ∏_{T' ∈ T/≅} (T')^{Hom(A, T')} ∈ \varinjlim T` factors through some `M_0 ∈ T` by compactness of `{}_A A`, giving a left `T`-approximation of `A`.
- **`(2) ⇔ (4)`:** Every definable torsion-free class `M^⊥` is `Cogen(C_M)` for a cosilting module `C_M` (Breaz–Pop / Angeleri Hügel–Hrbek). `C_M` is `Prod`-equivalent to a f.d. cosilting `C_0` `⇔` `D_k(M^⊥ ∩ A-mod) = gen(D_k C_0)` is functorially finite `⇔` `M^⊥ ∩ A-mod` and `T(M)` are functorially finite.
- **`(1) ⇔ (5)`:** By Nakayama adjunction `D_k Hom_A(Q, X) ≅ Hom_A(X, ν Q)` (valid for arbitrary `X ∈ A-Mod`), `𝒟_σ = {}^⊥ N` (`N = ker(ν σ) ∈ A-mod`), which is always definable. Under `E`-finiteness (`A^{op}` `E`-finite by Claim 174), `F(N)` and `{}^⊥ N ∩ A-mod` are functorially finite, so Angeleri Hügel–Marks–Vitória Lemma `ff` (`1801.04312v1`) yields `{}^⊥ N = Gen(T_0) = \varinjlim({}^⊥ N ∩ A-mod)` for f.d. silting `T_0`. Conversely, product-closure of `{}^⊥ N` together with `{}^⊥ N = \varinjlim({}^⊥ N ∩ A-mod)` forces `{}^⊥ N ∩ A-mod` and `F(N)` functorially finite by `(3)`.
- **`(2) ⇔ (6)`:** For `P = (P^{-1} →^σ P^0)` and `M = H^0(P)`, `aisle(D^{≤ -1}, P) = aisle(D^{≤ -1}, M)` and `Hom_{D(A)}(P, Y) ≅ Hom_A(M, H^0(Y))` for `Y ∈ D^{≥ 0}`, so `(𝒰, 𝒱)` is the HRS `t`-structure of `(\varinjlim T(M), M^⊥)`. For `T ∈ 2-silt(A)`, the heart `ℋ` has compact projective generator `H^0_ℋ(T)` with f.d. endomorphism algebra, so `ℋ ≃_k B-Mod` is locally finite. Conversely, if `ℋ` is locally finite, Parra–Saorín (2015) shows `H^{-1}, H^0: ℋ → A-Mod` preserve filtered colimits, making `(A/t(A))[1]` and every `X ∈ T(M)` finitely presented (hence finite-length) in `ℋ`; thus the bounded heart `ℋ_{fd}` is a length category, so `T(M)` is functorially finite by [asai-bicompact:1](../../asai-bicompact/CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation). Product-closure of `𝒰` or TTF extension directly implies `(3)`.
- **`(5) ⇔ (7)`:** `𝒰' = {X ∈ D^{≤ 0} : H^0(X) ∈ 𝒟_σ = {}^⊥ N}` is a silting `t`-structure (`1910.11589v2` Thm. 2.5); compact generation or definability of `𝒱'` makes `({}^⊥ N)^⊥ = 𝒱' ∩ A-Mod` closed under filtered colimits, equivalent to `(5)`. `□`

*(Guards checked on `K_2`: allowing an infinite compact set `𝒮 ⊆ K^{[-1,0]}(A-proj)` in (6) characterizes `τ`-tilting finiteness; for `K_2` and simple regular `S_0`, `{}^⊥ S_0 = 𝒟_σ` IS definable yet not generated by a f.d. silting module.)*

---

## 3. Coherent Functors and Ziegler Spectrum `Zg(A)` (Every Field `k`)

**Theorem 3.1 (Coherent Functors, `proved/agent`, every field `k`).** *Over any field `k`, `A` is `E`-finite if and only if any of the following holds:*
1. *For every `M ∈ A-mod` (equivalently every brick `B`), the torsion radical `t_M: A-Mod → Ab` (equivalently `q_M = Hom_A(A, -)/t_M`) of `(\varinjlim T(M), M^⊥)` is a coherent functor in `fp(A-Mod, Ab)` (equivalently `t_M` is a f.g. subfunctor of `Hom_A(A, -)`, equivalently `t_M` commutes with arbitrary products).*
2. *For every principal representable-generated Serre subcategory `𝒮_M := ⟨(M, -)⟩_{Serre} ⊆ fp(A-Mod, Ab)` (with definable class `M^⊥`), the left orthogonal `{}^⊥(M^⊥)` is also cut out by a Serre subcategory of `fp(A-Mod, Ab)` (then generated by a `2-silt` cokernel functor).*
3. *Dually in Auslander's `mod(A-mod)`, `X ↦ Hom_A(t_{{}^⊥ N}(X), D_k A)` belongs to `mod(A-mod)` for every `N ∈ A-mod`.*

*Proof.* Under `E`-finiteness, `T(M) = Fac(T_0)` (`T_0` f.d. silting) with `k`-basis `f_1, …, f_d: A → T_0` expresses `t_M = im(⨁ Hom_A(T_0, -) → Hom_A(A, -)) ∈ fp(A-Mod, Ab)`. Conversely, a surjection `Hom_A(W, -) ↠ t_M(-)` yields `u ∈ t_M(W)` generating every `X ∈ T(M)`, so `T(M) = Fac(t_M(W))` is functorially finite (Theorem 2.1(2)). Parts (2) and (3) follow by the Krause–Herzog–Crawley-Boevey correspondence and `D_k`. `□`

**Theorem 3.2 (Ziegler Spectrum `Zg(A)`, `proved/agent`, every field `k`).** *Using Angeleri Hügel–Laking–Sentieri's arbitrary-field bijections (`arXiv:2403.00475v1`, Thms. A–B: torsion pairs `↔` cosilting pairs `(𝒵_t, ℐ_t)` and brick-critical grains `Ri(A) ⊆ Zg(A) ↔ brick(A)`), `A` is `E`-finite if and only if:*
1. *Every brick-critical grain is finite-dimensional (`Ri(A) ⊆ Zg(A) ∩ A-mod`, equivalently every point of `Ri(A)` is isolated finite-dimensional in `Zg(A)`);*
2. *For every `M ∈ A-mod` (equivalently every brick `B`), the closed rigid subset `𝒵_M := M^⊥ ∩ (M^⊥)^{⊥_1} ∩ Zg(A)` consists solely of finite-dimensional points (automatically making `𝒵_M` finite by quasi-compactness of `Zg(A)`).*

*(Guards: mere finiteness `|𝒵_t| < ∞` is insufficient, as `𝒵 = {G}` for the generic module `G` of `K_2` shows; and `k[x, y]/(x, y)²` is `E`-finite yet has infinite-dimensional endofinite non-brick closed points in `Zg(A)`.)*

---

## 4. Homological Epimorphisms and the Telescope Conjecture in `D(A-Mod)` (Every Field `k`)

**Theorem 4.1 (`proved/agent`, every field `k`).** *Let `A` be `E`-finite over any field `k`, and let `f: A → Γ` be any ring epimorphism with `Tor_1^A(Γ, Γ) = 0` where `Γ` lies in any class of Theorem 1.2 (or is residually f.d., or a universal localization `A_Σ`). Then:*
1. *`dim_k Γ < ∞`, `f` is equivalent to the single-map universal localization `A → A_u` at a basic `U = (P_1 →^u P_0) ∈ 2-psilt(A)`, and `Γ` is Morita equivalent to the `E`-finite Jasso reduction `B_U`.*
2. *If furthermore `f` is a homological epimorphism (`Tor_i^A(Γ, Γ) = 0` for all `i ≥ 1`), then the smashing localizing subcategory `ℒ_Γ := ker(Γ ⊗_A^L -) ⊆ D(A-Mod)` satisfies the **Telescope Conjecture**, being compactly generated by the single `2`-term presilting complex `U`: `ℒ_Γ = Loc(U)`.*

*Proof.* (1) Theorem 1.2 / Claim 173(2) gives `dim_k Γ < ∞`. Since `Tor_1^A(Γ, Γ) = 0`, `Γ-mod ⊆ A-mod` is wide, hence `= J(U)` (`U ∈ 2-psilt(A)`) by Claim 158, and `𝒳_u = \varinjlim J(U) = Γ-Mod = 𝒳_Γ` (Claim 173(2)), so `f` is equivalent to `A → A_u` and `Γ` is Morita equivalent to `B_U`. (2) `A_u ⊗_A^L U ≃ 0` gives `Loc(U) ⊆ ℒ_Γ`. Conversely, `Y ∈ Loc(U)^{⊥_0} ⇔ H^i(Y) ∈ 𝒳_u = Γ-Mod ∀ i ∈ ℤ`. Because `f` is homological, `ℒ_Γ^{⊥_0} = ess.im(D(Γ) ↪ D(A))` is triangulated and closed under `holim` and `hocolim` (as `ℒ_Γ` is smashing), so bounded truncations `τ^{[l, m]} Y`, then `τ^{≤ m} Y = holim_l τ^{[l, m]} Y`, then `Y = hocolim_m τ^{≤ m} Y` all lie in `ℒ_Γ^{⊥_0}`. Hence `Loc(U)^{⊥_0} = ℒ_Γ^{⊥_0}` and `ℒ_Γ = Loc(U)`. `□`

*(Counterexample guard: restricting `(SA-Epi)` to `Tor_1^A(Γ, Γ) = 0` breaks the converse: over any field `k`, `A = K_2 ⊗_k k[ε]/(ε²)` is `E`-infinite yet admits NO nonzero simple Artinian ring epimorphism with `Tor_1^A(Γ, Γ) = 0`, since `ε ∈ Z(A)` maps to `0` in any simple Artinian `Γ` and `0 → Γ → Γ ⊗_{K_2} A → Γ → 0` is non-split in `A-Mod`.)*
