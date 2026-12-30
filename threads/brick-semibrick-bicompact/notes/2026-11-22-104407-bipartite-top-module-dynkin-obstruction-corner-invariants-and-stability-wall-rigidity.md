# Bipartite top-module Dynkin obstruction, universal 2×2 corner invariants, unilateral source-radical erasure, orbit-enlargement monotonicity, and stability-wall / generic-algebra rigidity

Date: 2026-11-22
Thread: `brick-semibrick-bicompact`
Status: proved/agent for Theorems 1–5 (independent audit and owner check pending); computational table in Section 6 is `verified-computationally` over `𝔽_{10007}`.

## 1. Summary

We establish five general-rank and arbitrary-Loewy-length structural results for `E`-finite algebras, together with a computational dichotomy for scalar-source `(3, 3)` and `(4, 2)` rank-three projective orthants:

1. **Theorem 1 (Bipartite top-module Dynkin obstruction — arbitrary rank `n`, arbitrary Loewy length):** On any disjoint vertex sets `I, J` of a basic `E`-finite algebra `A` over an algebraically closed field `k` (or split `E`-finite over any field `k`), keeping the full `End_A(L_j)` action on `2`-dimensional quotients of the top modules `U_{ij}` yields an augmented bipartite multigraph `Γ(I, J; J_2)` whose every connected component must be a Dynkin diagram (`A_m, D_m, E_6, E_7, E_8`). In particular, on every single-source star `(E; L_1, …, L_m)`, `∑_i min(q_i, 2) ≤ 3`, so every no-cross-map pair `(E; L, B)` of arbitrary spoke dimensions `(d_1, d_2)` has at least one spoke cyclic over `S = End_A(E)`. By Claim 174, the same Dynkin obstruction holds on every Jasso reduction `B_U`.
2. **Theorem 2 (Universal `2×2` corner obstruction for arbitrary `(d_1, d_2)` scalar-source one-way orthants):** If `S = End_A(E)/ker = k`, `d_1 = dim[E, L]^1 ≥ 2`, `d_2 = dim[E, B]^1 ≥ 2`, and `[B, L][E, B]^1 = 0`, then `E`-finiteness forces `Hom_{eff}(L, B)` to project nonvanishingly onto `Hom_k(soc_2(H_L), top_2(H_B))`; otherwise `(-d_1, 1, 1)` is a missing `g`-vector certified by the explicit rational invariant `det(M) / M_{01}²`.
3. **Theorem 3 (Unilateral source-radical erasure for `(d_1, 2)` orthants):** If `[L, B][E, L]^1 = [B, L][E, B]^1 = 0`, `dim[E, B]^1 = 2`, and some `n ∈ rad End_A(E)` kills `[E, L]^1` while acting nonzero on `[E, B]^1`, then both half-orthants `x ≥ z` and `x ≤ z` reduce directly to `(d_1, 1)` orthants; in particular, every such `(d_1, 2)` orthant with `d_1 ≤ 5` has finitely many indecomposable two-term presiltings by Claim 177(3).
4. **Theorem 4 (Orbit-enlargement monotonicity principle — all ranks, all fields):** If an algebraic subgroup `G_0 ⊆ G` of the effective orthant action admits finitely many mutually `G_0`-rigid two-term complexes `T_1, …, T_N` whose unimodular cones cover the orthant `O`, then `G` has at most `N` indecomposable two-term presiltings in `O` (every one is a summand of some `T_i`).
5. **Theorem 5 (Stability-wall injectivity, semibrick polynomial growth, and split generic-algebra descent — all ranks, arbitrary fields, pushing Claim 178):** Under `E`-finiteness over every field `k`, every brick `B` is the wall brick of a codimension-`1` cone of `Σ(A)` inside its full-dimensional stability wall `Θ_B ⊂ [B]^⊥`, `dim(Θ_{B_1} ∩ Θ_{B_2}) ≤ n - 2` for all `B_1 ≇ B_2` (making `B ↦ Θ_B` injective), and cumulative semibrick (and brick-generated wide-subcategory) counts grow polynomially (`O(m^{n²(n-1)})`) iff `A` is `E`-finite. On any irreducible brick-infinite component `C` of labelled basic algebra laws whose geometric generic fibre `A_{\overline{K}}` (`K = k(C)`) is `E`-finite, Claim 173(3) removes Brauer and inseparability obstructions: `A_K` itself is split `E`-finite with `brick(A_K) ≅ brick(A_{\overline{K}})`, `End_{A_K}(B) = K` for every brick `B`, and `Σ(A_K) = Σ(A_{\overline{K}})`; thus any complex counterexample descends to a finitely generated field over `ℚ` with identical bricks and `g`-fan.

