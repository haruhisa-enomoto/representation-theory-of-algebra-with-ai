# Equal-class orthogonal bricks, numerical disjointness, and arbitrary-field functoriality of E-finiteness

Date: 2026-11-22T08:24:12+09:00
Agent: Antigravity (Gemini)
Status: proved/agent; independent audit pending, not owner-checked.

## Summary

Building on [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse)
and [Claim 173](../CLAIMS.md#173-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields),
this note records two further arbitrary-field results useful for a unified
exposition of the brick-finiteness network:

1. **Brick-only equal-class characterization over EVERY field `k` (`Theorem 1`):**
   Over **every field `k`** (including finite fields `F_q`), `E`-finiteness is
   equivalent to **absence of two nonisomorphic Hom-orthogonal bricks of the
   same composition class** (`[B_1] = [B_2]`, `Hom_A(B_1, B_2) = 0 = Hom_A(B_2, B_1)`),
   equivalently to one-way `Hom_A(B_1, B_2) ≠ 0` for all bricks with `[B_1] = [B_2]`,
   to absence of two-sided Hom-orthogonal equal-class modules `(H_2)`, and to
   numerical disjointness of every torsion pair `(NumDis)` (which immediately
   gives `E`-finite `⇒` Asai over every field via Asai's Theorem 1.5). Over
   finite fields, the brick-only equivalence is proved via a Lang–Weil exact
   Frobenius-orbit count on a component of `θ`-stable bricks, producing
   arbitrarily many pairwise Hom-orthogonal `θ`-stable `F_q`-bricks of one
   common `K₀(A-mod)` class.
2. **Arbitrary-field functoriality and non-invariance (`Theorem 2`):**
   Over **every field `k`**, `E`-finiteness is self-dual (`A ⇔ A^op`), descends
   along every fully faithful exact functor `B-mod → A-mod` (hence to quotients,
   wide subcategories, and Jasso reductions), descends to every idempotent
   corner `e A e` via a 5-line intermediate-extension argument on semibricks,
   and is invariant under central-radical quotients and split local tensor
   factors `A ⊗_k R`. Conversely, it is not preserved by classical tilting,
   cotilting, or derived equivalence ([Claim 43](../CLAIMS.md#43-the-all-wide-ff-property-can-fail-under-a-faithful-classical-cotilting-equivalence)).

---

## Theorem 1. Equal-class bricks, two-sided orthogonality, and numerical disjointness (every field `k`)

Let `A` be a finite-dimensional algebra over an arbitrary field `k`. The
following conditions on `A` are equivalent to `E`-finiteness (`(D)` and all
Tier 1 conditions of [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse)):

- **(NumDis)** Every torsion pair `(T, F)` in `A-mod` is numerically disjoint
  (`X ∈ T, Y ∈ F, [X] = [Y] ⇒ X = Y = 0`).
- **(H_2)** No two nonzero mutually Hom-orthogonal modules `M, N ∈ A-mod`
  (`Hom_A(M, N) = 0 = Hom_A(N, M)`) satisfy `[M] = [N]`.
- **(H_brick)** For any two bricks `B_1, B_2 ∈ A-mod`, `[B_1] = [B_2]` implies
  `Hom_A(B_1, B_2) ≠ 0` (so any two nonisomorphic bricks of the same class have
  nonzero Hom in **both** directions).
- **(H_{2,brick})** No two nonisomorphic Hom-orthogonal bricks `B_1, B_2 ∈ A-mod`
  satisfy `[B_1] = [B_2]`.
- **(H_{N,brick})** For some (equivalently every) integer `N ≥ 2`, there do not
  exist `N` pairwise nonisomorphic Hom-orthogonal `θ`-stable bricks of one
  common `K₀(A-mod)` class for a single integral weight `θ ∈ K₀(A-proj)`.

*(Immediate corollary for Asai's conjecture over every field `k`: by Asai,
`arXiv:2604.04505v2`, Theorem 1.5 (`Thm_bicpt_num_dis`, valid over every field),
a torsion class is functorially finite iff it is bicompact and numerically
disjoint. Thus `(D) ⇔ (NumDis)` immediately implies Asai's conjecture for every
`E`-finite algebra over every field `k` in one line.)*

### Proof of Theorem 1

By [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse),
`(D)` is equivalent over every field `k` to `(H)`: `[M] = [N] ≠ 0 ⇒ Hom_A(M, N) ≠ 0`.

1. **`(H) ⇔ (NumDis)`:** If `X ∈ T` and `Y ∈ F = T^⊥`, then `Hom_A(X, Y) = 0`,
   so `(H)` gives `(NumDis)`. Conversely, if `Hom_A(M, N) = 0`, then
   `M ∈ T(M)` and `N ∈ M^⊥ = T(M)^⊥`, so `(NumDis)` gives `(H)`.
2. **`(H) ⇔ (H_2)`:** `(H) ⇒ (H_2)` is trivial. Conversely, suppose `(H)` fails
   and choose nonzero `X, Y ∈ A-mod` with `[X] = [Y]` and `Hom_A(X, Y) = 0` of
   minimal common length `ℓ(X)`. Any nonzero `g: Y → X` would replace `(X, Y)`
   by `(coker g, ker g)`, which still has equal classes and `Hom(coker g, ker g) = 0`
   (quotient of `X`, submodule of `Y`) and strictly smaller length; the new
   length cannot be zero, else `g` would be an isomorphism contradicting
   `Hom_A(X, Y) = 0`. Thus `Hom_A(Y, X) = 0` as well, refuting `(H_2)`.
3. **`(H) ⇒ (H_brick) ⇒ (H_{2,brick}) ⇒ (H_{N,brick})`:** All three are
   immediate (`N ≥ 2` pairwise Hom-orthogonal bricks of the same class contain
   two distinct ones).
4. **`(H_{N,brick}) ⇒ (D)` (for every fixed `N ≥ 2`, over every field `k`):**
   Suppose `A` fails `(D)`.
   - *If `k` is infinite:* [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength)
     yields an integral weight `θ ∈ K₀(A-proj)` and infinitely many pairwise
     nonisomorphic `θ`-stable bricks of one common `K₀(A-mod)` class `b`. Any
     `N` of them refute `(H_{N,brick})`.
   - *If `k = F_q` is finite:* By the proof of
     [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength)
     ([2026-11-18-113801](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)),
     there exist an `F_q`-defined integral weight `θ ∈ K₀(A-proj)` and an
     integer `d ≥ 1` such that the Zariski-open `θ_{F̄_q}`-stable locus
     `U^{st} ⊆ rep(A, d)` over `F̄_q` contains infinitely many `GL_d`-orbits.
     Pick an irreducible component `Z` of `U^{st}` containing infinitely many
     `GL_d`-orbits. Put `D := dim Z`, `G := GL_d`, and `N_0 := dim(G / 𝔾_m) = d² - 1`.
     Every point `x ∈ Z(F̄_q)` is a brick (`End_{A_{F̄_q}}(x) = F̄_q`), so every
     `G`-orbit in `Z` has dimension `N_0`, whence `m := D - N_0 ≥ 1`.

     Since `rep(A, d)` and `θ` are defined over `F_q`, the Frobenius `F`
     permutes the finitely many irreducible components of `U^{st}`. Let
     `s_0 ≥ 1` be the size of the `F`-orbit of `Z`; then `Z_{red}` is a
     geometrically integral variety defined over `F_{q^{s_0}}`. For any
     positive multiple `r` of `s_0`:
     - By the Lang–Weil theorem, `|Z(F_{q^r})| = q^{D r} + O(q^{(D - 1/2) r})`.
     - For any `x ∈ Z(F_{q^r})`, Noether–Deuring gives
       `G(F̄_q)·x ∩ Z(F_{q^r}) = G(F_{q^r})·x`, of exact cardinality
       `|GL_d(F_{q^r})| / (q^r - 1) = q^{N_0 r} ∏_{j=2}^d (1 - q^{-j r}) ∈ [c_0 q^{N_0 r}, q^{N_0 r}]`,
       where `c_0 := ∏_{j=2}^∞ (1 - 2^{-j}) > 0`.
     - Therefore `Z(F_{q^r})` contains at least
       `q^{m r} - O(q^{(m - 1/2) r})` distinct `A_{F̄_q}`-isomorphism classes.
     - Count how many isomorphism classes `[x]` in `Z(F_{q^r})` have Frobenius
       orbit size `e < r` (`e | r`, so `e ≤ r / 2`) over `F_q`:
       - If `s_0 ∤ e`, then `Z^{F^e} ≠ Z` and `x ∈ Z ∩ Z^{F^e}`. The union
         `⋃_{j=1}^{s_0 - 1} (Z ∩ Z^{F^j})` is a proper closed subvariety of `Z`
         of dimension `≤ D - 1`, hence has `O(q^{(D - 1) r})` points over
         `F_{q^r}`, contributing at most `O(q^{(m - 1) r})` isomorphism classes.
       - If `s_0 | e`, then `Z` is defined over `F_{q^e}`. Since `x^{F^e} ≅ x`
         over `F̄_q` and `End(x) = F̄_q`, the descent obstruction lies in
         `H¹(Gal(F̄_q / F_{q^e}), PGL_d(F̄_q)) = Br(F_{q^e}) = 0` (Wedderburn's
         little theorem), so `x` is isomorphic over `F̄_q` to a point
         `x' ∈ rep(A, d)(F_{q^e})`, which lies in `Z(F_{q^e})` by
         `GL_d`-invariance of `Z`. Thus `Z(F_{q^e})` contributes at most
         `|Z(F_{q^e})| / (c_0 q^{N_0 e}) = O(q^{m e}) ≤ O(q^{m r / 2})` classes;
         summing over the `< r` proper divisors `e | r` gives
         `O(r · q^{m r / 2})`.
     - Subtracting both error terms (both `o(q^{m r})` since `m ≥ 1`) and
       dividing by the exact orbit size `r`, for all sufficiently large
       multiples `r` of `s_0` there are at least
       `(q^{m r} / r)(1 - o(1)) ≥ N` distinct `F_q`-Frobenius orbits of exact
       size `r` in `Z`.

     By the Frobenius descent step of [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength)
     (`2026-11-18-113801`, lines 67–77), each such orbit `{B, B^F, ..., B^{F^{r-1}}}`
     descends to a `θ`-stable `F_q`-brick `S` satisfying
     `S ⊗_{F_q} F̄_q ≅ ⊕_{j=0}^{r-1} B^{F^j}`, with distinct orbits yielding
     nonisomorphic `S`. For every indecomposable projective `P_i` of `A`, the
     function `M ↦ dim_{F̄_q} Hom_{A_{F̄_q}}(P_i ⊗ F̄_q, M)` is locally constant
     on `rep(A, d)`, hence constant on the irreducible component `Z`, say equal
     to `a_i`. Since `P_i ⊗ F̄_q` is Frobenius-invariant,

     ```text
     dim_{F_q} Hom_A(P_i, S) = Σ_{j=0}^{r-1} dim_{F̄_q} Hom_{A_{F̄_q}}(P_i ⊗ F̄_q, B^{F^j}) = r · a_i
     ```

     is identical for all `≥ N` descended `F_q`-bricks `S`. Because
     `dim_{F_q} Hom_A(P_i, S) = d_i [S : S_i]` with `d_i ≥ 1`, all `≥ N` of
     these `θ`-stable `F_q`-bricks have the **exact same `K₀(A-mod)` class**
     and are pairwise Hom-orthogonal, refuting `(H_{N,brick})`. `□`

*(Sanity check: in an `E`-finite or even brick-finite algebra, two
nonisomorphic bricks can still share a composition class — e.g., `(1/2)` and
`(2/1)` over `k(1 ⇄ 2)/J²`, or the doubled four-vertex line — and indeed both
`Hom(B_1, B_2)` and `Hom(B_2, B_1)` are nonzero.)*

---

## Theorem 2. Functoriality and non-invariance of `E`-finiteness over every field `k`

Let `A` be a finite-dimensional algebra over an arbitrary field `k`.

1. **Opposite duality:** `A` is `E`-finite `⇔` `A^op` is `E`-finite.
2. **Exact full embeddings:** If `Φ: B-mod → A-mod` is a fully faithful exact
   `k`-linear functor from a finite-dimensional `k`-algebra `B`, and `A` is
   `E`-finite, then `B` is `E`-finite. In particular, `E`-finiteness descends
   to every **quotient `A/I`**, every **wide subcategory `W ≃ C-mod`**, and
   every **Jasso reduction `B_U`**.
3. **Idempotent corners:** If `A` is `E`-finite and `e ∈ A` is any nonzero
   idempotent, then `e A e` is `E`-finite.
4. **Central-radical quotients and split local tensor factors:**
   - If `I ⊆ A` is generated by central elements in `rad A`, then `A` is
     `E`-finite `⇔` `A/I` is `E`-finite.
   - If `R` is a finite-dimensional local `k`-algebra with `R/rad R = k`, then
     `A` is `E`-finite `⇔` `A ⊗_k R` is `E`-finite.
5. **Failure under tilting / derived equivalence:** `E`-finiteness is **not**
   invariant under classical tilting, cotilting, or derived equivalence
   ([Claim 43](../CLAIMS.md#43-the-all-wide-ff-property-can-fail-under-a-faithful-classical-cotilting-equivalence):
   a representation-finite algebra admits a faithful classical cotilting HRS
   heart containing a 3-arrow Kronecker Serre subcategory).

### Proof of Theorem 2

1. `U ↦ Hom_A(U, A)[1]` is a bijection `2-psilt(A) → 2-psilt(A^op)` negating
   `K₀`-coordinates, hence negating `Σ(A)`. (Equivalently, `D_k` preserves
   `(H)`.)
2. If `B` fails `(H)` via `[M] = [N] ≠ 0` and `Hom_B(M, N) = 0`, exactness of
   `Φ` preserves equality of classes in `K₀(A-mod)` and full faithfulness gives
   `Φ(M), Φ(N) ≠ 0` and `Hom_A(Φ(M), Φ(N)) = 0`, refuting `(H)` for `A`.
3. *(5-line intermediate-extension proof via `(Eno)`):* Suppose `e A e` is not
   `E`-finite. By Tier 1 (`(Eno)`), `(e A e)-mod` contains an infinite
   semibrick `S`. For each `B ∈ S`, define the intermediate extension
   `B̃ := im(A e ⊗_{eAe} B → Hom_{eAe}(e A, B)) ∈ A-mod`. Then `e B̃ ≅ B`, and
   every nonzero submodule or quotient of `B̃` has nonzero `e`-component (by
   adjunction from `B̃ ↪ Hom_{eAe}(e A, B)` and `A e ⊗_{eAe} B ↠ B̃`). Hence for
   any `B_1, B_2 ∈ S`, every nonzero `f: B̃_1 → B̃_2` has `e(im f) = im(e f) ≠ 0`,
   so `e(-): Hom_A(B̃_1, B̃_2) → Hom_{eAe}(B_1, B_2)` is injective. In
   particular, `End_A(B̃)` embeds into the finite-dimensional division
   `k`-algebra `End_{eAe}(B)`, hence is itself a division ring (`B̃` is a
   brick); distinct `B_1, B_2 ∈ S` give nonisomorphic `B̃_1, B̃_2` with
   `Hom_A(B̃_1, B̃_2) = 0`. Thus `{B̃ : B ∈ S}` is an infinite semibrick in
   `A-mod`, so `A` is not `E`-finite.
4. Both `A ↠ A/I` (for central-radical `I`) and `A ⊗_k R ↠ A` preserve all
   bricks and inter-brick Hom spaces over every field `k` ([Claim 9](../CLAIMS.md#9-central-radical-reduction-preserves-both-conjectures)
   and [asai-bicompact:11](../../asai-bicompact/CLAIMS.md#11-split-local-tensor-factors-preserve-torsion-classes-and-asai)),
   hence preserve `(Eno)`.
5. [Claim 43](../CLAIMS.md#43-the-all-wide-ff-property-can-fail-under-a-faithful-classical-cotilting-equivalence). `□`

## Canonical implications

Record Theorems 1 and 2 as Claim 174 in [CLAIMS.md](../CLAIMS.md) and update
[LEDGER.md](../LEDGER.md). Together with Claims 158 and 173, this completes a
self-contained arbitrary-field equivalence and functoriality package ready for
preprint drafting.
