# Linear relative-simple ceiling, uniform enlargement semibricks, and characteristic-free brick-extension bound

Date: 2026-11-22T11:51:03+09:00
Agent: Antigravity (Route 3 subagent `b46d2e57-a888-4594-9274-2fdd9964b4ca`, synthesized and checked by lead)
Status: proved/agent. Independent audit and owner check pending.

## Overview

[Claim 178](../CLAIMS.md#178-polynomial-growth-of-brick-counts-and-a-generic-test-for-the-unrestricted-implication) proved that over every field `k`, `E`-finiteness is equivalent to polynomial growth of cumulative brick counts (`≤ 2(n-1)(m+1)^{n(n-1)}` of composition length `≤ m`). A natural attack is to play this polynomial ceiling against the branching, proportional-multiplicity, and enlargement structure at a non-functorially finite torsion cut `(t, f)` in the minimum-rank perpendicular model `(B, K)` (Claims 161–172).

This note shows that relative-simple branching and subset enlargements at `(t, f)` **cannot** force super-polynomial brick growth, by proving four sharp quantitative upper bounds and structural criteria:

1. **Theorem 1 (Linear Ceiling on Relative Simples — Every Field `k`):** For any class `K ⊆ mod B` satisfying the arbitrary-target equal-class Hom property (including `K = mod A` for any `E`-finite algebra over any field `k`, and the minimum-rank model `(B, K)`) and any torsion pair `(t, f)` with `t ⊆ K`, there are **at most `n - 1`** `f`-relative simples in `K` (and at most `n - 1` `t`-relative simples) of every fixed composition length `L ≥ 2`, hence at most `(n - 1)(m - 1) + n` of length `≤ m` (tightening Claim 178's exponent from `n(n-1)` down to `1` for relative simples).
2. **Theorem 2 (Uniform Semibrick Bound `≤ n - 1` on Relative-Simple Enlargements):** In the minimum-rank model `(B, K)` (`K^⊥ = Sub J`) at a nonfinite cut `(t, f)` with strict separator `θ`, for every `f`-relative simple `S ∈ K`, the set `ℰ(S)` of ALL `f`-relative enlargements `0 → S → E → D → 0` (`E ∈ K`, `D` `t`-relative simple) and the set `𝒟(S)` of their quotients are **both semibricks in `K`** in bijection with `dim Hom(S, E) = dim Hom(E, D) = dim Ext¹(D, S) = 1` and **`1 ≤ |ℰ(S)| = |𝒟(S)| ≤ n - 1`**. Dually, for every `t`-relative simple `D` with `2θ[D] < g(J)`, both `𝒯(D)` and `ℱ(D)` are **semibricks in `K`** with **`1 ≤ |𝒯(D)| = |ℱ(D)| ≤ n - 1`** (upgrading Claim 169's mere finiteness to a uniform rank-only bound — in rank `3`, at most `2` enlargements).
3. **Theorem 3 (Characteristic-Free Brick-Extension Dimension Ceiling):** Under arbitrary-target equal-class Hom over `k = \overline{k}`, if `A, C` are bricks with `Hom(C, A) = 0` and a brick `X ∈ K` appears as a middle term in `Ext¹(C, A)`, then `X` is unique up to isomorphism and
   $$\dim \operatorname{Ext}^1(C, A) \le \min\bigl(\dim \operatorname{Hom}(A, X),\, \dim \operatorname{Hom}(X, C)\bigr) \le 1 + \min(\dim \ker \Phi_A, \dim \ker \Phi_C) \le 1 + \dim \operatorname{Hom}(A, C)$$
   in every characteristic (fiber-dimension proof without reducedness assumptions).
4. **Theorem 4 (Pushout/Pullback Brick Criterion & Long-Quotient Obstruction):** Pushouts `P_I = (⨁_{E ∈ I} E)/S` (`I ⊆ ℰ(S)`) satisfy `dim End(P_I) ≤ 2` for `|I| = 2` and are bricks in `K` whenever `Hom(S, D) = 0` for all `E ∈ I` except possibly one (and dually for `Q_I` on `𝒯(D)`). Conversely, for fixed `F` (`-θ[F] < g(J)`) and growing `D`, any brick `X ∈ K` in `Ext¹(D, F)` has `X ∈ K ∩ f` for large `D`, and every `f`-relative simple quotient `X ↠ E` (with kernel `K_E ⊆ D`) satisfies both `ℓ(E) → ∞` and `ℓ(K_E) → ∞`.

Section 5 records the exact diagnosis of why branching/subset-enlargement counting cannot beat Claim 178, and Section 6 notes an independent 3-line proof of `𝔽_q`-Galois descent of bricks via Claim 178's submodule-profile uniqueness.

---

## 1. Theorem 1: Linear Ceiling on Relative Simples (Every Field `k`)

**Theorem 1 (`proved/agent`).** *Let `B` be a finite-dimensional algebra of rank `n` over any field `k`, and let `K ⊆ mod B` be a class satisfying the arbitrary-target equal-class Hom property (`X ∈ K, Y ∈ mod B, [X] = [Y] ≠ 0 ⇒ Hom_B(X, Y) ≠ 0`). Let `(t, f)` be any torsion pair in `mod B` with `t ⊆ K`. Then:*
1. *For every integer `L ≥ 2`, there are at most `n - 1` isomorphism classes of `f`-relative simples in `K` of composition length `L`, and at most `n - 1` isomorphism classes of `t`-relative simples of length `L`.*
2. *The number of `f`-relative simples in `K` (resp. `t`-relative simples) of composition length `≤ m` is at most `(n - 1)(m - 1) + n`.*

*Proof.* Let `E_1, …, E_r ∈ K` be pairwise non-isomorphic `f`-relative simples of the same composition length `L ≥ 2`. Any nonzero morphism `E_i → E_j` has image in `f` (since `f` is closed under submodules), which is a nonzero quotient of `E_i`; by `f`-relative simplicity of `E_i` (every proper nonzero quotient lies in `t`), the map is monic, hence an isomorphism by equal lengths `L`. Thus `Σ = {E_1, …, E_r}` is a semibrick in `K`.

By the separation argument of [2026-11-22-074631](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) §§1–2 (which uses only `X ∈ K, Y ∈ mod B, [X] = [Y] ≠ 0 ⇒ Hom_B(X, Y) ≠ 0`, valid over every field `k`), the classes `[E_1], …, [E_r] ∈ K_0(mod B)` are linearly independent and admit a common stability weight `ψ ∈ K_0(mod B)^*` (`ψ[E_i] = 0` for all `i`, and `ψ[U] < 0` for every proper nonzero submodule `U ⊂ E_i`). If `r = n`, linear independence forces `ψ = 0`, contradicting `ψ[U] < 0` for proper nonzero submodules `U ⊂ E_i` (which exist since `L ≥ 2`). Thus `r ≤ n - 1`. The `t`-relative case is dual (any nonzero map between `t`-relative simples is epic, hence an isomorphism at equal length, and `t ⊆ K`). Summing `≤ n` for `L = 1` and `≤ n - 1` for each `L ∈ {2, …, m}` gives (2). □

---

## 2. Theorem 2: Uniform Semibrick Bound `≤ n - 1` on Relative-Simple Enlargements

Work over an algebraically closed field `k` in the minimum-rank perpendicular model `(B, K)` of rank `n` (`K^⊥ = Sub J`, as in [2026-11-18-185913](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)), at a non-functorially finite torsion class `t ⊂ K` with `f = t^⊥` and strict separator `θ`. Recall `g(J) = min{-θ[U] : 0 ≠ U ⊆ J} > 0` (`+∞` if `J = 0`).

**Theorem 2 (`proved/agent`).**
1. *For every `f`-relative simple `S ∈ K`, let `ℰ(S)` be the set of isomorphism classes of all `f`-relative simples `E ∈ K` fitting in a short exact sequence `0 → S → E → D → 0` with `D` `t`-relative simple, and let `𝒟(S)` be the set of corresponding quotients `D`. Then:*
   - *`dim Hom(S, E) = dim Hom(E, D) = dim Ext¹(D, S) = 1` for every `(E, D)` (so `E ↔ D` is a bijection);*
   - *both `ℰ(S)` and `𝒟(S)` are semibricks in `K`;*
   - *`1 ≤ |ℰ(S)| = |𝒟(S)| ≤ n - 1` uniformly for all `S`.*
2. *Dually, for every `t`-relative simple `D` with `2θ[D] < g(J)` (in particular all sufficiently long `D`), let `𝒯(D)` be the set of all `t`-relative simples `T` fitting in `0 → F → T → D → 0` with `F` `f`-relative simple, and `ℱ(D)` the set of corresponding kernels `F`. Then:*
   - *`F ∈ K` and `dim Hom(F, T) = dim Hom(T, D) = dim Ext¹(D, F) = 1`;*
   - *both `𝒯(D)` and `ℱ(D)` are semibricks in `K`;*
   - *`1 ≤ |𝒯(D)| = |ℱ(D)| ≤ n - 1` uniformly for all such `D`.*

*Proof.*
**(1)** Fix `ξ: 0 → S →^i E →^p D → 0` with `S, E ∈ K` `f`-relative simple and `D ∈ t ⊆ K` `t`-relative simple. Every nonzero `u: S → E` is monic (as `S, E ∈ f` and `S` is `f`-relative simple), and its cokernel `E/u(S)` lies in `t ⊆ K` with class `[D]`. By equal-class Hom with source `E/u(S) ∈ K`, there is a nonzero map `E/u(S) → D`, which is epic since `E/u(S) ∈ t` and `D` is `t`-relative simple, hence an isomorphism by equal lengths. If `dim Hom(S, E) ≥ 2`, the projective-line bundle exact sequence `0 → S ⊗ 𝒪(-1) → E ⊗ 𝒪 → D ⊗ 𝒪(m) → 0` of [2026-11-18-165012](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md#a-projective-line-of-embeddings-with-a-single-brick-quotient) yields `[S] = m[D]` (`m ≥ 1`), contradicting `θ[S] < 0 < θ[D]`. Hence `dim Hom(S, E) = 1`.

Every nonzero `q: E → D` is epic (else its image lies in `f`, making `q` monic by `f`-relative simplicity of `E`, impossible since `ℓ(E) > ℓ(D)`), with kernel `K_q ∈ f` of class `[S]`. Equal-class Hom with source `S ∈ K` gives a nonzero map `S → K_q`, which is monic by `f`-relative simplicity of `S`, hence an isomorphism. All nonzero maps `E → D` therefore have the same kernel `im(i)` and differ by scalars, so `dim Hom(E, D) = 1`. Since `E ∈ K` is stable (at `θ - (θ[E]/ℓ(E))ℓ`) and every stable module of class `[E]` receives a nonzero map from `E` (hence is `≅ E`), `E` has open `GL`-orbit; pulling back to the affine space `Ext¹(D, S)` gives a nonempty open subset contained in `k ξ` (by the two 1-dimensional Hom spaces), so `Ext¹(D, S) = k ξ`.

- *`ℰ(S)` is a semibrick:* Let `f: E_1 → E_2` be nonzero (`E_1, E_2 ∈ ℰ(S)`). By `f`-relative simplicity, `f` is monic. Since `dim Hom(S, E_2) = 1`, `f ∘ i_1 = λ i_2` (`λ ∈ k*`), so `f` induces a monomorphism `D_1 = E_1/S ↪ E_2/S = D_2`. Since `D_1 ∈ t \ {0}` and every proper submodule of `D_2` lies in `f`, `D_1 ≅ D_2`, forcing `E_1 ≅ E_2`.
- *`𝒟(S)` is a semibrick:* Let `g: D_1 → D_2` be nonzero (`D_1 ≇ D_2` in `𝒟(S)`). By `t`-relative simplicity of `D_2`, `g` is epic with kernel `K_g ∈ f`. Consider `g^* ξ_2 ∈ Ext¹(D_1, S) = k ξ_1`. If `g^* ξ_2 ≠ 0`, then `g^* ξ_2 = λ ξ_1` (`λ ∈ k*`), yielding a nonzero morphism `E_1 → E_2` lifting `g`, contradicting `Hom(E_1, E_2) = 0`. Thus `g^* ξ_2 = 0`. From the exact sequence `0 = Hom(D_1, S) → Hom(K_g, S) →^δ Ext¹(D_2, S) →^{g^*} Ext¹(D_1, S)`, `ξ_2 = δ(u)` for some `u: K_g → S`, so `ξ_2` is the pushout of `0 → K_g → D_1 → D_2 → 0` along `u`. This gives a morphism `D_1 → E_2` lifting `g`, contradicting `Hom(D_1, E_2) = 0` (`t` to `f`).

Since `ℓ(E) ≥ 2` for every `E ∈ ℰ(S)`, no member of the semibrick `ℰ(S) ⊆ K` is an ordinary simple, so `|ℰ(S)| ≤ n - 1` (by the same linear-independence + stability-weight argument as Theorem 1). Nonemptiness `|ℰ(S)| ≥ 1` holds by [Claim 166](../CLAIMS.md) ([2026-11-18-190921](2026-11-18-190921-nearest-relative-simple-extensions-and-infinite-simple-quotients-of-a-fixed-finite-object.md)).

**(2)** For `2θ[D] < g(J)`, `F ∈ K`, `dim Hom(F, T) = dim Hom(T, D) = dim Ext¹(D, F) = 1`, and `|𝒯(D)| ≥ 1` are already established in [2026-11-18-192139](2026-11-18-192139-kernels-of-proportional-quotients-avoid-every-relative-simple-extension-of-the-fixed-target.md#the-extensions-with-three-relative-simple-terms).
- *`𝒯(D)` is a semibrick:* Any nonzero `h: T_1 → T_2` (`T_1, T_2 ∈ 𝒯(D)`) is epic; since `dim Hom(T_1, D) = 1`, `p_2 ∘ h = λ p_1` (`λ ∈ k*`), inducing an epimorphism `F_1 ↠ F_2`. Since `F_2 ∈ f \ {0}` and every proper quotient of `F_1` lies in `t`, `F_1 ≅ F_2`, forcing `T_1 ≅ T_2`.
- *`ℱ(D)` is a semibrick:* Any nonzero `f: F_1 → F_2` (`F_1 ≇ F_2` in `ℱ(D)`) is monic with cokernel `Q_f ∈ t`. If `f_* ξ_1 ≠ 0` in `Ext¹(D, F_2) = k ξ_2`, we get a nonzero map `T_1 → T_2`, impossible. Hence `f_* ξ_1 = 0`, so from `0 = Hom(D, F_2) → Hom(D, Q_f) →^δ Ext¹(D, F_1) →^{f_*} Ext¹(D, F_2)`, `ξ_1` is the pullback of `0 → F_1 → F_2 → Q_f → 0` along some `D → Q_f`, giving a nonzero map `T_1 → F_2`, contradicting `Hom(t, f) = 0`.
Again `ℓ(T) ≥ 2` for all `T ∈ 𝒯(D)` forces `|𝒯(D)| = |ℱ(D)| ≤ n - 1`. □

---

## 3. Theorem 3: Characteristic-Free Brick-Extension Dimension Ceiling

**Theorem 3 (`proved/agent`).** *Let `K ⊆ mod B` over `k = \overline{k}` (of arbitrary characteristic) satisfy the arbitrary-target equal-class Hom property. Let `A, C ∈ mod B` be any two bricks with `Hom(C, A) = 0`. If there exists a brick `X ∈ K` fitting into a short exact sequence `ξ: 0 → A → X → C → 0`, then:*
1. *`X` is the unique brick in `K` (up to isomorphism) occurring as a middle term in `Ext¹(C, A)`, and the locus of classes in `Ext¹(C, A)` with middle term `≅ X` is nonempty Zariski-open.*
2. *In every characteristic,*
   $$\dim \operatorname{Ext}^1(C, A) \le \min\bigl(\dim \operatorname{Hom}(A, X),\, \dim \operatorname{Hom}(X, C)\bigr) \le 1 + \min\bigl(\dim \ker\Phi_A,\, \dim \ker\Phi_C\bigr) \le 1 + \dim \operatorname{Hom}(A, C),$$
   *where `Φ_A: Hom(A, C) → Ext¹(A, A)` is `u ↦ u^* ξ` and `Φ_C: Hom(A, C) → Ext¹(C, C)` is `u ↦ u_* ξ`.*

*Proof.*
(1) By equal-class Hom (as in Claim 178), `X ∈ K` admits a stability weight `ψ`, and every `ψ`-stable module of class `[X]` receives a nonzero map from `X`, hence is `≅ X`. Thus the orbit `𝒪_X = U_ψ` is Zariski-open in `rep_{[X]}(B)`. Pulling back along a linear cocycle section `α: Ext¹(C, A) → rep_{[X]}(B)` makes `α^{-1}(𝒪_X)` nonempty Zariski-open in irreducible `Ext¹(C, A)`. If another brick `X' ∈ K` occurred in `Ext¹(C, A)`, `α^{-1}(𝒪_X) ∩ α^{-1}(𝒪_{X'}) ≠ ∅` would force `X ≅ X'`.

(2) Since `X` is a brick, `ξ ≠ 0`, and `Hom(C, A) = 0` forces `Hom(C, X) = 0` and `Hom(X, A) = 0`. Consider the locally closed variety
$$V = \{(f, g) \in \operatorname{Hom}(A, X) \times \operatorname{Hom}(X, C) : f \text{ monic},\; g \text{ epic},\; g f = 0\}.$$
Since `Aut(C) = k*`, projecting `(f, g) ↦ f` makes `V` a `k*`-bundle over `{f ∈ Hom(A, X) : f monic, coker f ≅ C}`, so `dim V ≤ dim Hom(A, X) + 1`; symmetrically `dim V ≤ dim Hom(X, C) + 1`. The regular morphism `γ: V → Ext¹(C, A) \ {0}` taking `(f, g)` to its extension class has image `α^{-1}(𝒪_X)` (dense open in `Ext¹(C, A)`). Since `Aut(X) = k*`, every fiber of `γ` is a single `k*`-orbit `{(λ f, λ^{-1} g)}`, of dimension `1`. By the fiber-dimension theorem (valid in all characteristics, without assuming reducedness of `𝒪_X`),
$$\dim \operatorname{Ext}^1(C, A) = \dim V - 1 \le \min\bigl(\dim \operatorname{Hom}(A, X),\, \dim \operatorname{Hom}(X, C)\bigr).$$
Applying `Hom(A, -)` and `Hom(-, C)` to `ξ` gives `0 → k → Hom(A, X) → Hom(A, C) →^{Φ_A} Ext¹(A, A)` and `0 → k → Hom(X, C) → Hom(A, C) →^{Φ_C} Ext¹(C, C)`, yielding the remaining inequalities. □

---

## 4. Theorem 4: Pushout/Pullback Brick Criterion and Long-Quotient Obstruction

**Theorem 4 (`proved/agent`).** *In the minimum-rank model `(B, K)` at `(t, f)`:*
1. *For any `f`-relative simple `S ∈ K` and any subset `I ⊆ ℰ(S)` (`|I| ≥ 2`), let `P_I = (⨁_{E ∈ I} E) / S` be the pushout over `S`. For `|I| = 2`, `dim End(P_I) ≤ 2` and `P_I` lies wholly in `t` or wholly in `f`. Moreover, if `Hom(S, D) = 0` for all `E ∈ I` except possibly one `E_1 ∈ I`, then `P_I ∈ K` is a brick (`End(P_I) = k`).*
2. *Dually, for `D` with `2θ[D] < g(J)` and `I ⊆ 𝒯(D)` (`|I| ≥ 2`), the fibre product `Q_I = ×_{T ∈ I, D} T` satisfies `dim End(Q_I) ≤ 2` for `|I| = 2`, and is a brick in `K` whenever `Hom(F, D) = 0` for all `T ∈ I` except possibly one.*
3. *Fix an `f`-relative simple `F ∈ K` with `-θ[F] < g(J)`. If `X ∈ K` is a brick in `Ext¹(D, F)` for a `t`-relative simple `D` with `θ[D] < -θ[F]`, then `X ∈ K ∩ f`, and along any sequence with `ℓ(D) → ∞`, every `f`-relative simple quotient `X ↠ E` (with kernel `K_E ⊆ D`, `K_E ∈ K ∩ f`) satisfies BOTH `ℓ(E) → ∞` and `ℓ(K_E) → ∞`.*

*Proof.*
(1) For each `j ∈ I`, we have an exact sequence `0 → E_j → P_I → ⨁_{l ≠ j} D_l → 0`. Since `Hom(D_j, E_j) = 0` (`t` to `f`) and `𝒟(S)` is a semibrick (Theorem 2), `Hom(D_j, P_I) = 0` for all `j ∈ I`. In particular, for `|I| = 2`, `P_I` fits in `0 → E_1 → P_I → D_2 → 0` with `Hom(D_2, P_I) = 0`, so `End(P_I) ↪ Hom(E_1, P_I)`; from `0 → Hom(E_1, E_1) (= k) → Hom(E_1, P_I) → Hom(E_1, D_2)` and `Hom(E_1, D_2) ↪ Hom(S, D_2)` (since `Hom(D_1, D_2) = 0`), together with `dim Hom(S, D_2) ≤ 1` from `0 → S → E_2 → D_2 → 0` ([2026-11-18-165012](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md)), we obtain `dim End(P_I) ≤ 1 + dim Hom(S, D_2) ≤ 2`. Furthermore, if `t(P_I) ≠ 0`, then `t(P_I) ∩ E_1 = 0` (`E_1 ∈ f`), so `t(P_I) ↪ D_2` is a nonzero torsion submodule of the `t`-relative simple `D_2`, forcing `t(P_I) ≅ D_2` and splitting `P_I → D_2`, contradicting `Hom(D_2, P_I) = 0`; hence `t(P_I) ∈ {0, P_I}`, i.e., `P_I` lies wholly in `t` or wholly in `f`.
Now suppose `Hom(S, D_l) = 0` for all `l ≠ 1`. From `0 → Hom(D_1, D_l) (= 0) → Hom(E_1, D_l) → Hom(S, D_l) (= 0)`, we get `Hom(E_1, D_l) = 0` for all `l ≠ 1`, whence `Hom(E_1, P_I) = Hom(E_1, E_1) = k`. Any `φ ∈ End(P_I)` therefore restricts on `E_1` to `λ · incl`, so `φ - λ id` factors through `⨁_{l ≠ 1} D_l → P_I`, which is `0`. Thus `End(P_I) = k`. Moreover `P_I ∈ K` since `E_1, D_l ∈ K` and `K` is closed under extensions.
(2) Exact dual of (1) using Theorem 2(2).
(3) If `t(X) ≠ 0`, then `t(X) ∩ F = 0` (`F ∈ f`), so `t(X) ↪ D` is a nonzero torsion submodule of the `t`-relative simple `D`, forcing `t(X) ≅ D` and splitting `0 → F → X → D → 0`, impossible for a brick `X`. Thus `X ∈ f` (and `X ∈ K ∩ f` since `F, D ∈ K`). Let `X ↠ E` be any `f`-relative simple quotient of `X`, with kernel `K_E ∈ f` (as `f` is closed under submodules). Since `θ[X] = θ[F] + θ[D] < 0` and `θ[E] < 0`, we have `θ[K_E] = θ[X] - θ[E] > θ[X] > θ[F] > -g(J)`, so `K_E ∈ K ∩ f`. Also `F ↪ X ↠ E` cannot vanish (else `F ⊆ K_E` gives `X/F = D ↠ E`, contradicting `Hom(t, f) = 0`), so `F ↪ E` (by `f`-relative simplicity of `F`), whence `K_E ∩ F = 0` and `K_E ↪ X/F = D` with `D / K_E ≅ E / F`.
- If `ℓ(E)` stayed bounded along a subsequence with `ℓ(D) → ∞`, then `dim Hom(E, D) = Ω(ℓ(D))` (proportional quotients) while `dim Hom(E, E/F) ≤ ℓ(E)²` stays bounded, so `dim Hom(E, K_E) ≥ dim Hom(E, D) - dim Hom(E, E/F) > 0`, giving a nonzero nilpotent endomorphism `X ↠ E → K_E ↪ X`, contradicting that `X` is a brick.
- Since `ℓ(D) → ∞` and `ℓ(E) → ∞`, both `θ[D] → 0` and `θ[E] → 0`, so `0 < θ[D] - θ[E] = θ[K_E] - θ[F] → 0`. If `ℓ(K_E)` stayed bounded, `[K_E]` would take only finitely many values and `θ[K_E] - θ[F] > 0` would be bounded strictly away from `0`, contradiction. Thus `ℓ(K_E) → ∞` as well. □

---

## 5. Exact Diagnosis: Why Branching and Subset Enlargements Cannot Beat Claim 178

1. **Claim 168 has zero module-type branching (`b_j = 1`):** In [2026-11-18-191607](2026-11-18-191607-finite-powers-across-a-torsion-cut-and-scalar-endomorphisms-of-all-path-unions.md), the `|k|^{ℵ_0}` non-isomorphic chain unions `G_λ` are built from a single linear sequence `E_1, E_2, …` of finite `f`-relative simples, varying only transition scalars `a_i + λ_i b_i : E_i ↪ E_{i+1}`. The resulting inequality `2^N ≤ dim Hom(E_1, E_{N+1}) ≤ ℓ(E_1) ℓ(E_{N+1})` forces only exponential length growth `ℓ(E_{N+1}) ≥ 2^N / ℓ(E_1)` (already realized by Fibonacci preprojectives of the 3-Kronecker quiver `K_3`).
2. **Linear relative-simple growth & uniformly bounded enlargement branching:** By Theorems 1 and 2, there are at most `(n-1)(m-1) + n` relative simples of length `≤ m` and at most `n-1` enlargements at every relative simple; moreover pushouts `E_1 ⊕_S E_2` commute rather than generating a binary tree.
3. **Pure fan geometry cannot contradict Claim 178:** Multidimensional continued-fraction / unimodular stellar subdivision around an irrational ray in `ℝ^n` (`n ≥ 3`) covers every rational ray with only `O(log m)` wall normals of norm `≤ m`.
4. **Subset-enlargement / iterated-extension obstructions:**
   - For large `F` and short `D_i`: `dim Hom(F, D_i) = Ω(ℓ(F))`, `θ[X_S] > 0` leaves `f`, and pushing out a fixed enlargement `0 → F_0 → T_0 → D_i → 0` gives `0 → T_0 → X → F/F_0 → 0` with `dim Hom(F/F_0, T_0) = Ω(ℓ(F))`, producing `Ω(ℓ(F))` independent nilpotent endomorphisms of `X`.
   - For short `F` and long `D`: outside `𝒟(F)` (`|𝒟(F)| ≤ n - 1`), Theorem 3 allows at most one brick middle term in `Ext¹(D, F)` and Theorem 4(3) forces both `ℓ(E) → ∞` and `ℓ(K_E) → ∞` on every `f`-relative simple quotient `X ↠ E`.

---

## 6. Remark: Three-Line `𝔽_q`-Galois Descent of Bricks via Claim 178

As a quick corollary of Claim 178's submodule-profile uniqueness (recovering the finite-field special case of [Claim 173](../CLAIMS.md#173-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields)(3) without passing through universal localizations): if `A` is a split basic finite-dimensional `𝔽_q`-algebra with `A ⊗_{𝔽_q} \overline{𝔽}_q` `E`-finite, then Frobenius `σ ∈ Gal(\overline{𝔽}_q / 𝔽_q)` fixes every primitive idempotent, hence preserves `[B]` and the submodule dimension-vector set `{[U] : U ⊆ B}` of any geometric brick `B`. By Claim 178's submodule-profile uniqueness, `B^σ ≅ B`; since `Aut(B) = \overline{𝔽}_q^*` and `Br(𝔽_q) = 0`, `B` descends to a brick over `𝔽_q`.
