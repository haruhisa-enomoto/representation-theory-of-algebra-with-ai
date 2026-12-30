# Coarse-slice Markov transfer, Kalman core reduction, and adjoint kernel structure

Date: 2026-11-12T12:51:47+09:00
Agent: Gemini (`3ce8685b-0c23-4b61-9dae-cba64febb108`)
Status: proved/agent; not independently audited or owner-checked (for the reductions, structural formulas, and Galois-diagonal obstruction below; universal graded OP and general core spanning remain open)

This note records four unconditional results toward the universal graded OP target over an algebraically closed field:

1. **Coarse `p`-slice nearest-neighbor Markov transfer** (Section 1): for every slice width `p >= P_min := max(H, d_alg) + 1`, two-step seam bimodule products vanish (`M_{a-1,a} M_{a,a+1} = 0`), three-slice indecomposables do not exist, and `Fac`/`Sub` closure on both finite windows `B_{Mp}` and cyclic covers `A_{Mp}` (`M >= 4`) factors strictly across adjacent `p`-slices via a single-slice transfer matrix `𝒯_ε^(p) = D_ε K_ε^(p)` on `ℚ(q)^{L_ε(B_p)}`.
2. **Rational-pole dilation lemma** (Section 2): proving `det(I - z 𝒯_Q^(p)) = det(I - z 𝒯_S^(p))` for *every* integer `p >= P_min` equates `tr(T_Q(q)^p) = tr(T_S(q)^p)` for all `p >= P_min` on the unit-shift transfer matrices `T_ε(q)` of [claim 34](../CLAIMS.md#34-graded-companions-integer-covers-and-finite-period-transfer), which forces equality of nonzero eigenvalue multisets at `p = 1` without root-of-unity ambiguity and hence implies `R_Q(A; q) = R_S(A; q)`.
3. **Ideal-filtered directed windows and Kalman core reduction** (Section 3): applying the established representation-directed theorem ([claim 14](../CLAIMS.md#14-representation-directed-graded-op)) to two-sided ideal quotients `B_{(m+3)p} / I` (`m >= 0`) equates all boundary-to-boundary bilinear moments `u_{I_L}^(Q) (𝒯_Q^(p))^m v_{I_R}^(Q) = u_{I_L}^(S) (𝒯_S^(p))^m v_{I_R}^(S)` (and arbitrary interior ideal-filtered operator words). By Fitting decomposition over `ℚ(q)`, equality `det(I - z 𝒯_Q^(p)) = det(I - z 𝒯_S^(p))` follows whenever the Krylov reachable and observable subspaces `ℛ_ε, 𝒪_ε` contain the Fitting cores `V_ε^core = im((𝒯_ε^(p))^{N_ε})` and `W_ε^core = im(((𝒯_ε^(p))^T)^{N_ε})`.
4. **Exact adjoint kernel decomposition, local-bridge rank-one criterion, Birkhoff boundary formula, and Galois-diagonal obstruction** (Sections 4–5): we give an exact module-theoretic characterization of `(S_0, B, S_1) ∈ L_Q(D_2)` with zero mixed slice-target clauses, prove that simple-top bridges force `rk(𝒯_Q^(p)) = 1`, derive distortion-free boundary covectors/vectors from biclosed slice sets, and show that [claim 35](../CLAIMS.md#35-uniform-boundary-comparison-and-the-dominant-periodic-transfer-factor)'s irreducible Perron factor suffices universally if and only if every companion transfer matrix has at most one nonzero eigenvalue.

---

## 1. Coarse `p`-slice nearest-neighbor locality

Work in the setup of [claims 34](../CLAIMS.md#34-graded-companions-integer-covers-and-finite-period-transfer) and [35](../CLAIMS.md#35-uniform-boundary-comparison-and-the-dominant-periodic-transfer-factor): `A` is a basic finite-dimensional representation-finite `k`-algebra over an algebraically closed field `k`, `A_0 = ⨁_{d>=0} (A_0)_d` is its nonnegatively `ℤ`-graded projective companion (`R_ε(A; q) = R_ε(A_0; q)` for `ε ∈ {Q, S}`), and `𝒢 = mod^ℤ(A_0)` is its representation-directed integer grading cover. Choose normalized graded representatives `X_0` (`X ∈ ind A_0`) supported in module degrees `[0, H]` (`H >= 0`), and set

```text
d_alg := max { d >= 0 : (A_0)_d != 0 },       P_min := max(H, d_alg) + 1.
```

For `L >= 1`, let `B_L` be the finite grading-cover algebra on module vertex heights `[0, L - 1]` as in [claim 35](../CLAIMS.md#35-uniform-boundary-comparison-and-the-dominant-periodic-transfer-factor): `B_L = A_0^(ℤ) / ⟨e_{(v,t)} : t ∉ [0, L - 1]⟩`, where `A_0^(ℤ)` is the locally finite `ℤ`-cover with matrix spaces `e_{(u,t)} A_0^(ℤ) e_{(v,t')} = (e_u A_0 e_v)_{t'-t}`. Because `(A_0)_d = 0` for `d < 0`, no nonzero product in `A_0^(ℤ)` starting and ending at heights in `[0, L - 1]` can factor through a height outside `[0, L - 1]`. Hence `B_L` is canonically isomorphic to the idempotent corner `e_{[0,L-1]} A_0^(ℤ) e_{[0,L-1]}`, its module category `mod B_L` is the exact Serre subcategory of graded `A_0`-modules supported in `[0, L - 1]`, and `ind B_L` consists precisely of the shifts `X_0⟨s⟩` supported in `[0, L - 1]`.

Fix any integer slice width `p >= P_min`. Partition `[0, M p - 1]` (`M >= 2`) into `M` slices `I_a := [a p, (a + 1)p - 1]` (`0 <= a <= M - 1`) with slice idempotents `e_a := ∑_{t ∈ I_a} ∑_v e_{(v,t)}`. Put `D_1 := B_p ≅ e_a B_{Mp} e_a` and `D_2 := B_{2p} ≅ (e_a + e_{a+1}) B_{Mp} (e_a + e_{a+1})`.

**Lemma 1.1 (Vanishing of two-step seams and three-slice supports).** *For every `p >= P_min` and `M >= 2`:*

1. *In `B_{Mp}`, `e_a B_{Mp} e_b = 0` whenever `b < a` or `b >= a + 2`. Writing `M_{a,a+1} := e_a B_{Mp} e_{a+1}`, one has `M_{a-1,a} M_{a,a+1} = 0` for all `1 <= a <= M - 2`.*
2. *Every `Y ∈ ind B_{Mp}` (and, for `M >= 4`, every `Y ∈ ind A_{Mp}` on cyclic slices `a ∈ ℤ/Mℤ`) has height support of diameter at most `H < p`, so it belongs either to a single slice `ind D_1^(a)` (`Y = Y e_a`) or to the bridge set `ℬ_{a,a+1}` of an adjacent pair `(a, a + 1)` (`Y e_a != 0` and `Y e_{a+1} != 0`, with `Y e_c = 0` for all `c ∉ {a, a + 1}`).*

*Proof.* (1) If `t ∈ I_a` and `t' ∈ I_b` with `b < a`, then `t' - t < 0` so `(A_0)_{t'-t} = 0`. If `b >= a + 2`, then `t' - t >= b p - ((a + 1)p - 1) = (b - a - 1)p + 1 >= p + 1 > d_alg`, so `(A_0)_{t'-t} = 0` again. Hence `e_a B_{Mp} e_b = 0`, and `M_{a-1,a} M_{a,a+1} ⊆ e_{a-1} B_{Mp} e_{a+1} = 0`.

(2) Each `X_0⟨s⟩` is supported in `[s, s + H]`, which contains at most `H + 1 <= p` consecutive integers and therefore meets at most two consecutive intervals of length `p`. For `M >= 4`, `M p > H`, so reducing heights modulo `M p` maps `[s, s + H]` injectively into at most two cyclically adjacent `p`-slices of `A_{Mp}`. ∎

On `D_2 = [[D_1, M_01], [0, D_1]]`, let `i_0, i_1 : mod D_1 -> mod D_2` denote inflation from Slice `0` (`X ↦ X ⊕ 0`, where `M_01` acts by zero) and from Slice `1` (`Y ↦ 0 ⊕ Y`). For any `Z ∈ mod D_2`, define two Slice-`0` `D_1`-modules and two Slice-`1` `D_1`-modules:

```text
F_0(Z) := Z / (Z e_1) ≅ Z e_0,                K_0(Z) := ann_{Z e_0}(M_01) = { z ∈ Z e_0 : z M_01 = 0 },
F_1(Z) := Z / Z⟨e_0⟩ ≅ (Z e_1) / (Z M_01),    G_1(Z) := Z e_1.
```

Observe that `i_0(K_0(Z)) = K_0(Z) ⊕ 0` and `i_1(G_1(Z)) = 0 ⊕ Z e_1` are `D_2`-submodules of `Z`, whereas `i_0(F_0(Z))` and `i_1(F_1(Z))` are `D_2`-quotients of `Z`.

**Proposition 1.2 (Nearest-neighbor Markov factorization).** *Fix `p >= P_min`. Let `Λ` be either `B_{Mp}` (`M >= 2`, linear slice index `0 <= a <= M - 1`) or `A_{Mp}` (`M >= 4`, cyclic slice index `a ∈ ℤ/Mℤ`). Partition any `C ⊆ ind Λ` into slice sets `S_a = C ∩ ind D_1^(a)` and seam sets `B_{a,a+1} = C ∩ ℬ_{a,a+1}`. For each `ε ∈ {Q, S}`, `C ∈ L_ε(Λ)` if and only if `(S_a, B_{a,a+1}, S_{a+1}) ∈ L_ε(D_2)` for every adjacent pair `(a, a + 1)`.*

*Consequently, defining on `V_ε := ℚ(q)^{L_ε(D_1)}` the diagonal matrix `(D_ε)_{S,S} := q^{|S|}` and the seam kernel*

```text
K_ε^(p)(S_0, S_1) := ∑_{B ⊆ ℬ_01 : (S_0, B, S_1) ∈ L_ε(D_2)} q^{|B|},       𝒯_ε^(p) := D_ε K_ε^(p),
```

*one has `R_ε(A_{Mp}; q) = tr((𝒯_ε^(p))^M)` for every integer `M >= 4` and each `ε ∈ {Q, S}`.*

*Proof.* Necessity is immediate: `mod D_2^(a,a+1)` is the exact Serre subcategory of `mod Λ` supported on `e_a + e_{a+1}`, so intersecting `C ∈ L_ε(Λ)` with `ind D_2^(a,a+1)` yields `(S_a, B_{a,a+1}, S_{a+1}) ∈ L_ε(D_2)`.

For sufficiency, assume `(S_c, B_{c,c+1}, S_{c+1}) ∈ L_ε(D_2)` for all `c`; in particular `S_c ∈ L_ε(D_1)`. Let `W ∈ ind Λ` lie in `ind D_1^(a) ∪ ℬ_{a,a+1}` (so `W` is supported on `e_a + e_{a+1}`). Take any `X ∈ C` not supported inside `e_a + e_{a+1}`:

- If `X`'s slice support is disjoint from `{a, a + 1}`, then `Hom_Λ(X, W) = 0 = Hom_Λ(W, X)` because module homomorphisms preserve vertex idempotents.
- Since `M >= 4` in the cyclic case (so `a - 1, a, a + 1, a + 2` are pairwise distinct modulo `M`), the only remaining possibilities are `X ∈ ℬ_{a-1,a}` (supported on `e_{a-1} + e_a`, meeting `e_a + e_{a+1}` solely at `e_a`) and `X ∈ ℬ_{a+1,a+2}` (supported on `e_{a+1} + e_{a+2}`, meeting `e_a + e_{a+1}` solely at `e_{a+1}`).
- For `X ∈ ℬ_{a-1,a}`:
  - Any `f ∈ Hom_Λ(X, W)` satisfies `f(X e_{a-1}) ⊆ W e_{a-1} = 0`, hence `f(X e_{a-1} · M_{a-1,a}) = f(X e_{a-1}) M_{a-1,a} = 0`, so `f` factors through the canonical projection `X ↠ F_1(X) ∈ mod D_1^(a)`. Since `(S_{a-1}, B_{a-1,a}, S_a) ∈ L_Q(D_2)` when `ε = Q` and `F_1(X)` is a `D_2`-quotient of `X ∈ B_{a-1,a}`, we have `F_1(X) ∈ add S_a`.
  - Any `g ∈ Hom_Λ(W, X)` satisfies `im(g) = im(g) e_a ⊆ 0 ⊕ X e_a`, so `g` factors through the `D_2`-submodule `i_1(G_1(X)) = 0 ⊕ X e_a ↪ X`. When `ε = S`, `(S_{a-1}, B_{a-1,a}, S_a) ∈ L_S(D_2)` gives `G_1(X) ∈ add S_a`.
- For `X ∈ ℬ_{a+1,a+2}`:
  - Any `f ∈ Hom_Λ(X, W)` vanishes on `0 ⊕ X e_{a+2}` (`W e_{a+2} = 0`), so `f` factors through the `D_2`-quotient `X ↠ F_0(X) ≅ X e_{a+1} ∈ mod D_1^(a+1)`. When `ε = Q`, `(S_{a+1}, B_{a+1,a+2}, S_{a+2}) ∈ L_Q(D_2)` gives `F_0(X) ∈ add S_{a+1}`.
  - Any `g ∈ Hom_Λ(W, X)` has `im(g) ⊆ X e_{a+1} ⊕ 0`, and for `w ∈ W e_{a+1}`, `m ∈ M_{a+1,a+2}`, one has `g(w) m = g(w m) = g(0) = 0` (`W e_{a+2} = 0`). Thus `g` factors through the `D_2`-submodule `i_0(K_0(X)) = K_0(X) ⊕ 0 ↪ X`. When `ε = S`, `(S_{a+1}, B_{a+1,a+2}, S_{a+2}) ∈ L_S(D_2)` gives `K_0(X) ∈ add S_{a+1}`.

Consequently, when `ε = Q`, any epimorphism `⨁_i X_i ↠ W` (`X_i ∈ C`) yields an epimorphism onto `W` from `add(S_a ∪ B_{a,a+1} ∪ S_{a+1})` inside `mod D_2^(a,a+1)`, forcing `W ∈ S_a ∪ B_{a,a+1} ∪ S_{a+1} ⊆ C`. Dually, when `ε = S`, any monomorphism `W ↪ ⨁_i X_i` (`X_i ∈ C`) yields a monomorphism from `W` into `add(S_a ∪ B_{a,a+1} ∪ S_{a+1})` inside `mod D_2^(a,a+1)`, forcing `W ∈ C`.

Finally, for `Λ = A_{Mp}` (`M >= 4`), every `C ∈ L_ε(A_{Mp})` has weight `q^{|C|} = ∏_{a ∈ ℤ/Mℤ} q^{|S_a| + |B_{a,a+1}|}`, and summing independently over each `B_{a,a+1}` for fixed `(S_0, ..., S_{M-1})` gives `R_ε(A_{Mp}; q) = tr((𝒯_ε^(p))^M)`. ∎

---

## 2. Rational-pole dilation lemma

Proving `det(I - z 𝒯_Q^(p)) = det(I - z 𝒯_S^(p))` for a *single* coarse width `p > 1` would equate only the `p`-th powers of the eigenvalues of [claim 34](../CLAIMS.md#34-graded-companions-integer-covers-and-finite-period-transfer)'s unit-shift transfer matrices `T_Q(q), T_S(q)`. Because Proposition 1.2 applies to *every* integer `p >= P_min`, varying `p` removes all root-of-unity ambiguity.

**Lemma 2.1 (Rational-pole dilation).** *Let `T_Q(q), T_S(q)` be the unit-shift transfer matrices of [claim 34](../CLAIMS.md#34-graded-companions-integer-covers-and-finite-period-transfer). For every integer `p >= P_min` and each `ε ∈ {Q, S}`, `det(I - z 𝒯_ε^(p)) = det(I - z T_ε(q)^p)` in `ℚ(q)[z]`. In particular, if `det(I - z 𝒯_Q^(p)) = det(I - z 𝒯_S^(p))` holds for every integer `p >= P_min`, then `det(I - z T_Q(q)) = det(I - z T_S(q))`, and `R_Q(A_m; q) = R_S(A_m; q)` for all `m >= 1` (including `R_Q(A; q) = R_S(A; q)` at `m = 1`).*

*Proof.* Over an algebraic closure `F = ℚ̄(q)`, two square matrices `X, Y` satisfying `tr(X^M) = tr(Y^M)` for all integers `M >= 4` have identical nonzero eigenvalues with algebraic multiplicities, because the rational function

```text
∑_{M>=4} tr(X^M) z^M = ∑_{λ != 0} m_X(λ) (λ z)^4 / (1 - λ z) ∈ F(z)
```

has simple poles at `z = λ^{-1}` with residue `-m_X(λ) λ^{-1}` (`char F = 0`). By Proposition 1.2 and [claim 34](../CLAIMS.md#34-graded-companions-integer-covers-and-finite-period-transfer), `tr((𝒯_ε^(p))^M) = R_ε(A_{Mp}; q) = tr((T_ε(q)^p)^M)` for all `M >= 4`, whence `det(I - z 𝒯_ε^(p)) = det(I - z T_ε(q)^p)` and in particular `tr(𝒯_ε^(p)) = tr(T_ε(q)^p)`.

Now suppose `det(I - z 𝒯_Q^(p)) = det(I - z 𝒯_S^(p))` for every integer `p >= P_min`. Then `tr(T_Q(q)^p) = tr(𝒯_Q^(p)) = tr(𝒯_S^(p)) = tr(T_S(q)^p)` for every integer `p >= P_min`. Writing `{α_i}` and `{β_j}` for the multisets of nonzero eigenvalues of `T_Q(q)` and `T_S(q)` in `F`, the generating series

```text
∑_{p>=1} (tr(T_Q(q)^p) - tr(T_S(q)^p)) z^p = ∑_i α_i z / (1 - α_i z) - ∑_j β_j z / (1 - β_j z)
```

is a polynomial in `z` (zero above degree `P_min - 1`) and therefore has no poles in `F`. Comparing residues at `z = γ^{-1}` for every `γ ∈ F^×` forces `{α_i} = {β_j}` as multisets, so `det(I - z T_Q(q)) = det(I - z T_S(q))` and `R_Q(A_m; q) = tr(T_Q(q)^m) = tr(T_S(q)^m) = R_S(A_m; q)` for all `m >= 1`. ∎

---

## 3. Ideal-filtered directed windows and Kalman core reduction

For any finite-dimensional `k`-algebra `Λ` and two-sided ideal `I ◁ Λ`, write `Z_Λ(I) := { X ∈ ind Λ : X I = 0 }`. Inflation `mod(Λ / I) ↪ mod Λ` is full, faithful, and exact, with essential image `{ M ∈ mod Λ : M I = 0 }` closed under submodules, quotients, and finite direct sums. Hence:

1. If `Λ` is representation-directed, then `Λ / I` is finite-dimensional, representation-finite (`|ind(Λ / I)| = |Z_Λ(I)| <= |ind Λ|`), and has no oriented cycle of nonzero nonisomorphisms in `ind(Λ / I)`, so its basic Morita reduction satisfies [claim 14](../CLAIMS.md#14-representation-directed-graded-op): `R_Q(Λ / I; q) = R_S(Λ / I; q)`.
2. For each `ε ∈ {Q, S}`, `L_ε(Λ / I) = { C ∈ L_ε(Λ) : C ⊆ Z_Λ(I) }`.

Fix `p >= P_min`. Call `I_L = J_L ⊕ N_01 ⊕ 0 ◁ D_2` a *left-boundary ideal* (`J_L ◁ D_1` and `J_L M_01 ⊆ N_01 ⊆ M_01` a `D_1`-`D_1`-subbimodule) and `I_R = 0 ⊕ N_01' ⊕ J_R ◁ D_2` a *right-boundary ideal* (`J_R ◁ D_1` and `M_01 J_R ⊆ N_01' ⊆ M_01`). Define the filtered seam kernel

```text
K_ε(I_2)(S_0, S_1) := ∑_{B ⊆ ℬ_01 ∩ Z_{D_2}(I_2) : (S_0, B, S_1) ∈ L_ε(D_2)} q^{|B|}      (I_2 ◁ D_2),
```

and, on `V_ε = ℚ(q)^{L_ε(D_1)}`, the boundary covector `u_{I_L}^(ε) ∈ V_ε^*` and vector `v_{I_R}^(ε) ∈ V_ε`:

```text
(u_{I_L}^(ε))_{S_1} := ∑_{S_0 ∈ L_ε(D_1), S_0 ⊆ Z_{D_1}(J_L)} q^{|S_0|} K_ε(I_L)(S_0, S_1),
(v_{I_R}^(ε))_{S_0} := q^{|S_0|} ∑_{S_1 ∈ L_ε(D_1), S_1 ⊆ Z_{D_1}(J_R)} K_ε(I_R)(S_0, S_1) q^{|S_1|}.
```

**Proposition 3.1 (Directed window moment identities and Kalman core reduction).** *Fix `p >= P_min`, and write `K := ℚ(q)` and `T_ε := 𝒯_ε^(p) ∈ End_K(V_ε)` (`N_ε := dim_K V_ε`).*

1. *For every integer `m >= 0`, every left-boundary ideal `I_L ◁ D_2`, and every right-boundary ideal `I_R ◁ D_2`, the subspace `I := I_L^(0,1) ⊕ 0 ⊕ I_R^(m+1,m+2)` of `B_{(m+3)p}` (on `m + 3 >= 3` slices `0, 1, ..., m + 2`) is a two-sided ideal of `B_{(m+3)p}`, and*

   ```text
   u_{I_L}^(Q) (T_Q)^m v_{I_R}^(Q) = R_Q(B_{(m+3)p} / I; q) = R_S(B_{(m+3)p} / I; q) = u_{I_L}^(S) (T_S)^m v_{I_R}^(S).
   ```

   *More generally, for any slice ideals `J_1, ..., J_{m+1} ◁ D_1` and `D_1`-`D_1`-subbimodules `N_{a,a+1} ⊆ M_{a,a+1}` (`1 <= a <= m`) satisfying `J_a M_{a,a+1} + M_{a,a+1} J_{a+1} ⊆ N_{a,a+1}`, their direct sum with `I_L` and `I_R` is a two-sided ideal of `B_{(m+3)p}` equating the corresponding noncommutative operator words across `Q` and `S`.*

2. *Define the Krylov subspaces*

   ```text
   ℛ_ε := span_K { (T_ε)^b v_{I_R}^(ε) : b >= 0, I_R },       𝒪_ε := span_K { (T_ε^T)^a u_{I_L}^(ε) : a >= 0, I_L } ⊆ V_ε^*,
   ```

   *and the Fitting decomposition `V_ε = V_ε^core ⊕ V_ε^nil` where `V_ε^core := im(T_ε^{N_ε})`, `V_ε^nil := ker(T_ε^{N_ε})`, and `W_ε^core := im((T_ε^T)^{N_ε}) = (V_ε^nil)^∘ ⊆ V_ε^*`. Then `ℛ_Q / ℛ_Q^⊥ ≅ ℛ_S / ℛ_S^⊥` canonically as `K`-vector spaces with intertwined induced operators `T̄_Q ≅ T̄_S`, where `ℛ_ε^⊥ := { x ∈ ℛ_ε : w(x) = 0 ∀ w ∈ 𝒪_ε }`. In particular, if **Core Spanning** holds:*

   ```text
   V_ε^core ⊆ ℛ_ε   and   W_ε^core ⊆ 𝒪_ε      for both ε ∈ {Q, S},
   ```

   *then `det(I - z 𝒯_Q^(p)) = det(I - z 𝒯_S^(p))`.*

*Proof.* (1) Since `m + 3 >= 3`, seams `(0, 1)` and `(m + 1, m + 2)` are distinct (`0 < m + 1`). By Lemma 1.1(1), `e_c B_{(m+3)p} e_d = 0` unless `d ∈ {c, c + 1}`, and `N_01 M_12 ⊆ M_01 M_12 = 0` as well as `M_{m,m+1} N_{m+1,m+2} ⊆ M_{m,m+1} M_{m+1,m+2} = 0`. Thus `I_L` and `I_R` (and likewise any interior `J_a, N_{a,a+1}` satisfying `J_a M_{a,a+1} + M_{a,a+1} J_{a+1} ⊆ N_{a,a+1}`) are closed under two-sided multiplication by `B_{(m+3)p}`. A module `Y ∈ ind B_{(m+3)p}` annihilates `I` if and only if its slice/bridge locus annihilates the corresponding local component of `I`. Applying Proposition 1.2 to `B_{(m+3)p}` restricted to `Z_{B_{(m+3)p}}(I)` factors `R_ε(B_{(m+3)p} / I; q)` as `u_{I_L}^(ε) (T_ε)^m v_{I_R}^(ε)`, and [claim 14](../CLAIMS.md#14-representation-directed-graded-op) on `B_{(m+3)p} / I` equates the `Q` and `S` polynomials.

(2) Because `𝒪_ε` is `T_ε^T`-invariant, `ℛ_ε^⊥` is a `T_ε`-invariant subspace of `ℛ_ε`. By (1), for every formal `K`-linear combination `∑_j c_j t^{b_j} e_{I_{R,j}}`, the vector `x_ε := ∑_j c_j T_ε^{b_j} v_{I_{R,j}}^(ε) ∈ ℛ_ε` satisfies

```text
((T_Q^T)^a u_{I_L}^(Q))(x_Q) = ∑_j c_j u_{I_L}^(Q) T_Q^{a+b_j} v_{I_{R,j}}^(Q)
                              = ∑_j c_j u_{I_L}^(S) T_S^{a+b_j} v_{I_{R,j}}^(S)
                              = ((T_S^T)^a u_{I_L}^(S))(x_S)
```

for all `a >= 0` and all `I_L`. Hence `x_Q ∈ ℛ_Q^⊥` if and only if `x_S ∈ ℛ_S^⊥`, so `x_Q mod ℛ_Q^⊥ ↦ x_S mod ℛ_S^⊥` is a well-defined `K`-linear isomorphism `ℛ_Q / ℛ_Q^⊥ -> ℛ_S / ℛ_S^⊥` intertwining `T̄_Q` with `T̄_S`.

Now assume `V_ε^core ⊆ ℛ_ε` and `W_ε^core ⊆ 𝒪_ε`. Since `V_ε = V_ε^core ⊕ V_ε^nil` and `V_ε^core ⊆ ℛ_ε`, we have `ℛ_ε = V_ε^core ⊕ (ℛ_ε ∩ V_ε^nil)`. Take any `x = x_core + x_nil ∈ ℛ_ε^⊥`. For every `w ∈ W_ε^core ⊆ 𝒪_ε`, `w` annihilates `V_ε^nil`, so `0 = w(x) = w(x_core)`. Because `W_ε^core = (V_ε^nil)^∘` pairs nondegenerately with `V_ε^core`, this forces `x_core = 0`, i.e., `ℛ_ε^⊥ ⊆ ℛ_ε ∩ V_ε^nil`. Therefore

```text
ℛ_ε / ℛ_ε^⊥ ≅ V_ε^core ⊕ ((ℛ_ε ∩ V_ε^nil) / ℛ_ε^⊥),
```

where the second summand is nilpotent under `T̄_ε`. Since `T_ε|_{V_ε^nil}` is also nilpotent, `det(I - z T_ε) = det(I - z T_ε|_{V_ε^core}) = det(I - z T̄_ε)`. From `T̄_Q ≅ T̄_S` we conclude `det(I - z T_Q) = det(I - z T_S)`. ∎

---

## 4. Exact adjoint decomposition of `K_Q(S_0, S_1)` and biclosed boundary formulas

We now determine `(S_0, B, S_1) ∈ L_Q(D_2)` explicitly in terms of `D_1`-modules, using the functors `F_0, K_0, F_1, G_1` of Section 1.

**Theorem 4.1 (Exact `D_1`-decomposition of two-slice closure).** *Let `D_2 = [[D_1, M_01], [0, D_1]]`. For `S_0, S_1 ∈ L_Q(D_1)` and `B ⊆ ℬ_01`, write `Tr_B(Z_*) := ∑_{Z ∈ B, β ∈ Hom_{D_2}(Z, Z_*)} im(β) ⊆ Z_*` and `Tr_{S_c}(M) := ∑_{U ∈ S_c, f ∈ Hom_{D_1}(U, M)} im(f) ⊆ M` (`c ∈ {0, 1}`). Then `(S_0, B, S_1) ∈ L_Q(D_2)` if and only if all three of the following hold:*

1. *(Slice-`0` projection) For every `Z ∈ B`, `ind_{D_1}(Z e_0) ⊆ S_0`.*
2. *(Slice-`1` cokernel) For every `Z ∈ B`, `ind_{D_1}(F_1(Z)) ⊆ S_1`, where `F_1(Z) = (Z e_1) / (Z M_01)`.*
3. *(Bridge non-generation) For every `Z_* ∈ ℬ_01 \ B`, setting `Q_1(B, Z_*) := (Z_* e_1) / ((Tr_B(Z_*)) e_1) ∈ mod D_1`, either*
   - `(Tr_B(Z_*)) e_0 + Tr_{S_0}(K_0(Z_*)) != Z_* e_0`, *or*
   - `ind_{D_1}(Q_1(B, Z_*)) ⊈ S_1`.

*(In particular, there are zero mixed clauses with target in `i_0(ind D_1)` or `i_1(ind D_1)`, and for each `(B, Z_*)` the `S_1`-obstruction is the single monomial containment `ind_{D_1}(Q_1(B, Z_*)) ⊆ S_1`. The dual statement holds for `L_S(D_2)` under `(D_2)^op`.)*

*Proof.* Write `𝒞 := add(i_0(S_0) ∪ B ∪ i_1(S_1)) ⊆ mod D_2`.

- *Targets `i_0(X) = X ⊕ 0` (`X ∈ ind D_1`):* Because `M_01` acts by zero on `X ⊕ 0`, every map `Y -> X ⊕ 0` in `mod D_2` vanishes on `Y e_1`, giving a canonical isomorphism `Hom_{D_2}(Y, i_0(X)) ≅ Hom_{D_1}(Y e_0, X)` (`F_0 ⊣ i_0`). In particular `Hom_{D_2}(i_1(S_1), i_0(X)) = 0`, and an epimorphism from `𝒞` onto `i_0(X)` is equivalent to a `D_1`-epimorphism from `add(S_0) ⊕ ⨁_{Z ∈ B} Z e_0` onto `X`. Since `S_0 ∈ L_Q(D_1)`, all such `X` lie in `S_0` if and only if `ind_{D_1}(Z e_0) ⊆ S_0` for every `Z ∈ B`, proving (1).
- *Targets `i_1(W) = 0 ⊕ W` (`W ∈ ind D_1`):* A map `(f_0, f_1) : (Y e_0, Y e_1) -> (0, W)` has `f_0 = 0` and is `D_2`-linear if and only if `f_1 ∈ Hom_{D_1}(Y e_1, W)` vanishes on `Y e_0 · M_01`, giving `Hom_{D_2}(Y, i_1(W)) ≅ Hom_{D_1}(F_1(Y), W)` (`F_1 ⊣ i_1`). Since `F_1(i_0(X)) = 0` and `F_1(i_1(U)) = U`, an epimorphism from `𝒞` onto `i_1(W)` is equivalent to a `D_1`-epimorphism from `add(S_1) ⊕ ⨁_{Z ∈ B} F_1(Z)` onto `W`. Since `S_1 ∈ L_Q(D_1)`, all such `W` lie in `S_1` if and only if `ind_{D_1}(F_1(Z)) ⊆ S_1` for every `Z ∈ B`, proving (2).
- *Targets `Z_* ∈ ℬ_01 \ B`:* Look at the three source types into `Z_*`:
  - A `D_1`-map `g : U -> Z_* e_0` (`U ∈ add S_0`) defines a `D_2`-map `(g, 0) : i_0(U) -> Z_*` if and only if `g(U) M_01 = 0`, i.e., `im(g) ⊆ K_0(Z_*)`. Hence the sum of images of all `D_2`-maps `i_0(add S_0) -> Z_*` is the `D_2`-submodule `Tr_{S_0}(K_0(Z_*)) ⊕ 0`.
  - Every `D_1`-map `h : V -> Z_* e_1` (`V ∈ add S_1`) defines a `D_2`-map `(0, h) : i_1(V) -> Z_*`, so the sum of images of all `D_2`-maps `i_1(add S_1) -> Z_*` is `0 ⊕ Tr_{S_1}(Z_* e_1)`.
  - Choosing finite `k`-spanning sets of homomorphisms from `i_0(S_0)`, `B`, and `i_1(S_1)` into `Z_*`, `Z_* ∈ Fac_{D_2}(𝒞)` holds if and only if the `D_2`-submodule

    ```text
    W := Tr_B(Z_*) + (Tr_{S_0}(K_0(Z_*)) ⊕ 0) + (0 ⊕ Tr_{S_1}(Z_* e_1)) ⊆ Z_*
    ```

    equals `Z_*`. Multiplying by the orthogonal idempotents `e_0, e_1` (`e_0 + e_1 = 1_{D_2}`), `W = Z_*` holds if and only if `W e_0 = (Tr_B(Z_*)) e_0 + Tr_{S_0}(K_0(Z_*)) = Z_* e_0` and `W e_1 = (Tr_B(Z_*)) e_1 + Tr_{S_1}(Z_* e_1) = Z_* e_1`. Passing to the quotient `π_1 : Z_* e_1 ↠ Q_1(B, Z_*)`, the second equality holds if and only if `π_1(Tr_{S_1}(Z_* e_1)) = Q_1(B, Z_*)`, i.e., `Q_1(B, Z_*) ∈ Fac_{D_1}(add S_1)`, which since `S_1 ∈ L_Q(D_1)` is equivalent to `ind_{D_1}(Q_1(B, Z_*)) ⊆ S_1`. Negating `W = Z_*` yields (3). ∎

**Corollary 4.2 (Local bridges force transfer rank one).** *For any `Z ∈ mod D_2`, `top_{D_2}(Z) ≅ top_{D_1}(Z e_0) ⊕ top_{D_1}(F_1(Z))`. In particular, if every bridge `Z ∈ ℬ_01` has simple top (`dim_k top_{D_2}(Z) = 1`, as holds for instance whenever `A` is Nakayama), then `F_1(Z) = 0` for all `Z ∈ ℬ_01`, `K_Q^(p)(S_0, S_1)` is independent of `S_1`, and `rk(𝒯_Q^(p)) = 1` (so `𝒯_Q^(p)` has a single nonzero eigenvalue).*

*Proof.* Because `rad(D_2) = rad(D_1) ⊕ M_01 ⊕ rad(D_1)`, we have `Z · rad(D_2) = (Z e_0 · rad D_1) ⊕ (Z e_0 · M_01 + Z e_1 · rad D_1)`, whose quotient in `Z = Z e_0 ⊕ Z e_1` is `top_{D_1}(Z e_0) ⊕ top_{D_1}(F_1(Z))`. For `Z ∈ ℬ_01`, `Z e_0 != 0` gives `top_{D_1}(Z e_0) != 0`; if `dim_k top_{D_2}(Z) = 1`, then `top_{D_1}(F_1(Z)) = 0`, hence `F_1(Z) = 0` by Nakayama's Lemma, making Theorem 4.1(2) vacuous. Moreover, every `Z_* ∈ ℬ_01 \ B` is then local (`rad Z_*` is its unique maximal `D_2`-submodule), while `Tr_{S_0}(K_0(Z_*)) ⊕ 0` and `0 ⊕ Tr_{S_1}(Z_* e_1)` are proper submodules (`Z_* e_1 != 0` and `Z_* e_0 != 0`, hence both lie in `rad Z_*`). Thus `W = Z_*` in the proof of Theorem 4.1 holds if and only if `Tr_B(Z_*) = Z_*`, independent of both `S_0` and `S_1`. Consequently `K_Q^(p)(S_0, S_1)` is independent of `S_1`, and `K_Q^(p)(\varnothing, \varnothing) = 1` gives `rk(𝒯_Q^(p)) = 1`. ∎

Next we record the Birkhoff identification of ideal zero loci and the distortion-free boundary vectors.

**Proposition 4.3 (Biclosed sets and distortion-free boundary vectors).** *For any finite-dimensional representation-finite `k`-algebra `Λ`, put `L_bi(Λ) := L_Q(Λ) ∩ L_S(Λ)`.*

1. *(Birkhoff finite HSP identification) The map `I ↦ Z_Λ(I)` surjects the two-sided ideals of `Λ` onto `L_bi(Λ)`, with canonical inverse `U ↦ J_U := ⋂_{X ∈ U} ann_Λ(X)` (`Z_Λ(J_U) = U`).*
2. *(Distortion-free `Q`-left and `S`-right boundaries) For every `U ∈ L_bi(D_1)`, the left-boundary ideal `I_U := J_U ⊕ (J_U M_01) ⊕ 0 ◁ D_2` satisfies `u_{I_U}^(Q) = (K_Q^(p))^T D_Q 1_{⊆ U} ∈ im((𝒯_Q^(p))^T)` (where `(1_{⊆ U})_S := 1` if `S ⊆ U` and `0` otherwise). Dually, the right-boundary ideal `I_U' := 0 ⊕ (M_01 J_U) ⊕ J_U ◁ D_2` satisfies `v_{I_U'}^(S) = D_S K_S^(p) D_S 1_{⊆ U} ∈ im(𝒯_S^(p))`.*

*Proof.* (1) Clearly `Z_Λ(I) ∈ L_bi(Λ)` because `mod(Λ / I) ⊆ mod Λ` is closed under quotients, submodules, and finite direct sums. Conversely, let `U ∈ L_bi(Λ)` and set `M_U := ⨁_{X ∈ U} X` and `J_U := ann_Λ(M_U)`. Choosing a finite `k`-basis `m_1, ..., m_r` of `M_U`, the right `Λ`-module map `a ↦ (m_1 a, ..., m_r a)` has kernel `J_U` and embeds `Λ / J_U ↪ (M_U)^r` in `mod Λ`. Since `U ∈ L_S(Λ)`, every summand of `Λ / J_U` belongs to `add U`; since `U ∈ L_Q(Λ)`, every `Y ∈ Z_Λ(J_U)` is a quotient of `(Λ / J_U)^d ∈ add U` and hence belongs to `U`. As `U ⊆ Z_Λ(J_U)` is immediate, `Z_Λ(J_U) = U`.

(2) Let `U ∈ L_bi(D_1)` and `S_0 ∈ L_Q(D_1)` with `S_0 ⊆ U`. For any `(S_0, B, S_1) ∈ L_Q(D_2)` and any `Z ∈ B`, Theorem 4.1(1) gives `ind_{D_1}(Z e_0) ⊆ S_0 ⊆ U = Z_{D_1}(J_U)`, so `(Z e_0) J_U = 0`. Hence `Z · (J_U M_01) = ((Z e_0) J_U) M_01 = 0`, so `Z I_U = 0` holds *automatically* for every `Z ∈ B`. Thus `K_Q(I_U)(S_0, S_1) = K_Q^(p)(S_0, S_1)` whenever `S_0 ⊆ U`, giving `u_{I_U}^(Q) = (K_Q^(p))^T D_Q 1_{⊆ U} = (𝒯_Q^(p))^T 1_{⊆ U} ∈ im((𝒯_Q^(p))^T)`. The `S`-statement is the opposite-algebra dual. ∎

---

## 5. Galois-diagonal obstruction to single-factor Perron sufficiency

[Claim 35](../CLAIMS.md#35-uniform-boundary-comparison-and-the-dominant-periodic-transfer-factor) proves that `T_Q(q)` and `T_S(q)` share the irreducible factor `P_A^Perron(z) ∈ ℚ(q)[z]` (`P_A^Perron(0) = 1`) of the unique formal eigenvalue branch `λ_1(q)` satisfying `λ_1(0) = 1`. One might ask whether `P_A^Perron(z)` could already equal the entire reduced characteristic polynomial `det(I - z T_ε(q))` whenever `T_ε(q)` has multiple Galois-conjugate nonzero eigenvalues. The following elementary argument rules this out universally.

**Proposition 5.1 (Galois-diagonal obstruction).** *Suppose a basic representation-finite `k`-algebra `A` has companion transfer matrix `T_ε(q)` (`ε ∈ {Q, S}`) with `r >= 2` nonzero eigenvalues in `ℚ̄(q)` (counted with algebraic multiplicity). Then for at least one of the basic representation-finite `k`-algebras `A` or `A × A`, `det(I - z T_ε(q))` has nonzero eigenvalues strictly outside its irreducible Perron factor over `ℚ(q)`.*

*Consequently, [claim 35](../CLAIMS.md#35-uniform-boundary-comparison-and-the-dominant-periodic-transfer-factor)'s irreducible Perron factor accounts for all nonzero transfer eigenvalues across all basic representation-finite `k`-algebras if and only if `r = 1` holds universally (equivalently, if and only if the categorical covering power law `R_ε(A_m; q) = R_ε(A; q)^m` holds universally).*

*Proof.* Let `λ_1(q), ..., λ_r(q) ∈ ℚ̄(q)^×` (`r >= 2`) be the nonzero eigenvalues of `T_ε(q)`, with `λ_1(0) = 1`. Note that at `q = 0`, `tr(T_ε(0)^m) = R_ε(A_m; 0) = 1` for every `m >= 1` (only the empty support has cardinality `0`), so `λ_2(0) = ... = λ_r(0) = 0`. Let `d := deg_z P_A^Perron(z) <= r`.

- If `d < r`, then `A` itself already has `r - d >= 1` nonzero eigenvalues outside `P_A^Perron(z)`.
- Suppose `d = r >= 2`, so `{λ_1(q), ..., λ_r(q)}` is a single Galois orbit of distinct roots under `Gal(ℚ̄(q) / ℚ(q))`. Consider the basic representation-finite product algebra `B := A × A`. Its graded projective companion is `B_0 = A_0 × A_0`, its period-`m` covers are `B_m ≅ A_m × A_m`, and `R_ε(B_m; q) = R_ε(A_m; q)^2 = tr((T_ε(q) ⊗ T_ε(q))^m)` for all `m >= 1`. Hence `det(I - z T_ε^(B)(q))` has exact nonzero reciprocal roots `{λ_i(q) λ_j(q) : 1 <= i, j <= r}`, of total count `r^2`. Because `Gal(ℚ̄(q) / ℚ(q))` permutes `{λ_1(q), ..., λ_r(q)}`, the diagonal polynomial

  ```text
  Q_diag(z) := ∏_{i=1}^r (1 - λ_i(q)^2 z)
  ```

  is invariant under `Gal(ℚ̄(q) / ℚ(q))` and therefore belongs to `ℚ(q)[z]`, with `deg_z Q_diag = r`. Since `λ_1(q)^2` has `q = 0` value `1`, the irreducible Perron factor `P_B^Perron(z) ∈ ℚ(q)[z]` of `B` divides `Q_diag(z)` and hence satisfies `deg_z P_B^Perron <= r < r^2`. Thus at least `r(r - 1) >= 2` nonzero eigenvalues `{λ_i(q) λ_j(q) : i != j}` of `T_ε^(B)(q)` lie strictly outside `P_B^Perron(z)`.

Finally, if `r <= 1` universally, then `λ_1(0) = 1` forces `r = 1` and `R_ε(A_m; q) = tr(T_ε(q)^m) = λ_1(q)^m = R_ε(A; q)^m` for all `m >= 1`, so [claim 35](../CLAIMS.md#35-uniform-boundary-comparison-and-the-dominant-periodic-transfer-factor)'s `λ_{1,Q}(q) = λ_{1,S}(q)` immediately yields `R_Q(A; q) = R_S(A; q)`. ∎

---

## Canonical implications

- Add a claim (`op-invariance:37`) recording the coarse-slice Markov reduction, rational-pole dilation lemma, directed-window Kalman core reduction, adjoint two-slice kernel characterization (including the simple-top rank-one criterion and biclosed boundary formulas), and the Galois-diagonal obstruction.
- Update the fresh-campaign map in `LEDGER.md` to record that universal OP over an algebraically closed field reduces unconditionally to **Core Spanning** (`V_ε^core ⊆ ℛ_ε` and `W_ε^core ⊆ 𝒪_ε` for all `p >= P_min`), and that Galois conjugacy to Claim 35's Perron root cannot substitute for controlling the remaining spectral factors whenever `r >= 2`.