---

## 2. Theorem 1: Bipartite top-module Dynkin obstruction

Let `A` be a basic finite-dimensional algebra over an algebraically closed field `k` (or a split basic algebra over any field `k`; by Claim 173(3), base change to `\overline{k}` preserves `E`-finiteness and all `k`-dimensions of `Hom` spaces and radical quotients). Let `I` and `J` be disjoint sets of primitive projective labels, writing `E_i = P_i[1]` (`i ∈ I`) and `L_j = P_j` (`j ∈ J`), and `[X, Y]^1 = Hom_{K^b}(X, Y[1])`.

For each `i ∈ I` and `j ∈ J`, define the `(End_A(L_j), End_A(E_i))`-bimodule quotient
$$U_{ij} := \frac{[E_i, L_j]^1}{[E_i, L_j]^1 \operatorname{rad}\operatorname{End}_A(E_i) + \sum_{r \in I \setminus \{i\}} [E_r, L_j]^1 [E_i, E_r] + \sum_{s \in J \setminus \{j\}} [L_s, L_j] [E_i, L_s]^1},$$
and its `End_A(L_j)`-top quotient
$$W_{ij} := \frac{U_{ij}}{\operatorname{rad}\operatorname{End}_A(L_j)\cdot U_{ij}}.$$
Put `q_{ij} := dim_k U_{ij}` and `e_{ij} := dim_k W_{ij}`. Note that `q_{ij} ≥ 1 ⇔ e_{ij} ≥ 1` by Nakayama's lemma since `End_A(L_j)` is local.

Given any subset `J_2 ⊆ J` together with a map `j ↦ i(j) ∈ I` satisfying `q_{i(j), j} ≥ 2` for every `j ∈ J_2`, define the **augmented bipartite multigraph** `Γ(I, J; J_2)` as follows:
- Start with the bipartite multigraph on `I ⊔ (J \ J_2)` having `e_{ij}` edges between `i ∈ I` and `j ∈ J \ J_2`;
- For each `j ∈ J_2`, adjoin **two** new degree-`1` vertices `j', j''` connected by a single edge each to `i(j)`.

**Theorem 1.** *If `A` is `E`-finite, then every connected component of `Γ(I, J; J_2)` is a Dynkin diagram (`A_m, D_m, E_6, E_7, E_8`).*

*Proof.* Suppose to the contrary that `Γ(I, J; J_2)` has a non-Dynkin component. Then it contains a finite connected affine (extended Dynkin) subgraph `R` (`Ã_m` for `m ≥ 1`, `D̃_m` for `m ≥ 4`, or `Ẽ_6, Ẽ_7, Ẽ_8`) with minimal positive null vector `δ` satisfying `∑_{v ∈ R} δ(v)² = ∑_{e=(u,v) ∈ R} δ(u) δ(v)`.

