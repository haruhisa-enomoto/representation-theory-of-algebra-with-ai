# Arbitrary-field rank-two bisection, purely transcendental rigidity, and bilateral wall-bending obstructions

Date: 2026-11-22T09:01:15+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

## Summary

We establish two general theorems over **arbitrary fields** `k` (finite or
infinite, perfect or imperfect, with no splitting assumption on the algebra `A`):

1. **Purely transcendental base-change rigidity and the arbitrary-field rank-two
   theorem (Section 1):**
   - For **every** finite-dimensional `k`-algebra `A` (possibly non-split) and
     `L = k(t)`, `A` is `E`-finite if and only if `A_L` is `E`-finite, and under
     `E`-finiteness base change `- ⊗_k L` induces bijections
     `2-psilt(A) ≅ 2-psilt(A_L)` and `2-silt(A) ≅ 2-silt(A_L)` with
     `Σ(A) = Σ(A_L)`.
   - The bisection proof of
     [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)
     and
     [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite)
     holds over **every infinite field** without assuming `k = k̄` or splitness.
   - Combining both removes `k = k̄` and splitness from the rank-two theorem,
     planar-slice completeness, finite stars in rank three, and rational-plane
     coverage: **every `E`-finite finite-dimensional algebra with at most two
     simple modules over every field `k` is `τ`-tilting finite (brick-finite)**,
     with at most `2^{x+1} - 2` mixed indecomposable rigid `2`-term complexes in
     each mixed quadrant (`x = dim_k Hom_A(P_2, P_1)`). Consequently all Tier 1
     equivalences of
     [Claims 158, 173, 174](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse)
     (and Tier 2 over infinite fields) hold unconditionally for every rank-two
     algebra over every field `k`.

2. **Local bilateral wall-bending theorem (Section 2):**
   - Building on the primitive-ray height function `h(∑ b_i v_i) = ∑ b_i` of
     [`2026-09-23-183733`](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md)
     (which proved the global pairwise `g`-convexity theorem `∑ a_j ≤ 2`), we
     establish exact **local bilateral** exchange-wall obstructions in arbitrary
     rank `n ≥ 2` over every field `k`:
     - **(No purely convex neighborhood):** Around **every** missing direction
       `u_0 ∈ M := S^{n-1} \ Σ(A)` of a brick-infinite `E`-finite algebra with
       `τ`-tilting finite proper Jasso reductions (automatic at minimal rank and
       unconditional in rank three over every field `k`), every neighborhood of
       `u_0` contains infinitely many codimension-`1` walls with `∑ a_j ≥ 3`
       (at least three indecomposable middle summands counting multiplicity).
       In particular, `A` is `τ`-tilting finite if all but finitely many
       exchange walls satisfy `∑ a_j ≤ 2`.
     - **(No purely concave neighborhood):** Assuming further that every proper
       idempotent corner `e_J A e_J` is `τ`-tilting finite (automatic at minimal
       rank and unconditional in rank three over every field `k`), `M` avoids
       all coordinate hyperplanes, and around **every** strictly exposed point
       `u_0` of `M ∩ O` in any open coordinate orthant `O`, every neighborhood
       contains infinitely many codimension-`1` walls with `∑ a_j = 1` (single
       indecomposable middle term `T_k → W_j → T_k' → T_k[1]`). In rank three,
       this forces infinitely many rays `W_j` accumulating at `u_0` whose
       rank-two Jasso reduction `B_{W_j}` is **triangular**.

---

## 1. Purely transcendental rigidity and arbitrary-field bisection

Throughout this section `k` is an arbitrary field and `A` is a finite-dimensional
`k`-algebra (no splitting assumption). All `Hom` spaces for `2`-term complexes
are taken in `K^b(proj A)`.

### Lemma 1.1 (Purely transcendental base change `k ↪ k(t)`)

Let `L = k(t)` be the rational function field in one variable over `k`, and put
`A_L := A ⊗_k L`.

1. For every finite-dimensional division `k`-algebra `D`, `D ⊗_k L` is a
   division `L`-algebra.
2. `rad(A_L) = (rad A) ⊗_k L`, `A_L` has the same number `n` of simple modules
   as `A`, the indecomposable projectives of `A_L` are `(P_i)_L := P_i ⊗_k L`
   (`1 ≤ i ≤ n`), and `- ⊗_k L` identifies `K_0(proj A) ≅ K_0(proj A_L)`.
3. For every `U ∈ K^b(proj A)`, `U` is indecomposable if and only if `U_L` is
   indecomposable, and `U ↦ U_L` is injective on isomorphism classes in
   `K^b(proj A)`.
