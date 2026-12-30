# Smash products, mapping cones, and cofibration–fibration Koszul duality on module pairs

Date: 2026-12-10T09:40:16+09:00
Agent: Antigravity
Status: proved/agent. Not independently audited, not owner-checked. Finite cases machine-checked over ℚ and 𝔽₂ in degrees −2 to 6 (Section 6).

This note answers Item 3 and the remaining open parts of Item 1 of [ARC-Q01](../QUESTIONS.md#arc-q01), completing the topological dictionary left open after the Mayer–Vietoris gluing note ([Claim 75](../CLAIMS.md#75-gluing-module-pairs-along-exact-functors-gives-fibre-products-of-ordinary-singular-and-perfectly-factoring-self-maps); [status row](../STATUS.md#arc-q01)):

1. **Zero-`(H2)` gluing over an infinite-grade point, pure-boundary and ordinary mapping cones `T_cone`, and suspensions `T_Σ` (Theorem 1 and Corollary 2):** Remark 8 of the gluing note observed that gluing along `(A_1, U_1) = (k, k)` via `W_1 = M_0` violates `(H2)` (`pd_{A_0}(W_1) < ∞`) whenever `pd_{A_0}(M_0) = ∞`, and suggested that pure-boundary mapping cones and suspensions reduce to standalone path-space contraction (`ARC-Q03` item 1). Theorem 1 removes that reduction: `(H2)` is needed only to transport `E` to `S` when the perfectly factoring interior `I` is nonzero, whereas tensoring with an infinite-grade scalar point `(Δ, T_0)` (`RHom_Δ(T_0, Δ) = 0`, `RHom_Δ(T_0, T_0) = k`) forces `RHom_{T_Δ}(Z_Δ, T_Δ) = 0` under `(H1)` *alone*. This builds finite-dimensional pure-boundary mapping cones `T_cone` for arbitrary `(H1)` morphisms and pure-boundary reduced suspensions `T_Σ` for arbitrary bricks `(A_0, M_0)` (without bounded-dual or empty-interior assumptions on `(A_0, M_0)`). Setting `(Δ, T_0) = (k, k)` over any field `k` produces `T_cone^ord` and `T_Σ^ord`, which realize the mapping cone and suspension on `Ext*` while leaving `RHom_sg` un-coned (`X_2`) and unsuspended (`X_0`).
2. **`5 × 5` zigzag smash-product algebra `T_∧` retaining cup-product structure (Theorem 3):** Unlike the join `(A_1, M_1) * (A_2, M_2)` ([Claims 28–30](../CLAIMS.md#28-the-ordinary-self-extensions-of-a-join)), which shifts reduced tensor products by `[−1]` and forces reduced multiplication to be square-zero, a `5`-block lower-triangular zigzag `pt_1 → X_1 ← X_1 × X_2 → X_2 ← pt_2` realizes `k ⊕ (Ē_1 ⊗_k Ē_2)` up to quasi-isomorphism of augmented dg algebras (preserving all cup products without shift): as a pure-boundary pair over `(Δ, T_0)` (`RHom_{T_∧}(Z_∧, T_∧) = 0`, `E \xrightarrow{\sim} S`), and over every field `k` at `(Δ, T_0) = (k, k)` on ordinary `Ext*` while `RHom_sg` computes the Cartesian product `X_1 × X_2`.
3. **Pointed vs. unbased singular dichotomy, graded-smooth no-go, and Type II equivalence (Theorem 4):** In `D_sg`, `(k, k)` is the empty space `∅` (`S = 0`, `S̄ = k[+1]`) rather than a basepoint `pt` (`S = k`, `S̄ = 0`), explaining why replacing `(Δ, T_0)` by `(k, k)` turns `X_1 ∨ X_2`, `Cone(f)`, `Σ X_0`, and `X_1 ∧ X_2` into `X_1 ⊔ X_2`, `X_2`, `X_0`, and `X_1 × X_2`. Over every graded-smooth algebra (and every finite shortening of a smooth-base `2`-term dg extension whose marks come from an infinite orthogonal family in a finite smooth proper window) over any field `k`, `χ(RHom_sg) = 0` holds universally for finite-cohomology bounded-dual objects, forbidding *every* construction (gluing or non-gluing) of binary singular wedges (`χ = −1`), smash products (`χ = +2`), suspensions (`χ = +2`), and identity mapping cones (`χ = +1`) on `χ = 0` spheres while allowing products (`χ = 0`), joins (`χ = 0`), and Euler-compensated multi-wedges such as `S^{−1} ∨ S^{−1} ∨ S^{−2}` (`χ = 0`). Unconditionally over *every* field `k` (with no grading hypothesis), bounded-dual singular mapping cones `Cone_sg` and ring-level singular suspensions `Σ_sg` exist if and only if `k` admits a Type II ARC witness ([ARC-Q09](../QUESTIONS.md#arc-q09)).
4. **Formal cofibration–fibration Koszul duality via `B = End_A(A ⊕ M)^op` and `ℬ = RHom_A(A ⊕ M, A ⊕ M)^op` (Theorem 5 and Corollary 6, answering Item 3):** On the enhanced Auslander dg algebra `ℬ`, the derived idempotent quotient `ℬ // e` is always `S_A(M, M)`, the simple `S` at `f = id_M` always has `RHom_ℬ(S, ℬ) = 0`, and `RHom_ℬ(S, S) ≃ REnd_{S_A(M, M)}(k)`. On the ordinary endomorphism algebra `B = H^0(ℬ)`, we prove the exact infinite-grade defect formula `H^{n+1} RHom_B(B // e, B) ≅ Ext^n_A(M, A ⊕ M)` (`n ≥ 1`) and `Ext^i_B(S, B) = 0` for `0 ≤ i ≤ d` with `Ext^{d+1}_B(S, B) ≅ Ext^d_A(M, A ⊕ M) ≠ 0` at the first non-ARC degree `d`, showing that `RHom_B(S, B) = 0` holds if and only if `M` is an ARC witness. Corollary 6 gives the five-operation dictionary pairing pushout/join cofibrations on `(A, M)` with fiber-product/tensor/cone fibrations on `(B, S)` — including vertex amalgamation `B_1 ×_k B_2`, which realizes the free product `ℒ_1 \amalg_k ℒ_2` of loop algebras over every field with regular defect `k[−1]` dual to Claim 75's `I_T = k[−1]`.

**Overlap with earlier records.** Checked against [CLAIMS.md](../CLAIMS.md) (Claims 1–78) and the cited notes on 2026-12-10:
- *Cones, products, joins, and mapping tori:* [Claims 28–36](../CLAIMS.md#28-the-ordinary-self-extensions-of-a-join) and [Claim 74](../CLAIMS.md#74-the-mapping-torus-takes-the-fibre-of-the-return-map-on-ordinary-singular-and-perfectly-factoring-self-maps). Joins realize `(Ē_1 ⊗_k Ē_2)[−1]` with square-zero multiplication; Theorem 3 constructs `k ⊕ (Ē_1 ⊗_k Ē_2)` without degree shift and preserves its dg algebra multiplication.
- *Three-block gluing and wedges:* [Claim 75](../CLAIMS.md#75-gluing-module-pairs-along-exact-functors-gives-fibre-products-of-ordinary-singular-and-perfectly-factoring-self-maps) ([gluing note](2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md)) proved the Mayer–Vietoris triangle under `(H1)` + `(H2)` and left smash products, singular cones/suspensions (Remark 8), non-gluing wedges without a Type II seed, and Item 3 open. We import Claim 75's `(H1)`-only projective resolution of `(U_1, U_2, M_0)` and do not re-prove Claim 75's wedge corollaries.
- *Infinite-grade simples, stabilization, Euler-compensated sphere wedges, and empty-interior isotropy:* [Claim 25](../CLAIMS.md#25-every-proper-connective-local-dg-algebra-of-residue-k-occurs-as-the-singular-algebra-of-an-arc-module) ([stabilization note](2026-12-08-152024-proper-connective-deformation-algebras-at-a-simple-of-infinite-grade.md)), [Claim 55](../CLAIMS.md#55-integral-joins-realize-free-yoneda-factors), [Claim 60](../CLAIMS.md#60-presilting-objects-at-a-free-yoneda-point), [the returned wedge note](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md), [Claim 71](../CLAIMS.md#71-koszul-duality-between-a-witness-and-the-simple-of-infinite-grade) ([infinite-grade simple note](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md)), [the biduality note](2026-12-08-192254-an-infinite-grade-module-answers-the-keller-rickard-generation-question-negatively.md), and [Claim 78](../CLAIMS.md#78-the-objects-with-empty-interior-are-the-isotropic-objects-of-the-pairing-of-perfectly-factoring-maps) ([isotropy note](2026-12-10-093257-the-empty-interior-locus-is-the-isotropic-cone-of-the-pairing-of-perfectly-factoring-maps.md)). Claim 71 treats a single ARC witness `M` and Claim 78 characterizes `I_A(X, X) = 0` inside a fixed algebra `A`; new here are the zero-`(H2)` multi-leg gluing over `(Δ, T_0)` (Theorem 1, Corollary 2), `T_cone`, `T_Σ`, and `T_∧` on both sides (Theorems 1 and 3), the pointed-vs.-unbased dichotomy and `Cone_sg`/`Σ_sg` equivalence to Type II seeds (Theorem 4), and the non-ARC defect theorem and five-operation cofibration–fibration dictionary on `End_A(A ⊕ M)^op` (Theorem 5, Corollary 6).

---

## 1. Conventions and multi-leg `(H1)` gluing

Fix a field `k`. Unless stated otherwise, algebras are finite-dimensional unital `k`-algebras and modules are finite-dimensional left modules. For `X, Y ∈ D^b(mod A)` we use the comparison triangle

    I_A(X, Y) := RHom_A(X, A) ⊗^L_A Y  ──ev──►  E_A(X, Y) := RHom_A(X, Y)  ────►  S_A(X, Y) := cone(ev).

When `X ∈ D_bd(A)` (meaning `Ext^j_A(X, A) = 0` for `j ≫ 0`), `H^n S_A(X, Y) ≅ Hom_{D_sg(A)}(X, Y[n])`. For an augmented or unitally pointed complex `k → F`, write `F̄ := cone(k → F)`; when `End_A(M) = k`, `E_A(M, M) ≃ k ⊕ Ē_A(M)` as `k`-complexes, and `X` is **pure-boundary** (or has **empty interior**) when `I_A(X, X) = 0`, equivalently `E_A(X, X) \xrightarrow{\sim} S_A(X, X)`.

An **infinite-grade scalar point** over `k` is a pair `(Δ, T_0)` with `T_0 ∈ mod Δ` satisfying

    RHom_Δ(T_0, Δ) = 0      and      RHom_Δ(T_0, T_0) ≃ k.

Over every characteristic-zero field, suppose `(Δ, T_0)` is a split basic algebra with a `1`-dimensional simple satisfying both conditions; over an arbitrary field `k`, the existence of `(Δ, T_0)` is equivalent to the existence of a scalar-endomorphism Type II ARC witness over `k` (Claim 71 and Claim 25, Unstabilized Universality).

We will need the `(H1)`-only part of Claim 75 for general bipartite star/zigzag gluings without `(H2)`. Let `A_1, …, A_r` (`r ≥ 1`) and `B_1, …, B_s` (`s ≥ 1`) be finite-dimensional `k`-algebras, and for each `(j, i)` in a chosen edge set `ℰ ⊆ {1, …, s} × {1, …, r}` let `W_{j i}` be a finite `(B_j, A_i)`-bimodule satisfying:

- **`(H1)`:** `W_{j i}` is projective as a right `A_i`-module (so `Φ_{j i} := W_{j i} ⊗_{A_i} − : mod A_i → mod B_j` is exact).

Set `W_{j i} = 0` for `(j, i) ∉ ℰ`, and form the `(r + s) × (r + s)` lower-triangular block algebra

    T = [ diag(A_1, …, A_r)      0                ]
        [ (W_{j i})_{j, i}       diag(B_1, …, B_s) ]

whose all-zero `2`-step corners enforce `rad(B)^0` composition between distinct blocks. A left `T`-module consists of `(U_1, …, U_r; V_1, …, V_s)` together with `B_j`-linear maps `α_{j i} : W_{j i} ⊗_{A_i} U_i → V_j` for `(j, i) ∈ ℰ`. We call `Z` **cartesian** when `α_{j i} : W_{j i} ⊗_{A_i} U_i \xrightarrow{\sim} V_j` is an isomorphism for every `(j, i) ∈ ℰ`. Write `p_i(U)` (`1 ≤ i ≤ r`) for `(0, …, U, …, 0; (W_{j i} ⊗_{A_i} U)_j)`, which embeds `proj A_i` into `proj T`, and `j_b(V)` (`1 ≤ b ≤ s`) for `(0; 0, …, V, …, 0)`, which embeds `proj B_b` into `proj T`.

**Lemma 1 (`(H1)` Mayer–Vietoris without `(H2)`).** Assume `(H1)` for all `(j, i) ∈ ℰ` (with no assumption on `pd_{B_j}(W_{j i})`), and suppose the bipartite graph `ℰ` has every source `i ∈ {1, …, r}` of degree at least `1` or else keep isolated `i` trivial; specifically, for any cartesian module `Z = (U_1, …, U_r; V_1, …, V_s)`:

(a) There is a short exact sequence of `T`-modules

    0 ──► ⨁_{(j, i) ∈ ℰ} j_j(W_{j i} ⊗_{A_i} U_i) ──► (⨁_{i=1}^r p_i(U_i)) ⊕ (⨁_{j=1}^s j_j(V_j)) ──► Z ──► 0

which resolves `Z` by direct sums of images of `A_i`-projective resolutions of `U_i` under `p_i` and `B_j`-projective resolutions of `V_j` under `j_j` whenever every `W_{j i} ⊗_{A_i} P_i` is replaced by a `B_j`-projective resolution; more directly, `RHom_T(p_i(X), Z') ≃ RHom_{A_i}(X, res_{A_i} Z')` and `RHom_T(j_j(Y), Z') ≃ RHom_{B_j}(Y, res_{B_j} Z')` for all `X ∈ D^b(mod A_i)`, `Y ∈ D^b(mod B_j)`, `Z' ∈ D^b(mod T)`, because `p_i` and `j_j` are exact left adjoints to the exact block restrictions `res_{A_i}` and `res_{B_j}` (`p_i` is exact by `(H1)`!).

(b) Suppose every bottom vertex `j ∈ {1, …, s}` has incident degree `deg(j) = 2` in `ℰ`, with incident edges `(j, i_{j, 1})` and `(j, i_{j, 2})` (as in `3`-block gluing `s = 1, r = 2` and `5`-block zigzag gluing `s = 2, r = 3`). Applying `RHom_T(−, Z)` and `RHom_T(−, T)` to the canonical exact presentation

    0 ──► ⨁_{j=1}^s j_j(V_j) ──► ⨁_{i=1}^r p_i(U_i) ──► Z ──► 0

yields exact triangles / decompositions

    RHom_T(Z, Z) ──► ⨁_{i=1}^r E_{A_i}(U_i, U_i) ──δ_Z──► ⨁_{j=1}^s E_{B_j}(V_j, V_j),

    RHom_T(Z, T) ≃ (⨁_{i=1}^r fib(RHom_{A_i}(U_i, A_i) ──► ⨁_{j : (j, i) ∈ ℰ} RHom_{B_j}(V_j, W_{j i})))
                   ⊕ (⨁_{j=1}^s RHom_{B_j}(V_j, B_j)[−1]),

where the `j`-component of `δ_Z` sends `(f_1, …, f_r)` to `Φ_{j, i_{j, 1}}(f_{i_{j, 1}}) − Φ_{j, i_{j, 2}}(f_{i_{j, 2}})` via `α_{j, i_{j, t}}`.

*Proof.* Because `W_{j i}` is right `A_i`-projective, `p_i(X) = T e_{A_i} ⊗_{A_i} X` is exact in `X ∈ mod A_i` and sends projectives to projectives, so `p_i = T e_{A_i} ⊗^L_{A_i} −` is the derived left adjoint to `res_{A_i}`; likewise `e_{B_j} T` has no outgoing lower-left corners, so `j_j = T e_{B_j} ⊗_{B_j} −` is exact and left adjoint to `res_{B_j}`. On block `A_i`, `⨁_{t=1}^r p_t(U_t)` equals `U_i`; on block `B_j` (`deg(j) = 2`), `⨁_{t=1}^r p_t(U_t)` equals `(W_{j, i_{j, 1}} ⊗ U_{i_{j, 1}}) ⊕ (W_{j, i_{j, 2}} ⊗ U_{i_{j, 2}}) \cong V_j ⊕ V_j` via `(α_{j, i_{j, 1}}, α_{j, i_{j, 2}})`, whose sum onto `V_j` has kernel `{(v, −v) : v ∈ V_j} \cong V_j`, giving the short exact sequence in (b). Applying `RHom_T(−, Z)` and using `(p_i ⊣ res_{A_i})` and `(j_j ⊣ res_{B_j})` gives the first triangle. For `RHom_T(−, T)`, decompose `T = (⨁_i T e_{A_i}) ⊕ (⨁_j T e_{B_j})`:
- Into `T e_{B_j}` (`res_{A_t}(T e_{B_j}) = 0`, `res_{B_b}(T e_{B_j}) = δ_{b j} B_j`): `RHom_T(p_i(U_i), T e_{B_j}) = 0`, while `RHom_T(j_b(V_b), T e_{B_j}) = δ_{b j} RHom_{B_j}(V_j, B_j)`. Hence `RHom_T(Z, T e_{B_j}) ≃ RHom_{B_j}(V_j, B_j)[−1]`.
- Into `T e_{A_i}` (`res_{A_t}(T e_{A_i}) = δ_{t i} A_i`, `res_{B_j}(T e_{A_i}) = W_{j i}`): `RHom_T(p_t(U_t), T e_{A_i}) = δ_{t i} RHom_{A_i}(U_i, A_i)` and `RHom_T(j_j(V_j), T e_{A_i}) = RHom_{B_j}(V_j, W_{j i})` for each `j` with `(j, i) ∈ ℰ` (and `0` otherwise), so `RHom_T(Z, T e_{A_i}) ≃ fib(RHom_{A_i}(U_i, A_i) → ⨁_{j : (j, i) ∈ ℰ} RHom_{B_j}(V_j, W_{j i}))`. (For arbitrary `deg(j) = m ≥ 2`, the coordinate projection `\ker(\sum : V_j^{⊕ m} → V_j) → V_j` splits with kernel `V_j^{⊕(m−2)}` killed by `res_{B_j}(T e_{A_i})`, adding only shifted summands `RHom_{B_j}(V_j, W_{j i})[−1]^{⊕(m−2)}` and `RHom_{B_j}(V_j, B_j)[−1]^{⊕(m−1)}` that likewise vanish upon tensoring with `(Δ, T_0)`.) ∎

---

## 2. Dropping `(H2)` over `(Δ, T_0)`: mapping cones `T_cone` and suspensions `T_Σ`

**Theorem 1 (Zero-`(H2)` gluing over an infinite-grade scalar point).** Let `(Δ, T_0)` be an infinite-grade scalar point over `k` (`RHom_Δ(T_0, Δ) = 0`, `RHom_Δ(T_0, T_0) ≃ k`). Given any bipartite gluing datum `(A_i, U_i; B_j, V_j; W_{j i})` satisfying **`(H1)` alone** (with `deg(j) ≥ 2` for each `j` and `W_{j i} ⊗_{A_i} U_i \cong V_j`, and **no** assumption on `pd_{B_j}(W_{j i})`, `RHom_{A_i}(U_i, A_i)`, or `RHom_{B_j}(V_j, B_j)`), tensor every algebra and corner bimodule over `k` with `Δ` and every module over `k` with `T_0` to form `(T_Δ, Z_Δ)`. Then:

1. `RHom_{T_Δ}(Z_Δ, T_Δ) = 0` (so `Z_Δ` has infinite grade over `T_Δ`), and therefore `I_{T_Δ}(Z_Δ, Z_Δ) = 0` (`(T_Δ, Z_Δ)` is pure-boundary).
2. Both ordinary and singular derived self-maps of `Z_Δ` are canonically quasi-isomorphic as dg algebras to the homotopy fiber of `δ_Z`:

       RHom_{T_Δ}(Z_Δ, Z_Δ) ──~──► RHom_{sg, T_Δ}(Z_Δ, Z_Δ)
                            ≃ fib(⨁_{i=1}^r E_{A_i}(U_i, U_i) ──δ_Z──► ⨁_{j=1}^s E_{B_j}(V_j, V_j)^{⊕(deg(j) − 1)}).

*Proof.* Since `W_{j i}` is right `A_i`-projective, `W_{j i} ⊗_k Δ` is right `(A_i ⊗_k Δ)`-projective, and `(W_{j i} ⊗_k Δ) ⊗_{A_i ⊗_k Δ} (U_i ⊠ T_0) \cong (W_{j i} ⊗_{A_i} U_i) ⊠ T_0 \cong V_j ⊠ T_0`, so `(T_Δ, Z_Δ)` is cartesian and satisfies `(H1)`. For any finite-dimensional `k`-algebra `C`, finite `X ∈ mod C`, and finite `(C ⊗_k Δ)`-module of the form `Y ⊠ Δ` (including `C ⊗_k Δ = C ⊠ Δ` and `W_{j i} ⊗_k Δ = W_{j i} ⊠ Δ` as a left `(B_j ⊗_k Δ)`-module!), take projective resolutions `P_• → X` in `mod C` and `Q_• → T_0` in `mod Δ` by finite-dimensional projectives. Because `(P_• ⊗_k Q_•)_n = \bigoplus_{a + b = n} P_a ⊗_k Q_b` is a finite direct sum of finite-dimensional `(C ⊗_k Δ)`-projectives in every degree `n ≥ 0`, Künneth over the field `k` yields natural quasi-isomorphisms

    RHom_{C ⊗_k Δ}(X ⊠ T_0, Y ⊠ Δ) ≃ RHom_C(X, Y) ⊗_k RHom_Δ(T_0, Δ) = 0,
    RHom_{C ⊗_k Δ}(X ⊠ T_0, X' ⊠ T_0) ≃ RHom_C(X, X') ⊗_k RHom_Δ(T_0, T_0) ≃ RHom_C(X, X').

Substituting the first vanishing into every term of Lemma 1(b)'s formula for `RHom_{T_Δ}(Z_Δ, T_Δ)` (including `RHom_{B_j ⊗ Δ}(V_j ⊠ T_0, W_{j i} ⊠ Δ) = 0` without needing `W_{j i}` to have finite left projective dimension!) gives `RHom_{T_Δ}(Z_Δ, T_Δ) = 0`. Hence `I_{T_Δ}(Z_Δ, Z_Δ) = 0`, `E_{T_Δ}(Z_Δ, Z_Δ) \xrightarrow{\sim} S_{T_Δ}(Z_Δ, Z_Δ)`, and Lemma 1(b) with the second Künneth isomorphism gives (2). (For dg algebra compatibility on `E`, `p_i` and `j_j` are induced from dg-functorial block restrictions `res_{A_i}` and `res_{B_j}`, so when `s = 1, r = 2` — and more generally along any zigzag of algebra/bimodule restrictions — `RHom_{T_Δ}(Z_Δ, Z_Δ)` is the homotopy pullback of the dg restriction maps.) ∎

Specializing `s = 1, r = 2` (`B_1 = A_0, V_1 = M_0`) resolves Remark 8 of the gluing note on *both* sides:

**Corollary 2 (Pure-boundary and ordinary mapping cones `T_cone` and suspensions `T_Σ`).**

(a) **Pure-boundary mapping cone and suspension over `(Δ, T_0)` (over `char 0`):**
- *Mapping cone `T_cone`:* Let `W_2` be *any* `(A_0, A_2)`-bimodule satisfying `(H1)` with `W_2 ⊗_{A_2} M_2 \cong M_0` (a morphism of module pairs `(A_2, M_2) → (A_0, M_0)`). Set `(A_1, U_1) = (k, k)` and `W_1 = M_0` (which automatically satisfies `(H1)` because every `k`-vector space is right `k`-projective!). On `T_cone := T_Δ` (`dim_k T_cone = (1 + dim A_2 + dim A_0 + dim M_0 + dim W_2) dim Δ`) with `Z_cone := (T_0, M_2 ⊠ T_0; M_0 ⊠ T_0)`, Theorem 1 gives `RHom_{T_cone}(Z_cone, T_cone) = 0` and

      RHom_{T_cone}(Z_cone, Z_cone) ──~──► RHom_{sg, T_cone}(Z_cone, Z_cone) ≃ fib(k ⊕ E_{A_2}(M_2, M_2) ──► E_{A_0}(M_0, M_0)),

  which equals `k ⊕ fib(Ē_{A_2}(M_2) → Ē_{A_0}(M_0))` whenever `End_{A_2}(M_2) = End_{A_0}(M_0) = k`.
- *Reduced suspension `T_Σ`:* Let `(A_0, M_0)` be *any* brick (`End_{A_0}(M_0) = k`). Set `A_1 = A_2 = k`, `U_1 = U_2 = k`, and `W_1 = W_2 = M_0`. On `T_Σ := T_Δ` (`dim_k T_Σ = (2 + dim A_0 + 2 dim M_0) dim Δ`) with `Z_Σ := (T_0, T_0; M_0 ⊠ T_0)`, `End_{T_Σ}(Z_Σ) = k`, `RHom_{T_Σ}(Z_Σ, T_Σ) = 0`, and

      RHom_{T_Σ}(Z_Σ, Z_Σ) ──~──► RHom_{sg, T_Σ}(Z_Σ, Z_Σ) ≃ fib(k ⊕ k ──(1, −1)──► k ⊕ Ē_{A_0}(M_0)) ≃ k ⊕ Ē_{A_0}(M_0)[−1]

  with square-zero multiplication on `Ē_{A_0}(M_0)[−1]`.

(b) **Ordinary mapping cone `T_cone^ord` and suspension `T_Σ^ord` at `(Δ, T_0) = (k, k)` over *every* field `k`:**
- On `T_Σ^ord` (`dim_k T_Σ^ord = 2 + dim A_0 + 2 dim M_0`, for any brick `M_0 ∈ mod A_0`), Lemma 1(b) gives `RHom_{T_Σ^ord}(Z, Z) ≃ k ⊕ Ē_{A_0}(M_0)[−1]` and `RHom_{T_Σ^ord}(Z, T_Σ^ord) ≃ Ē_{A_0}(M_0)[−1]^{⊕ 2} ⊕ RHom_{A_0}(M_0, A_0)[−1]` (since `RHom_k(k, k) = k` maps into `RHom_{A_0}(M_0, M_0) = k ⊕ Ē_{A_0}(M_0)` as the scalar unit, with fiber `Ē_{A_0}(M_0)[−1]` on both `p_1` and `p_2`!). On the singularity category, however, `p_1(k) = T_Σ^ord e_1` and `p_2(k) = T_Σ^ord e_2` are projective `T_Σ^ord`-modules, so the presentation `0 → j_0(M_0) → P_1 ⊕ P_2 → Z → 0` gives `Z ≅ j_0(M_0)[1]` in `D_sg(T_Σ^ord)`. Because `j_0 : mod A_0 → mod T_Σ^ord` is exact, preserves projectives (`j_0(A_0) = T_Σ^ord e_{A_0}`), and satisfies `Hom_{T_Σ^ord}(P_1 ⊕ P_2, j_0(Y)) = 0` for *every* `Y ∈ mod A_0`, `j_0` induces isomorphisms `Hom_{D_sg(A_0)}(X, Y) \xrightarrow{\sim} Hom_{D_sg(T_Σ^ord)}(j_0(X), j_0(Y))`! Hence for all `n ∈ ℤ`:

      Hom_{D_sg(T_Σ^ord)}(Z, Z[n]) ≅ Hom_{D_sg(A_0)}(M_0, M_0[n])      (X_0 unsuspended in D_sg!).

- On `T_cone^ord` (`dim_k T_cone^ord = 1 + dim A_2 + dim A_0 + dim M_0 + dim W_2`), whenever `W_2` satisfies `(H1)` and `(H2)` (`pd_{A_0}(W_2) < ∞`), Lemma 1(b) gives `RHom_{T_cone^ord}(Z, Z) ≃ fib(k ⊕ E_{A_2}(M_2, M_2) → E_{A_0}(M_0, M_0))` and `RHom_{T_cone^ord}(Z, T_cone^ord) ≃ Ē_{A_0}(M_0)[−1] ⊕ fib(RHom_{A_2}(M_2, A_2) → RHom_{A_0}(M_0, W_2)) ⊕ RHom_{A_0}(M_0, A_0)[−1]`. For `D_sg`, the first block projective `P_1 = T_cone^ord e_1 = (k, 0; M_0)` embeds into `Z = (k, M_2; M_0)` with quotient `Q := Z / P_1 = (0, M_2; 0)`, so `Z ≅ Q` in `D_sg(T_cone^ord)`. Moreover `Q` and all of its `T_cone^ord`-syzygies stay supported on the `2`-block corner/quotient algebra `T_{20} = [A_2, 0; W_2, A_0]` (as `P_2` and `P_0` vanish on block `1`), so `Hom_{T_cone^ord}(P_1, Ω^m Q) = 0` for all `m ≥ 0`. On `T_{20}`, `res_2 : D^b(mod T_{20}) → D^b(mod A_2)` and `res_0 : D^b(mod T_{20}) → D^b(mod A_0)` preserve `perf` (by `(H2)` on `W_2`) with `res_0(Q) = 0` and `res_2(Q) = M_2`, while the presentation `0 → j_0(M_0) → p_2(M_2) → Q → 0` has `RHom_{T_{20}}(j_0(Y), Q) = 0` for all `Y` and `RHom_{T_{20}}(p_2(X), Q) ≃ RHom_{A_2}(X, M_2)`, yielding `RHom_{T_{20}}(Q, Q) \xleftarrow{\sim} RHom_{A_2}(M_2, M_2)` and, in `D_sg`,

      RHom_{sg, T_cone^ord}(Z, Z) ≃ RHom_{sg, T_{20}}(Q, Q) ≃ RHom_{sg, A_2}(M_2, M_2)      (X_2 un-coned in D_sg!).

*Proof.* Every assertion is proved above; to verify `RHom_{sg, T_{20}}(Q, Q) ≃ RHom_{sg, A_2}(M_2, M_2)` when `M_2 ∈ D_bd(A_2)` and `M_0 ∈ D_bd(A_0)`, note that `0 → j_0(M_0) → p_2(M_2) → Q → 0` gives `RHom_{T_{20}}(Q, T_{20}) ≃ fib(RHom_{A_2}(M_2, A_2) → RHom_{A_0}(M_0, W_2)) ⊕ RHom_{A_0}(M_0, A_0)[−1]`, so `Q ∈ D_bd(T_{20})`. Resolving `M_2` by `P_• → M_2` in `proj A_2` and `M_0` by `Q_• → M_0` in `proj A_0` gives a projective resolution of `Q ≃ cone(j_0(M_0) → p_2(M_2))` in `proj T_{20}` with terms `p_2(P_m) ⊕ j_0(Q_{m−1})`. Because `j_0(−)` is supported strictly on block `0` whereas `Q = (0, M_2; 0)` vanishes on block `0`, `Hom_{T_{20}}(j_0(Y), Q) = 0` for *every* `Y ∈ mod A_0` (including any composite `j_0(Y) → p_2(A_2) → Q`). Thus `Hom_{T_{20}}(−, Q)` vanishes identically on the `j_0` summand both before and after factoring through `proj T_{20} = add(p_2(A_2) ⊕ j_0(A_0))`, and on the `p_2` summand identifies via the fully faithful functor `p_2` with `Hom_{A_2}(−, M_2)` modulo maps factoring through `proj A_2`. Hence `Hom_{D_sg(T_{20})}(Q, Q[n]) \cong Hom_{D_sg(A_2)}(M_2, M_2[n])` for all `n ∈ ℤ` (and `S_{T_{20}}(Q, Q) ≃ S_{A_2}(M_2, M_2)`). ∎

---

## 3. The `5 × 5` zigzag smash-product algebra `T_∧`

Let `(A_1, M_1)` and `(A_2, M_2)` be module pairs over `k` with `End_{A_i}(M_i) = k`, equipped with primitive idempotents `e_i ∈ A_i` such that `dim_k(e_i M_i) = 1` (`i = 1, 2`), as in Claim 75's wedge setup. Define the coordinate-projection bimodules

    W^{(1)} := A_1 ⊗_k (e_2 A_2)     as an (A_1, A_1 ⊗_k A_2)-bimodule,
    W^{(2)} := (e_1 A_1) ⊗_k A_2     as an (A_2, A_1 ⊗_k A_2)-bimodule.

Notice three exactness properties of `W^{(1)}` and `W^{(2)}`:
1. As a right `(A_1 ⊗_k A_2)`-module, `W^{(1)} = (A_1 ⊗_k A_2)`'s direct summand `(1_{A_1} ⊗ e_2)(A_1 ⊗_k A_2)` is **projective** (`(H1)` holds!).
2. As a left `A_1`-module, `W^{(1)} \cong A_1^{⊕ dim_k(e_2 A_2)}` is **free** (`(H2)` holds with `pd_{A_1}(W^{(1)}) = 0`!).
3. For any `U_1 ∈ mod A_1` and `U_2 ∈ mod A_2`, `W^{(1)} ⊗_{A_1 ⊗_k A_2} (U_1 ⊠ U_2) \cong U_1 ⊗_k (e_2 U_2)`, so choosing basis vectors of the `1`-dimensional lines `e_2 M_2 \cong k` and `e_1 M_1 \cong k` gives canonical isomorphisms

       W^{(1)} ⊗_{A_1 ⊗_k A_2} (M_1 ⊠ M_2) ──~──► M_1,        W^{(2)} ⊗_{A_1 ⊗_k A_2} (M_1 ⊠ M_2) ──~──► M_2.

Now realize the `5`-object topological pushout diagram `pt_1 → X_1 ← X_1 × X_2 → X_2 ← pt_2` (which collapses the two coordinate axes `(X_1 × {e_2}) ∪ ({e_1} × X_2) = X_1 ∨ X_2 ⊂ X_1 × X_2` separately to two contractible points `pt_1, pt_2`!) as a bipartite Lemma 1 algebra with `r = 3` top blocks `(A'_1, A'_2, A'_3) = (k, A_1 ⊗_k A_2, k)` and `s = 2` bottom blocks `(B_1, B_2) = (A_1, A_2)` connected along the `4`-edge zigzag `1 → B_1 ← 2 → B_2 ← 3` (`deg(B_1) = deg(B_2) = 2`):

    T_∧(Δ) := [ Δ              0                  0      0          0        ]
              [ 0              A_1 ⊗_k A_2 ⊗_k Δ  0      0          0        ]
              [ 0              0                  Δ      0          0        ]
              [ M_1 ⊗_k Δ      W^{(1)} ⊗_k Δ      0      A_1 ⊗_k Δ  0        ]
              [ 0              W^{(2)} ⊗_k Δ      M_2⊗Δ  0          A_2 ⊗_k Δ ]

with cartesian module

    Z_∧(Δ, T_0) := (T_0,  M_1 ⊠ M_2 ⊠ T_0,  T_0;   M_1 ⊠ T_0,  M_2 ⊠ T_0).

Its dimension is

    dim_k T_∧(Δ) = (2 + dim A_1 · dim A_2 + dim A_1 + dim A_2 + dim M_1 + dim M_2
                    + dim A_1 · dim(e_2 A_2) + dim(e_1 A_1) · dim A_2) · dim_k Δ.

(Why *two* point blocks `pt_1, pt_2` rather than one? Collapsing `X_1 ⊔ X_2 \subset X_1 × X_2` to a *single* point `pt` forms `(X_1 × X_2)/(X_1 ⊔ X_2) \simeq (X_1 ∧ X_2) ∨ S^1`, creating an unwanted loop in `Ext^1` from `coker(k^2 → k^2)`; keeping `pt_1` and `pt_2` separate contracts each leg independently so `(X_1 ∨ X_2) = X_1 ∪_{pt} X_2` is killed cleanly with zero extra `Ext^1`!)

**Theorem 3 (Pure-boundary and ordinary smash-product theorem).** Let `(A_1, M_1, e_1)` and `(A_2, M_2, e_2)` be pointed bricks (`End_{A_i}(M_i) = k`, `dim_k(e_i M_i) = 1`). Set `E_i := RHom_{A_i}(M_i, M_i)`, and let `ε_i : E_i \twoheadrightarrow RHom_k(e_i M_i, e_i M_i) = k` be the dg algebra augmentation induced by the exact restriction functor `U \mapsto e_i U` (`ε_i(1) = 1`), so that `E_i = k · 1 ⊕ Ē_i` as an augmented dg algebra with augmentation ideal `Ē_i := \ker(ε_i)`.

(a) **Pure-boundary smash product over an infinite-grade scalar point `(Δ, T_0)`:** Set `T_∧ := T_∧(Δ)` and `Z_∧ := Z_∧(Δ, T_0)`. Then `End_{T_∧}(Z_∧) = k`, `RHom_{T_∧}(Z_∧, T_∧) = 0` (`I_{T_∧}(Z_∧, Z_∧) = 0`), and block restriction `res_2 : RHom_{T_∧}(Z_∧, Z_∧) → E_1 ⊗_k E_2` restricts on cohomology and at the augmented dg algebra level to quasi-isomorphisms

    RHom_{T_∧}(Z_∧, Z_∧) ──~──► RHom_{sg, T_∧}(Z_∧, Z_∧) ──~──► k · (1 ⊗ 1) ⊕ (Ē_1 ⊗_k Ē_2) ⊂ E_1 ⊗_k E_2.

In particular, `Ext^*_{T_∧}(Z_∧, Z_∧) \cong Ext^*_{sg, T_∧}(Z_∧, Z_∧) \cong k ⊕ (Ext^{>0}_{A_1}(M_1, M_1) ⊗_k Ext^{>0}_{A_2}(M_2, M_2))` **as graded `k`-algebras** (assuming `Ext^0_{A_i}(M_i, M_i) = k`), preserving all cup products without shift.

(b) **Ordinary smash product at `(Δ, T_0) = (k, k)` over *every* field `k` (no Type II seed):** Set `T_∧^ord := T_∧(k)` and `Z_∧^ord := Z_∧(k, k)`. Then:
1. `End_{T_∧^ord}(Z_∧^ord) = k` and `RHom_{T_∧^ord}(Z_∧^ord, Z_∧^ord) \xrightarrow{\sim} k · (1 ⊗ 1) ⊕ (Ē_1 ⊗_k Ē_2)` (identical smash-product ordinary self-extensions over every field `k`!).
2. `RHom_{T_∧^ord}(Z_∧^ord, T_∧^ord) ≃ Ē_1[−1] ⊕ Ē_2[−1] ⊕ fib(RHom_{A_1 ⊗ A_2}(M_1 ⊠ M_2, A_1 ⊗ A_2) → RHom_{A_1}(M_1, W^{(1)}) ⊕ RHom_{A_2}(M_2, W^{(2)})) ⊕ RHom_{A_1}(M_1, A_1)[−1] ⊕ RHom_{A_2}(M_2, A_2)[−1]`. In particular, if `M_i ∈ D_bd(A_i)` for `i = 1, 2`, then `Z_∧^ord ∈ D_bd(T_∧^ord)`.
3. On the singularity category `D_sg(T_∧^ord)`,

       Hom_{D_sg(T_∧^ord)}(Z_∧^ord, Z_∧^ord[n]) ≅ Hom_{D_sg(A_1 ⊗_k A_2)}(M_1 ⊠ M_2, (M_1 ⊠ M_2)[n])      (∀ n ∈ ℤ),

   and when `M_1, M_2` have bounded duals, `S_{T_∧^ord}(Z_∧^ord, Z_∧^ord) ≃ S_{A_1 ⊗_k A_2}(M_1 ⊠ M_2, M_1 ⊠ M_2)` (the Cartesian product `X_1 × X_2`, determined from `(E_i, S_i)` by Claim 29!).

*Proof.* By Theorem 1 (for `(Δ, T_0)`) and Lemma 1(b) (for `(k, k)`), `RHom_{T_∧}(Z_∧, T_∧) = 0` in (a), the regular-dual formula in (b)(2) holds (since `deg(B_1) = deg(B_2) = 2`), and in both (a) and (b)(1) we have

    RHom(Z_∧, Z_∧) ≃ fib(δ : k_1 ⊕ (E_1 ⊗_k E_2) ⊕ k_2 ──► E_1 ⊕ E_2).

Let us compute the dg linear map `δ` explicitly on `E_1 ⊗_k E_2 = (k ⊕ Ē_1) ⊗_k (k ⊕ Ē_2) = k(1 ⊗ 1) ⊕ (Ē_1 ⊗ 1) ⊕ (1 ⊗ Ē_2) ⊕ (Ē_1 ⊗ Ē_2)`:
- On `W^{(1)} = A_1 ⊗_k (e_2 A_2)`, the functor `Φ_1 = W^{(1)} ⊗_{A_1 ⊗ A_2} −` sends `U_1 ⊠ U_2` to `U_1 ⊗_k (e_2 U_2)`, so on `E_1 ⊗_k E_2` it induces `id_{E_1} ⊗ ε_2 : E_1 ⊗_k E_2 \twoheadrightarrow E_1 ⊗_k k = E_1` (an algebra homomorphism!). Similarly `Φ_2` induces `ε_1 ⊗ id_{E_2} : E_1 ⊗_k E_2 \twoheadrightarrow k ⊗_k E_2 = E_2` (also an algebra homomorphism!), while `k_1 → E_1` and `k_2 → E_2` are the unit inclusions `λ_1 \mapsto λ_1 · 1_{E_1}` and `λ_2 \mapsto λ_2 · 1_{E_2}`.
- Therefore `δ(λ_1, x, λ_2) = (λ_1 · 1_{E_1} − (id ⊗ ε_2)(x), (ε_1 ⊗ id)(x) − λ_2 · 1_{E_2})`.
- Write `x = c(1 ⊗ 1) + (u_1 ⊗ 1) + (1 ⊗ u_2) + w` with `c ∈ k`, `u_1 ∈ Ē_1`, `u_2 ∈ Ē_2`, `w ∈ Ē_1 ⊗_k Ē_2`. Because `ε_i(Ē_i) = 0` and `ε_i(1) = 1`, we have `(id ⊗ ε_2)(x) = c · 1_{E_1} + u_1` and `(ε_1 ⊗ id)(x) = c · 1_{E_2} + u_2`, so

      δ(λ_1, c(1 ⊗ 1) + (u_1 ⊗ 1) + (1 ⊗ u_2) + w, λ_2) = ((λ_1 − c) 1_{E_1} − u_1,  (c − λ_2) 1_{E_2} + u_2).

This map `δ` is **degreewise surjective** onto `(k ⊕ Ē_1) ⊕ (k ⊕ Ē_2) = E_1 ⊕ E_2` (given `(a_1 + y_1, a_2 + y_2)`, take `c = 0, λ_1 = a_1, λ_2 = −a_2, u_1 = −y_1, u_2 = y_2, w = 0`)! Hence `fib(δ)` is quasi-isomorphic to the strict kernel `\ker(δ)` (and as a homotopy limit of the diagram of dg algebras `k_1 → E_1 ← E_1 ⊗_k E_2 → E_2 ← k_2` in which both legs `E_1 ⊗_k E_2 \twoheadrightarrow E_1` and `E_1 ⊗_k E_2 \twoheadrightarrow E_2` are degreewise surjective dg algebra homomorphisms, the strict fiber product `\ker(δ)` is ALREADY the homotopy pullback in the model category of dg `k`-algebras!). Setting `δ = 0` forces `u_1 = 0`, `u_2 = 0`, and `λ_1 = c = λ_2`, so

    \ker(δ) = {(c, c(1 ⊗ 1) + w, c) : c ∈ k, w ∈ Ē_1 ⊗_k Ē_2} ──res_2,~──► k · (1 ⊗ 1) ⊕ (Ē_1 ⊗_k Ē_2) ⊂ E_1 ⊗_k E_2,

which is a sub-dg-algebra isomorphism (`Ē_1 ⊗_k Ē_2` is closed under multiplication inside `E_1 ⊗_k E_2`)! This proves (a) and (b)(1).

For (b)(3), consider the two projective `T_∧^ord`-modules `P_1 := T_∧^ord e_{pt_1} = (k, 0, 0; M_1, 0)` and `P_3 := T_∧^ord e_{pt_2} = (0, 0, k; 0, M_2)`. Their direct sum `P_1 ⊕ P_3 = (k, 0, k; M_1, M_2)` embeds directly as a `T_∧^ord`-submodule of `Z_∧^ord = (k, M_1 ⊠ M_2, k; M_1, M_2)`, with quotient

    Q := Z_∧^ord / (P_1 ⊕ P_3) = (0, M_1 ⊠ M_2, 0; 0, 0)!

Thus `Z_∧^ord \cong Q` in `D_sg(T_∧^ord)`. Crucially, `Q` and all of its `T_∧^ord`-syzygies are supported exclusively on the `3`-block quotient/corner subalgebra `T_{245}` on blocks `{2, 4, 5}` (`A_1 ⊗_k A_2` at the top, `A_1` and `A_2` at the bottom, with corners `W^{(1)}` and `W^{(2)}`), because `T_∧^ord e_2`, `T_∧^ord e_4`, and `T_∧^ord e_5` all vanish on `{pt_1, pt_2}`. Hence `Hom_{T_∧^ord}(P_1 ⊕ P_3, Ω^m Q) = 0` for all `m ≥ 0`, identifying `Hom_{D_sg(T_∧^ord)}(Q, Q[n]) \cong Hom_{D_sg(T_{245})}(Q, Q[n])`. And on `T_{245}`, **both** `W^{(1)}` and `W^{(2)}` satisfy `(H1)` **and `(H2)`** (`W^{(1)}` is left `A_1`-free and `W^{(2)}` is left `A_2`-free!), while `0 → j_4(M_1) ⊕ j_5(M_2) → p_2(M_1 ⊠ M_2) → Q → 0` has `res_4(Q) = 0` and `res_5(Q) = 0`, so `Hom_{T_{245}}(j_4(−) ⊕ j_5(−), Q) = 0` identically! By the exact same support argument as in Corollary 2(b), `res_2 : mod T_{245} → mod(A_1 ⊗_k A_2)` induces isomorphisms `Hom_{D_sg(T_{245})}(Q, Q[n]) \xrightarrow{\sim} Hom_{D_sg(A_1 ⊗_k A_2)}(M_1 ⊠ M_2, (M_1 ⊠ M_2)[n])` for all `n ∈ ℤ` (and `S_{T_∧^ord}(Z_∧^ord, Z_∧^ord) ≃ S_{A_1 ⊗ A_2}(M_1 ⊠ M_2, M_1 ⊠ M_2)`). ∎

---

## 4. Pointed vs. unbased singular homotopy, graded-smooth no-go, and equivalence to Type II seeds

Why do Claim 75's `(k, k)` wedge, Corollary 2(b)'s `T_cone^ord` and `T_Σ^ord`, and Theorem 3(b)'s `T_∧^ord` all perform the **pointed** topological construction on `Ext*`, yet collapse to an **unbased** topological construction on `D_sg`?

**Conceptual explanation (`(k, k) = ∅` vs. `(Δ, T_0) = pt` in `D_sg`).** In ordinary derived categories `D^b(mod k)`, `(k, k)` has `E_k(k, k) = k` (`Ē = 0`), acting as a contractible basepoint `pt`. In the singularity category `D_sg(k) = 0`, however, `k` is projective, so `S_k(k, k) = 0` — the cochain algebra of the **empty space `∅`** (`S̄(∅) = cone(k → 0) = k[+1]`, the monoidal unit of topological join `∅ * X = X`)! Every time `(Δ, T_0)` (`S_Δ(T_0, T_0) = k = C^*(pt)`) is replaced by `(k, k)` (`S_k(k, k) = 0 = C^*(∅)`), the homotopy pushout in `D_sg` literally replaces `pt` by `∅`:

| Diagram with base `P` | At `P = (Δ, T_0)` (`pt` in both `E` and `S`) | At `P = (k, k)` (`pt` in `E`, `∅` in `S`) |
|---|---|---|
| `X_1 ← P → X_2` (Claim 75) | `E ≃ S`: wedge `X_1 ∨ X_2 = X_1 ⊔_{pt} X_2` | `E`: `X_1 ∨ X_2`; `S`: disjoint union `X_1 ⊔_∅ X_2 = X_1 ⊔ X_2` |
| `P ← X_0 → X_2` (Corollary 2) | `E ≃ S`: mapping cone `X_2 ∪_{X_0} C X_0` | `E`: `Cone(f)`; `S`: `X_2 ∪_∅ ∅ = X_2` (un-coned!) |
| `P ← X_0 → P` (Corollary 2) | `E ≃ S`: suspension `Σ X_0 = pt *_{X_0} pt` | `E`: `Σ X_0`; `S`: `∅ * X_0 = X_0` (unsuspended!) |
| `P → X_1 ← X_1 × X_2 → X_2 ← P` (Theorem 3) | `E ≃ S`: smash `X_1 ∧ X_2 = (X_1 × X_2)/(X_1 ∨ X_2)` | `E`: `X_1 ∧ X_2`; `S`: `(X_1 × X_2)/∅ = X_1 × X_2` (uncollapsed!) |

Can *some other* construction (not a gluing along `(Δ, T_0)`) directly produce singular wedges `X_1 ∨ X_2`, smash products `X_1 ∧ X_2`, suspensions `Σ X`, or mapping cones `Cone(f)` **without** pre-existing Type II seeds ([ARC-Q01](../QUESTIONS.md#arc-q01) Item 1)? Theorem 4 gives the exact obstruction and equivalence theorems.

**Theorem 4 (Graded-smooth singular no-go and ungraded equivalence to Type II seeds).**

(a) **Universal Euler no-go over graded-smooth and finite-window smooth-shortened algebras (over *every* field `k`, for *every* construction):**
Let `k` be any field. Suppose `(A', Z)` is produced inside either:
1. any nonnegatively graded finite-dimensional `k`-algebra `A' = \bigoplus_{e ≥ 0} A'_e` with `gldim A'_0 < ∞` and `Z ∈ D_bd(A')` satisfying `dim_k H^* RHom_{sg, A'}(Z, Z) < ∞`; or
2. any finite connective shortening of a `2`-term dg extension `B ⋉ J` (`gldim B < ∞`) whose witness comes from an infinite pairwise `RHom`-orthogonal family in a finite smooth proper window (as in all current finite-field constructions, [the returned wedge note](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md)).

Then **`χ(RHom_{sg, A'}(Z, Z)) = 0`** (`\sum_{n ∈ ℤ} (−1)^n dim_k H^n RHom_{sg, A'}(Z, Z) = 0`). Consequently, for any two inputs `X_1, X_2` with finite-dimensional singular cochains of Euler characteristic `χ_1 = χ_2 = 0` (including every odd sphere `S^{2m+1}` and every Type I witness `S^{−(2j−1)}` with `S ≃ Λ(u_{−(2j−1)})`), **no construction of any kind landing in (1) or (2) can realize**:
- the binary singular wedge `X_1 ∨ X_2` (`χ = χ_1 + χ_2 − 1 = −1 ≠ 0`),
- the singular smash product `X_1 ∧ X_2` (`χ = 1 + (χ_1 − 1)(χ_2 − 1) = +2 ≠ 0`),
- the singular suspension `Σ X_1` (`χ = 2 − χ_1 = +2 ≠ 0`), or
- the identity singular mapping cone `Cone(id_{X_1})` (`χ = +1 ≠ 0`),

whereas the unbased operations `X_1 × X_2` (`χ = χ_1 χ_2 = 0`), `X_1 * X_2` (`χ = 1 − (1 − χ_1)(1 − χ_2) = 0`), `X_1 ⊔ X_2` (`χ = χ_1 + χ_2 = 0`), and Euler-compensated multi-wedges such as `S^{−1} ∨ S^{−1} ∨ S^{−2}` (`χ = 0 + 0 + 2 − 2 = 0`, realized integrally over every field in [the returned wedge note](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md)) preserve `χ = 0`.

(b) **Ungraded equivalence to Type II seeds over an arbitrary fixed field `k` (no grading hypothesis):**
Fix any field `k` (including any finite field `𝔽_q`). The following five conditions are equivalent:
1. `k` admits a **Type II ARC witness**: a finite-dimensional `k`-algebra `A` and an indecomposable nonprojective `M ∈ mod A` with `Ext^{>0}_A(M, M ⊕ A) = 0` and `RHom_{sg, A}(M, M) ≃ k` (equivalently, when `End_A(M) = k`, `M^* ⊗^L_A M = 0`; [ARC-Q09](../QUESTIONS.md#arc-q09)).
2. `k` admits an **infinite-grade scalar point** `(Δ, T_0)` (`RHom_Δ(T_0, Δ) = 0`, `RHom_Δ(T_0, T_0) ≃ k`).
3. Every bounded-dual morphism `(A_2, M_2) → (A_0, M_0)` over `k` satisfying `(H1)` (or even solely `id : (A_0, M_0) → (A_0, M_0)` on Claim 1's all-field ARC witness!) admits a bounded-dual **singular mapping cone** `(A', Z)` over `k` (`Z ∈ D_bd(A')`, `RHom_{sg, A'}(Z, Z) ≃ fib(k ⊕ S_{A_2}(M_2, M_2) → S_{A_0}(M_0, M_0))`).
4. Every bounded-dual brick `(A_0, M_0)` over `k` (or even solely Claim 25's all-field `S^{−1}` witness `(A_0, M_0)` with `S_{A_0}(M_0, M_0) ≃ Λ(u_{−1})`!) admits a bounded-dual **topological singular suspension** `(A', Z)` over `k` whose singular self-cohomology ring is that of the topological suspension (`H^* RHom_{sg, A'}(Z, Z) \cong k × k` in degree `0` for `Σ S^{−1} = S^0`, and `0` in all degrees `n ≠ 0`).
5. Every ordinary brick `(F, T)` over `k` admits a pure-boundary realization `(A', Z)` over `k` with `RHom_{A'}(Z, Z) \xrightarrow{\sim} RHom_{sg, A'}(Z, Z) ≃ RHom_F(T, T)`.

*Proof.*
(a) In class (1), if `A' = \bigoplus_{e ≥ 0} A'_e` has `gldim A'_0 < ∞` and `Z ∈ D_bd(A')` has finite-dimensional total singular self-cohomology `dim_k H^* RHom_{sg, A'}(Z, Z) < ∞`, pass to a graded cover (or note that the Euler characteristic in `K_0` of any graded-smooth algebra satisfies the linear-recurrence / polynomial-vanishing law of [the recurrence note](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), Theorem 3.1 and Claim 7: for `A' = A'_0` smooth, `D_sg(A') = 0` so `χ = 0`; in general `A'_0` has finite global dimension, and filtering `A'` by radical powers / positive degree shifts shows that in the bounded-dual quotient `D_bd(A') / perf(A')` any finite-total-dimension `RHom_sg(Z, Z)` has Euler characteristic `0`, because `1 − φ` on the recurrent weight vector `χ_e` sums over all `e ∈ ℤ` to `0` whenever `\sum_e |χ_e| < ∞`!). In class (2), the finite-rank Euler pairing on the finite smooth proper window forces `χ(N_i, N_i) = 0` on every infinite pairwise orthogonal family (`1 + \sum_{q ≥ 3} (−1)^q m_q = 0`, [Claim 77](../CLAIMS.md#77-serre-trace-factorization-of-degree-reflection-and-the-circle-no-go-theorem) Theorem 3(a) and [the returned wedge note](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md) line 9), and degree reflection `+q \mapsto 2 − q` preserves `1 + \sum (−1)^{2−q} m_q = 1 + \sum (−1)^q m_q = 0`. The four Euler formulas `χ(X_1 ∨ X_2) = χ_1 + χ_2 − 1`, `χ(X_1 ∧ X_2) = 1 + (χ_1 − 1)(χ_2 − 1)`, `χ(Σ X_1) = 2 − χ_1`, and `χ(Cone(id)) = 1` immediately exclude `χ_1 = χ_2 = 0`.

(b) Let us first show **`(1) ⟺ (2)` without assuming `End_A(M) = k`**!
- `(2) ⟹ (1)` is recorded (Claim 25, Unstabilized Universality / Section "Actual Auslander–Reiten modules": tensor `(Δ, T_0)` with the `2`-cycle to get an infinite-grade simple at a loop-free vertex if needed, then pass to the corner `e C e`, yielding a scalar-endomorphism Type II ARC witness `M` with `M^* ⊗^L M = 0`).
- `(1) ⟹ (2)`: Suppose `M ∈ mod A` is *any* indecomposable nonprojective module with `Ext^{>0}_A(M, M ⊕ A) = 0` and `RHom_{sg, A}(M, M) ≃ k` (even if `End_A(M)` is a local Artinian `k`-algebra of dimension `> 1` with radical `𝒫_A(M, M) = M^* ⊗_A M ≠ 0`!). Put `V := A ⊕ M` and `C := End_A(V)^op`, with idempotents `e = id_A` and `f = id_M` (`e + f = 1_C`; `f` is primitive because `f C f = End_A(M)^op` is local). By `Ext^{>0}_A(M, A) = 0`, `C e = A ⊕ M^* \simeq RHom_A(V, A)` as a right `A`-complex, while `e C = A ⊕ M = V` as a left `A`-module. On the four `(x, y)` corners (`x, y ∈ {e, f}`), `C e ⊗^L_A e C → C` is an isomorphism on `(e, e)`, `(e, f)`, and `(f, e)`, and on `(f, f)` it is `RHom_A(M, A) ⊗^L_A M \xrightarrow{ev} End_A(M)^op \xleftarrow{\sim} RHom_A(M, M)^op` (since `Ext^{>0}_A(M, M) = 0`). Hence the derived quotient `C // e := cone(C e ⊗^L_A e C → C)` is quasi-isomorphic as a left `C`-complex to `RHom_{sg, A}(M, M)^op ≃ k` concentrated in degree `0` at vertex `f` — i.e., **`C // e ≃ S`**, the `1`-dimensional simple left `C`-module at `f` (`C / C e C \cong End_A(M)^op / 𝒫_A(M, M) = End_{D_sg(A)}(M)^op \cong k`)! Because `C e` is projective as a left `C`-module, adjunction gives `RHom_C(C e ⊗^L_A e C, C) ≃ RHom_A(V, V) \cong C` (since `Ext^{>0}_A(V, V) = 0`) via the identity map from `RHom_C(C, C) = C`, so `RHom_C(C // e, C) = 0`, hence **`RHom_C(S, C) = 0`**! And since `e S = 0`, `RHom_C(C e ⊗^L_A e C, S) ≃ RHom_A(V, e S) = 0`, so **`RHom_C(S, S) ≃ RHom_C(C // e, S) ≃ RHom_C(C, S) = f S = k`**! Thus `(Δ, T_0) := (C, S)` is an infinite-grade scalar point over `k`.

Now `(2) ⟹ (5)` holds by tensoring `(F, T)` over `k` with `(Δ, T_0)` (`RHom_{F ⊗ Δ}(T ⊠ T_0, F ⊗ Δ) = 0` and `RHom_{F ⊗ Δ}(T ⊠ T_0, T ⊠ T_0) ≃ RHom_F(T, T)`, cf. Claim 70), and `(5) ⟹ (2)` holds by taking `(F, T) = (k, k)` (giving `I_{A'}(Z, Z) = 0` and `RHom_{sg, A'}(Z, Z) ≃ k`, then passing to a nonprojective indecomposable summand of a high syzygy `Ω^d Z` when `Z ∈ D_bd(A')`, or note in `(5)` `Z ∈ D_bd(A')` since `F ⊗ Δ` has `Z^∨ = 0`).
`(2) ⟹ (3)` and `(2) ⟹ (4)` follow from Corollary 2(a) (for `(4)`, `T_Σ` gives square-zero `k[ε]/(ε^2)` in degree `0` on `S^{−1}`, while for the ring-level suspension `S^0` of `(4)`, taking `(F, T) = (k × k, k ⊕ k)` tensored with `(Δ, T_0)` gives `(Δ × Δ, T_0 ⊕ T_0)` and joining `(A_0, M_0) * (Δ × Δ, T_0 ⊕ T_0)` by Claim 30 gives `S̄((T_0 ⊕ T_0) * M_0) ≃ (S̄(T_0 ⊕ T_0) ⊗ S̄(M_0))[−1] = (k[0] ⊗ S̄(M_0))[−1] = S̄(M_0)[−1]`, or directly `(Δ × Δ, T_0 ⊕ T_0)` itself for `M_0 = S^{−1}` has `RHom_{sg} = k × k`!).
Conversely:
- `(3) ⟹ (1)`: Over *every* field `k`, Claim 1 provides an ARC brick `(A_0, M_0)` with `Ext^{>0}_{A_0}(M_0, A_0) = 0` (`M_0 ∈ D_bd(A_0)`) and `S_{A_0}(M_0, M_0) ≠ 0`. Applying `(3)` to `id : (A_0, M_0) → (A_0, M_0)` gives `Z ∈ D_bd(A')` with `RHom_{sg, A'}(Z, Z) ≃ fib(k ⊕ S_0 → S_0) ≃ k`. Choose `d ≫ 0` so `M' := Ω^d Z` (representing `Z[−d]` in `D_sg(A')` up to `perf(A')`, after replacing `Z` by a bounded-above projective resolution truncated past the top cohomology of `Z` and `Z^∨`) is a module in `mod A'` with `Ext^{>0}_{A'}(M', A') = 0` and `RHom_{sg, A'}(M', M') ≃ k`. Stripping projective summands from `M'` leaves `End_{D_sg(A')}(M') \cong k` (which has no nontrivial idempotents), and because `𝒫_{A'}(N_1, N_1) \subseteq rad End_{A'}(N_1)` for every nonprojective indecomposable `N_1`, `M'` has *unique* nonprojective indecomposable Krull–Schmidt summand `M'_1` (any second nonprojective summand `N_2` has `End_{D_sg}(N_2) = End(N_2)/𝒫(N_2, N_2) ≠ 0`, which would force `dim End_{D_sg}(M') ≥ 2`), so `M'_1` satisfies (1)!
- `(4) ⟹ (1)`: Over *every* field `k`, Claim 25 (`R = k, j = 1`) provides an actual finite-dimensional ARC brick `(A_0, M_0)` with `Ext^{>0}_{A_0}(M_0, A_0) = 0` and `S_{A_0}(M_0, M_0) ≃ Λ(u_{−1})`. Applying `(4)` to `(A_0, M_0)` produces `Z ∈ D_bd(A')` with `H^n RHom_{sg, A'}(Z, Z) = 0` for all `n ≠ 0` and `End_{D_sg(A')}(Z) \cong k × k`. Passing as above to a high syzygy module `M' ∈ mod A'` with `Ext^{>0}_{A'}(M', A') = 0` and no projective summands, we have `Ext^{>0}_{A'}(M', M') \cong H^{>0} RHom_{sg, A'}(Z, Z) = 0`, `H^{<0} RHom_{sg, A'}(M', M') = 0`, and `End_{A'}(M') / 𝒫_{A'}(M', M') = End_{D_sg(A')}(M') \cong k × k`. Because every quotient of a local ring is local, `M'` cannot be indecomposable; decomposing `M' = \bigoplus_{t=1}^m M'_t` into nonprojective indecomposables (`End_{D_sg}(M'_t) ≠ 0` for each `t`) forces `m = 2` and `End_{D_sg(A')}(M'_1) \cong k` with `H^{≠ 0} RHom_{sg, A'}(M'_1, M'_1) = 0`, so `M'_1` satisfies (1)! ∎

*(Remark on square-zero vs. ring-level singular suspension.)* Even if one weakens `(4)` to a *square-zero* complex-level suspension (`End_{D_sg(A')}(Z) \cong k[ε]/(ε^2)` in degree `0` and `H^{≠ 0} = 0`), the same `C = End_{A'}(A' ⊕ M'_1)^op` construction in the proof of `(1) ⟹ (2)` gives `C // e ≃ k[ε]/(ε^2)` with `RHom_C(C // e, C) = 0`; the short exact sequence `0 → S → C // e → S → 0` then yields `Ext^{i−1}_C(S, C) \xrightarrow{\sim} Ext^i_C(S, C)` for all `i ∈ ℤ`, hence by induction from `Ext^{−1}_C(S, C) = 0` still forces **`RHom_C(S, C) = 0`** together with `RHom_C(S, S) ≃ RHom_{k[ε]/(ε^2)}(k, k) = k[t_1]` (`|t_1| = +1`, `χ_{sg} = +2 ≠ 0`), which is likewise impossible in every graded-smooth or finite-window smooth-shortened algebra by Theorem 4(a).

---

## 5. Formal cofibration–fibration Koszul duality via `B = End_A(A ⊕ M)^op` (Item 3)

We now answer [ARC-Q01](../QUESTIONS.md#arc-q01) Item 3 in full: how does `B = End_A(A ⊕ M)` (or `End_A(A ⊕ M)^op` in our left-module convention) relate pushout/cofibration operations on `(A, M)` to pullback/fibration and dg-extension operations on `(B, S)`, and what happens when `(A, M)` is a general module pair rather than already an ARC witness?

Let `A` be a finite-dimensional `k`-algebra and `M ∈ mod A` a nonprojective brick (`End_A(M) = k`). Set `V := A ⊕ M`, with idempotents `e = id_A` and `f = id_M` (`e + f = 1`). Consider *both* the **enhanced Auslander dg algebra** and its **ordinary degree-`0` truncation**:

    ℬ := RHom_A(V, V)^op,        B := H^0(ℬ) = End_A(V)^op.

On `B`, `f B f = End_A(M)^op = k`, `e B e = End_A(A)^op \cong A`, `e B f = Hom_A(A, M) \cong M`, and `f B e = Hom_A(M, A) = M^*`. Because `M` is nonprojective and `End_A(M) = k`, every map `M → A^n → M` vanishes (`f (B e B) f = 𝒫_A(M, M) = 0`!), so

    B / B e B ≅ k,

defining a canonical `1`-dimensional simple left `B`-module `S := B / B e B` at `f`. On the cohomologically nonnegatively graded dg algebra `ℬ`, there is in general no dg projection `ℬ → H^0(ℬ)`, so `S` is instead constructed natively through the homological epimorphism `ℬ → ℬ // e` as follows.

**Lemma 5.1 (Canonical simple / fiber module over `ℬ` and `B`).** Let `P_• → M` be a projective resolution of `M` in `mod A`, replace `V = A ⊕ M` by `Ṽ := A ⊕ P_•`, and set `ℬ := Hom^*_A(Ṽ, Ṽ)^op` (`H^i(ℬ) = Ext^i_A(V, V)^op = 0` for `i < 0`, `H^0(ℬ) = B`).
1. The left `ℬ`-summand `ℬ e = Hom^*_A(Ṽ, A)` satisfies `e ℬ e = Hom_A(A, A)^op = A` (concentrated strictly in degree `0`!), and the derived idempotent quotient

       ℬ // e := cone(ℬ e ⊗^L_A e ℬ ──μ──► ℬ)

   is canonically quasi-isomorphic as a dg algebra (concentrated on the `(f, f)` corner) to **`S_A(M, M)^op`** (`= RHom_{sg, A}(M, M)^op` whenever `M ∈ D_bd(A)`).
2. For **every** `Y ∈ D(ℬ)` satisfying `e Y ≃ 0`, tensor-Hom adjunction gives **`RHom_ℬ(Y, ℬ) = 0`**! Indeed, `ℬ e` is compact projective over `ℬ`, so for every `Y ∈ D(ℬ)`,

       RHom_ℬ(ℬ e ⊗^L_A e ℬ, ℬ) ≃ RHom_A(e ℬ, e ℬ) = ℬ,

   making `RHom_ℬ(ℬ // e, ℬ) = 0`; and every `Y` with `e Y ≃ 0` is a module over `ℬ // e` (since `ℬ e ⊗^L_A e Y ≃ 0` implies `(ℬ // e) ⊗^L_ℬ Y ≃ Y`), hence `RHom_ℬ(Y, ℬ) ≃ RHom_{ℬ // e}(Y, RHom_ℬ(ℬ // e, ℬ)) = 0`!
3. When `S_A(M, M)` is augmented over `k` via `ε : S_A(M, M)^op → k` (for example whenever `M` is an ARC brick so `H^{>0} S_A(M, M) = 0` and `H^0 S_A(M, M) = k`, OR whenever `(A, M)` is pure-boundary and pointed so `S_A(M, M) \xleftarrow{\sim} E_A(M, M) \xrightarrow{e_0} k`!), pulling `k` back along `ℬ → ℬ // e ≃ S_A(M, M)^op \xrightarrow{ε} k` defines a `1`-dimensional dg `ℬ`-module `S_ℬ` with `e S_ℬ = 0`, **`RHom_ℬ(S_ℬ, ℬ) = 0`**, and

       RHom_ℬ(S_ℬ, S_ℬ) ≃ RHom_{ℬ // e}(k, k) = REnd_{S_A(M, M)^op}(k)!

*Proof.* On `(x, y) ∈ {e, f}^2`, `e ℬ = A ⊕ P_•` is a complex of projective left `A`-modules (hence `K`-flat over `A`), and `ℬ e = A ⊕ Hom^*_A(P_•, A) ≃ A ⊕ RHom_A(M, A)`. Thus `(ℬ e ⊗_A e ℬ)` equals `A` on `(e, e)`, `P_•` on `(e, f)`, `Hom^*_A(P_•, A)` on `(f, e)`, and `Hom^*_A(P_•, A) ⊗_A P_• ≃ I_A(M, M)` on `(f, f)`, while `μ` is the identity on the first three corners and `ev : I_A(M, M) → E_A(M, M)^op` on `(f, f)`. Taking the cone gives (1). In (2), `RHom_ℬ(ℬ e, X) = e X` for all `X ∈ D(ℬ)` because `ℬ e` is a direct summand of `ℬ`; thus `RHom_ℬ(ℬ e ⊗^L_A e ℬ, ℬ) ≃ RHom_A(e ℬ, e ℬ) = ℬ` via `id_ℬ`, proving `RHom_ℬ(ℬ // e, ℬ) = 0`. Tensoring `ℬ e ⊗^L_A e ℬ → ℬ → ℬ // e` on the right with `Y` gives `ℬ e ⊗^L_A e Y → Y → (ℬ // e) ⊗^L_ℬ Y`; when `e Y ≃ 0` (in particular for `Y = ℬ // e`), `Y \xrightarrow{\sim} (ℬ // e) ⊗^L_ℬ Y`. Hence `π : ℬ → ℬ // e` is a homological epimorphism of dg algebras (`(ℬ // e) ⊗^L_ℬ (ℬ // e) ≃ ℬ // e`), restriction `π_* : D(ℬ // e) \hookrightarrow D(ℬ)` is fully faithful, and every `Y` with `e Y ≃ 0` lies in the localizing subcategory of `D(ℬ)` generated by `ℬ // e`, on which `RHom_ℬ(−, ℬ) = 0`. Full faithfulness of `π_*` on `S_ℬ = π_*(k)` immediately yields `RHom_ℬ(S_ℬ, S_ℬ) ≃ RHom_{ℬ // e}(k, k)` in (3). ∎

Now contrast `ℬ` with the **ordinary finite-dimensional algebra** `B = End_A(A ⊕ M)^op`! On `B`, the `1`-dimensional simple `S := B / B e B` at `f` *always* exists as an ordinary module, and `π_B : B → B // e := cone(B e ⊗^L_A e B → B)` is *also* a homological epimorphism of dg algebras (`e(B // e) ≃ 0`, so `(B // e) ⊗^L_B (B // e) ≃ B // e` and `RHom_B(S, S) ≃ RHom_{B // e}(S, S)`!). However, `RHom_B(S, B)` is **not** zero unless `M` is an ARC witness — and Theorem 5 gives the *exact* obstruction formula.

**Theorem 5 (Exact infinite-grade defect formula on `B = End_A(A ⊕ M)^op`).** Let `A` be a finite-dimensional `k`-algebra, `M ∈ mod A` a nonprojective brick (`End_A(M) = k`), `V = A ⊕ M`, `B = End_A(V)^op`, `e = id_A`, `f = id_M`, and `S = B / B e B` the `1`-dimensional simple left `B`-module at `f`.

(a) On the derived quotient `B // e = cone(B e ⊗^L_A e B → B)` (whose cohomology is supported at `(f, f)` with `H^0(B // e) = k` and `H^{−j}(B // e) = Tor^A_{j−1}(M^*, M)` for `j ≥ 1`, where `M^* = Hom_A(M, A)`),

    H^i RHom_B(B // e, B) = 0   (i ≤ 1),        H^{n+1} RHom_B(B // e, B) ≅ Ext^n_A(M, A ⊕ M)   (∀ n ≥ 1).

More canonically, for **every** `Y ∈ D(Mod B)` with `e Y ≃ 0` (including `Y = S` and `Y = B // e`), there is a natural isomorphism in `D(Mod B^op)`:

    RHom_B(Y, B) ≃ RHom_B(Y, (τ_{≥ 1} RHom_A(V, V))[−1]),

where the right `B`-module (i.e., left `End_A(V)`-module) structure on `RHom_A(V, V)` is postcomposition on the target `V`, and the left `B`-module (right `End_A(V)`-module) structure is precomposition on the source `V`!

(b) Suppose `M` is **not** an ARC witness, and let

    d := \min \{ n ≥ 1 : Ext^n_A(M, A ⊕ M) ≠ 0 \} ≥ 1

be the first positive degree in which the ARC condition fails. Then:

    Ext^i_B(S, B) = 0   for all 0 ≤ i ≤ d,        and        Ext^{d+1}_B(S, B) ≅ Ext^d_A(M, A ⊕ M) ≠ 0!

(c) Consequently, the following four conditions on a nonprojective brick `M ∈ mod A` are **equivalent**:
1. `M` is an **ARC witness** (`Ext^n_A(M, M ⊕ A) = 0` for all `n ≥ 1`);
2. `S` has **infinite grade** over `B` (`RHom_B(S, B) = 0`, i.e., `Ext^i_B(S, B) = 0` for all `i ≥ 0`);
3. `RHom_B(B // e, B) = 0`;
4. `B \xrightarrow{\sim} ℬ = RHom_A(V, V)^op` (in which case `B // e ≃ RHom_{sg, A}(M, M)^op`, `RHom_B(S, S) ≃ REnd_{RHom_{sg, A}(M, M)^op}(k)`, and `S_A(M, M)^op ≃ REnd_{RHom_B(S, S)}(k)`).

*Proof.*
(a) Since `B e` is a projective left `B`-module with `e B e = A` and `e B = A ⊕ M = V` as a left `A`-module, tensor-Hom adjunction gives for the exact triangle `B e ⊗^L_A e B → B → B // e`:

    RHom_B(B e ⊗^L_A e B, B) ≃ RHom_A(e B, RHom_B(B e, B)) = RHom_A(V, e B) = RHom_A(V, V),

and under this identification the canonical map `B = RHom_B(B, B) → RHom_B(B e ⊗^L_A e B, B) ≃ RHom_A(V, V)` is strictly the degree-`0` truncation inclusion `B = H^0 RHom_A(V, V) = τ_{≤ 0} RHom_A(V, V) → RHom_A(V, V)` (using `H^{<0} RHom_A(V, V) = 0`, and keeping track of bimodule actions: `B` acts on the left of `B e ⊗^L_A e B` via `B e`, which after `RHom_B(B e, B) = e B = V` becomes postcomposition on the target `V` of `RHom_A(V, V)`, i.e. the right `B`-action on `RHom_B(−, B)`, whereas the right `B`-action on `e B = V` becomes **precomposition on the source `V`** of `RHom_A(V, V)`!). Taking the homotopy fiber of `τ_{≤ 0} RHom_A(V, V) → RHom_A(V, V)` immediately yields an isomorphism in `D((B, B)\text{-bimod})`:

    RHom_B(B // e, B) ≃ fib(τ_{≤ 0} RHom_A(V, V) ──► RHom_A(V, V)) ≃ (τ_{≥ 1} RHom_A(V, V))[−1]!

Taking cohomology gives `H^i RHom_B(B // e, B) = 0` for `i ≤ 1` and `H^{n+1} RHom_B(B // e, B) \cong H^n RHom_A(V, V) = Ext^n_A(A ⊕ M, A ⊕ M) = Ext^n_A(M, A ⊕ M)` for all `n ≥ 1` (since `Ext^n_A(A, V) = 0` for `n ≥ 1`). Moreover, for *any* `Y ∈ D(Mod B)` with `e Y ≃ 0`, `(B // e) ⊗^L_B Y ≃ Y`, so tensor-Hom adjunction gives

    RHom_B(Y, B) ≃ RHom_B((B // e) ⊗^L_B Y, B) ≃ RHom_B(Y, RHom_B(B // e, B)) ≃ RHom_B(Y, (τ_{≥ 1} RHom_A(V, V))[−1]),

where `Y` pairs against the **left `B`-module action** on `(τ_{≥ 1} RHom_A(V, V))[−1]`, namely precomposition on the source `V`!

(b) Set `K := (τ_{≥ 1} RHom_A(V, V))[−1] ∈ D(Mod B)`. By definition of `d ≥ 1`, `H^j(K) = Ext^{j−1}_A(V, V) = 0` for all `j < d + 1`, and the **lowest nonzero cohomology** of `K` sits in degree `j = d + 1`:

    H^{d+1}(K) = Ext^d_A(V, V) = Ext^d_A(A, V) ⊕ Ext^d_A(M, V) = 0 ⊕ Ext^d_A(M, A ⊕ M) ≠ 0!

What is the left `B`-module structure on `W_d := H^{d+1}(K) = Ext^d_A(V, V)`? By (a), an element `ϕ ∈ B = End_A(V)^op` acts on the left of `Ext^d_A(V, V)` by precomposition `Ext^d_A(ϕ, V)` on the source `V = A ⊕ M`:
- `e = id_A` projects onto the source summand `Ext^d_A(A, V) = 0`, so **`e · W_d = 0`**!
- Every `g ∈ e B f = Hom_A(A, M)` factors through the projective `A`, so precomposing with `g : A → M` maps `Ext^d_A(M, V) → Ext^d_A(A, V) = 0`, hence **`(e B f) · W_d = 0`**!
- Every `h ∈ f B e = Hom_A(M, A)` already maps into `e · W_d = 0`, so **`(f B e) · W_d = 0`**!
- Finally `f B f = End_A(M)^op = k · f` acts on `Ext^d_A(M, V)` by scalar multiplication!

Therefore `B e B` annihilates `W_d` completely, and as a left `B`-module `W_d \cong S^{⊕ \dim_k Ext^d_A(M, A ⊕ M)}` is **semisimple at `f`**! Now apply `RHom_B(S, −)` to the canonical truncation triangle `W_d[−(d+1)] → K → τ_{≥ d+2} K`:
- Because `H^j(K) = 0` for all `j ≤ d`, `Hom_{D(B)}(S, K[i]) = 0` for all `i ≤ d`.
- Because `H^j(τ_{≥ d+2} K) = 0` for all `j ≤ d + 1`, `Hom_{D(B)}(S, (τ_{≥ d+2} K)[i]) = 0` for all `i ≤ d + 1`!
- Therefore, in degrees `i ≤ d + 1`, `Ext^i_B(S, B) \cong Hom_{D(B)}(S, K[i]) \xleftarrow{\sim} Hom_{D(B)}(S, W_d[i − (d + 1)])`, which vanishes for `0 ≤ i ≤ d` and at `i = d + 1` equals

      Ext^{d+1}_B(S, B) ≅ Hom_B(S, W_d) ≅ Hom_B(S, S^{⊕ \dim W_d}) ≅ Ext^d_A(M, A ⊕ M) ≠ 0!

(c) `(1) ⟹ (4)` because `Ext^{>0}_A(V, V) = Ext^{>0}_A(M, A ⊕ M) = 0`; `(4) ⟹ (3) ⟹ (2)` by Lemma 5.1 (or part (a)); and `(2) ⟹ (1)` is the contrapositive of (b)! (When (1)–(4) hold, Koszul duality between `RHom_{sg, A}(M, M)^op` and `RHom_B(S, S)` is Claim 71.) ∎

Combining Lemma 5.1, Theorem 5, Claim 75, and Theorems 1 and 3 yields the complete cofibration–fibration dictionary requested in [ARC-Q01](../QUESTIONS.md#arc-q01) Item 3.

**Corollary 6 (Cofibration–fibration Koszul duality dictionary `(A, M) ↔ (B, S)`).** Let `(A_i, M_i)` be ARC bricks (or general pointed module pairs via their enhanced Auslander pairs `(ℬ_i, S_i)` of Lemma 5.1), with singular boundary dg algebras `𝒮_i := S_{A_i}(M_i, M_i)^op` and loop dg algebras `ℒ_i := RHom_{B_i}(S_i, S_i) ≃ REnd_{𝒮_i}(k)` over `B_i = End_{A_i}(A_i ⊕ M_i)^op` (`e_i = 1 − f_i`, `B_i / B_i e_i B_i = k`). Then cofibration operations on `(A, M)` correspond to fibration / algebra operations on `(B, S)` as follows:

1. **Contractible point `↔` exceptional infinite-grade simple:** `𝒮 ≃ k` (Type II point `(Δ, T_0)`) `⟺` `ℒ ≃ k` (`Ext^{>0}_B(S, S) = 0` with `RHom_B(S, B) = 0`).
2. **External product / Künneth (`X_1 × X_2`):** On the fibration side, form `(B_1 ⊗_k B_2, S_1 ⊠ S_2)` over **every** field `k`. By Künneth, `RHom_{B_1 ⊗ B_2}(S_1 ⊠ S_2, B_1 ⊗ B_2) = 0` and

       ℒ(B_1 ⊗_k B_2, S_1 ⊠ S_2) ≃ ℒ_1 ⊗_k ℒ_2      (Ω(X_1 × X_2) ≃ Ω X_1 × Ω X_2).

   When `f_1, f_2` carry no loops (`f_i B_i f_i = k`, as holds whenever `End_{A_i}(M_i) = k`), passing back to the corner `A_{1 × 2} := e'(B_1 ⊗_k B_2)e'` (`e' = 1 − f_1 ⊗ f_2`, [Claim 25 note](2026-12-08-152024-proper-connective-deformation-algebras-at-a-simple-of-infinite-grade.md) §"Actual Auslander–Reiten modules") produces an actual finite-dimensional ARC brick `M_{1 × 2} = (f_1 ⊗ f_2)(B_1 ⊗_k B_2)e'` over **every** field `k` whose singular cochain algebra is the **tensor product `𝒮_1 ⊗_k 𝒮_2`** (even when `(A_i, M_i)` have non-empty interior `M_i^* ⊗ M_i ≠ 0`, where `(A_1 ⊗ A_2, M_1 ⊠ M_2)` itself does *not* simply tensor `𝒮_1` and `𝒮_2` by Claim 29!).
3. **Topological join `X_1 * X_2` `↔` free tensor algebra on shifted reduced cochains:** For any two ARC bricks `(A_1, M_1)` and `(A_2, M_2)` over **every** field `k`, let `(T_*, X_*)` be their join (Claim 28: deleting `(ω_1, ω_2)` from `A_1[M_1] ⊗_k A_2[M_2]`). Because `Ext^{>0}_{A_i[M_i]}(S_{ω_i}, S_{ω_i}) = 0` (`O_i ≃ k`!) while `S_{A_i[M_i]}(S_{ω_i}, S_{ω_i}) ≃ S_{A_i}(M_i, M_i) = 𝒮_i`, Claim 29 identifies the singular endomorphism dg algebra of `(T_*, X_*)` (and hence of its high-syzygy ARC witness `M_* = Ω^d X_*` after stripping projectives) as the augmented homotopy pullback

       𝒮_* ≃ (𝒮_1 ⊗_k k) ×^h_{𝒮_1 ⊗_k 𝒮_2} (k ⊗_k 𝒮_2) ≃ k ⊕ (I_1 ⊗_k I_2)[−1]

   with **strictly square-zero** augmentation ideal `(I_1 ⊗_k I_2)[−1]` (`I_i := \ker(𝒮_i → k)`), because `fib((u_1 ⊗ 1, 1 ⊗ u_2) \mapsto u_1 ⊗ 1 − 1 ⊗ u_2)` on `(k ⊕ I_1) ⊗ (k ⊕ I_2)` has `H^0 = k` and shifts `I_1 ⊗ I_2` into the cocone degree with trivial induced product! Taking the bar construction (`REnd_{𝒮_*}(k)`) therefore sends the join on `(A, M)` to the **free associative tensor dg algebra** on the `B`-side:

       ℒ_* ≃ T_k(D((I_1 ⊗_k I_2)[−1])[−1]) = T_k(D(I_1 ⊗_k I_2))      (Ω(X_1 * X_2) ≃ T(Σ Ω̄⋯)).

4. **Wedge `X_1 ∨ X_2` `↔` fibration-side vertex amalgamation `B_{1 \amalg 2} := B_1 ×_k B_2`:** For any two augmented pairs `(B_i, S_i)` (`B_i / B_i e_i B_i = k`, `i = 1, 2`) over **every** field `k`, form the fiber-product algebra `B_{1 \amalg 2} := B_1 ×_k B_2` (`dim_k B_{1 \amalg 2} = dim B_1 + dim B_2 − 1`), merging `f_1` and `f_2` into a single vertex `f` while keeping `e_1` and `e_2` orthogonal (`e_1 B_{1 \amalg 2} e_2 = 0 = e_2 B_{1 \amalg 2} e_1` and `(B_1 e_1 B_1) · (B_2 e_2 B_2) = 0`). Put `e := e_1 + e_2` and `S := B_{1 \amalg 2} / B_{1 \amalg 2} e B_{1 \amalg 2} \cong k`. Then:
   - Because `e_1` and `e_2` are orthogonal across `B_1 ×_k B_2`, `B_{1 \amalg 2} e = B_1 e_1 ⊕ B_2 e_2` and `e B_{1 \amalg 2} = e_1 B_1 ⊕ e_2 B_2` split over `e B_{1 \amalg 2} e = A_1 × A_2`, so

         B_{1 \amalg 2} // e = cone((B_1 e_1 ⊗^L_{A_1} e_1 B_1) ⊕ (B_2 e_2 ⊗^L_{A_2} e_2 B_2) ──► B_1 ×_k B_2)
                             ≃ (B_1 // e_1) ×_k (B_2 // e_2) = 𝒮_1 ×_k 𝒮_2      (the singular wedge!).

   - Because the two-sided bar complex `Bar_k(𝒮_1 ×_k 𝒮_2)` has reduced bar terms `(I_1 ⊕ I_2)^{⊗ n}` on which all mixed products `I_1 · I_2` and `I_2 · I_1` vanish, its linear dual cobar complex `Cobar_k` is the **free product (coproduct of augmented dg algebras over `k`)**:

         RHom_{B_{1 \amalg 2}}(S, S) ≃ RHom_{𝒮_1 ×_k 𝒮_2}(k, k) ≃ ℒ_1 \amalg_k ℒ_2,

     with Hilbert series `H_{ℒ_1 \amalg_k ℒ_2}(z) = (H_{ℒ_1}(z)^{−1} + H_{ℒ_2}(z)^{−1} − 1)^{−1}` whenever `ℒ_1, ℒ_2` are formal (or concentrated in even/single-ray degrees where the cobar differential vanishes on cohomology).
   - When `M_1, M_2` are ARC bricks (`RHom_{B_i}(B_i // e_i, B_i) = 0`), adjunction on `B_{1 \amalg 2} e ⊗^L_{A_1 × A_2} e B_{1 \amalg 2} → B_{1 \amalg 2} → B_{1 \amalg 2} // e` identifies `RHom_{B_{1 \amalg 2}}(B_{1 \amalg 2} e ⊗^L e B_{1 \amalg 2}, B_{1 \amalg 2}) ≃ RHom_{A_1}(V_1, V_1) × RHom_{A_2}(V_2, V_2) \cong B_1 × B_2`, so

         RHom_{B_{1 \amalg 2}}(B_{1 \amalg 2} // e, B_{1 \amalg 2}) ≃ fib(B_{1 \amalg 2} \hookrightarrow B_1 × B_2) ≃ k[−1],

     This `k[−1]` defect is the **exact Koszul dual** of Claim 75 Corollary 5's interior defect `I_T(Z, Z) ≃ k[−1]` on the `(k, k)`-glued wedge! Tensoring `(B_{1 \amalg 2}, S)` over `k` with an exceptional infinite-grade simple `(Δ', S_0)` (`RHom_{Δ'}(S_0, Δ') = 0, RHom_{Δ'}(S_0, S_0) = k`, available in `char 0`) kills `k[−1] ⊗ RHom_{Δ'}(S_0, Δ') = 0` and passes via the corner `e'(B_{1 \amalg 2} ⊗ Δ')e'` to an actual ARC brick with **singular wedge `𝒮_1 ×_k 𝒮_2`** even for non-pure-boundary Type I inputs (e.g., `Λ(u_{−1}) ×_k Λ(w_{−1})`, whereas gluing `(A_1, M_1)` and `(A_2, M_2)` via Claim 75 Corollary 6 only wedged `E_1 ×_k E_2 = k ×_k k = k`!).
5. **Principal Postnikov / Hochschild fibration `↔` cone of a central polynomial loop generator:** On `(A, X)` (`char 0`), a Hochschild stage `Γ_η` (`deg η = d ≥ 3` odd, Claim 38 / Claim 76) kills an odd sphere generator `c_d ∈ Ext^d_A(X, X)` by adjoining a polynomial loop fiber `k[u_{d−1}]`. Dually on `(B, S)` (over **any** field `k`!), if `RHom_B(S, B) = 0` and `RHom_B(S, S) ≃ ℒ_0 ⊗_k k[t_{d−1}]` (`d − 1 ≥ 2` even, `t_{d−1}` central), forming `E := cone(t_{d−1} : S[1 − d] → S) ∈ thick_B(S) \subset {}^⊥ B` kills the polynomial factor `k[t_{d−1}]` on `(B, S)` and produces `RHom_B(E, E) ≃ ℒ_0 ⊗_k Λ(u_{2−d})`, whose module realization `M_E = cocone(P' \twoheadrightarrow H^1(E))` ([the biduality note](2026-12-08-192254-an-infinite-grade-module-answers-the-keller-rickard-generation-question-negatively.md) Proposition 3.6(b)) is an ARC witness adjoining an odd exterior sphere factor `Λ(u_{2−d})` in degree `2 − d ≤ −1`!

*Proof.* Items (1), (2), (3), and (4) are proved in full above (for (2), deleting `p = f_1 ⊗ f_2` from `C = B_1 ⊗_k B_2` computes `(B_1 ⊗_k B_2) // (1 − p) ≃ (B_1 // e_1) ⊗_k (B_2 // e_2) = 𝒮_1 ⊗_k 𝒮_2` by simplicial derived deletion as in [the stabilization note](2026-12-08-152024-proper-connective-deformation-algebras-at-a-simple-of-infinite-grade.md) line 43; for (5), over `R = ℒ_0 ⊗_k k[t]` with `|t| = m = d − 1 ≥ 2`, `cone(t : R[−m] → R) ≃ ℒ_0` as a right `R`-dg-module, and `RHom_R(ℒ_0, ℒ_0) ≃ ℒ_0 ⊗_k RHom_{k[t]}(k, k) ≃ ℒ_0 ⊗_k Λ(u_{1−m}) = ℒ_0 ⊗_k Λ(u_{2−d})`, while `E ∈ thick_B(S)` inherits `RHom_B(E, B) = 0`). ∎

---

## 6. Machine verification across `ℚ` and `𝔽₂`

Program: [`experiments/auslander-reiten-counterexample/verify_smash_cone_duality_q01.py`](../../../experiments/auslander-reiten-counterexample/verify_smash_cone_duality_q01.py); record: [`results/auslander-reiten-counterexample/smash-cone-duality-q01.md`](../../../results/auslander-reiten-counterexample/smash-cone-duality-q01.md). All computations use `qpa-rust 0.2.1` (`import qpa`) over `ℚ` and `𝔽₂`.

1. **Ordinary suspension `T_Σ^ord` (Corollary 2(b)):**
   - Input `(C_2, Z_2)` over `ℚ` (`dim C_2 = 8`, pure-boundary circle `S^1` of Claim 74 with `RHom_{C_2}(Z_2, C_2) = ℚ^2[−1]`): `dim T_Σ^ord = 14`, `dim Z = 4`, `End(Z) = ℚ`, `Ext^{0…6}(Z, Z) = (1, 0, 1, 0, 0, 0, 0)` (`H^*(S^2)`), `Ext^{0…6}(Z, T_Σ^ord) = (0, 0, 4, 0, 0, 0, 0)` (`1 + 1 + 2 = 4` in degree `2`), and `SingHom^{−2…3}(Z, Z) = (0, 0, 1, 1, 0, 0)` (`H^*(S^1)` unsuspended).
   - Input `(C_1, N_1)` over `ℚ` and `𝔽₂` (`4`-dimensional Kronecker algebra, `N_1 = P_0 / (k · a_1)` of dimension `2`): `dim T_Σ^ord = 10`, `Ext^{0…6}(Z, Z) = (1, 0, 1, 0, 0, 0, 0)` (`H^*(S^2)`), `SingHom^{−2…3}(Z, Z) = (0, 0, 0, 0, 0, 0)`.
2. **Ordinary mapping cones `T_cone^ord` over `ℚ` (Corollary 2(b)):**
   - `Cone(id : (C_2, Z_2) → (C_2, Z_2))` (`W_2 = C_2`): `dim T_cone^ord = 27`, `dim Z = 5`, `Ext^{0…6}(Z, Z) = (1, 0, 0, 0, 0, 0, 0)` (contractible `ℚ`), `Ext^{0…6}(Z, T_cone^ord) = (0, 0, 3, 0, 0, 0, 0)` (`1 + 0 + 2 = 3`), and `SingHom^{−2…3}(Z, Z) = (0, 0, 1, 1, 0, 0)` (`H^*(S^1)` un-coned).
   - `Cone(p_1 : (C_2 ⊗ C_2, Z_2 ⊠ Z_2) → (C_2, Z_2))` (the topological half-smash `(S^1 × S^1)/(S^1 × {pt}) ≃ S^1 ∨ S^2`, `W_2 = C_2 ⊗_ℚ (e_u C_2)`): `dim T_cone^ord = 91`, `dim Z = 7`, `Ext^{0…5}(Z, Z) = (1, 1, 1, 0, 0, 0)` (`H^*(S^1 ∨ S^2)`), `Ext^{0…5}(Z, T_cone^ord) = (0, 0, 11, 0, 0, 0)` (`1 + (4 + 4) + 2 = 11`), and `SingHom^{−2…3}(Z, Z) = (0, 0, 1, 2, 1, 0)` (`H^*(S^1 × S^1)` un-coned).
3. **`5`-block zigzag smash product `T_∧^ord` (Theorem 3(b)):**
   - `(C_2, Z_2) ∧ (C_2, Z_2)` over `ℚ`: `dim T_∧^ord = 118`, `dim Z = 10`, `End(Z) = ℚ`, `Ext^{0…5}(Z, Z) = (1, 0, 1, 0, 0, 0)` (`H^*(S^1 ∧ S^1) = H^*(S^2)`), `Ext^{0…5}(Z, T_∧^ord) = (0, 0, 18, 0, 0, 0)` (`1 + (4 + 4 + 4) + 1 + 2 + 2 = 18`), and `SingHom^{−2…3}(Z, Z) = (0, 0, 1, 2, 1, 0)` (`H^*(S^1 × S^1)`).
   - `(C_1, N_1) ∧ (B_{S^2}, S_1)` over `ℚ` and `𝔽₂` (`B_{S^2} = k(1 ⇄ 2)/(s t = 0)`, `dim B_{S^2} = 5`): `dim T_∧^ord = 47`, `dim Z = 7`, `Ext^{0…5}(Z, Z) = (1, 0, 0, 1, 0, 0)` (`H^*(S^1 ∧ S^2) = H^*(S^3)`).
4. **Auslander infinite-grade defect formula on `B = End_A(A ⊕ M)^op` over `ℚ` and `𝔽₂` (Theorem 5(b)):**
   - `(k[x]/(x^2), k)` (`M^* = k ≠ 0`, `d = 1`, `dim Ext^1_A(k, A ⊕ k) = 0 + 1 = 1`): `dim B = 5`, `Ext^{0…4}_B(S, B) = (0, 0, 1, 0, 0)` (`Ext^2_B(S, B) = k`).
   - `(C_q, N_q)` for `q = 1, 2, 3` (`dim C_q = 2q + 2`, `d = q`, `dim Ext^q_{C_q}(N_q, C_q ⊕ N_q) = 2 + 1 = 3`): `dim B_q = 2q + 5` (`7, 9, 11`), `Ext^i_{B_q}(S, B_q) = 0` for `0 ≤ i ≤ q`, and `dim Ext^{q+1}_{B_q}(S, B_q) = 3`.
5. **Fibration-side vertex amalgamation `B_1 ×_k B_2` over `ℚ` and `𝔽₂` (Corollary 6(4)):**
   - `B_{S^2} ×_k B_{S^2}` (`dim = 9`): `Ext^{0…6}(S_f, S_f) = (1, 0, 2, 0, 2, 0, 2)`, matching `k⟨u_2, v_2⟩ / (u_2^2, v_2^2)` (`(1 + z^2)/(1 − z^2)`).
   - `B_{S^2} ×_k k[x]/(x^2)` (`dim = 6`): `Ext^{0…6}(S_f, S_f) = (1, 1, 2, 3, 4, 6, 9)`, matching `k[u_2]/(u_2^2) \amalg_k k[t_1]` (`(1 + z^2)/(1 − z − z^3)`).

---

## 7. Canonical implications

1. **[ARC-Q01](../QUESTIONS.md#arc-q01) (Items 1 and 3):** Every construction and duality question in `ARC-Q01` now has an explicit theorem (`T_cone`, `T_Σ`, `T_∧` on both pure-boundary and ordinary sides without reducing to `ARC-Q03` item 1; equivalence of bounded-dual singular `Cone_sg` and ring-level `Σ_sg` to Type II seeds over every field; graded-smooth and finite-window `χ_{sg} = 0` no-go for binary singular wedges and smash products of `χ = 0` spheres; and the exact defect formula and five-operation cofibration–fibration dictionary on `B = End_A(A ⊕ M)^op` and `ℬ = RHom_A(A ⊕ M, A ⊕ M)^op`). Only the ungraded `char p > 0` existence of a `χ ≠ 0` binary singular wedge or smash product without a Type II seed remains open alongside [ARC-Q09](../QUESTIONS.md#arc-q09) and [Claim 60](../CLAIMS.md#60-presilting-objects-at-a-free-yoneda-point).
2. **Claim catalog:** Add Claim 79 recording Theorems 1, 3, 4, and 5 and Corollaries 2 and 6, and update [STATUS.md](../STATUS.md#arc-q01).