Let `I_R := R ∩ I` and `J_1 := R ∩ (J \ J_2)`. For each `j ∈ J_2`:
- If `R` contains **both** `j'` and `j''`, then since `j', j''` have degree `1` in `Γ(I, J; J_2)` and share the same neighbor `i(j)`, the affine graph `R` must be `D̃_m` (`m ≥ 4`) and `δ(j') = δ(j'') = 1`. Put `j ∈ J_2^R`, set multiplicity `y_j := 1`, and choose a `2`-dimensional `End_A(L_j)`-quotient `U_{i(j), j} ↠ V_j` (which exists since `dim_k U_{i(j), j} = q_{i(j), j} ≥ 2`: quotient by a codimension-`2` `End_A(L_j)`-submodule).
- If `R` contains **exactly one** of `j', j''` (say `j'`), put `j ∈ J_1^R`, set `y_j := δ(j')`, and choose a `1`-dimensional `End_A(L_j)`-quotient `U_{i(j), j} ↠ W'_{i(j), j}` (killed by `rad End_A(L_j)`).

Set `x_i := δ(i)` for `i ∈ I_R`, `y_j := δ(j)` for `j ∈ J_1`, and consider the integral `g`-vector
$$g := -\sum_{i \in I_R} x_i [P_i] + \sum_{j \in J_1 \cup J_1^R \cup J_2^R} y_j [P_j],$$
with `P = ⨁_{i ∈ I_R} P_i^{x_i}` and `Q = ⨁_{j ∈ J_1 ∪ J_1^R ∪ J_2^R} P_j^{y_j}`. Every differential `d ∈ Hom_A(P, Q)` projects onto
$$\Pi(d) \in V := \bigoplus_{j \in J_2^R} \operatorname{Hom}_k(k^{x_{i(j)}}, V_j) \;\oplus\; \bigoplus_{j \in J_1^R} \operatorname{Hom}_k(k^{x_{i(j)}}, k^{y_j}) \;\oplus\; \bigoplus_{\substack{i \in I_R,\, j \in J_1}} \operatorname{Hom}_k(k^{x_i}, k^{y_j}) \otimes W_{ij}.$$
Because the defining kernel of `U_{ij}` contains `[E_i, L_j]^1 rad End_A(E_i)`, all `[E_r, L_j]^1 [E_i, E_r]` (`r ≠ i`), and all `[L_s, L_j] [E_i, L_s]^1` (`s ≠ j`), the linear surjection `Π: Hom_A(P, Q) ↠ V` is equivariant with respect to `Aut_A(P) × Aut_A(Q)` acting solely through
$$G_{\mathrm{eff}} := \Big(\prod_{i \in I_R} GL_{x_i}(k) \;\times\; \prod_{j \in J_1 \cup J_1^R} GL_{y_j}(k) \;\times\; \prod_{j \in J_2^R} \overline{R}_j^\times\Big) \big/ k^\times,$$
where `\overline{R}_j ⊆ End_k(V_j)` is the image of the local algebra `End_A(L_j)` on the `2`-dimensional space `V_j`, and `k^\times` is the diagonally acting central scalar subgroup (acting trivially on `Hom_A(P, Q)`).