4. `A` is `E`-finite if and only if `A_L` is `E`-finite. Moreover, when `A` is
   `E`-finite, `- ⊗_k L` induces bijections `2-psilt(A) ≅ 2-psilt(A_L)` and
   `2-silt(A) ≅ 2-silt(A_L)`, and `Σ(A) = Σ(A_L)` in `ℝ^n`.

**Proof.**

**(1)** In the polynomial ring `D[t] = D ⊗_k k[t]`, the leading coefficients of
two nonzero polynomials lie in the division ring `D`, so their product is
nonzero. Hence `D[t]` is a domain. Localizing at the central multiplicative set
`k[t] \ {0}` yields `D ⊗_k L`, which is a domain of finite dimension `dim_k D`
over `L`. Left multiplication by any nonzero element is an injective, hence
surjective, `L`-linear endomorphism, so `D ⊗_k L` is a division algebra.

**(2)** Since `(rad A) ⊗_k L` is a nilpotent ideal of `A_L` whose quotient is
`(A / rad A) ⊗_k L ≅ ∏_{i=1}^n M_{n_i}(D_i ⊗_k L)`, which is semisimple with `n`
simple blocks by (1), we have `rad(A_L) = (rad A) ⊗_k L`. Primitive orthogonal
idempotents of `A` remain primitive orthogonal in `A_L` because
`e_i A_L e_i / rad(e_i A_L e_i) ≅ D_i ⊗_k L` is a division algebra. Hence the
indecomposable projectives of `A_L` are `(P_i)_L` (`1 ≤ i ≤ n`) and
`K_0(proj A) → K_0(proj A_L)` is the identity in the bases `[P_i]` and
`[(P_i)_L]`.

**(3)** For any `U ∈ K^b(proj A)`, `End_{K^b(proj A_L)}(U_L) ≅ End_{K^b(proj A)}(U) ⊗_k L`.
If `U` is indecomposable, `End(U)` is a finite-dimensional local `k`-algebra with
division quotient `D = End(U)/rad End(U)`, so `End(U_L)` has nilpotent ideal
`(rad End(U)) ⊗_k L` with division quotient `D ⊗_k L` by (1), hence is local and
`U_L` is indecomposable. Conversely, any decomposition of `U` induces one of
`U_L`.

For injectivity on isomorphism classes, suppose `U_L ≅ V_L` in `K^b(proj A_L)`.
Clearing denominators in `k(t)` yields chain maps `f(t): U ⊗_k k[t] → V ⊗_k k[t]`
and `g(t): V ⊗_k k[t] → U ⊗_k k[t]`, homotopies over `k[t]`, and a nonzero
polynomial `p(t) ∈ k[t]` such that `g(t) f(t) - p(t) id_U` and
`f(t) g(t) - p(t) id_V` are null-homotopic over `k[t]`. Because `k[t]` has
infinitely many monic irreducible polynomials over every field `k` (Euclid's
proof), choose an irreducible `q(t) ∈ k[t]` not dividing `p(t)` and set
`K := k[t]/(q(t))`, a finite field extension of `k` of degree `d := deg q ≥ 1`.
In `K`, the residue of `p(t)` is invertible, so reducing modulo `q(t)` gives
`U ⊗_k K ≅ V ⊗_k K` in `K^b(proj A_K)`. Restricting scalars back to `A` yields
`U^{⊕ d} ≅ V^{⊕ d}` in the Hom-finite Krull–Schmidt category `K^b(proj A)`,
whence `U ≅ V`.

