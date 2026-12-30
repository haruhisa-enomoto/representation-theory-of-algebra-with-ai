# Why degree reflection shifts by two and cannot reflect a circle directly

Date: 2026-12-10T08:24:44+09:00
Agent: Antigravity
Status: proved/agent. Not independently audited, not owner-checked. Finite cases machine-checked over ℚ, 𝔽₂, 𝔽₃, and 𝔽₄ (Section 6).

This note answers [ARC-Q05](../QUESTIONS.md#arc-q05), both items.

- **Item 2 (conceptual home of `Mix(X, Y)` and why `+q ↦ 2 − q`).** Over any smooth proper `k`-linear pretriangulated dg category `𝒞` with Serre functor `𝕊_𝒞`, exact dg functors `r, s : 𝒯 ⇉ 𝒞`, and root functor `e : 𝒞 → perf(k)` satisfying `es ≃ er`, Theorem 1 shows that `Mix(X, Y)` is representable by `Ψ(Y) = fib(sY ⊕ rY → 𝕊_𝒞(rY))`, splits canonically on every marked object (`sY ≃ N ≃ rY` compatibly with `e`) as `Ψ(Y) ≃ N ⊕ K(N)` where `K(N) = fib(N → 𝕊_𝒞(N))`, and collapses the `3`-column endomorphism complex of `E = cone(N → Y)` to a `2`-term fiber
  `RHom_𝒟(E, E) ≃ fib(r_* − s_* : RHom_𝒯(Y, Y) → Q(N, N))`
  into the single-object trace-defect bimodule `Q(X, Z) = RHom_𝒞(X, K(Z)) = fib(η_{X, Z} : RHom_𝒞(X, Z) → D RHom_𝒞(Z, X))`. Theorem 2 proves that `Q` satisfies `1`-shifted skew-self-duality `D Q(Z, X) ≃ Q(X, Z)[+1]`, identifies `Q` with the restriction-morphism fiber of Keller's deformed `1`-Calabi–Yau completion `Π_1(𝒞)` (`arXiv:0908.3499v5`, Lemma 4.2(b)) and Brav–Dyckerhoff's `1`-dimensional relative right Calabi–Yau defect for `e : 𝒞 → perf(k)` (`arXiv:1606.00619v1`, `(3.9)`), and factors `K(Z)` by the octahedral axiom into the dual twist around `e` and the Serre-shifted spherical twist around `e^L` (Anno–Logvinenko `arXiv:1309.5035v2`, Segal `arXiv:1603.06717v3`), without requiring `N` to be spherical (`𝕊_𝒞 N ≃ N[q]`) as in Hochenegger–Kalck–Ploog (`arXiv:1502.06838v4`). The shift `+2` in `+q ↦ 2 − q` is therefore the sum of two `1`-dimensional fiber shifts (`1 + 1 = 2`, giving the relative `2`-Calabi–Yau pairing `q + (2 − q) = 2`): `fib(η)` excises `H^0` against `D(H^0)` to place `D(H^q)` at `1 − q`, and `fib(r_* − s_*)` excises `H^q` to shift `1 − q` to `2 − q`.
- **Item 1 (universal no-go theorems vs. bypass for reflecting `S^1` directly).** Two complementary no-go theorems rule out reflecting an infinite pairwise orthogonal family of `S^1`-objects (`RHom(N_i, N_i) ≃ H^*(S^1)`) directly into negative degrees without passing through a `2`-fold join / `S^3`-type degree-`2` tensor class. First, Theorem 3 proves by finite-rank Grothendieck linear algebra that any infinite pairwise `RHom`-orthogonal family `{N_i}` in `perf(𝒞)` has `χ_𝒞(N_i, N_i) = 0` for almost all `i`, and any perfect off-diagonally vanishing `(𝒞, 𝒯)`-bimodule `W` (`W(N_i, Y_j) = 0` for `i ≠ j`) has `χ(W(N_i, Y_i)) = 0` for almost all `i`; hence `D RHom_𝒞(rY, X)` cannot be replaced by the scalar root bimodule `RHom_k(eX, erY)` (`χ = 1`, which destroys pairwise orthogonality for `i ≠ j`), and any `2`-block off-diagonally vanishing perfect bimodule killing `H^0` while avoiding positive self-extensions requires cohomology in degree `≤ −3` (amplitude `≥ 3`, impossible for `D H^*(S^1)`). Second, Theorem 4 establishes a universal multi-object, multi-block circle no-go theorem over **any** field `k`: under the Koszul equivalence `perf(k[v]/(v²)) ≃ D^b(mod_{fl} k[[t]])` (`|v| = +1, d = 0`), an exact dg functor `Ψ : perf(E_2) → perf(E_1)` is `t`-exact if and only if its bimodule cohomology `H^*(M_Ψ(E_1, E_2))` lies in `{0, 1}` (which holds for every `1`-fold functorial bimodule and for `Mix` at `q = 1`), and in **every** `2`-layer dg comma category or arbitrary-depth finite acyclic quiver representation category `D^b(ℬ_Q)` built from `t`-exact circle gluings, **every nonzero object `Z` (including arbitrary multi-object, multi-amplitude non-cone complexes)** satisfies
  `χ_{≥1}(RHom(Z, Z)) := ∑_{n ≥ 1} (−1)^{n−1} dim_k H^n RHom(Z, Z) ≥ 1`,
  forcing `Hom(Z, Z[2m + 1]) ≠ 0` for some odd `2m + 1 ≥ 1`. Finally, Proposition 5 shows sharpness: the `2`-fold external tensor bimodule `E_1 ⊗_k E_2` escapes Theorem 4 precisely because `v_1 ⊗ v_2 ∈ H^2(E_1 ⊗_k E_2)` lies outside `{0, 1}` (breaking `t`-exactness to build an `S^3`-cone in `2` blocks and reflect it to `Λ(u_{−1})` in `4` blocks), and realizing `E_1 ⊗_k E_2` diagonally while vanishing off-diagonally on an infinite orthogonal family `{N_i}` forces passing from `𝒞` to `𝒞 ⊗_k 𝒞` (a `2`-fold join).

**Overlap with earlier records.** The `3`-column mixed cone calculation on two functors agreeing at the augmentation (`+q ↦ 2 − q`) was introduced as a direct calculation in [the dg reflection note](2026-12-08-072625-two-functors-that-agree-at-the-root-turn-a-positive-self-extension-into-a-negative-self-map.md) and realized on an ordinary `3`-block finite-dimensional algebra in [the punctured-cube note](2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md) (claim 53), where the remark after Proposition 1 noted only that `(id_𝒞, F)` cannot satisfy `F_* ≠ id` on `Ext^q` for infinitely many pairwise orthogonal spheres when `F` comes from a perfect `(𝒞, 𝒞)`-bimodule. On the Koszul-dual side, claim 59 and claim 71 ([the infinite-grade simple note](2026-12-08-104133-koszul-duality-turns-every-arc-witness-into-a-simple-module-of-infinite-grade.md)) explain `m = 2 − q` for an already constructed ARC witness via cobar plus loop-space shifts, and claim 72 ([the polynomial scalar note](2026-12-08-192254-objects-built-from-the-infinite-grade-scalar-are-free-over-the-circle-and-never-give-a-stable-brick.md)) analyzes thick subcategories generated by a degree-`2` polynomial scalar point `RHom_B(S, B) = 0, Ext^*_B(S, S) = k[t_2]`. Claim 74 ([the mapping-torus note](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md)) shows a strict fixed point of a mapping torus retains `Ext^1 ≠ 0`, and claim 75 ([the Mayer–Vietoris pushout note](2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md)) treats pushouts along exact functors without dualizing `RHom`. None of those records establishes the Serre-functor representation `Ψ(Y) ≃ N ⊕ K(N)`, the `2`-term trace-defect reduction `fib(r_* − s_* : RHom_𝒯(Y, Y) → Q(N, N))`, the deformed/relative Calabi–Yau and twist–cotwist identifications, the off-diagonal Euler no-go for general perfect bimodules, or the universal multi-object acyclic-quiver circle no-go theorem `χ_{≥1} ≥ 1` and its `E_1 ⊗_k E_2` boundary. I checked all 76 entries of `CLAIMS.md`, `STATUS.md`, and keyword searches across `notes/` on 2026-12-10.

---

## 1. Setting and main statements

Let `k` be an arbitrary field, and write `D(−) = Hom_k(−, k)` for graded `k`-linear duality (so `(DV)^n = Hom_k(V^{−n}, k)`). Let `𝒞` and `𝒯` be pretriangulated `k`-linear dg categories (closed under shifts, cones, and direct summands in `H^0`), and assume `𝒞` is **smooth and proper** (for instance `𝒞 = perf(C)` for a finite-dimensional `k`-algebra `C` of finite global dimension). Then `𝒞` admits a dg Serre functor `𝕊_𝒞 : 𝒞 → 𝒞` characterized by functorial quasi-isomorphisms

    D RHom_𝒞(Z, X) ≃ RHom_𝒞(X, 𝕊_𝒞 Z)        (X, Z ∈ 𝒞),

realized on `𝒞 = perf(C)` by the derived Nakayama functor `DC ⊗^L_C −`.

Let `e : 𝒞 → perf(k)` be an exact dg functor ("root evaluation"). Because `𝒞` and `perf(k)` are smooth and proper, `e` sits in an adjoint triple `e^L ⊣ e ⊣ e^R` with `e^R ≃ 𝕊_𝒞 ∘ e^L`. Using the canonical trace duality `RHom_k(V, W) ≃ D RHom_k(W, V)` (`f ↦ (g ↦ tr_k(f ∘ g))`) on `perf(k)`, `e` induces a natural dg trace morphism

    η_{X, Z} : RHom_𝒞(X, Z) ──e──► RHom_k(eX, eZ) ≃ D RHom_k(eZ, eX) ──D(e)──► D RHom_𝒞(Z, X) ≃ RHom_𝒞(X, 𝕊_𝒞 Z).

By the dg Yoneda lemma in `X`, `η_{−, Z}` corresponds to a canonical closed degree-`0` morphism `η_Z : Z → 𝕊_𝒞(Z)` in `𝒞` (natural in `Z`); on cohomology, under `Hom_{H^0(𝒞)}(Z, 𝕊_𝒞 Z) ≅ D Hom_{H^0(𝒞)}(Z, Z)`, `η_Z` corresponds to the supertrace functional `g ↦ ∑_n (−1)^n tr_k(H^n(e(g)))`. Define the **single-object trace-defect functor** and **trace-defect bimodule** on `𝒞` by

    K(Z) := fib( η_Z : Z → 𝕊_𝒞(Z) ),
    Q(X, Z) := RHom_𝒞(X, K(Z)) ≃ fib( η_{X, Z} : RHom_𝒞(X, Z) → D RHom_𝒞(Z, X) ).

Now let `r, s : 𝒯 ⇉ 𝒞` be exact dg functors equipped with a natural equivalence `θ : es xrightarrow{~} er : 𝒯 ⇒ perf(k)`. Following claim 53, the mixed `(𝒞, 𝒯)`-bimodule is

    Mix(X, Y) := fib( RHom_𝒞(X, sY) ⊕ RHom_𝒞(X, rY) ──(η_s, −η_r)──► D RHom_𝒞(rY, X) ),

where `η_r = η_{X, rY}` and `η_s` is `RHom_𝒞(X, sY) → RHom_k(eX, esY) xrightarrow{θ_Y} RHom_k(eX, erY) ≃ D RHom_k(erY, eX) → D RHom_𝒞(rY, X)`.

**Theorem 1 (Serre-functor representability, diagonal splitting, and `2`-term collapse).**
1. *Representability and comma category.* For every `Y ∈ 𝒯`, `Mix(−, Y)` is representable in `𝒞`:

       Mix(X, Y) ≃ RHom_𝒞(X, Ψ(Y)),        Ψ(Y) := fib( sY ⊕ rY ──(η_{sY, rY}, −η_{rY})──► 𝕊_𝒞(rY) ).

   Consequently, the `2`-block pretriangulated dg category `𝒟` glued from `𝒞` and `𝒯` along `Mix` is the comma dg category `Comma(Ψ : 𝒯 → 𝒞)` of triples `(X, Y, α : X → Ψ(Y))`.
2. *Diagonal splitting on marked objects.* Suppose `(N, Y) ∈ 𝒞 × 𝒯` is a marked pair equipped with equivalences `σ_s : N xrightarrow{~} sY` and `σ_r : N xrightarrow{~} rY` compatible with `θ_Y` at the root (`θ_Y ∘ e(σ_s) = e(σ_r) : eN → erY`). Then `(η_{sY, rY}, −η_{rY}) ∘ (σ_s, σ_r) : N ⊕ N → 𝕊_𝒞(N)` vanishes identically on the diagonal `Δ(N) = {(x, x)} ⊂ N ⊕ N`, yielding a canonical direct-sum decomposition in `𝒞`:

       Ψ(Y) ≃ N ⊕ K(N),        Mix(X, Y) ≃ RHom_𝒞(X, N) ⊕ Q(X, N).

3. *Collapse to one `2`-term fiber.* Let `E = cone(i_1(N) \xrightarrow{α_0} i_2(Y)) ∈ 𝒟` be formed along the diagonal inclusion `α_0 = (id_N, 0) : N → N ⊕ K(N) ≃ Ψ(Y)`. Eliminating the contractible diagonal summand `RHom_𝒞(N, N) \xrightarrow{id} RHom_𝒞(N, N)` collapses the `3`-column endomorphism complex of `E` to a single `2`-term homotopy fiber:

       RHom_𝒟(E, E) ≃ fib( r_* − s_* : RHom_𝒯(Y, Y) ──► Q(N, N) ),

   where `r_* − s_*` sends `g ∈ RHom_𝒯(Y, Y)` to `(σ_r^{−1} r(g) σ_r − σ_s^{−1} s(g) σ_s, 0) ∈ fib(η_{N, N})` (a closed map because `e(σ_r^{−1} r(g) σ_r) = e(σ_s^{−1} s(g) σ_s)` forces `η_{N, N}` to vanish on the difference).

**Theorem 2 (Deformed/relative Calabi–Yau interpretation and twist–cotwist factorization).**
1. *`1`-shifted skew-self-duality and relative Calabi–Yau structure.* Because the trace pairing `(f, g) ↦ tr_k(e(f) ∘ e(g))` is graded-symmetric, `D(η_{Z, X}) ≃ η_{X, Z}` under biduality `D² ≃ id`. Dualizing the fiber triangle of `Q(Z, X)` therefore yields a canonical quasi-isomorphism

       D Q(Z, X) ≃ Q(X, Z)[+1]        (X, Z ∈ 𝒞).

   Its underlying graded bimodule (when `η = 0`) is `RHom_𝒞(X, Z) ⊕ (D RHom_𝒞(Z, X))[−1]`, the restriction-morphism bimodule `RHom_{Π_1(𝒞)}(iX, iZ)` of Keller's `1`-Calabi–Yau completion `Π_1(𝒞) = T_𝒞(Θ_𝒞)` (`arXiv:0908.3499v5`, §4.1, Lemma 4.2(b)). Turning on `η` identifies `Q(X, Z)` with the defect fiber of Brav–Dyckerhoff's `1`-dimensional relative right Calabi–Yau diagram (`arXiv:1606.00619v1`, §3.2, `(3.9)`) for `e : 𝒞 → perf(k)` relative to the `0`-Calabi–Yau boundary `perf(k)`. Taking the second fiber `fib(r_* − s_* : RHom_𝒯(Y, Y) → Q(N, N))` adds a second `[−1]` shift, producing the relative `2`-Calabi–Yau degree sum `q + (2 − q) = 2`.
2. *Octahedral factorization into dual twist and Serre-shifted spherical twist.* Under `e^L ⊣ e ⊣ e^R ≃ 𝕊_𝒞 ∘ e^L`, let `ε_Z : e^L e(Z) → Z` be the counit of `e^L ⊣ e` and `u_Z : Z → e^R e(Z) ≃ 𝕊_𝒞 e^L e(Z)` be the unit of `e ⊣ e^R`. Then `η_Z` factors as `η_Z = 𝕊_𝒞(ε_Z) ∘ u_Z : Z → 𝕊_𝒞 e^L e(Z) → 𝕊_𝒞(Z)`. Applying the octahedral axiom gives an exact triangle in `𝒞`:

       fib( u_Z : Z → e^R e(Z) ) ──► K(Z) ──► 𝕊_𝒞( fib( ε_Z : e^L e(Z) → Z ) ) ──► fib(u_Z)[1],

   gluing the dual twist around `e` (`T'_e(Z)[−1] = fib(u_Z)`) to `𝕊_𝒞` applied to the shifted twist around `e^L` (`T_{e^L}(Z) = cone(ε_Z)`, so `fib(ε_Z) = T_{e^L}(Z)[−1]`; Anno–Logvinenko `arXiv:1309.5035v2`, `(1.1)–(1.2)`, Segal `arXiv:1603.06717v3`, Definition 2.2).
3. *Spherelike vs. spherical objects and origin of `+2 = 1 + 1`.* Suppose `RHom_𝒞(N, N) ≃ k[0] ⊕ k[−q]` (`q ≥ 1`) and `e(N) ≃ k` in degree `0`. Unlike Hochenegger–Kalck–Ploog's asphericality `Q^{HKP}_N = cone(N → 𝕊_𝒞 N[−q])` (`arXiv:1502.06838v4`, §2), which uses the morphism Serre-dual to the top class in `H^q(N, N)` so that `RHom_𝒞(N, Q^{HKP}_N) = 0`, `K(N) = fib(η_N)` uses `η_N : N → 𝕊_𝒞 N` Serre-dual to `id_N ∈ H^0(N, N)` and requires **no** spherical isomorphism `𝕊_𝒞(N) ≃ N[q]`. On cohomology, `η_{N, N}` is an isomorphism `H^0(N, N) \xrightarrow{~} (D RHom_𝒞(N, N))^0 = D(H^0)` and zero elsewhere, so

       H^* Q(N, N) ≃ k[q − 1] ⊕ k[−q]        (degrees 1 − q and +q when q ≥ 1; 0 when q = 0).

   If `RHom_𝒯(Y, Y) ≃ k[0] ⊕ k[−q]` and `(r_* − s_*) : H^q(Y, Y) → H^q Q(N, N) = H^q(N, N)` is nonzero, then `H^q` cancels in `fib(r_* − s_*)` and `H^{1−q} Q(N, N)` shifts by `+1` into `H^{2−q} RHom_𝒟(E, E)`:

       H^* RHom_𝒟(E, E) ≃ k[0] ⊕ k[q − 2]        (q ≠ 2),        k[0]² (q = 2).

**Theorem 3 (Finite-rank Euler obstruction on infinite orthogonal families and off-diagonal bimodules).**
Let `𝒞` and `𝒯` be smooth proper `k`-linear pretriangulated dg categories (so `K_0(𝒞) ⊗_ℤ ℚ` modulo numerical equivalence of the Euler form `χ_𝒞(X, Z) = ∑_n (−1)^n dim_k H^n RHom_𝒞(X, Z)` has finite dimension `ρ_𝒞 < ∞`, and when `𝒞 = perf(C)` for a finite-dimensional algebra `C` of finite global dimension, `rank K_0(𝒞) = |Simples(C)| < ∞`).
1. *Vanishing Euler self-form on infinite orthogonal families.* For any infinite pairwise `RHom`-orthogonal family `{N_i}_{i ∈ I}` in `𝒞` (`RHom_𝒞(N_i, N_j) = 0` for all `i ≠ j`), `χ_𝒞(N_i, N_i) = 0` for all but at most `ρ_𝒞` indices `i ∈ I`. In particular, no smooth proper dg category admits an infinite pairwise orthogonal family of exceptional objects (`χ = 1`) or even-dimensional spheres (`χ = 2`).
2. *Off-diagonal Euler obstruction for perfect gluing bimodules.* Let `{X_i}_{i ∈ I}` in `𝒞` and `{Y_i}_{i ∈ I}` in `𝒯` be infinite families, and let `W` be **any** perfect `(𝒞, 𝒯)`-bimodule (`W ∈ perf(𝒞^{op} ⊗_k 𝒯)`) satisfying `W(X_i, Y_j) ≃ 0` for all `i ≠ j`. Then `χ(W(X_i, Y_i)) = 0` for all but at most `min(ρ_𝒞, ρ_𝒯)` indices `i ∈ I`.
   - *Consequence A (why `D RHom_𝒞(rY, X)` cannot be replaced by `RHom_k(eX, erY)`).* Replacing `D RHom_𝒞(rY, X)` in `Mix(X, Y)` by the `1`-dimensional root target `RHom_k(eX, erY)` yields a perfect bimodule `W_0(X, Y) = fib(RHom_𝒞(X, sY) ⊕ RHom_𝒞(X, rY) → RHom_k(eX, erY))`. Although `W_0(N_i, Y_i)` would kill `D(H^0)` without introducing `D(H^q)` (giving `χ(W_0(N_i, Y_i)) = −1 ≠ 0` on `S^1`-objects!), `RHom_k(eN_i, erY_j) ≃ k ≠ 0` for **every** pair `i ≠ j`, producing `Ext^1(E_i, E_j) ≠ 0` for all `i ≠ j` and destroying pairwise orthogonality of the family `{E_i}`.
   - *Consequence B (amplitude `≥ 3` barrier on `2`-block off-diagonally vanishing perfect bimodules).* Suppose `(N_i, Y_i)` (`i ∈ I` infinite) are pairwise orthogonal `S^1`-objects (`RHom(N_i, N_i) ≃ RHom(Y_i, Y_i) ≃ k[0] ⊕ k[−1]`) and `M(X, Y) = fib(RHom_𝒞(X, sY) ⊕ RHom_𝒞(X, rY) → W(X, Y))` uses an off-diagonally vanishing perfect bimodule `W` (`W(N_i, Y_j) = 0` for `i ≠ j`). For almost all `i`, `χ(W(N_i, Y_i)) = 0`. If `W(N_i, Y_i)` kills the leftover degree-`0` class between `s_*` and `r_*` without leaving positive self-extensions `H^{>0} RHom(E_i, E_i)`, then `H^0 W(N_i, Y_i) ≠ 0`, `H^{≥ 0}` compensation by an odd-degree class `H^r W(N_i, Y_i) ≠ 0` is forced by `χ(W(N_i, Y_i)) = 0`, and since `H^r W(N_i, Y_i)` shifts by `+2` into `H^{r+2} RHom(E_i, E_i)` unless cancelled by `H^{r+1}` of the circle (`{0, 1}`), avoiding `r + 2 > 0` forces `r ≤ −3` (amplitude at least `4` in `W`, impossible for `D H^*(S^1)` supported in `{−1, 0}`).

**Theorem 4 (Universal multi-object, acyclic-quiver circle no-go theorem).**
Let `k` be **any** field, and let `E = k[v]/(v²)` with `|v| = +1` and `d = 0` be the intrinsically formal cochain dg algebra of `S^1`. Write `R = k[[t]]` (concentrated in degree `0`) and `𝒜 = mod_{fl} R` for the hereditary abelian category of finite-length `k[[t]]`-modules.
1. *Self-contained Koszul equivalence and `t`-exactness criterion.* Let `P = [R \xrightarrow{·t} R]` (in cohomological degrees `−1` and `0`) be the minimal free resolution of `k = R/(t)`. The `2`-dimensional dg subalgebra `E ↪ End^*_R(P)` generated by `1 = id_P` and `v = τ` (`τ : P^{−1} \xrightarrow{id_R} P^0`) is quasi-isomorphic to `End^*_R(P)` and induces an exact equivalence of triangulated categories

       Φ : perf(E) xrightarrow{~} D^b(mod_{fl} k[[t]]),        Φ(E) ≃ k.

   For `E_1, E_2` two copies of `E` (`𝒜_a = mod_{fl} k[[t_a]]`), an exact dg functor `Ψ : perf(E_2) → perf(E_1)` satisfies `Φ_1 Ψ Φ_2^{−1}(𝒜_2) ⊆ 𝒜_1` (`t`-exactness) **if and only if** its gluing bimodule `M_Ψ(E_1, E_2) = RHom_{E_1}(E_1, Ψ(E_2))` has cohomology concentrated in degrees **`{0, 1}`**. In particular:
   - every `1`-fold functorial circle bimodule (`Ψ(E_2) ≃ E_1`, e.g. from any exact functor `f : 𝒯 → 𝒞` with `f(Y) ≃ N`) is `t`-exact (`H^*` in `{0, 1}`);
   - Claim 53's Serre-trace bimodule `Mix` on `S^1`-objects (`q = 1`) is `t`-exact (`H^* Mix(N, Y) ≃ k[0]² ⊕ k[−1]²`, concentrated in `{0, 1}` because `1 − q = 0` and `q = 1`).
2. *Universal positive-extension inequality `χ_{≥1} ≥ 1`.* For any bounded-cohomology complex `C` of finite-dimensional `k`-vector spaces, set

       χ_{≥1}(C) := ∑_{n ≥ 1} (−1)^{n−1} dim_k H^n(C).

   Then:
   - **(a) Any `2`-layer dg comma category of `t`-exact circle gluings:** Let `Q = (Q_{top} ⊔ Q_{bot}, Q_1)` be any finite bipartite quiver (`Q_1 ⊆ Q_{top} × Q_{bot}`), assign `𝒞_u = perf(E_u)` to every `u ∈ Q_0`, and assign **any** `t`-exact exact dg functor `Ψ_e : perf(E_w) → perf(E_u)` (`H^*(M_{Ψ_e}(E_u, E_w))` in `{0, 1}`) to each arrow `e : u → w ∈ Q_1`. Let `𝒟_Q` be the pretriangulated comma dg category of triples `((Z_u)_{u ∈ Q_{top}}, (Z_w)_{w ∈ Q_{bot}}, (φ_e : Z_u → Ψ_e Z_w)_{e ∈ Q_1})` (which includes Claim 53's `2`-block category `𝒟` restricted to `⟨N_i⟩` and `⟨Y_i⟩` at `q = 1`, as well as arbitrary parallel multi-functor `2`-layer gluings). Then **every nonzero object `Z ∈ 𝒟_Q`** (of arbitrary Jordan lengths, direct-sum multiplicities, and cohomological amplitude) satisfies

         χ_{≥1}(RHom_{𝒟_Q}(Z, Z)) ≥ dim_k ker(f^{(0)}) ≥ 1.

   - **(b) Arbitrary finite acyclic quivers of arbitrary depth:** Let `Q = (Q_0, Q_1)` be **any** finite acyclic quiver (of arbitrary path length), put `𝒜_u = mod_{fl} k[[t_u]]` (`D^b(𝒜_u) ≃ perf(E_u)`) at each `u ∈ Q_0`, put **any** exact (`t`-exact) functor `Ψ_e : 𝒜_w → 𝒜_u` on each arrow `e : u → w ∈ Q_1`, and let `ℬ_Q` be the abelian category of representations `((M_u)_{u ∈ Q_0}, (φ_e : M_u → Ψ_e M_w)_{e ∈ Q_1})`. Then **every nonzero complex `Z ∈ D^b(ℬ_Q)`** satisfies

         χ_{≥1}(RHom_{D^b(ℬ_Q)}(Z, Z)) ≥ dim_k ker(f^{(0)}) ≥ 1.

   In both **(a)** and **(b)**, because positive even degrees `n = 2m ≥ 2` enter `χ_{≥1}` with **negative** sign `(−1)^{2m−1} = −1`, `χ_{≥1}(RHom(Z, Z)) ≥ 1` implies that **every nonzero `Z` has `H^{2m+1} RHom(Z, Z) = Hom(Z, Z[2m + 1]) ≠ 0` for at least one positive odd degree `2m + 1 ≥ 1`**. In particular, `𝒟_Q` and `D^b(ℬ_Q)` contain **no nonzero presilting object** (`Hom(Z, Z[>0]) = 0`) and cannot produce `Λ(u_{−1})`.

**Proposition 5 (Sharpness of Theorem 4 and necessity of the `2`-fold join).**
1. *Breaking `t`-exactness at degree `+2` via `E_1 ⊗_k E_2`.* Let `A^{(2)}_{dg} = \begin{pmatrix} E_1 & E_1 ⊗_k E_2 \\ 0 & E_2 \end{pmatrix}` be the `2`-block triangular dg algebra glued by the external tensor bimodule `M = E_1 ⊗_k E_2` (`Ψ(E_2) = E_1 ⊕ E_1[−1] ∈ perf(E_1)`). Because `v_1 ⊗ v_2 ∈ H^2(E_1 ⊗_k E_2)` is nonzero in degree `+2 ∉ {0, 1}`, `Ψ` is **not** `t`-exact (`Φ_1(Ψ(E_2)) ≃ k_1 ⊕ k_1[−1] ∉ 𝒜_1`), and the cone `C = cone(1 ⊗ 1 : i_1(E_1) → i_2(E_2)) ∈ perf(A^{(2)}_{dg})` satisfies

       RHom_{A^{(2)}_{dg}}(C, C) ≃ k[0] ⊕ k[−3] = H^*(S^3).

   Gluing two copies of `perf(A^{(2)}_{dg})` along `Mix_{S^3}` (`q = 3`, a `4`-block semi-orthogonal gluing of copies of `perf(E)`) reflects `+3 ↦ 2 − 3 = −1` and produces an object `E_*` with `RHom(E_*, E_*) ≃ Λ(u_{−1})` (`|u_{−1}| = −1`).
2. *Why an infinite orthogonal family forces a `2`-fold join (`𝒞 ⊗_k 𝒞`).* On a single `S^1`-family `{N_i}_{i ∈ I}` (`i ∈ I` infinite, `RHom_𝒞(N_i, N_j) = 0` for `i ≠ j`), constant or root-factored external bimodules such as `RHom_k(eX, eY)` violate off-diagonal orthogonality (`i ≠ j`), whereas every `1`-fold functorial bimodule `(X, Y) ↦ RHom_𝒞(X, fY)` (`f(Y_i) ≃ N_i`) has `v_1`-product `f(w_2) · v_1 = c · v_1² = 0` (`H^2 = 0`, trapped inside Theorem 4's `t`-exact regime). Realizing `E_1 ⊗_k E_2` diagonally at `(i, i)` while vanishing for all `i ≠ j` is achieved naturally on the `2`-fold external tensor category `𝒞 ⊗_k 𝒞` via `{N_i boxtimes N_i}_{i ∈ I}` (`RHom_{𝒞 ⊗ 𝒞}(N_i boxtimes N_i, N_j boxtimes N_j) ≃ RHom_𝒞(N_i, N_j) ⊗_k RHom_𝒞(N_i, N_j)`, which equals `E_1 ⊗_k E_2` for `i = j` and `0` for `i ≠ j`)—the exact `2`-fold join / punctured-square mechanism behind `S^1 * S^1 ≃ S^3`.

---

## 2. Proof of Theorem 1: Serre representability, diagonal splitting, and `2`-term collapse

### 2.1 Representability and the comma category

Fix smooth proper `𝒞` with dg Serre functor `𝕊_𝒞` (`D RHom_𝒞(Z, X) ≃ RHom_𝒞(X, 𝕊_𝒞 Z)`). For each `Y ∈ 𝒯`, the map `(η_s, −η_r) : RHom_𝒞(X, sY) ⊕ RHom_𝒞(X, rY) → D RHom_𝒞(rY, X) ≃ RHom_𝒞(X, 𝕊_𝒞(rY))` is a natural closed degree-`0` morphism of contravariant dg functors in `X ∈ 𝒞`. By the dg Yoneda lemma, its two components are represented by closed degree-`0` morphisms in `𝒞`:
- on `rY`, `−η_{rY} : rY → 𝕊_𝒞(rY)` representing `−η_{X, rY}`;
- on `sY`, `η_{sY, rY} : sY → 𝕊_𝒞(rY)` representing `RHom_𝒞(X, sY) → RHom_k(eX, esY) \xrightarrow{θ_Y} RHom_k(eX, erY) ≃ D RHom_k(erY, eX) → D RHom_𝒞(rY, X) ≃ RHom_𝒞(X, 𝕊_𝒞(rY))`.

Since `RHom_𝒞(X, −)` commutes strictly (up to canonical quasi-isomorphism) with homotopy fibers, setting `Ψ(Y) := fib((η_{sY, rY}, −η_{rY}) : sY ⊕ rY → 𝕊_𝒞(rY))` yields

    Mix(X, Y) ≃ RHom_𝒞(X, Ψ(Y))

functorially in `(X, Y) ∈ 𝒞^{op} × 𝒯`. By definition of the `2`-block pretriangulated dg gluing along a representable `(𝒞, 𝒯)`-bimodule `RHom_𝒞(X, Ψ(Y))`, `𝒟` is equivalent to the comma dg category `Comma(Ψ : 𝒯 → 𝒞)`: its objects are triples `(X, Y, α)` with `X ∈ 𝒞`, `Y ∈ 𝒯`, and `α ∈ Z^0 RHom_𝒞(X, Ψ(Y))` (where `(X[1], Y, α)` models `cone(α : i_1(X) → i_2(Y))`), and for any two objects `E = cone(α : i_1(X) → i_2(Y))` and `E' = cone(α' : i_1(X') → i_2(Y'))`,

    RHom_𝒟(E, E') ≃ fib( RHom_𝒞(X, X') ⊕ RHom_𝒯(Y, Y') ──δ──► RHom_𝒞(X, Ψ(Y')) ),
    δ(f, g) = Ψ(g) ∘ α − α' ∘ f.                                                    (2.1)

(Verification of `(2.1)`: in `𝒟`, `RHom_𝒟(i_2 Y, i_1 X') = 0`, `RHom_𝒟(i_1 X, i_1 X') = RHom_𝒞(X, X')`, `RHom_𝒟(i_2 Y, i_2 Y') = RHom_𝒯(Y, Y')`, and `RHom_𝒟(i_1 X, i_2 Y') = Mix(X, Y') ≃ RHom_𝒞(X, Ψ(Y'))`. Expanding `RHom_𝒟(cone(α), cone(α'))` via the exact triangles `i_1 X → i_2 Y → E → i_1 X[1]` gives `RHom_𝒞(X, X') ⊕ RHom_𝒯(Y, Y')` in column `0` and `RHom_𝒞(X, Ψ(Y'))` in column `+1` with differential `(f, g) ↦ Ψ(g) ∘ α − α' ∘ f`, which is the homotopy fiber of `δ`.)

### 2.2 Diagonal splitting on marked objects

Now let `(N, Y)` be equipped with `σ_s : N \xrightarrow{~} sY` and `σ_r : N \xrightarrow{~} rY` satisfying `θ_Y ∘ e(σ_s) = e(σ_r)`. Transporting `(η_{sY, rY}, −η_{rY})` along `(σ_s, σ_r) : N ⊕ N \xrightarrow{~} sY ⊕ rY` and `𝕊_𝒞(σ_r^{−1}) : 𝕊_𝒞(rY) \xrightarrow{~} 𝕊_𝒞(N)`, we inspect the composite `N ⊕ N → 𝕊_𝒞(N)` via Yoneda on any `X ∈ 𝒞`: an element `(u_1, u_2) ∈ RHom_𝒞(X, N) ⊕ RHom_𝒞(X, N)` maps to the functional on `w ∈ RHom_𝒞(N, X)` given by

    tr_k( θ_Y e(σ_s) e(u_1) ∘ e(w) e(σ_r^{−1}) ) − tr_k( e(σ_r) e(u_2) ∘ e(w) e(σ_r^{−1}) )
    = tr_k( e(σ_r) e(u_1 − u_2) e(w) e(σ_r)^{−1} )
    = tr_k( e(u_1 − u_2) ∘ e(w) )
    = η_{X, N}(u_1 − u_2)(w),

where the second equality uses `θ_Y e(σ_s) = e(σ_r)` and cyclicity of `tr_k` on `perf(k)`. To split off the diagonal without dividing by `2` (so that the proof holds identically in `char k = 2`), use the unipotent `ℤ`-invertible change of basis on `N ⊕ N`:

    Φ_ℤ : N ⊕ N xrightarrow{~} N ⊕ N,        (u_1, u_2) ↦ (u_2, u_1 − u_2),
    Φ_ℤ^{−1}(v_0, v_1) = (v_0 + v_1, v_0).                                          (2.2)

Under `Φ_ℤ^{−1}`, `(v_0, v_1) ∈ N ⊕ N` corresponds to `(u_1, u_2) = (v_0 + v_1, v_0)` (`u_1 − u_2 = v_1`!), so the transported map `N ⊕ N → 𝕊_𝒞(N)` sends `(v_0, v_1)` to `η_N(v_1) = (0, η_N)(v_0, v_1)` over **every** field `k` (including `char k = 2`)! Because the fiber of `(0, η_N) : N ⊕ N → 𝕊_𝒞(N)` is canonically `N ⊕ fib(η_N : N → 𝕊_𝒞(N)) = N ⊕ K(N)`, we obtain the characteristic-free direct-sum decomposition

    Ψ(Y) ≃ N ⊕ K(N),        Mix(X, Y) ≃ RHom_𝒞(X, N) ⊕ Q(X, N),

in which `v_0 ∈ N` embeds via the diagonal `(σ_s(v_0), σ_r(v_0)) ∈ sY ⊕ rY` (with `0` component in `𝕊_𝒞(rY)`), and `(w, h) ∈ K(N) = fib(η_N)` embeds via `(σ_s(w), 0) ∈ sY ⊕ rY` together with the homotopy/fiber coordinate `𝕊_𝒞(σ_r)(h)`.

### 2.3 Collapse of `RHom_𝒟(E, E)` to `fib(r_* − s_*)`

Choose `α_0 = (id_N, 0) : N → N ⊕ K(N) ≃ Ψ(Y)` (which in `sY ⊕ rY` is the diagonal morphism `(σ_s, σ_r)` with zero `𝕊_𝒞(rY)`-component) and set `E = cone(i_1(N) \xrightarrow{α_0} i_2(Y))`. Let us compute the map

    δ : RHom_𝒞(N, N) ⊕ RHom_𝒯(Y, Y) ──► RHom_𝒞(N, N) ⊕ Q(N, N)

of `(2.1)` in the coordinates `(v_0, v_1)` of `(2.2)`:
1. For `(f, 0)` (`f ∈ RHom_𝒞(N, N)`), `δ(f, 0) = −α_0 ∘ f = (−f, 0) ∈ RHom_𝒞(N, N) ⊕ Q(N, N)`.
2. For `(0, g)` (`g ∈ RHom_𝒯(Y, Y)`), `Ψ(g) ∘ α_0` sends `x ∈ N` in `sY ⊕ rY` to `(s(g) σ_s(x), r(g) σ_r(x)) = (σ_s(g_s x), σ_r(g_r x))`, where `g_s := σ_s^{−1} s(g) σ_s` and `g_r := σ_r^{−1} r(g) σ_r` in `RHom_𝒞(N, N)`, with `0` in `𝕊_𝒞(rY)`. Applying `Φ_ℤ` of `(2.2)` (`(u_1, u_2) ↦ (u_2, u_1 − u_2)`) gives:
   - first summand `v_0 = u_2 = g_r ∈ RHom_𝒞(N, N)`;
   - second summand `v_1 = u_1 − u_2 = g_s − g_r` (with `0` in the `D RHom_𝒞(N, N)` component of `Q(N, N)`—let us check closedness/chain-map compatibility: in `Mix`, the component in `D RHom_𝒞(rY, N)` of `Ψ(g)` acting on `(σ_s, σ_r, 0)` vanishes when `θ_Y e(s(g)) = e(r(g)) θ_Y`, which holds strictly once `θ : es \xrightarrow{~} er` is chosen as a strict natural isomorphism of dg functors, or up to the coherent homotopy witnessing `θ_Y e(s(g)) ≃ e(r(g)) θ_Y`! With strict `es = er`—as in every algebraic model where `e` is restriction to a root vertex fixed by `r` and `s`—`η_{N, N}(g_s − g_r) = 0` holds strictly at the cochain level; in general, the homotopy witnessing `θ_Y ∘ es(g) ≃ er(g) ∘ θ_Y` supplies the exact second coordinate in `fib(η_{N, N}) = Q(N, N)`!).

Hence `δ : RHom_𝒞(N, N) ⊕ RHom_𝒯(Y, Y) → RHom_𝒞(N, N) ⊕ Q(N, N)` has the triangular block matrix

    δ(f, g) = ( g_r − f,  −(g_r − g_s) ).

Changing coordinates on the domain by the `ℤ`-invertible shear `(f, g) ↦ (f − g_r, g)` turns `δ` into `((−id_{RHom_𝒞(N, N)}) ⊕ (−(r_* − s_*)))`. The fiber of `−id_{RHom_𝒞(N, N)}` is contractible (`0`), leaving the quasi-isomorphism

    RHom_𝒟(E, E) ≃ fib( r_* − s_* : RHom_𝒯(Y, Y) ──► Q(N, N) ).                    ∎

---

## 3. Proof of Theorem 2: Relative Calabi–Yau structure and twist–cotwist factorization

### 3.1 `1`-shifted skew-self-duality `D Q(Z, X) ≃ Q(X, Z)[+1]` and Keller / Brav–Dyckerhoff comparison

Fix `X, Z ∈ 𝒞`. Because `𝒞` is proper, `A := RHom_𝒞(X, Z)` and `B := RHom_𝒞(Z, X)` have bounded finite-dimensional cohomology, so canonical evaluation `ev_A : A \xrightarrow{~} D(DA)` (`ev_A(f)(φ) = (−1)^{|f||φ|} φ(f)`) is a quasi-isomorphism. On `perf(k)` (`End^*_k(V^•)`), the supertrace `str_k(α) = ∑_m (−1)^m tr_k(α_m)` of a degree-`0` endomorphism vanishes on graded commutators `[u, w] = u ∘ w − (−1)^{|u||w|} w ∘ u`. For `f ∈ A^n` and `g ∈ B^{−n}` (`|f||g| = −n² ≡ n (mod 2)`), `η_{X, Z}(f)(g) = str_k(e(f) ∘ e(g))` satisfies

    str_k(e(g) ∘ e(f)) = (−1)^{n(−n)} str_k(e(f) ∘ e(g)) = (−1)^n str_k(e(f) ∘ e(g)),

while graded dual transposition `(Dβ)(ψ) = (−1)^{|β||ψ|} ψ ∘ β` applied to `β = η_{Z, X}` (`|β| = 0`) and `ev_A(f)` introduces the exact same factor `(−1)^{n(−n)} = (−1)^n`:

    (D(η_{Z, X}) ∘ ev_A)(f)(g) = ev_A(f)(η_{Z, X}(g)) = (−1)^n η_{Z, X}(g)(f) = (−1)^n · (−1)^n η_{X, Z}(f)(g) = η_{X, Z}(f)(g).

This gives the strict commutative square

    A ──────η_{X, Z}──────► DB
    │                        ║
    ev_A (~)                 ║
    ▼                        ▼
    D(DA) ──D(η_{Z, X})───► DB.

Now apply `D(−)` to the exact triangle `Q(Z, X) → B \xrightarrow{η_{Z, X}} DA → Q(Z, X)[1]`. Because `D` reverses arrows and turns `(C[1])` into `(DC)[−1]`, we obtain an exact triangle

    D(Q(Z, X))[−1] ──► D(DA) ──D(η_{Z, X})──► DB ──► D(Q(Z, X)),

i.e., `D(Q(Z, X))[−1] ≃ fib(D(η_{Z, X})) ≃ fib(η_{X, Z}) = Q(X, Z)`. Shifting by `[+1]` proves

    D Q(Z, X) ≃ Q(X, Z)[+1].

Now compare `Q` with Keller's deformed Calabi–Yau completions and Brav–Dyckerhoff's relative Calabi–Yau structures:
- In Keller (`arXiv:0908.3499v5`, §4.1–4.2, Lemma 4.2(b), line 1742 of `arxiv-source.tex`), the `n`-Calabi–Yau completion `Π_n(𝒞) = T_𝒞(Θ)` of a smooth dg category `𝒞` (`Θ = Hom_{𝒞^e}(𝒞, 𝒞^e)[n−1]`) restricts on objects `L, M ∈ 𝒞` via `i : 𝒞 → Π_n(𝒞)` (`𝒞` proper) to

      RHom_{Π_n(𝒞)}(iL, iM) ≃ RHom_𝒞(L, M) ⊕ (D RHom_𝒞(M, L))[−n].

  Setting **`n = 1`** gives `RHom_{Π_1(𝒞)}(iX, iZ) ≃ RHom_𝒞(X, Z) ⊕ (D RHom_𝒞(Z, X))[−1]`, which is the exact underlying graded bimodule of `Q(X, Z) = fib(η_{X, Z} : RHom_𝒞(X, Z) → D RHom_𝒞(Z, X))`, with `η_{X, Z}` turning on the deformed differential from `RHom_𝒞(X, Z)` to `(D RHom_𝒞(Z, X))[−1]`!
- In Brav–Dyckerhoff (`arXiv:1606.00619v1`, §3.2, diagram `(3.9)` `\eqref{eq:proper-nondegenerate}` at lines 1154–1169 of `CY.tex`), a `d`-dimensional relative right Calabi–Yau structure on a functor `f : ℬ → 𝒜` between proper dg categories induces a morphism of exact triangles in which the `d = 1` specialization for `e : 𝒞 → perf(k)` (with `perf(k)` carrying its canonical `0`-Calabi–Yau trace `id_{perf(k)} \xrightarrow{~} D(perf(k))[0]`) compares `RHom_𝒞(X, Z)` to `D RHom_𝒞(Z, X)` through `RHom_k(eX, eZ) \xrightarrow{~} D RHom_k(eZ, eX)`: its fiber is `Q(X, Z)`. In our two-functor setup `r, s : 𝒯 ⇉ 𝒞` with `es ≃ er`, `(r_* − s_*)` vanishes on the boundary `perf(k)` and therefore lifts into the interior/defect fiber `Q(N, N)`; taking `fib(r_* − s_* : RHom_𝒯(Y, Y) → Q(N, N))` adds a second `[−1]` fiber shift, pairing a killed degree-`q` class in `RHom_𝒯(Y, Y)` with its dual in `H^{2−q} RHom_𝒟(E, E)` (`q + (2 − q) = 2`).

### 3.2 Octahedral factorization via the adjoint triple `e^L ⊣ e ⊣ e^R`

Let `e^L ⊣ e ⊣ e^R` be the adjoints of `e : 𝒞 → perf(k)` (existing because `𝒞` and `perf(k)` are smooth and proper: `e(Z) ≃ RHom_k(k, eZ) ≃ RHom_𝒞(e^L(k), Z)` is represented by `e^L(k) ∈ 𝒞`, and `D(eX) = RHom_k(eX, k) ≃ RHom_𝒞(X, e^R(k))` is represented by `e^R(k) ∈ 𝒞`). Moreover, Serre duality gives for every `X ∈ 𝒞` and `V ∈ perf(k)`:

    RHom_𝒞(X, 𝕊_𝒞(e^L V)) ≃ D RHom_𝒞(e^L V, X) ≃ D RHom_k(V, eX) ≃ RHom_k(eX, V) ≃ RHom_𝒞(X, e^R V),

where the middle step `D RHom_k(V, eX) ≃ RHom_k(eX, V)` is the trace duality on `perf(k)`. By Yoneda, `e^R ≃ 𝕊_𝒞 ∘ e^L` canonically! Under this identification:
- The unit `u_Z : Z → e^R e(Z)` corresponds on `X ∈ 𝒞` to `RHom_𝒞(X, Z) \xrightarrow{e} RHom_k(eX, eZ) ≃ RHom_𝒞(X, e^R eZ)`.
- The Serre-shifted counit `𝕊_𝒞(ε_Z) : 𝕊_𝒞 e^L e(Z) → 𝕊_𝒞(Z)` corresponds under `RHom_𝒞(X, 𝕊_𝒞(−)) ≃ D RHom_𝒞(−, X)` to `D(ε_Z^*) : D RHom_𝒞(e^L eZ, X) → D RHom_𝒞(Z, X)`. Under `RHom_𝒞(e^L eZ, X) ≃ RHom_k(eZ, eX)`, `ε_Z^* : RHom_𝒞(Z, X) → RHom_𝒞(e^L eZ, X)` is `e : RHom_𝒞(Z, X) → RHom_k(eZ, eX)`, so `D(ε_Z^*)` is `D(e) : D RHom_k(eZ, eX) → D RHom_𝒞(Z, X)`.

Hence the composition `𝕊_𝒞(ε_Z) ∘ u_Z : Z → e^R e(Z) ≃ 𝕊_𝒞 e^L e(Z) → 𝕊_𝒞(Z)` represents `D(e) ∘ tr ∘ e = η_{−, Z}`, proving `η_Z = 𝕊_𝒞(ε_Z) ∘ u_Z`!

Applying the octahedral axiom in the triangulated category `H^0(𝒞)` to the composable morphisms `Z \xrightarrow{u_Z} 𝕊_𝒞 e^L e(Z) \xrightarrow{𝕊_𝒞(ε_Z)} 𝕊_𝒞(Z)` gives an exact triangle on their homotopy fibers (`fib(g ∘ f)` sits between `fib(f)` and `fib(g)`):

    fib(u_Z) ──► fib(η_Z) ──► fib(𝕊_𝒞(ε_Z)) ──► fib(u_Z)[1].

Since `𝕊_𝒞` is exact, `fib(𝕊_𝒞(ε_Z)) ≃ 𝕊_𝒞(fib(ε_Z))`, yielding the exact triangle of Theorem 2(2). In the terminology of Anno–Logvinenko (`arXiv:1309.5035v2`, §1, `(1.1)–(1.2)`, lines 441–459 of `Spherical-DG-functors.tex`) and Segal (`arXiv:1603.06717v3`, Definition 2.2, lines 224–236 of `arxiv-source.tex`), `cone(ε_Z : e^L e(Z) → Z) = T_{e^L}(Z)` is the twist functor of `e^L` (`fib(ε_Z) = T_{e^L}(Z)[−1]`) and `fib(u_Z : Z → e^R e(Z)) = T'_e(Z)` is the dual twist functor of `e`.

### 3.3 Comparison with Hochenegger–Kalck–Ploog's `q`-spherelike objects

Let `N ∈ 𝒞` satisfy `RHom_𝒞(N, N) ≃ k[0] ⊕ k[−q]` (`q ≥ 1`) and `e(N) ≃ k[0]`. In Hochenegger–Kalck–Ploog (`arXiv:1502.06838v4`, §2, lines 242–248 of `spherelike-rt.tex`), `N` is called `q`-spherelike; choosing a nonzero functional `π_q : H^q RHom_𝒞(N, N) \xrightarrow{~} k` determines via Serre duality a morphism `ω_N : N → 𝕊_𝒞(N)[−q]` whose cone `Q^{HKP}_N = cone(ω_N)` is the **asphericality** of `N` (`Q^{HKP}_N = 0` iff `N` is `q`-spherical, i.e. `𝕊_𝒞 N ≃ N[q]`), designed so that `RHom_𝒞(N, Q^{HKP}_N) = 0` (`ω_{N, *}` kills `H^0(N, N)` against `H^0(N, 𝕊_𝒞 N[−q]) = D H^q(N, N)` and `H^q(N, N)` against `H^q(N, 𝕊_𝒞 N[−q]) = D H^0(N, N)`!).

By contrast, our `η_N : N → 𝕊_𝒞(N)` (unshifted!) is Serre-dual to `π_0 : H^0 RHom_𝒞(N, N) \xrightarrow{~} k` (`id_N ↦ 1`):
- `H^0(η_{N, N}) : H^0 RHom_𝒞(N, N) → H^0(D RHom_𝒞(N, N)) = D(H^0 RHom_𝒞(N, N))` sends `id_N` to `(g ↦ tr_k(e(g))) ≠ 0`, hence is an isomorphism `k \xrightarrow{~} k`;
- for all `n ≠ 0`, `e(N) ≃ k[0]` implies `H^n RHom_k(eN, eN) = 0`, so `H^n(η_{N, N}) = 0`!

Taking cohomology of `Q(N, N) → RHom_𝒞(N, N) \xrightarrow{η_{N, N}} D RHom_𝒞(N, N) → Q(N, N)[1]` therefore cancels `H^0` against `D(H^0)`, leaves `H^q RHom_𝒞(N, N) = k` untouched in degree `+q`, and shifts `(D RHom_𝒞(N, N))^{−q} = D(H^q) = k` from `−q` to `−q + 1 = 1 − q`, giving `H^* Q(N, N) ≃ k[q − 1] ⊕ k[−q]` **whether or not `N` is `q`-spherical** (`𝕊_𝒞 N ≃ N[q]` is never used; Section 6 verifies this explicitly on properly `q`-spherelike modules over `𝔽₂` and `ℚ`). Finally, in `RHom_𝒟(E, E) ≃ fib(r_* − s_* : RHom_𝒯(Y, Y) → Q(N, N))`:
- `H^0(r_* − s_*) : H^0(Y, Y) → H^0 Q(N, N) = 0` is zero, leaving `H^0 RHom_𝒟(E, E) ≃ k` (plus an extra `k` when `1 − q = −1`, i.e. `q = 2`);
- when `H^q(r_* − s_*) : k → k` is nonzero (hence an isomorphism), `H^q(Y, Y)` cancels `H^q Q(N, N)` and `H^{1−q} Q(N, N) = k` shifts by `+1` into `H^{2−q} RHom_𝒟(E, E) = k`.                    ∎

---

## 4. Proof of Theorem 3: Finite-rank Euler obstructions

### 4.1 Infinite pairwise orthogonal families in `𝒞`

For any proper `k`-linear pretriangulated dg category `𝒞`, the Euler bilinear form `χ_𝒞([X], [Z]) = ∑_{n ∈ ℤ} (−1)^n dim_k H^n RHom_𝒞(X, Z)` on `K_0(𝒞) ⊗_ℤ ℚ` induces a nondegenerate right pairing on the numerical quotient `V_𝒞 := (K_0(𝒞) ⊗_ℤ ℚ) / R_0`, where `R_0 = {u ∈ K_0(𝒞) ⊗_ℤ ℚ : χ_𝒞(w, u) = 0 \text{ for all } w}`. Whenever `𝒞` is smooth and proper, `ρ_𝒞 := dim_ℚ V_𝒞 < ∞`:
- for `𝒞 = perf(C)` with `C` a finite-dimensional `k`-algebra of finite global dimension, `K_0(perf(C)) = K_0(mod C) ≅ ℤ^{|Simples(C)|}`, so `ρ_𝒞 ≤ |Simples(C)| < ∞` elementarily over every field `k` (and similarly `ρ_𝒞 ≤ ∑_u ρ_{𝒞_u} < ∞` for any finite semi-orthogonal gluing of such categories);
- in general, `K_0^{num}(𝒞)` is a finitely generated free abelian group for every smooth proper `k`-linear dg category over any field (via periodic cyclic homology in `char k = 0` and topological periodic cyclic homology / numerical noncommutative motives in arbitrary characteristic).

Now let `{N_i}_{i ∈ I}` be pairwise `RHom`-orthogonal (`χ_𝒞(N_i, N_j) = 0` for all `i ≠ j`), and set `J = {i ∈ I : χ_𝒞(N_i, N_i) ≠ 0}`. For any finite subset `{i_1, \dots, i_s} ⊆ J` and any linear relation `∑_{r=1}^s c_r [N_{i_r}] ∈ R_0` (`c_r ∈ ℚ`), pairing on the left with `[N_{i_p}]` yields `0 = ∑_{r=1}^s c_r χ_𝒞(N_{i_p}, N_{i_r}) = c_p χ_𝒞(N_{i_p}, N_{i_p})`, forcing `c_p = 0` for every `p`. Hence `{[N_i] + R_0}_{i ∈ J}` is linearly independent in `V_𝒞`, so `|J| ≤ ρ_𝒞 < ∞`.

### 4.2 Perfect off-diagonally vanishing `(𝒞, 𝒯)`-bimodules

Let `W ∈ perf(𝒞^{op} ⊗_k 𝒯)` be any perfect `(𝒞, 𝒯)`-bimodule. We first show that `W` is representable by an exact dg functor `G_W : 𝒯 → 𝒞`:

    W(X, Y) ≃ RHom_𝒞(X, G_W(Y))        (X ∈ 𝒞, Y ∈ 𝒯).                               (4.1)

Indeed, `perf(𝒞^{op} ⊗_k 𝒯)` is the thick subcategory generated by external representable bimodules `W_0(X, Y) = RHom_𝒞(X, U) ⊗_k RHom_𝒯(V, Y)` (`U ∈ 𝒞, V ∈ 𝒯`). Because `𝒯` is proper, `RHom_𝒯(V, Y) ∈ perf(k)`, so tensoring `U ∈ 𝒞` over `k` gives an exact dg functor `G_{W_0}(Y) := U ⊗_k RHom_𝒯(V, Y) ∈ 𝒞` satisfying `RHom_𝒞(X, G_{W_0}(Y)) ≃ RHom_𝒞(X, U) ⊗_k RHom_𝒯(V, Y) = W_0(X, Y)`. Since `𝒞` is pretriangulated and idempotent-complete, the full subcategory of `(𝒞, 𝒯)`-bimodules of the form `(X, Y) ↦ RHom_𝒞(X, G(Y))` is closed under shifts, cones, and homotopy direct summands (by Yoneda in `X`, a homotopy idempotent on `RHom_𝒞(−, G(Y))` comes from an idempotent on `G(Y)` in `H^0(𝒞)`), proving `(4.1)`.

Taking Euler characteristics in `(4.1)` gives `χ(W(X, Y)) = χ_𝒞([X], [G_W(Y)])`, which factors through the finite-dimensional spaces `V_𝒞` (`dim = ρ_𝒞`) on the left and `(K_0(𝒯) ⊗_ℤ ℚ) / \operatorname{rad}_L(χ_𝒯)` (`dim = ρ_𝒯`) on the right (using `W(X, Y) ≃ RHom_𝒯(G'_W(X), Y)` symmetrically when `𝒯` is smooth and proper). Hence for any families `{X_i}_{i ∈ I}` in `𝒞` and `{Y_i}_{i ∈ I}` in `𝒯`, every finite submatrix of `M_{i, j} := χ(W(X_i, Y_j))` has rank at most `min(ρ_𝒞, ρ_𝒯)`. When `W(X_i, Y_j) ≃ 0` for all `i ≠ j`, `(M_{i, j})_{i, j ∈ I}` is diagonal, so at most `min(ρ_𝒞, ρ_𝒯)` diagonal entries `χ(W(X_i, Y_i))` can be nonzero.

*Consequences A and B.* In Consequence A, `RHom_k(eN_i, erY_j) ≃ RHom_k(k, k) ≃ k` for **all** `i, j ∈ I`, so `W_0(N_i, Y_j) = fib(0 → k) ≃ k[−1]` for every `i ≠ j`; inside `RHom(E_i, E_j)` (`i ≠ j`), `RHom(i_1 N_i, i_2 Y_j) = W_0(N_i, Y_j) ≃ k[−1]` sits in column `+1` of the cone bicomplex `(2.1)` (where column `0` is `RHom_𝒞(N_i, N_j) ⊕ RHom_𝒯(Y_i, Y_j) = 0`), producing `H^2 RHom(E_i, E_j) ≃ k ≠ 0` (or `H^1 ≠ 0` if placed directly without the fiber shift) for all `i ≠ j` and destroying pairwise orthogonality. In Consequence B, for any off-diagonally vanishing perfect `W`, almost all `i ∈ I` satisfy `χ(W(N_i, Y_i)) = 0`. In `M(N_i, Y_i) = fib(RHom_𝒞(N_i, sY_i) ⊕ RHom_𝒞(N_i, rY_i) → W(N_i, Y_i))`, preventing the `1`-dimensional degree-`0` cokernel of `N_i \xrightarrow{Δ} sY_i ⊕ rY_i` from surviving into `H^1 RHom(E_i, E_i)` requires `H^0 W(N_i, Y_i) ≠ 0`. By `χ(W(N_i, Y_i)) = 0`, `W(N_i, Y_i)` must also have `H^r W(N_i, Y_i) ≠ 0` for at least one odd integer `r`. In `RHom(E_i, E_i)`, any uncancelled class in `H^r W(N_i, Y_i)` shifts once in `M = fib(⋯ → W)` (to degree `r + 1`) and a second time in the cone fiber `(2.1)` (to degree `r + 2`); if `r = +1`, either `r + 2 = +3 > 0` survives or cancelling `H^1(W)` in `M` consumes the circle `H^1` class so that `H^1(Y_i, Y_i)` survives into `H^1 RHom(E_i, E_i) ≠ 0`. Thus `H^{>0} RHom(E_i, E_i) = 0` forces an odd class of `W(N_i, Y_i)` in degree `r` with `r + 2 ≤ 0`, i.e. `r ≤ −3` (amplitude at least `4`, impossible for `D H^*(S^1)` supported in `{−1, 0}`).                    ∎

---

## 5. Proof of Theorem 4 and Proposition 5: Universal circle no-go and sharpness

### 5.1 Self-contained Koszul equivalence `perf(E) ≃ D^b(mod_{fl} k[[t]])` and `t`-exactness criterion

Let `k` be any field and `E = k[v]/(v²)` (`|v| = +1, d = 0`). Note first that `E` is **intrinsically formal** over every field `k`: on any minimal `A_∞`-algebra with cohomology `E` and strict unit `1 ∈ E^0`, `m_n(v, \dots, v)` (`n ≥ 2`) has degree `n · 1 + (2 − n) = 2`, which vanishes identically because `E^2 = 0`. Thus every object `N` in a pretriangulated dg category with `H^* RHom(N, N) ≃ H^*(S^1)` satisfies `⟨N⟩ = thick(N) ≃ perf(E)`.

Let `R = k[[t]]` (in degree `0`), `𝒜 = mod_{fl} R`, and let `P = (P^{−1} \xrightarrow{d} P^0) = (R \xrightarrow{·t} R)` be the free resolution of the simple module `k = R/(t)`. The endomorphism dg algebra `A_{end} := End^*_R(P)` is concentrated in degrees `{−1, 0, +1}`:
- `A_{end}^{−1} = Hom_R(P^0, P^{−1}) = R · σ` (`σ : P^0 \xrightarrow{id_R} P^{−1}`);
- `A_{end}^0 = Hom_R(P^{−1}, P^{−1}) ⊕ Hom_R(P^0, P^0) = R · e_{−1} ⊕ R · e_0`, with `d(σ) = d ∘ σ + σ ∘ d = t(e_{−1} + e_0)`;
- `A_{end}^{+1} = Hom_R(P^{−1}, P^0) = R · τ` (`τ : P^{−1} \xrightarrow{id_R} P^0`), with `d(e_0) = −e_0 ∘ d = −t τ` and `d(e_{−1}) = d ∘ e_{−1} = +t τ`, so `ker(d^0) = {(f, g) ∈ R ⊕ R : t(f − g) = 0} = R · (1, 1) = R · id_P`, `im(d^{−1}) = t R · id_P`, and `im(d^0) = t R · τ`.

Consequently, `H^0(A_{end}) = R/(t) · [id_P] ≅ k`, `H^1(A_{end}) = R/(t) · [τ] ≅ k`, and `H^{−1}(A_{end}) = 0`. Inside `A_{end}`, the `2`-dimensional `k`-subspace `E = k · id_P ⊕ k · τ` satisfies `d(id_P) = 0`, `d(τ) = 0`, and `τ ∘ τ = 0` (since `τ(P^0) = 0`), so `E ↪ A_{end}` is a **strict dg algebra homomorphism and quasi-isomorphism**!

Because `R = k[[t]]` is a complete DVR of global dimension `1`, every object of `D^b(mod_{fl} R)` is built in finitely many extensions and shifts from the unique simple module `k ≃ P`, while `P` is compact in `D^b(mod R)` and `D^b(mod_{fl} R) ⊂ D^b(mod R)` is the full triangulated subcategory `thick(P)` of complexes with finite-length cohomology. By Keller's derived Morita theorem for compact generators (`arXiv:math/0601185v5`, Theorem 3.8), `RHom_R(P, −)` combined with restriction along `E \xrightarrow{~} End^*_R(P)` gives an exact equivalence of pretriangulated dg categories (and of their homotopy categories):

    Φ : perf(E) xrightarrow{~} D^b(mod_{fl} k[[t]]),        X ↦ X ⊗^L_E P,        Φ(E) = P ≃ k.

Now let `E_1, E_2` be two copies of `E` (`R_a = k[[t_a]]`, `𝒜_a = mod_{fl} R_a`, `k_a = R_a/(t_a)`), and let `Ψ : perf(E_2) → perf(E_1)` be an exact dg functor with gluing bimodule `M_Ψ(X, Y) = RHom_{E_1}(X, Ψ(Y))`. Evaluating on `(E_1, E_2)` and applying `Φ_1` gives

    H^n M_Ψ(E_1, E_2) ≅ Hom_{perf(E_1)}(E_1, Ψ(E_2)[n]) ≅ Hom_{D^b(𝒜_1)}(k_1, W[n]),

where `W := Φ_1(Ψ(E_2)) ∈ D^b(𝒜_1)`. Because `𝒜_1` is hereditary (`Ext^m_{𝒜_1} = 0` for `m ≥ 2`), `W ≅ \bigoplus_{m ∈ ℤ} W_m[−m]` in `D^b(𝒜_1)` with `W_m = H^m(W) ∈ 𝒜_1`. Every nonzero finite-length `k[[t_1]]`-module `U ≅ \bigoplus_r R_1/(t_1^{a_r})` (`a_r ≥ 1`) satisfies `Hom_{R_1}(k_1, U) ≠ 0` (socle) and `Ext^1_{R_1}(k_1, U) ≠ 0` (top, via `0 → R_1 \xrightarrow{·t_1} R_1 → k_1 → 0`), so `RHom_{𝒜_1}(k_1, W_m[−m])` has nonzero cohomology in **both** degrees `m` and `m + 1` whenever `W_m ≠ 0`. Therefore `H^* M_Ψ(E_1, E_2)` is concentrated in `{0, 1}` **if and only if** `W_m = 0` for all `m ≠ 0`, i.e., `Φ_1(Ψ(E_2)) ∈ 𝒜_1`. Since every object of `𝒜_2` is an iterated extension of copies of `k_2 ≃ Φ_2(E_2)` and the heart `𝒜_1 ⊂ D^b(𝒜_1)` is closed under extensions, `Φ_1(Ψ(E_2)) ∈ 𝒜_1` holds if and only if `Φ_1 Ψ Φ_2^{−1}(𝒜_2) ⊆ 𝒜_1` (`t`-exactness).

Checking the two examples in Theorem 4(1):
- Any `1`-fold functorial bimodule (`Ψ(E_2) ≃ E_1`) has `H^* M_Ψ(E_1, E_2) = H^*(E_1) = k[0] ⊕ k[−1]` (degrees `{0, 1}`).
- Claim 53's `Mix` on `S^1`-objects (`q = 1`) has `Mix(N, Y) ≃ RHom_𝒞(N, N) ⊕ Q(N, N)` by Theorem 1(2) and `H^* Q(N, N) ≃ k[0] ⊕ k[−1]` by Theorem 2(3) (`1 − q = 0`, `q = 1`), so `H^* Mix(N, Y) ≃ k[0]² ⊕ k[−1]²` (degrees `{0, 1}`).

### 5.2 DVR balance identity on `D^b(mod_{fl} k[[t]])`

Let `𝒜 = mod_{fl} R` (`R = k[[t]]`). For any two cyclic modules `R/(t^a)` and `R/(t^b)` (`a, b ≥ 1`), applying `Hom_R(−, R/(t^b))` to the projective resolution `0 → R \xrightarrow{·t^a} R → R/(t^a) → 0` computes `Hom_R(R/(t^a), R/(t^b)) = ker(·t^a : R/(t^b) → R/(t^b))` and `Ext^1_R(R/(t^a), R/(t^b)) = coker(·t^a : R/(t^b) → R/(t^b))`. Since `R/(t^b)` is finite-dimensional over `k`, kernel and cokernel of the endomorphism `·t^a` have equal dimension (`min(a, b)`), and `Ext^m_R = 0` for all `m ≥ 2`. By finite additivity and the structure theorem for finite-length PID modules, **every** pair `M, N ∈ 𝒜` satisfies

    dim_k Hom_𝒜(M, N) = dim_k Ext^1_𝒜(M, N),        Ext^m_𝒜(M, N) = 0  (m ≥ 2).      (5.1)

Now let `U, W ∈ D^b(𝒜)`. Because `𝒜` has global dimension `1`, for every `n ∈ ℤ` there is a canonical short exact sequence

    0 ──► ⨁_{i ∈ ℤ} Ext^1_𝒜(H^i U, H^{i + n − 1} W) ──► Hom_{D^b(𝒜)}(U, W[n]) ──H^*──► ⨁_{i ∈ ℤ} Hom_𝒜(H^i U, H^{i + n} W) ──► 0,   (5.2)

where the right-hand surjection sends `g : U → W[n]` to `(H^i(g))_{i ∈ ℤ}` (surjective with the stated kernel because `U` and `W` split non-canonically into shifts of their cohomology modules and `Ext^2_𝒜 = 0`). Using `(5.2)` and `(5.1)` to evaluate `χ_{≥1}(RHom_𝒜(U, W)) = ∑_{n ≥ 1} (−1)^{n−1} dim_k Hom_{D^b(𝒜)}(U, W[n])`:

    χ_{≥1}(RHom_𝒜(U, W)) = ∑_{n ≥ 1} (−1)^{n−1} ∑_{i ∈ ℤ} ( dim_k Ext^1_𝒜(H^i U, H^{i + n − 1} W) + dim_k Hom_𝒜(H^i U, H^{i + n} W) ).

Put `d = n − 1 ≥ 0` in the first sum and `d = n ≥ 1` in the second sum: for every `d ≥ 1`, `(−1)^d dim_k Ext^1_𝒜(H^i U, H^{i+d} W)` and `(−1)^{d−1} dim_k Hom_𝒜(H^i U, H^{i+d} W)` have **opposite signs and equal magnitude by `(5.1)`**, so all `d ≥ 1` terms telescope to zero, leaving only the `d = 0` (`n = 1`) term `∑_{i ∈ ℤ} dim_k Ext^1_𝒜(H^i U, H^i W) = ∑_{i ∈ ℤ} dim_k Hom_𝒜(H^i U, H^i W)`:

    χ_{≥1}(RHom_𝒜(U, W)) = ∑_{i ∈ ℤ} dim_k Hom_𝒜(H^i U, H^i W).                      (5.3)

Combining `(5.3)` with `(5.2)` at `n = 0` shows that `Hom_{D^b(𝒜)}(U, W)` carries the **canonical** `2`-step subspace/quotient decomposition

    0 ──► K^{(1)}(U, W) ──► Hom_{D^b(𝒜)}(U, W) ──H^*──► Q^{(0)}(U, W) ──► 0,
    Q^{(0)}(U, W) := ⨁_{i ∈ ℤ} Hom_𝒜(H^i U, H^i W),    dim_k Q^{(0)}(U, W) = χ_{≥1}(RHom_𝒜(U, W)),
    dim_k K^{(1)}(U, W) = dim_k Hom_{D^b(𝒜)}(U, W) − χ_{≥1}(RHom_𝒜(U, W)) ≥ 0.       (5.4)

### 5.3 The exact `2`-term fiber sequence in settings (a) and (b)

We establish the same long exact sequence of endomorphisms in both settings of Theorem 4(2):

- **Setting (a) (`2`-layer dg comma category `𝒟_Q` for any bipartite `Q = (Q_{top} ⊔ Q_{bot}, Q_1)`):** Transporting along `Φ_u : perf(E_u) \xrightarrow{~} D^b(𝒜_u)`, an object `Z ∈ 𝒟_Q` consists of `(Z_u ∈ D^b(𝒜_u))_{u ∈ Q_0}` and closed degree-`0` maps `φ_e : Z_u → Ψ_e(Z_w)` for `e : u → w ∈ Q_1`, where `Ψ_e : D^b(𝒜_w) → D^b(𝒜_u)` is a `t`-exact triangulated functor (`Ψ_e(𝒜_w) ⊆ 𝒜_u`). By the multi-object comma formula `(2.1)`,

      RHom_{𝒟_Q}(Z, Z) ≃ fib( ⨁_{u ∈ Q_0} RHom_{𝒜_u}(Z_u, Z_u) ──f──► ⨁_{e : u → w ∈ Q_1} RHom_{𝒜_u}(Z_u, Ψ_e Z_w) ),

  where on degree-`0` cohomology `f^0((g_u)_{u ∈ Q_0})_e = Ψ_e(g_w) ∘ φ_e − φ_e ∘ g_u` in `Hom_{D^b(𝒜_u)}(Z_u, Ψ_e Z_w)`. Because `Ψ_e` is triangulated and `t`-exact (`Ψ_e(D^{≤ i}) ⊆ D^{≤ i}` and `Ψ_e(D^{> i}) ⊆ D^{> i}`), uniqueness and functoriality of `t`-truncation triangles give canonical natural isomorphisms `H^i(Ψ_e(Z_w)) ≅ Ψ_e(H^i(Z_w))` intertwining `H^i(Ψ_e(g_w))` with `Ψ_e(H^i(g_w))`.

- **Setting (b) (`D^b(ℬ_Q)` for an arbitrary finite acyclic quiver `Q = (Q_0, Q_1)` of exact functors `Ψ_e : 𝒜_w → 𝒜_u`):** For each `u ∈ Q_0`, let `U_u : ℬ_Q → 𝒜_u`, `M ↦ M_u`, be the exact forgetful functor. Because `Q` is finite and acyclic, the set `Paths(v, u)` of directed paths `p = e_r ⋯ e_1` (`r ≥ 0`) from `v` to `u` is finite for every `v ∈ Q_0`. Define `R_u : 𝒜_u → ℬ_Q` on `X ∈ 𝒜_u` by

      (R_u X)_v := ⨁_{p ∈ Paths(v, u)} Ψ_p(X)        (Ψ_p := Ψ_{e_1} ∘ ⋯ ∘ Ψ_{e_r},   Ψ_{id_u} := id_{𝒜_u}),

  with structure map `φ_e : (R_u X)_v → Ψ_e((R_u X)_w) = \bigoplus_{q ∈ Paths(w, u)} Ψ_e(Ψ_q X)` along `e : v → w` projecting identically onto the summands `p = q e` starting with `e` and annihilating all other summands. A morphism `g : M → R_u X` in `ℬ_Q` satisfies `g_{v, q e} = Ψ_e(g_{w, q}) ∘ φ^M_e` for every `e : v → w` and `q ∈ Paths(w, u)`, so by induction on path length `|p| ≥ 0` every component `g_{v, p} = Ψ_p(g_{u, id_u}) ∘ φ^M_p` is uniquely determined by `g_{u, id_u} : M_u → X`. Thus `U_u ⊣ R_u`, and **`R_u` is exact** because each `(R_u X)_v` is a finite direct sum of exact functors `Ψ_p(X)`. Since both `U_u` and `R_u` are exact, they preserve chain homotopies and quasi-isomorphisms on bounded chain complexes, so their termwise unit and counit satisfy the triangle identities directly in `D^b(ℬ_Q)` and `D^b(𝒜_u)`, giving a derived adjunction

      Hom_{D^b(ℬ_Q)}(Z, R_u(W)[n]) ≅ Hom_{D^b(𝒜_u)}(Z_u, W[n])        (Z ∈ D^b(ℬ_Q), W ∈ D^b(𝒜_u), n ∈ ℤ).

  Moreover, every `M ∈ ℬ_Q` sits in a functorial short exact sequence in `ℬ_Q`:

      0 ──► M ──ι_M──► ⨁_{u ∈ Q_0} R_u(M_u) ──δ_M──► ⨁_{e : u → w ∈ Q_1} R_u(Ψ_e M_w) ──► 0,

  where `(ι_M)_{v, p} = φ^M_p : M_v → Ψ_p(M_u)` (`p ∈ Paths(v, u)`) and `(δ_M(x))_{e, v, q} = x_{v, e q} − Ψ_q(φ^M_e)(x_{v, q})` (`e : u → w`, `q ∈ Paths(v, u)`). Exactness at every vertex `v ∈ Q_0` is immediate by induction on path length (`0 ≤ |p| ≤ max_path_length(Q) < ∞`): `(ι_M)_{v, id_v} = id_{M_v}` makes `(ι_M)_v` injective; `δ_M(x) = 0` forces `x_{v, p} = φ^M_p(x_{v, id_v})` inductively in `|p|`, giving `ker(δ_M) = im(ι_M)`; and setting `x_{v, id_v} = 0` solves `x_{v, e q} = y_{e, v, q} + Ψ_q(φ^M_e)(x_{v, q})` uniquely in increasing length `|e q| = 1, 2, \dots`, proving `δ_M` surjective! Applying this functorial exact sequence termwise to any bounded complex `Z ∈ C^b(ℬ_Q)` gives an exact triangle `Z → \bigoplus_u R_u(Z_u) \xrightarrow{δ_Z} \bigoplus_{e : u → w} R_u(Ψ_e Z_w) → Z[1]` in `D^b(ℬ_Q)`. Applying `Hom_{D^b(ℬ_Q)}(Z, −[*])` and the derived adjunction `U_u ⊣ R_u` produces the long exact sequence

      ⋯ ──► H^{n−1}(B) ──► Hom_{D^b(ℬ_Q)}(Z, Z[n]) ──► H^n(A) ──f^n──► H^n(B) ──► Hom_{D^b(ℬ_Q)}(Z, Z[n+1]) ──► ⋯,

  with `H^n(A) = \bigoplus_{u ∈ Q_0} Hom_{D^b(𝒜_u)}(Z_u, Z_u[n])`, `H^n(B) = \bigoplus_{e : u → w} Hom_{D^b(𝒜_u)}(Z_u, Ψ_e(Z_w)[n])`, and `(f^0(g))_e = Ψ_e(g_w) ∘ φ^Z_e − φ^Z_e ∘ g_u`.

### 5.4 Completion of the proof of `χ_{≥1} ≥ dim_k ker(f^{(0)}) ≥ 1`

Write `E^n := H^n RHom(Z, Z)` (`n ∈ ℤ`), `A^n := H^n(A)`, and `B^n := H^n(B)` in either setting (a) or (b). From the long exact sequence `A^0 \xrightarrow{f^0} B^0 → E^1 → A^1 \xrightarrow{f^1} B^1 → E^2 → ⋯` (terminating in finite degree because `Z` is bounded), taking alternating dimensions from `E^1` upwards gives

    χ_{≥1}(E) = dim_k coker(f^0) + χ_{≥1}(A) − χ_{≥1}(B)
              = dim_k B^0 − dim_k im(f^0) + χ_{≥1}(A) − χ_{≥1}(B).                   (5.5)

Now apply `(5.4)` to every summand of `A^0` and `B^0`, obtaining canonical subspaces `A^{(1)} = \ker(H^*_A) ⊆ A^0` and `B^{(1)} = \ker(H^*_B) ⊆ B^0` with quotients `A^{(0)} = \bigoplus_{u, i} Hom_{𝒜_u}(H^i Z_u, H^i Z_u)` (`dim_k A^{(0)} = χ_{≥1}(A)`) and `B^{(0)} = \bigoplus_{e : u → w, i} Hom_{𝒜_u}(H^i Z_u, Ψ_e(H^i Z_w))` (`dim_k B^{(1)} = dim_k B^0 − χ_{≥1}(B)`). Applying `H^i` to `(f^0(g))_e = Ψ_e(g_w) ∘ φ_e − φ_e ∘ g_u` and using `H^i(Ψ_e(g_w)) = Ψ_e(H^i(g_w))` gives

    H^i((f^0(g))_e) = Ψ_e(H^i(g_w)) ∘ H^i(φ_e) − H^i(φ_e) ∘ H^i(g_u).

Hence `g ∈ A^{(1)}` (`H^i(g_u) = 0` for all `u, i`) implies `H^i((f^0(g))_e) = 0` for all `e, i`, i.e. **`f^0(A^{(1)}) ⊆ B^{(1)}`**! Therefore `f^0` induces a quotient linear map `f^{(0)} : A^{(0)} → B^{(0)}`, `(h_{u, i}) ↦ (Ψ_e(h_{w, i}) ∘ H^i(φ_e) − H^i(φ_e) ∘ h_{u, i})`, and linear algebra on the filtered map `f^0` gives

    dim_k im(f^0) = dim_k(im(f^0) ∩ B^{(1)}) + dim_k im(f^{(0)})
                  ≤ dim_k B^{(1)} + (dim_k A^{(0)} − dim_k ker(f^{(0)}))
                  = (dim_k B^0 − χ_{≥1}(B)) + χ_{≥1}(A) − dim_k ker(f^{(0)}).

Substituting this bound into `(5.5)` cancels `dim_k B^0`, `χ_{≥1}(A)`, and `χ_{≥1}(B)` identically, leaving

    χ_{≥1}(RHom(Z, Z)) ≥ dim_k ker(f^{(0)}).

Finally, if `Z ≠ 0`, then `H^i(Z_u) ≠ 0` for at least one pair `(u, i) ∈ Q_0 × ℤ` (in setting (a), `Z_u = 0` for all `u` implies `Z = 0`; in setting (b), `H^i(Z)_u = H^i(Z_u)`, so `H^i(Z_u) = 0` for all `u, i` implies `Z` is acyclic, hence `0` in `D^b(ℬ_Q)`). The tuple `h_{u, i} := id_{H^i(Z_u)}` for all `(u, i)` is therefore a **nonzero** element of `A^{(0)}` satisfying `Ψ_e(id_{H^i(Z_w)}) ∘ H^i(φ_e) − H^i(φ_e) ∘ id_{H^i(Z_u)} = 0` for every `e, i`, so `dim_k ker(f^{(0)}) ≥ 1`. Since `χ_{≥1} = ∑_{m ≥ 0} dim_k E^{2m+1} − ∑_{m ≥ 1} dim_k E^{2m} ≥ 1`, at least one positive odd degree satisfies `dim_k E^{2m+1} ≥ 1`.                    ∎

### 5.5 Proof of Proposition 5: Sharpness of the `E_1 ⊗_k E_2` threshold

In `A^{(2)}_{dg} = \begin{pmatrix} E_1 & E_1 ⊗_k E_2 \\ 0 & E_2 \end{pmatrix}` (`d = 0` on `E_1`, `E_2`, and `E_1 ⊗_k E_2`), let `C = cone(1 ⊗ 1 : i_1(E_1) → i_2(E_2))`. By `(2.1)`, `RHom_{A^{(2)}_{dg}}(C, C) ≃ fib(δ : E_1 ⊕ E_2 → E_1 ⊗_k E_2)` where `δ(a, b) = a · (1 ⊗ 1) − (1 ⊗ 1) · b = a ⊗ 1 − 1 ⊗ b`:
- in degree `0`, `δ^0 : k ⊕ k → k · (1 ⊗ 1)` has `ker(δ^0) = k · (1, 1)` (`H^0 = k`) and `coker(δ^0) = 0`;
- in degree `1`, `δ^1 : k · v_1 ⊕ k · v_2 → k · (v_1 ⊗ 1) ⊕ k · (1 ⊗ v_2)` is an isomorphism (`ker(δ^1) = 0`, `coker(δ^1) = 0`), killing both circle `Ext^1` classes;
- in degree `2`, `(E_1 ⊕ E_2)^2 = 0` while `(E_1 ⊗_k E_2)^2 = k · (v_1 ⊗ v_2)` (`H^2 ≠ 0`, outside `{0, 1}`!), so `coker(δ^2) = k · (v_1 ⊗ v_2)` shifts by `+1` in `fib(δ)` to total degree `2 + 1 = +3`, giving `RHom_{A^{(2)}_{dg}}(C, C) ≃ k[0] ⊕ k[−3]`.

Taking `𝒯 = 𝒞 = perf(A^{(2)}_{dg})` with root functor `e : perf(A^{(2)}_{dg}) → perf(k)` evaluating on the first vertex (`e(C) ≃ k[0]`), `r = id`, and `s` scaling `v_1 ↦ −v_1` (or over `𝔽₂` using the `2`-chord `GL_2(𝔽₂)` order-`3` automorphism on `(C ∨_{S^0} C)` as in Section 6.3), Theorem 1 and Theorem 2(3) at `q = 3` reflect `+3 ↦ 2 − 3 = −1`, producing `E_*` in a `4`-block gluing of copies of `perf(E)` with `H^{>0} RHom(E_*, E_*) = 0` and `H^{−1} RHom(E_*, E_*) ≠ 0` (`Λ(u_{−1})` when `char k ≠ 2`). On an infinite pairwise orthogonal family `{N_i}_{i ∈ I}` in `𝒞`, `1`-fold functorial bimodules `(X, Y) ↦ RHom_𝒞(X, fY)` have `H^*` in `{0, 1}` (Theorem 4(1)), whereas passing to `{N_i boxtimes N_i}_{i ∈ I}` in `𝒞 ⊗_k 𝒞` realizes `RHom_𝒞(N_i, N_j) ⊗_k RHom_𝒞(N_i, N_j) = E_1 ⊗_k E_2` for `i = j` and `0` for `i ≠ j`.                    ∎

---

## 6. Explicit ordinary finite-dimensional QPA models across characteristics

The script [`experiments/auslander-reiten-counterexample/verify_degree_reflection_q05.py`](../../experiments/auslander-reiten-counterexample/verify_degree_reflection_q05.py) (`qpa-rust 0.2.1`, exact arithmetic over `ℚ`, `𝔽₂`, `𝔽₃`, and `𝔽₄`, summarized in [`results/auslander-reiten-counterexample/degree-reflection-q05.md`](../../results/auslander-reiten-counterexample/degree-reflection-q05.md)) machine-checks four finite families against Theorems 1, 2, and 4:

1. **Ordinary `3`-block reflection algebras `B_q` (`q = 1, 2, 3, 4`) over `ℚ`, `𝔽₃`, and `𝔽₄`.** Over the `(q + 1)`-vertex `q`-sphere algebra `C_q` (`dim C_q = 2q + 2`, `gldim C_q = q`, simple `N_q = S_0` with `Ext^*_{C_q}(N_q, N_q) = k[0] ⊕ k[−q]`), gluing `r = id` and `s` (`a_1 ↦ λ a_1`, `λ ≠ 0, 1`) via the admissible `3(q + 1)`-vertex quotient `B_q` (`dim B_q = 14(q + 1)`: `28, 42, 56, 70` for `q = 1, 2, 3, 4`) gives `H^* RHom_{B_q}(E_q, E_q) = k[0] ⊕ k[q − 2]` (`k[0]²` at `q = 2`) identically over `ℚ`, `𝔽₃`, and `𝔽₄`.
2. **Diagonal splitting of `Mix(N_q, N_q)` and properly `q`-spherelike base algebras `C'_q`.** Over `ℚ` (`q = 1, 2, 3, 4`), `H^* Mix(N_q, N_q) = (k[0] ⊕ k[−q]) ⊕ (k[q − 1] ⊕ k[−q])` matches Theorem 1(2). Adjoining an extra sink `q + 1` (`d_out : q → q + 1`, `a_q d_out = 0`, `c d_out = 0`) forms `C'_q` (`dim C'_1 = 6`, `dim C'_3 = 10`), where over `𝔽₂` we verify `RHom_{C'_q}(P_{q+1}, N_q) = 0` while `dim Ext^{q+1}_{C'_q}(N_q, P_{q+1}) = 1` (so `𝕊_{C'_q}(N_q)` is not isomorphic to any shift of `N_q`: `N_q` is properly `q`-spherelike, not `q`-spherical), yet on the glued algebra `B'_q` (`dim B'_1 = 42`, `dim B'_3 = 70`), `H^* Mix(N_q, N_q)` and `H^* RHom_{B'_q}(E_q, E_q)` remain unchanged, confirming Theorem 2(3).
3. **Prime-field `𝔽₂` reflection via `GL_2(𝔽₂)`.** Doubling `a_1, a'_1 : 0 → 1` (`Ext^* = 𝔽₂[0] ⊕ 𝔽₂[−q]²`) and twisting `s` by the order-`3` matrix `[[1, 1], [1, 0]] ∈ GL_2(𝔽₂)` (`I_2 − s` invertible over `𝔽₂`) gives `B^{(2)}_q` (`dim = 35, 49, 63` for `q = 1, 2, 3`) with `H^* RHom_{B^{(2)}_q}(E_q, E_q) = 𝔽₂[0] ⊕ 𝔽₂[q − 2]²` (`𝔽₂[0]³` for `q = 2`; `H^{−1} = 𝔽₂², H^0 = 𝔽₂, H^{≥ 1} = 0` for `q = 3` over `𝔽₂`, whereas `q = 1` has `H^0 = 𝔽₂, H^1 = 𝔽₂²`).
4. **Multi-complex circle no-go checks on `B_1` (`q = 1`) over `ℚ`.** Four distinct complexes `Z ∈ D^b(mod B_1)` (the marked cone `E_1`, a length-`2` Jordan block cone, a degree-`1`-shifted extension cone, and a two-amplitude `N_1 ⊕ N_1[−1]` cone) yield `χ_{≥1}(RHom_{B_1}(Z, Z)) = 1, 2, 4, 3 ≥ 1`, all carrying `Ext^1_{B_1}(Z, Z) ≠ 0` as required by Theorem 4(2).

---

## 7. Canonical implications

- Add **Claim 77** (`Serre-trace factorization of degree reflection and the circle no-go theorem`) to [`CLAIMS.md`](../CLAIMS.md) at status `proved/agent` (with finite cases `verified-computationally` over `ℚ`, `𝔽₂`, `𝔽₃`, and `𝔽₄`).
- Mark **[ARC-Q05](../QUESTIONS.md#arc-q05)** as `Done` in [`STATUS.md`](../STATUS.md), with both Item 1 and Item 2 answered.