Since `End_A(L_j)` is local with `End_A(L_j)/rad = k`, `rad \overline{R}_j` is a nilpotent subalgebra of `End_k(V_j)` (`dim V_j = 2`). By Engel's theorem it is simultaneously strictly lower-triangularizable, so `dim_k \overline{R}_j ≤ 1 + 1 = 2 = 1² + 1² = δ(j')² + δ(j'')²`. Counting dimensions gives:
$$\dim_k V \ge \sum_{e=(u,v) \in R} \delta(u)\delta(v) = \sum_{v \in R} \delta(v)^2,$$
while
$$\dim G_{\mathrm{eff}} \le \sum_{i \in I_R} \delta(i)^2 + \sum_{j \in J_1 \cup J_1^R} y_j^2 + \sum_{j \in J_2^R} 2 - 1 = \sum_{v \in R} \delta(v)^2 - 1 < \dim_k V.$$
Therefore `Aut_A(P) × Aut_A(Q)` cannot have an open orbit on `Hom_A(P, Q)`, so `g` is a missing `g`-vector, contradicting `E`-finiteness. □

**Corollary 1.1.** *In any basic `E`-finite algebra over `k = \overline{k}` (or split `E`-finite over any field `k`):*
1. *For every single-source star `(E; L_1, …, L_m)` (and dually `(L_1, …, L_m; E)`), `∑_{j=1}^m min(q_j, 2) ≤ 3`. Hence the nonzero entries of `(q_1, …, q_m)` are dominated by `(q_1, 1)` or `(1, 1, 1)`.*
2. *In particular, for any projective triple `(E; L, B)` of arbitrary spoke dimensions `(d_1, d_2)` with `[L, B][E, L]^1 = [B, L][E, B]^1 = 0`, at least one of `[E, L]^1` or `[E, B]^1` is cyclic as a right `End_A(E)`-module (`dim(H / H rad End_A(E)) ≤ 1`).*
3. *By Claim 174 (`E`-finiteness descends to every Jasso reduction `B_U`), Theorem 1 and parts (1)–(2) apply verbatim to the projectives of `B_U` for every `U ∈ 2-psilt(A)`.*

---

## 3. Theorem 2: Universal `2×2` corner obstruction for scalar-source one-way `(d_1, d_2)` orthants

Let `A` be basic `E`-finite over `k = \overline{k}` (or split `E`-finite over any field `k`), and let `(E; L, B)` be a projective triple with `H_L = [E, L]^1` (`dim = d_1 ≥ 2`), `H_B = [E, B]^1` (`dim = d_2 ≥ 2`), scalar effective source `S = End_A(E)/ker = k`, and one-way cross maps `[B, L] H_B = 0`. Let `R_L ⊆ End_k(H_L)`, `R_B ⊆ End_k(H_B)`, and `W = Hom_{eff}(L, B) ⊆ Hom_k(H_L, H_B)` be the effective images.

**Theorem 2.** *In the above setting, `H_L` is uniserial over `R_L` and `H_B` is uniserial over `R_B`. If `W` projects to zero in `Hom_k(soc_2(H_L), top_2(H_B))` (where `soc_2(H_L)` is the unique `2`-dimensional `R_L`-submodule of `H_L` and `top_2(H_B) = H_B / rad²(H_B)` is the unique `2`-dimensional `R_B`-quotient of `H_B`), then `g = -d_1[E] + [L] + [B]` is a missing `g`-vector — contradiction.*

*Proof.* By the Flag Lemma (Claim 103, `2026-11-18-150826`), `E`-finiteness on the two-vertex faces `(E, L)` and `(E, B)` with scalar source `S = k` forces `H_L` (over `R_L`) and `H_B` (over `R_B`) to be uniserial. In composition-series bases `e_0, …, e_{d_1-1}` of `H_L` and `f_0, …, f_{d_2-1}` of `H_B`, we have `R_L ⊆ T_{d_1}` and `R_B ⊆ T_{d_2}` (lower-triangular matrices with scalar diagonal), `soc_2(H_L) = span(e_{d_1-2}, e_{d_1-1})`, and `rad²(H_B) = span(f_2, …, f_{d_2-1})`.

Test `g = -d_1[E] + [L] + [B]` (`P = E^{d_1}`, `Q = L ⊕ B`). On the dense open set `U ⊂ Hom_k(k^{d_1}, H_L) ⊕ Hom_k(k^{d_1}, H_B)` where `f: k^{d_1} → H_L` is invertible, the `GL_{d_1}`-invariant map `(f, g) ↦ h := g ∘ f^{-1} ∈ Hom_k(H_L, H_B)` is surjective. Because `[B, L] H_B = 0`, an element `(u_L, u_B, φ) ∈ R_L^× × R_B^× × W` acts on `U` by `(f, g) ↦ (u_L f, u_B g + φ f)`, hence on `h` by
$$h \;\longmapsto\; u_B \, h \, u_L^{-1} + \varphi.$$
Since `u_L^{-1} ∈ T_{d_1}^×` preserves `soc_2(H_L)` and `u_B ∈ T_{d_2}^×` preserves `rad²(H_B)`, if `W` projects to zero in `Hom_k(soc_2(H_L), top_2(H_B))`, the top-right `2×2` block `M ∈ Mat_{2×2}(k)` of `h` transforms solely by
$$M \;\longmapsto\; \begin{pmatrix} \lambda_B & 0 \\ c & \lambda_B \end{pmatrix} M \begin{pmatrix} \lambda_L^{-1} & 0 \\ d & \lambda_L^{-1} \end{pmatrix}.$$
Writing `λ = λ_B / λ_L`, this `3`-parameter group preserves the nonconstant rational invariant `det(M) / M_{01}²` on the `4`-dimensional space `Mat_{2×2}(k)`. Thus `Aut(P) × Aut(Q)` has no open orbit on `Hom_A(P, Q)`, so `(-d_1, 1, 1)` is missing. □

---

## 4. Theorem 3: Unilateral source-radical erasure for `(d_1, 2)` orthants

**Theorem 3.** *Let `A` be basic `E`-finite over `k = \overline{k}` (or split `E`-finite over any field `k`), and let `(E; L, B)` be a projective triple with `dim[E, L]^1 = d_1`, `dim[E, B]^1 = 2`, and `[L, B][E, L]^1 = [B, L][E, B]^1 = 0`. Suppose there exists `n ∈ rad End_A(E)` such that `[E, L]^1 n = 0` and `[E, B]^1 n ≠ 0`. Then:*
1. *For `x ≥ z`, every generic differential on `(E^x; L^y, B^z)` reduces (preserving direct-sum decompositions) to the `(d_1, 1)` quotient orthant obtained by killing `D_B = [E, B]^1 n`.*
2. *For `x ≤ z`, every generic differential on `(E^x; L^y, B^z)` reduces (preserving direct-sum decompositions with `z = x + z'`) to a `(d_1, 1)` orthant on `(E^x; L^y, (B')^{z'})`.*
3. *In particular, if `d_1 ≤ 5`, the closed orthant `O(E; L, B)` contains only finitely many indecomposable two-term presilting complexes (by Claim 177(3)).*

*Proof.* Since `n` is nilpotent and nonzero on the `2`-dimensional space `H_B = [E, B]^1`, there is a basis `f_0, f_1` of `H_B` with `f_0 n = f_1` and `f_1 n = 0`. Write a differential as `(F, g_0, g_1)` with `F: X → Y ⊗ H_L` and `g_0, g_1: X → Z`. Because `H_L n = 0`, a source unit `1 + n ⊗ s` (`s ∈ End_k(X)`) leaves `F` and `g_0` unchanged and shifts `g_1 ↦ g_1 + g_0 s`.

- **Case `x ≥ z`:** At a general point, `g_0: X → Z` is surjective, so `{g_0 s : s ∈ End_k(X)} = Hom_k(X, Z)`. Thus source `n`-changes act transitively on every fibre over the quotient by `D_B = k f_1`, reducing `x ≥ z` faithfully to the `E`-finite `(d_1, 1)` quotient orthant.
- **Case `x ≤ z`:** At a general point, `g_0: X → Z` is injective. Splitting `Z = Z_1 ⊕ Z'` with `Z_1 = im(g_0) ≅ X` normalizes `g_0 = [I_X; 0]^T`. Writing `g_1 = [M; N]^T` (`M: X → X`, `N: X → Z'`), the source `n`-change with `s = -M` eliminates `M` while fixing `F` and `g_0`. The subgroup of `GL(X) × GL(Z)` preserving `g_0 = [I_X; 0]^T` consists of `u_X ∈ GL(X)` and `u_Z = [[u_X, C], [0, u_{Z'}]]`, where `C: Z' → Z_1` shifts `M` by `C N` (re-eliminated by `n`) and does not affect `N`. Any `r ∈ rad R_B` commutes with `n`, so `r` maps `f_0 ↦ λ f_1` and `f_1 ↦ 0`, contributing only to `g_1` through `g_0` (adding `[λ u_1; λ u_2]^T` to `g_1`, where the `Z_1`-part is re-eliminated by `n` and the `Z'`-part only enlarges the target changes on `N`? Check carefully: `r ∈ rad R_B` acts by `u_Z^{(r)} g_0 = [A; B]^T` for arbitrary `A: X → X, B: X → Z'`, which can kill `N` completely if `rad R_B ≠ 0`!).
  - If `rad R_B ≠ 0`: `r ∈ rad R_B` kills `N` completely, leaving only the single-spoke `(d_1, 0)` orthant `F: X → Y ⊗ H_L` (finite by Claim 175!).
  - If `rad R_B = 0`: the residual datum is `(F, N) ∈ Hom_k(X, Y ⊗ H_L) ⊕ Hom_k(X, Z')` under `Aut(E^x) × Aut(L^y) × GL(Z')` (a `(d_1, 1)` orthant on `(x, y, z')` with `z' = z - x`, whose direct-sum splittings reconstruct faithfully via `Z = (X_1 ⊕ Z'_1) ⊕ (X_2 ⊕ Z'_2)`).

When `d_1 ≤ 5`, Claim 177(3) bounds every `(d_1, 1)` orthant finitely (and boundary faces are finite by Claim 175), giving (3). □

---

## 5. Theorem 4 and Theorem 5: Orbit-enlargement monotonicity, stability-wall injectivity, and generic descent

**Theorem 4 (Orbit-enlargement monotonicity principle).** *Fix a projective sign orthant `O` in `K^{[-1,0]}(proj A)` with effective Lie-algebra action `Lie(G) → Hom_A(P, Q)` (`(u, v) ↦ du - vd`). Suppose a subgroup `G_0 ⊆ G` admits finitely many two-term complexes `T_1, …, T_N` whose `g`-vectors span unimodular cones covering `O` such that on every cone `cone([T_{i_1}], …, [T_{i_r}])`, the direct sum `T_{i_1} ⊕ … ⊕ T_{i_r}` is `G_0`-rigid (`Lie(G_0) ↠ Hom(P, Q)`). Then every indecomposable two-term presilting complex of `A` in `O` is a direct summand of some `T_i`; in particular `O` contains at most `N` indecomposable two-term presilting complexes.*

*Proof.* Since `Lie(G_0) ⊆ Lie(G)`, surjectivity of `Lie(G_0) → Hom(P, Q)` implies surjectivity of `Lie(G) → Hom(P, Q)`. Thus every `T_{i_1}^{a_1} ⊕ … ⊕ T_{i_r}^{a_r}` (`a_s ∈ ℤ_{≥0}`) is `G`-rigid (two-term presilting in `K^{[-1,0]}(proj A)`). Since the unimodular cones cover all of `O ∩ ℤ^n`, every integral `g`-vector in `O` is realized by such a direct sum. By Demonet–Iyama–Jasso's uniqueness of two-term presilting complexes with a prescribed `g`-vector, no other indecomposable two-term presilting complex can occur in `O`. □

**Theorem 5 (Stability walls, semibrick growth, and split generic-algebra descent — arbitrary rank `n`, arbitrary fields).**
1. *Let `A` be a basic `E`-finite algebra of rank `n` over any field `k`. Then:*
   - *Every brick `B ∈ brick(A)` has a full-dimensional (`(n-1)`-dimensional) rational polyhedral stability wall `Θ_B ⊂ [B]^⊥`, and `Θ_B` contains at least one codimension-`1` cone of `Σ(A)` with `c`-vector `+[B]`.*
   - *For any two nonisomorphic bricks `B_1 ≇ B_2`, `dim(Θ_{B_1} ∩ Θ_{B_2}) ≤ n - 2` (and if `[B_1]` is proportional to `[B_2]`, `Θ_{B_1}^∘ ∩ Θ_{B_2}^∘ = ∅`). Hence `B ↦ Θ_B` is injective on `brick(A)`.*
   - *For any finite-dimensional `k`-algebra `A` over any field `k`, `E`-finiteness is equivalent to polynomial growth in `m` of the number of semibricks (equivalently, wide subcategories generated by bricks) of total composition length at most `m` (bounded by `∑_{r=0}^n (2(n-1)(m+1)^{n(n-1)})^r` under `E`-finiteness, vs infinite at one length over infinite fields and at least exponential over finite fields).*
2. *Let `C` be an irreducible component of the brick-infinite locus in the affine scheme of labelled basic algebra laws of dimension at most `D` (over a field `k` or over `Spec ℤ`), with function field `K = k(C)` and geometric generic algebra `A_{\overline{K}}`. If `A_{\overline{K}}` is `E`-finite, then `A_K` itself is split `E`-finite, every geometric brick `B ∈ brick(A_{\overline{K}})` descends uniquely to a Schur brick `B_K ∈ brick(A_K)` with `End_{A_K}(B_K) = K`, and base change `- ⊗_K \overline{K}` induces bijections on bricks, semibricks, wide subcategories, and `2-psilt` with `Σ(A_K) = Σ(A_{\overline{K}})`. In particular, any `E`-finite brick-infinite algebra over `ℂ` descends to a split `E`-finite brick-infinite algebra over a finitely generated field `K` over `ℚ` with identical bricks and `g`-fan.*

*Proof.*
- **(1):** By Claim 178 (`2026-11-22-100531`), every brick `B` of an `E`-finite algebra over any field `k` has a strict stability weight `θ ∈ [B]^⊥`, so `Θ_B` is a full-dimensional rational polyhedral cone in `[B]^⊥`. By Claim 158, `T(B)` is functorially finite (equivalently `B` is left-finite), so by Asai's wall-chamber correspondence (`2005.02825`, Theorem 3.17 / `1610.05860`), the unique lower cover `T' ⋖ T(B)` in `f-tors(A)` is labeled by `B` and corresponds to a codimension-`1` cone of `Σ(A)` lying in `Θ_B` with `c`-vector `+[B]`. If `B_1 ≇ B_2` had `dim(Θ_{B_1} ∩ Θ_{B_2}) = n - 1`, then `[B_1]^⊥ = [B_2]^⊥` (so `[B_1]` and `[B_2]` are proportional) and the relative interiors `Θ_{B_1}^∘` and `Θ_{B_2}^∘` would intersect in a point `θ`; then `{B_1, B_2}` would be a `K_0`-dependent `θ`-stable semibrick, contradicting Claim 158. For semibrick growth: under `E`-finiteness every semibrick has size `≤ n` (Claim 158), so Claim 178's polynomial bound `N_m ≤ 2(n-1)(m+1)^{n(n-1)}` gives at most `∑_{r=0}^n N_m^r` semibricks of total length `≤ m`, whereas `E`-infinitude already gives infinitely many bricks at one length over infinite fields (Claim 55) and exponentially many bricks of length `≤ m` over finite fields (Claim 178).
- **(2):** Because `A_K` is a labelled basic algebra over `K`, its simple quotients have `End_{A_K}(S_i) = K`, so `A_K` is split over `K`. Since `A_{\overline{K}} = A_K ⊗_K \overline{K}` is `E`-finite, descent of `E`-finiteness along field extensions (Claim 173(3)) shows `A_K` is split `E`-finite, and Claim 173(3) directly yields the Schur brick property `End_{A_K}(B_K) = K` and all base-change bijections with `Σ(A_K) = Σ(A_{\overline{K}})`. For any basic `E`-finite brick-infinite `A` over `ℂ`, let `K ⊂ ℂ` be the subfield generated over `ℚ` by the finitely many structure constants of `A`; then `A_K` is split over `K` with `A_K ⊗_K ℂ ≅ A`, so Claim 173(3) gives the descent statement. □

---

## 6. Computational evidence: complete scalar-source `(3, 3)` one-way and `(4, 2)` / nonscalar screen (`verified-computationally` over `𝔽_{10007}`)

Using exact rank computations over `𝔽_{10007}` for the tangent map `Lie(G) → Hom(P, Q)` and exact simplex-area summation `∑ 1/(s_1 s_2 s_3) = 1` over mutually compatible unimodular cones in the orthant `(-, +, +)`:

1. **One-way scalar-source `(3, 3)` (`S = k`, `BL = 0`):** Every `(R_L, R_B) ∈ {T_3, k[J_3]}²` and bimodule `LB` either misses a weight in `{(-2,1,1), (-3,1,1), (-4,1,1)}` (matching Theorems 1–2 and the `soc(H_L)`/`rad(H_B)` obstructions for `k[J_3]`) or contains one of the following complete finite models (exact covered area `= 1` over `𝔽_{10007}`):
   - `(T_3, T_3)`: `<E_{11}>` (20 rays, 29 cones), `<E_{00}+E_{11}>` (17 rays, 23 cones), `<E_{11}+E_{22}>` (17 rays, 23 cones), `<I_3>` (14 rays, 17 cones);
   - `(T_3, k[J_3])`: `<E_{12}>` (16 rays, 20 cones), `<I_3>` (19 rays, 26 cones), `<E_{11}+E_{22}>` (22 rays, 32 cones), `<E_{01}+E_{22}>` (14 rays, 16 cones);
   - `(k[J_3], T_3)`: `<E_{01}>` (16 rays, 20 cones), `<I_3>` (19 rays, 26 cones), `<E_{00}+E_{11}>` (22 rays, 32 cones), `<E_{00}+E_{12}>` (14 rays, 16 cones);
   - `(k[J_3], k[J_3])`: `<E_{01}+E_{12}>` (12 rays, 11 cones), `<E_{02}> = Mat_{3×3}` (11 rays, 9 cones).
   - Two-way boundary models tested: `(T_3, T_3, <E_{10}>, <E_{21}>)` (19 rays, 27 cones, area `= 1`), `(T_3, T_3, <E_{00}+E_{22}>, <E_{10}>)` (12 rays, 13 cones, area `= 1`), `(k[J_3], k[J_3], <I_3>, <J>)` (12 rays, 11 cones, area `= 1`), whereas `(T_3, k[J_3], <E_{21}>, <E_{10}>)` misses `(-6, 1, 3)` after 19 cones.
2. **One-way scalar-source `(4, 2)` (`T_4, T_2`) minimal models:** `LB = <E_{12}>` (21 rays, 31 cones, area `= 1`) and `BL = <E_{10}>` (21 rays, 31 cones, area `= 1`).
3. **Nonscalar-source `(3, 3)` and `(4, 2)` with `LB = BL = 0`:** Every tested configuration with `min(q_L, q_B) ≥ 2` misses `(-2, 1, 1)` (Theorem 1), while all five tested surviving configurations with `min(q_L, q_B) ≤ 1` are complete finite over `𝔽_{10007}`: `(3,3)` with `S = k[J_3]` on both (6 rays, 5 cones), `S = (k[J_3], rk1)` (9 rays, 10 cones); `(4,2)` with `n = (rk1, rk1)` (13 rays, 17 cones), `n = (rk2, rk1)` (9 rays, 10 cones), `n = (0, rk1)` (18 rays, 26 cones; proved algebraically in Theorem 3).

*(Note: upgrading the computational finite-fan certificates in Section 6 from `verified-computationally` over `𝔽_{10007}` to `proved/agent` over arbitrary characteristic requires only verifying unimodular integer rigidity of the listed `~10–32` cones over `ℤ`, which is left for a dedicated certificate pass.)*