**(4)** If `A` is `E`-finite, every `g ∈ ℤ^n = K_0(proj A)` is the class of some
`U ∈ 2-psilt(A)`; since `Hom(U_L, U_L[1]) ≅ Hom(U, U[1]) ⊗_k L = 0`, `U_L` is a
rigid `2`-term complex of `A_L` of class `g`. Thus `A_L` is `E`-finite. The
converse is universal descent of `E`-finiteness
([Claim 173](../CLAIMS.md#173-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields)).

Now assume `A` is `E`-finite, and let `V ∈ 2-psilt(A_L)` be any indecomposable
rigid `2`-term complex. Its `g`-vector `g = [V]` lies in `ℤ^n = K_0(proj A)`,
so there is `U = ⊕_{j=1}^r U_j ∈ 2-psilt(A)` (`U_j` indecomposable) with
`[U] = g`. Then `U_L = ⊕_{j=1}^r (U_j)_L` is rigid over `A_L` with
`[U_L] = [V]`. By uniqueness of rigid `2`-term complexes of a fixed `g`-vector
over the infinite field `L` (proved in Lemma 1.2 below, or directly by
Dehy–Keller / Demonet–Iyama–Jasso), `U_L ≅ V`. Since each `(U_j)_L` is
indecomposable by (3) and `V` is indecomposable, `r = 1`, `U` is indecomposable,
and `V ≅ U_L`. Hence `U ↦ U_L` is a bijection on indecomposable `2`-term
presilting complexes. Since `Hom(U_L, W_L[1]) = Hom(U, W[1]) ⊗_k L`, it
preserves and reflects compatibility, giving `2-silt(A) ≅ 2-silt(A_L)` and
`Σ(A) = Σ(A_L)`. ∎

### Lemma 1.2 (Bisection and versality over every infinite field)

Assume `k` is **infinite** and `A` is any finite-dimensional `k`-algebra.

1. **(Open rigid orbit and `k`-rational uniqueness):** Fix `P^{-1}, P^0 ∈ proj A`,
   put `V := Hom_A(P^{-1}, P^0)` and `G := Aut_A(P^{-1}) × Aut_A(P^0)`, and
   write `X_d := (P^{-1} --d--> P^0)` for `d ∈ V`. Then
   `U_rig := {d ∈ V : Hom(X_d, X_d[1]) = 0}` is a Zariski open subset of the
   affine space `V` defined over `k`. Any two points `d, d' ∈ U_rig(k)` satisfy
   `X_d ≅ X_{d'}` in `K^b(proj A)`.
2. **(Minimal rigid complexes):** A minimal rigid `2`-term complex `Y` over `A`
   has no common indecomposable projective summand in `Y^{-1}` and `Y^0`.
3. **(Bisection and versality):** Lemma 2, Lemma 3, Proposition B, Theorem A,
   and Theorem C of
   [`2026-11-10-232840`](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
   hold verbatim for `A` over `k`, with `e = dim_k Hom(L, E[1])` and
   `x = dim_k Hom_A(P_2, P_1)`.

**Proof.**

**(1)** As in Lemma 1 of `2026-11-10-232840`,
`Hom(X_d, X_d[1]) = V / im(Φ_d)`, where
`Φ_d: End_A(P^{-1}) × End_A(P^0) → V`, `(α, β) ↦ β d - d α`. Thus `U_rig` is
the complement of the vanishing locus of the maximal minors of `Φ_d`, hence a
Zariski open subset of `V` defined over `k`. If `d, d' ∈ U_rig(k)`, then
`Hom(X_d ⊗_k k̄, X_d[1] ⊗_k k̄) = Hom(X_d, X_d[1]) ⊗_k k̄ = 0` and similarly for
`d'`, so over `k̄` both orbits `G_{k̄} · d` and `G_{k̄} · d'` are nonempty
Zariski open subsets of the irreducible affine space `V_{k̄}`. They therefore
intersect: there exists `(g_0, h_0) ∈ G(k̄)` with `h_0 d = d' g_0`. Consider the
`k`-linear subspace
`W := {(α, β) ∈ End_A(P^{-1}) × End_A(P^0) : β d = d' α}`
and its Zariski open subset
`Ω := {(α, β) ∈ W : det_k(α) ≠ 0, det_k(β) ≠ 0}`,
defined over `k`. Since `(g_0, h_0) ∈ Ω(k̄)`, `Ω` is nonempty; because `k` is
infinite, `Ω(k)` is nonempty. Any `(g, h) ∈ Ω(k)` lies in `G(k)` and satisfies
`h d = d' g`, giving an isomorphism `X_d ≅ X_{d'}` over `k`.

**(2)** If `P_i` occurs as a direct summand of both `Y^{-1}` and `Y^0`, the
morphism `f: Y^{-1} → Y^0` acting as `1_{P_i}` between those copies and `0` on
complements must satisfy `f = β d_Y - d_Y α` by rigidity. Since `Y` is minimal,
`d_Y` lies in the Jacobson radical of `proj A`, so the `(P_i, P_i)` entry of
`β d_Y - d_Y α` lies in `rad End_A(P_i)`, contradicting `1_{P_i} ∉ rad End_A(P_i)`.

**(3)** In Lemma 3 of `2026-11-10-232840`:
- For (3), `0 ≠ w ∈ Hom(L, E[1])` implies `k · w ⊆ End(E) w` and
  `k · w ⊆ w End(L)`, so `dim_k Hom(Z, E[1]) ≤ e - 1` and
  `dim_k Hom(L, Z[1]) ≤ e - 1`.
- For (4), when `a ≥ b`, both `U_1 := {ω ∈ A_{a,b}(E, L) : X(ω) rigid}` and
  `U_2 := {ω ∈ A_{a,b}(E, L) : X(ω') rigid}` are nonempty Zariski open subsets of
  the affine space `A_{a,b}(E, L)` defined over `k` (using `(GR)` and `Z^b`).
  Since `k` is infinite, `U_1(k) ∩ U_2(k) ≠ ∅`. For `ω ∈ U_1(k) ∩ U_2(k)`, part
  (1) gives `X(ω') ≅ Z^b` and `X(ω) ≅ G_{a,b}(E, L)` over `k`, yielding the
  required triangle over `k`; the case `a ≤ b` is dual.
- For Lemma 5 (versality), the `k`-morphism
  `Ψ: G × A_{a,b}(E, L) → V`, `(g, ω) ↦ g · d_ω`,
  has surjective differential at `(1, 0)` over `k` (hence over `k̄`), so `Ψ_{k̄}`
  is dominant. Since `U_rig ⊆ V` is nonempty (containing `Y ⊕ (Q = Q)` by (2)),
  `Ψ^{-1}(U_rig)` is a nonempty Zariski open subset of `G × A_{a,b}(E, L)`
  (itself an open subset of an affine space over `k`). Because `k` is infinite,
  `Ψ^{-1}(U_rig)(k) ≠ ∅`. Picking `(g, ω)` in it gives `g · d_ω ∈ U_rig(k)`,
  whence `X(ω)` is rigid over `k`.
- In Theorem A, a basic rigid `2`-term complex over any finite-dimensional
  algebra of rank `2` has at most `2` indecomposable summands (Aihara–Iyama,
  `arXiv:1007.1297, Theorem 2.27`: `g`-vectors of summands are `ℤ`-linearly
  independent in `K_0(proj A) ≅ ℤ^2`). The rest of Proposition B, Theorem A, and
  Theorem C goes through verbatim. ∎

### Theorem 1.3 (Arbitrary-field rank-two Demonet theorem and planar slices)

Let `k` be **any** field (finite or infinite, possibly imperfect) and `A` be **any**
finite-dimensional `k`-algebra (not necessarily split).

1. **(Rank two):** If `A` has at most two simple modules and is `E`-finite, then
   `A` is `τ`-tilting finite (equivalently brick-finite). More precisely, with
   indecomposable projectives `P_1, P_2` and `x = dim_k Hom_A(P_2, P_1)`, there
   are at most `2^{x+1} - 2` isomorphism classes of indecomposable rigid `2`-term
   complexes of class `a[P_1] - b[P_2]` (`a, b > 0`), and dually. Consequently,
   for every rank-two algebra over every field `k`, all Tier 1 assertions of
   [Claims 158, 173, 174](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse)
   hold (and all Tier 2 assertions hold over every infinite field).
2. **(Planar slices in arbitrary rank):** If `A` is `E`-finite and `E, L ∈ 2-psilt(A)`
   satisfy `Hom(E, L[1]) = 0`, then finitely many cones of `Σ(A)` cover
   `cone([E], [L])`. In particular, for all `α, β ∈ ℕ^n` and real `s, t ≥ 0`,
   `s α - t β ∈ Σ(A)`.
3. **(Rank-three finite stars and missing set over every field):** If `A` is
   `E`-finite of rank at most three over **any** field `k`, then every nonzero
   `U ∈ 2-psilt(A)` has `τ`-tilting finite Jasso reduction `B_U`, `Σ(A) \ {0}`
   is open and locally finite, every planar cone `cone([E], [L])` with
   `Hom(E, L[1]) = 0` meets only finitely many ambient cones of `Σ(A)` away from
   `0`, every proper corner `e_J A e_J` is `τ`-tilting finite, and
   `S^2 \ Σ(A)` is compact and nowhere dense with all coordinates nonzero and an
   irrational ratio between its two same-sign coordinates.

**Proof.** Put `L = k(t)` (which is infinite). By Lemma 1.1(2,4), `A_L` is
`E`-finite of the same rank `n`, `2-psilt(A) ≅ 2-psilt(A_L)`,
`2-silt(A) ≅ 2-silt(A_L)`, and `Σ(A) = Σ(A_L)`. Applying Lemma 1.2(3) to `A_L`
and pulling back via Lemma 1.1(4) proves (1) and (2) directly (note
`dim_L Hom_{A_L}((P_2)_L, (P_1)_L) = dim_k Hom_A(P_2, P_1)`). For (3), every
nonzero `U ∈ 2-psilt(A)` has `E`-finite Jasso reduction `B_U` of rank `≤ 2`
(the proof in
[`2026-09-23-183733`](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md#integral-completeness-passes-to-jasso-reduction)
works over every field), hence `B_U` is `τ`-tilting finite by (1). Every proper
corner `e_J A e_J` is `E`-finite ([Claim 174](../CLAIMS.md#174-equal-class-orthogonal-bricks-numerical-disjointness-and-arbitrary-field-functoriality-of-e-finiteness))
of rank `≤ 2`, hence `τ`-tilting finite by (1). Now
[Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support)
and Theorem 1(3) of
[`2026-11-11-192625`](2026-11-11-192625-global-fan-convexity-thin-generic-brick-exclusion-and-silver-mazet-pencils.md)
(both valid over arbitrary fields), together with (2), give all assertions of (3). ∎

---

## 2. Local bilateral wall-bending obstructions in arbitrary rank

Let `k` be **any** field, `A` a basic finite-dimensional `k`-algebra of rank
`n ≥ 2`, and `Σ(A) ⊆ ℝ^n` its `2`-term silting `g`-fan. As in
[`2026-09-23-183733`](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md),
define `h: ℝ^n → ℝ_{≥ 0}` on each maximal cone `C_A(T)` (`T = T_1 ⊕ ... ⊕ T_n`,
primitive rays `v_i = [T_i]`) by
```text
h(∑_{i=1}^n b_i v_i) := ∑_{i=1}^n b_i   (b_i ≥ 0),
```
and `h(x) := 0` for `x ∉ Σ(A)`. Across any codimension-`1` wall
`W = cone(w_1, ..., w_{n-1})` separating adjacent maximal cones `C_A(T)` and
`C_A(T')` (with non-shared rays `v = [T_k]` and `v' = [T_k']`), the exchange
triangle `T_k → ⊕_{j=1}^{n-1} W_j^{a_j} → T_k' → T_k[1]` (`a_j ∈ ℤ_{≥ 0}`)
gives the wall relation
```text
v + v' = ∑_{j=1}^{n-1} a_j w_j.
```
Write `m(W) := ∑_{j=1}^{n-1} a_j ∈ ℤ_{≥ 0}` for the middle-term multiplicity sum
of `W`, and let `c_W ∈ ℤ^n` be the dual `c`-vector satisfying `⟨w_j, c_W⟩ = 0`
(`1 ≤ j ≤ n - 1`), `⟨v', c_W⟩ = 1`, and `⟨v, c_W⟩ = -1`.

### Lemma 2.1 (Sign coherence, continuity of `h`, and exact wall-bending formula)

1. Every maximal cone `C_A(T)` lies in a single closed coordinate orthant of
   `ℝ^n`; hence `‖z‖_1 = ∑_{i=1}^n b_i ‖v_i‖_1` for all `z = ∑ b_i v_i ∈ C_A(T)`.
2. If every nonzero `U ∈ 2-psilt(A)` has `τ`-tilting finite Jasso reduction
   `B_U`, then `Σ(A) \ {0}` is open and locally finite, `M := S^{n-1} \ Σ(A)` is
   compact, and `h` is continuous on all of `ℝ^n`.
3. Across any codimension-`1` wall `W` separating `C_A(T)` and `C_A(T')`, the
   linear extensions `h_T, h_{T'}` of `h|_{C_A(T)}, h|_{C_A(T')}` satisfy
   ```text
   h_{T'}(x) - h_T(x) = (2 - m(W)) ⟨x, c_W⟩   for all x ∈ ℝ^n.
   ```
   Hence `h` bends **convexly** across `W` iff `m(W) ≤ 2` and **concavely**
   across `W` iff `m(W) ≥ 2`.

**Proof.**

**(1)** By Lemma 1.2(2) (which uses only minimality and rigidity over any field
`k`), a minimal `2`-term silting complex `T` has no common indecomposable
projective summand in `T^{-1}` and `T^0`. Hence for each coordinate `j`, the
`j`-th entries of `v_1, ..., v_n` are either all `≥ 0` or all `≤ 0`, yielding
`‖∑ b_i v_i‖_1 = ∑ b_i ‖v_i‖_1`.

**(2)** Openness and local finiteness of `Σ(A) \ {0}` and compactness of `M` are
[Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support).
Local finiteness gives continuity of `h` on `Σ(A) \ {0}`, and `0 ≤ h(z) ≤ ‖z‖_1`
gives continuity at `0`. For `u_0 ∈ M` and `z_k = ∑ b_i^{(k)} v_i^{(k)} ∈ C_A(T^{(k)})`
converging to `u_0`, we must have `min_i ‖v_i^{(k)}‖_1 → ∞`: otherwise a
subsequence shares a bounded lattice vector `v_* ∈ ℤ^n`, which has only finitely
many incident maximal cones by finite stars, forcing `u_0` into a closed cone
`C_A(T_*) ⊆ Σ(A)`, contradiction. By (1),
`0 ≤ h(z_k) ≤ ‖z_k‖_1 / min_i ‖v_i^{(k)}‖_1 → 0 = h(u_0)`. Thus `h` is continuous
on all of `ℝ^n`.

**(3)** Both sides vanish on `w_1, ..., w_{n-1}` and evaluate on `v'` to
`h_{T'}(v') - h_T(∑ a_j w_j - v) = 1 - (m(W) - 1) = 2 - m(W) = (2 - m(W)) ⟨v', c_W⟩`.
Since `⟨x, c_W⟩ > 0` on `int C_A(T')` and `< 0` on `int C_A(T)`, `h` bends
convexly (`h_{T'} ≥ h_T` on `C_A(T')`) iff `2 - m(W) ≥ 0`, and concavely iff
`2 - m(W) ≤ 0`. ∎

### Theorem 2.2 (Local bilateral wall-bending theorem)

Let `k` be **any** field and `A` be an `E`-finite, brick-infinite
finite-dimensional `k`-algebra of rank `n ≥ 2` such that every nonzero
`U ∈ 2-psilt(A)` has `τ`-tilting finite Jasso reduction `B_U`. Set
`M := S^{n-1} \ Σ(A) ≠ ∅`.

1. **(No purely convex neighborhood):** For **every** missing ray `u_0 ∈ M`,
   every open neighborhood of `u_0` in `S^{n-1}` intersects infinitely many
   codimension-`1` walls `W` of `Σ(A)` with `m(W) ≥ 3`.
   Consequently, if all but finitely many exchange walls of `Σ(A)` satisfy
   `m(W) ≤ 2`, then `A` is `τ`-tilting finite (localizing the global pairwise
   `g`-convexity theorem of
   [`2026-09-23-183733`](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md)).
2. **(No purely concave neighborhood):** Assume in addition that every proper
   idempotent corner `e_J A e_J` (`∅ ≠ J ⊊ {1, ..., n}`) is `τ`-tilting finite
   (automatic for any minimal-rank counterexample over `k`, and unconditional in
   rank `n = 3` by Theorem 1.3(3)). Then `M` is disjoint from every coordinate
   hyperplane `{x_i = 0}`. For any open coordinate orthant
   `O = {x ∈ ℝ^n : σ_i x_i > 0}` (`σ_i ∈ {±1}`) meeting `M`, let
   `Δ := O ∩ {ℓ(x) = 1}` where `ℓ(x) := ∑ σ_i x_i`, so `M_O := M ∩ Δ` is a
   nonempty compact subset of the open simplex `Δ`. Then for **every** strictly
   exposed point `u_0` of `M_O` in `Δ` (at least one exists, e.g., any point of
   `M_O` maximizing Euclidean distance from a fixed point of `Δ`), every
   neighborhood of `u_0` in `Δ` intersects infinitely many codimension-`1` walls
   `W` with **`m(W) = 1`** (single indecomposable middle term
   `T_k → W_j → T_k' → T_k[1]`).
3. **(Rank-three triangular Jasso consequence):** Under the hypotheses of (2)
   with `n = 3`, every wall `W = W_1 ⊕ W_2` with `m(W) = 1` (say `a_1 = 1,
   a_2 = 0`) has **triangular** rank-two Jasso reduction `B_{W_1}`
   (`Hom_{B_{W_1}}(P_1, P_2) = 0` or `Hom_{B_{W_1}}(P_2, P_1) = 0`). Thus every
   neighborhood of every strictly exposed missing ray `u_0 ∈ M_O` contains
   infinitely many rays `W_1` with triangular rank-two Jasso reduction `B_{W_1}`
   (paired with infinitely many `m(W) ≥ 3` walls by (1)).

**Proof.**

**(1)** Suppose for contradiction that some open conical neighborhood
`U_0 = ℝ_{> 0} · B(u_0, δ)` of `u_0` (with `B(u_0, δ)` a convex spherical cap
around `u_0`) meets only finitely many walls with `m(W) ≥ 3`. Since `u_0 ∉ Σ(A)`
and every wall `W` is a closed cone in `Σ(A)`, shrinking `δ > 0` ensures that
**every** codimension-`1` wall `W` meeting `U_0` satisfies `m(W) ≤ 2`.

We claim `h` is convex on `U_0`. Let `x, y ∈ U_0` and `t ∈ (0, 1)`, and put
`z = (1 - t) x + t y`. If `z ∉ Σ(A)`, then `h(z) = 0 ≤ (1 - t) h(x) + t h(y)`.
Otherwise let `(a, b)` be the connected component of
`{s ∈ (0, 1) : (1 - s) x + s y ∈ Σ(A) \ {0}}` containing `t`. For every closed
subinterval `[a', b'] ⊂ (a, b)`, the segment `[x', y']` lies inside the open
locally finite region `U_0 ∩ Σ(A) \ {0}`, so a compact `ε`-tube around
`[x', y']` meets only finitely many cones of `Σ(A)` and all walls crossing it
have `m(W) ≤ 2`. Perturbing `[x', y']` by arbitrarily small `v_k → 0` to avoid
the codimension-`≥ 2` faces of those finitely many cones (exactly as in
Theorem 1(2) of
[`2026-11-11-192625`](2026-11-11-192625-global-fan-convexity-thin-generic-brick-exclusion-and-silver-mazet-pencils.md)),
`h` is convex on `[x' + v_k, y' + v_k]` by Lemma 2.1(3), hence on `[x', y']` by
continuity of `h`. Letting `a' ↓ a` and `b' ↑ b` and using continuity of `h` on
`ℝ^n` (Lemma 2.1(2)) gives convexity of `h` on `[a, b]`; at the endpoints `a, b`
either the endpoint equals `x` or `y`, or it lies outside `Σ(A)` where `h = 0`.
Hence `h(z) ≤ (1 - t) h(x) + t h(y)`, proving convexity of `h` on `U_0`.

Choose `r > 0` small enough that
`K := {u_0 + w : w ⊥ u_0, ‖w‖_2 ≤ r} ⊂ U_0`.
By continuity of `h`, `C := max_{p ∈ K} h(p) < ∞` (`C > 0` since `h > 0` on
`Σ(A) \ {0}` and `Σ(A)` is dense by `E`-finiteness). For any `t > 1 / (2 C)` and
`w ⊥ u_0` with `‖w‖_2 ≤ r / (2 C)`, both `(t - 1/(2C)) u_0` and
`(1/(2C))(u_0 + 2 C w)` lie in `U_0`. Convexity and positive `1`-homogeneity of
`h` on `U_0` imply subadditivity `h(p + q) ≤ h(p) + h(q)` on `U_0`, so
```text
h(t u_0 + w) ≤ (t - 1/(2C)) h(u_0) + (1/(2C)) h(u_0 + 2 C w) ≤ 0 + C / (2 C) = 1/2.
```
By Dirichlet's simultaneous approximation theorem (or Minkowski's convex body
theorem applied to the symmetric cylinder `{s u_0 + w : |s| ≤ T, w ⊥ u_0,
‖w‖_2 ≤ r / (2 C)}`), there exists a nonzero lattice point `v = t u_0 + w ∈ ℤ^n`
with `t > 1 / (2 C)` and `‖w‖_2 ≤ r / (2 C)`. Then `v ∈ U_0 ∩ (ℤ^n \ {0})` has
`h(v) ≤ 1/2`. On the other hand, `E`-finiteness places `v` in some unimodular
cone `C_A(T)`, so `v = ∑ c_i v_i` with `c_i ∈ ℤ_{≥ 0}` not all zero, forcing
`h(v) = ∑ c_i ∈ ℤ_{≥ 1}`, a contradiction.

**(2)** Since every proper corner `e_J A e_J` is `τ`-tilting finite, Theorem
1(3) of
[`2026-11-11-192625`](2026-11-11-192625-global-fan-convexity-thin-generic-brick-exclusion-and-silver-mazet-pencils.md)
(valid over every field `k`) shows that `M` is disjoint from every coordinate
hyperplane `{x_i = 0}`, so `M_O = M ∩ Δ` is a nonempty compact subset of the
open simplex `Δ`. Let `u_0 ∈ M_O` be strictly exposed, with affine supporting
hyperplane `L_0` in `{ℓ(x) = 1}` such that `L_0 ∩ M_O = {u_0}` and `M_O` lies
on one closed side of `L_0`. Let `ν` be the unit normal vector to `L_0` in
`{ℓ(x) = 0}` pointing strictly away from `M_O`.

Suppose for contradiction that some open ball `B(u_0, δ) ⊂ Δ` meets only
finitely many walls with `m(W) ≤ 1`. Shrinking `δ > 0` (using `u_0 ∉ Σ(A)` and
closedness of walls), every wall `W` meeting `B(u_0, δ)` satisfies `m(W) ≥ 2`.
Pick `x_0, y_0 ∈ L_0 ∩ B(u_0, δ/2)` with `u_0 = (1 - t) x_0 + t y_0` for some
`0 < t < 1`. Since `L_0 ∩ M_O = {u_0}`, both `x_0` and `y_0` lie in
`Δ \ M_O ⊂ Σ(A)`, so `c := min(h(x_0), h(y_0)) > 0`. For all sufficiently small
`ε > 0`, the shifted segment
`[x_ε, y_ε] := [x_0 + ε ν, y_0 + ε ν]`
lies entirely inside `B(u_0, δ) \ M_O ⊂ Σ(A) \ {0}` and contains
`z_ε := u_0 + ε ν = (1 - t) x_ε + t y_ε`. Because every wall meeting
`B(u_0, δ)` has `m(W) ≥ 2`, Lemma 2.1(3) and the same perturbation off
codimension-`≥ 2` faces make `h` **concave** on `[x_ε, y_ε]`. Hence
```text
h(z_ε) ≥ (1 - t) h(x_ε) + t h(y_ε) → (1 - t) h(x_0) + t h(y_0) ≥ c > 0   (ε → 0),
```
contradicting `h(z_ε) → h(u_0) = 0` (Lemma 2.1(2)).

Finally, no wall `W` meeting `Δ ⊂ O` can have `m(W) = 0`: by Lemma 2.1(1),
both adjacent maximal cones `C_A(T)` and `C_A(T')` meeting the open orthant `O`
lie in `cl(O)`, so their primitive rays `v, v'` satisfy `ℓ(v) > 0` and
`ℓ(v') > 0`, ruling out `v + v' = 0`. Thus infinitely many walls meeting
`B(u_0, δ)` satisfy `m(W) = 1`.

**(3)** On a rank-three wall `W = W_1 ⊕ W_2` with `a_1 = 1, a_2 = 0`, the
exchange triangle is `T_k → W_1 → T_k' → T_k[1]`. Under Jasso reduction
`red_{W_1}: K^{[-1,0]}(proj A) → K^{[-1,0]}(proj B_{W_1})` to the rank-two
algebra `B_{W_1}`, `red_{W_1}(W_1) = 0`, so
`red_{W_1}(T_k') ≅ red_{W_1}(T_k)[1]`. Because both objects lie in
`K^{[-1,0]}(proj B_{W_1})`, `red_{W_1}(T_k)` is an indecomposable projective
`P_1` of `B_{W_1}` and `red_{W_1}(T_k') ≅ P_1[1]`. The remaining wall summand
`Y := red_{W_1}(W_2)` is an indecomposable minimal rigid `2`-term complex over
`B_{W_1}` compatible with both `P_1` and `P_1[1]`, so
`Hom(Y, P_1[1]) = 0` and `Hom(P_1, Y) = Hom(P_1[1], Y[1]) = 0`.
If `P_1` occurred in `Y^0`, the split inclusion `P_1 ↪ Y^0` could not factor
through the radical differential `d_Y: Y^{-1} → Y^0`, giving `Hom(P_1, Y) ≠ 0`;
dually, if `P_1` occurred in `Y^{-1}`, `Y^{-1} ↠ P_1` could not factor through
`d_Y`, giving `Hom(Y, P_1[1]) ≠ 0`. Since `B_{W_1}` has rank two, `Y` is
supported solely at the other projective `P_2`, so `Y ≅ P_2` (giving
`Hom_{B_{W_1}}(P_1, P_2) = 0`) or `Y ≅ P_2[1]` (giving
`Hom_{B_{W_1}}(P_2, P_1) = 0`). Thus `B_{W_1}` is triangular. ∎

## Canonical implications

- Extends [Claim 1](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples),
  [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite),
  and [Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support)
  to **every field `k`** without algebraically closed or splitting hypotheses,
  and adds unconditional purely transcendental base-change rigidity to
  [Claim 173](../CLAIMS.md#173-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields).
- Adds the local bilateral wall-bending obstructions (`m(W) ≥ 3` near every
  missing ray and `m(W) = 1` near every exposed missing ray, with triangular
  rank-two Jasso reductions in rank three) to the rank-three and general-rank
  fan frontier.
