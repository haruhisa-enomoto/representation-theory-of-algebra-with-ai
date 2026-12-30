# Unified proof of the brick-finiteness equivalence collapse

Date: 2026-11-22T07:19:11+09:00
Agent: Antigravity (Gemini)
Status: proved/agent; independent audit deferred, not owner-checked.

## Purpose and scope

This note reorganizes and simplifies the proofs behind the fixed-algebra
equivalence collapse in the brick-finiteness network
([Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse)
and its dependencies in Claims 14, 17, 31, 55, 56). In particular:

1. The core collapse holds over **every field `k`** (including finite and
   imperfect fields), with a direct, self-contained proof of the presilting
   reduction layer (`W_θ = J(U)`, `T_θ = Fac(H⁰(U))`, `U^{⊥_{0,1}} ≃ B_U-Mod`,
   and `K₀`-independence of `W_θ`-simples) that avoids Buan–Hanson, two-term
   simple-minded collections, and the reflection-cone machinery.
2. Over **infinite fields**, fixed-class stable brick-discreteness joins the
   equivalence class directly from [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength).
3. Over **algebraically closed fields**, ordinary brick-discreteness, absence
   of generic bricks (with arbitrary endomorphism division ring), and absence
   of generic grains join the class. The generic-brick implication is proved
   directly by minimal-rank induction from the Bongartz-triangle reduction,
   avoiding general universal localizations (`2026-09-24-074857`) and the
   vertex-dimension-two localization analysis (`2026-11-18-081953`).
4. Simultaneous `θ`-stability of every finite semibrick (`(Stab)`) is
   explicitly separated as **strictly weaker** than the collapsed class (it
   already holds for the E-infinite 2-arrow Kronecker algebra).

## Conventions

Let `k` be a field and `A` a finite-dimensional `k`-algebra with `n` simple
left modules `S_1, ..., S_n` up to isomorphism, and corresponding pairwise
nonisomorphic indecomposable projective left modules `P_1, ..., P_n`. Write
`A-mod` for finite-dimensional left `A`-modules and `A-Mod` for all left
`A`-modules (right modules follow via `A^op`). For `M ∈ A-mod`, let
`[M] ∈ K₀(A-mod) ≅ ℤ^n` denote its composition-factor vector and `ℓ(M)` its
composition length.

Put `d_i := dim_k End_A(S_i) ≥ 1`. For `θ = Σ c_i [P_i] ∈ K₀(A-proj) ≅ ℤ^n`,
define the projective pairing

```text
⟨θ, M⟩ := Σ c_i dim_k Hom_A(P_i, M) = Σ c_i d_i [M : S_i].
```

Since `d_i ≥ 1`, `θ ↦ ⟨θ, -⟩` identifies `K₀(A-proj) ⊗_ℤ ℚ ≅ Hom_ℚ(K₀(A-mod), ℚ)`.
A nonzero `M ∈ A-mod` is `θ`-semistable if `⟨θ, M⟩ = 0` and `⟨θ, L⟩ ≤ 0` for
every submodule `L ⊆ M`, and `θ`-stable if `⟨θ, L⟩ < 0` for every proper
nonzero submodule `0 < L < M`. For an `(A, D)`-bimodule `M` of finite right
`D`-dimension over a division `k`-algebra `D`, define `⟨θ, M⟩_D` using `dim_D`
and test `(A, D)`-subbimodules. Write `Σ(A) ⊆ K₀(A-proj) ⊗_ℤ ℝ` for the support
of the two-term silting fan.

## Theorem (Three-tier fixed-algebra collapse)

Let `A` be a finite-dimensional algebra over a field `k` with `n` simples.

### Tier 1 (Arbitrary field `k`)

The following nine conditions on `A` are equivalent:

- **(D)** `E`-finiteness (Demonet's hypothesis): `K₀(A-proj) ⊆ Σ(A)`.
- **(SBT-endo)** No integral `θ ∈ K₀(A-proj)` has infinitely many pairwise
  nonisomorphic `θ`-stable modules of one common endolength `dim_{End_A(B)} B`.
- **(Eno)** Every semibrick in `A-mod` is finite (Enomoto's hypothesis).
- **(U)** The `n` ordinary simples are the unique `n`-element semibrick in `A-mod`.
- **(W)** Every wide subcategory of `A-mod` is functorially finite (equivalently,
  every wide subcategory is covariantly finite).
- **(K₀)** Every finite semibrick in `A-mod` has `ℚ`-linearly independent
  classes in `K₀(A-mod)` (equivalently, `K₀(W) → K₀(A-mod)` is injective for
  every wide subcategory `W`).
- **(H)** For all nonzero `M, N ∈ A-mod`, `[M] = [N]` implies `Hom_A(M, N) ≠ 0`.
- **(Circ)** No `ℚ`-linearly dependent finite semibrick in `A-mod` is
  simultaneously `θ`-stable for an integral weight `θ ∈ K₀(A-proj)`.
- **(Obs)** For every `X, Y ∈ A-mod` with `Hom_A(X, Y) = 0`, there exists a
  functorially finite torsion class `T` with `X ∈ T` and `Y ∈ T^⊥`
  (equivalently, `f-tors A` is dense in `(tors A, τ_obs)`).

Moreover, **(W)** is also equivalent over every field `k` to:

- **(LF) / (RF)** Every semibrick in `A-mod` is left finite (equivalently,
  every semibrick is right finite).

### Tier 2 (Infinite field `k`)

If `k` is infinite, the Tier 1 conditions are also equivalent to:

- **(SBT)** Stable brick-discreteness: no integral `θ ∈ K₀(A-proj)` has
  infinitely many pairwise nonisomorphic `θ`-stable modules of one common
  class in `K₀(A-mod)` (equivalently, one ordinary dimension).

### Tier 3 (Algebraically closed field `k = k̄`)

If `k` is algebraically closed, the Tier 1–2 conditions are also equivalent to:

- **(BD)** Brick-discreteness: `A-mod` has only finitely many bricks in each
  dimension vector (equivalently, no infinite fixed-dimension semibrick).
  In particular, **(SBT) ⇔ (BD)** settles the Chindriș–Kinser–Weyman
  stable-brick conjecture.
- **(GB)** `A-Mod` admits no generic brick (infinite `k`-dimension, finite
  endolength over `D = End_A(G)^op`, for arbitrary division ring `D`).
- **(GG)** `A-Mod` admits no generic grain ([Claim 17](../CLAIMS.md#17-generic-grains-characterize-failure-of-e-finiteness)).

### Corollary (Equivalence of universal conjectures)

Over any algebraically closed field `k` (or in any fixed characteristic), the
universal conjectures asserting that `(D)` (Demonet), `(SBT)` (stable brick BT II),
`(BD)` (ordinary brick BT II / strong semibrick), `(GB)` (Mousavand–Paquette
generic-brick), `(Eno)` (Enomoto), `(U)` (finite-size semibrick uniqueness),
`(W)` (all-wide functorial finiteness), or `(LF)` (all semibricks left finite)
implies brick-finiteness are all equivalent, algebra by algebra. Over an
arbitrary field `k`, Demonet (`(D)`), fixed-endolength stable brick BT II
(`(SBT-endo)`), Enomoto (`(Eno)`), `(U)`, `(W)`, `(LF)`, `(K₀)`, `(H)`, and
`(Obs)` are likewise equivalent algebra by algebra, whereas `(BD)` holds
trivially over finite fields (refuting Schroll–Treffinger Conjecture 2 in
[Claim 54](../CLAIMS.md#54-ordinary-length-in-the-second-tau-brauer-thrall-conjecture-over-finite-fields)).

---

## Proof architecture

The proof uses two self-contained elementary lemmas (Sections 1 and 2) and
closes the full Tier 1 cycle in Section 3, before adding Tiers 2–3 in Sections
4–5.

```text
Tier 1 (any field k):
  (D) ──[§1]──► (Circ) ──[§2]──► (H) ──[§2]──► (K₀) ──► (Circ)
   │                              │
   │                              ├──[§3]──► (U) ──► (Eno) ──► (SBT-endo) ──[Claim 55]──► (D)
   │                              │                   ▲
   ├──[§3: (D)+(H)⇒(W)]───────────┴──► (W) ──[3 lines]┘
   └──[§3: (D)+(H)⇒(Obs)]────────────► (Obs) ──[4 lines]──► (H)

Tier 2 (infinite k):   (Eno) ──► (SBT) ──[Claim 55]──► (D)

Tier 3 (k = k̄):
  (H) ──[MP]──► (BD) ──► (SBT)
  (D) ──[§5]──► (GB) ──[Claim 14]──► (BD)
  (D) ◄──[Claim 17]──► (GG)
```

---

## Section 1. Two-term presilting reduction (any field `k`)

Let `U = (P^{-1} →^u P^0) ∈ 2-psilt(A)` be a basic two-term presilting complex
with indecomposable summands `U_1, ..., U_m`, and let
`θ = Σ_{l=1}^m c_l g(U_l) ∈ C°(U)` with `c_l > 0` (`U = 0` gives `θ = 0`).
For any `M ∈ A-Mod`, `Hom_{D(A-Mod)}(U, M) = ker Hom_A(u, M) = Hom_A(H⁰(U), M)`
and `Hom_{D(A-Mod)}(U, M[1]) = coker Hom_A(u, M)`. Hence for `M ∈ A-mod`,

```text
⟨g(U_l), M⟩ = dim_k Hom(U_l, M) − dim_k Hom(U_l, M[1]),
```

and the same holds with `dim_D` for `(A, D)`-bimodules of finite `D`-dimension.
Put `T_U := Fac(H⁰(U)) ⊆ A-mod`, `F̄_U := {M ∈ A-mod : Hom(U, M) = 0}`,
`U^{⊥_{0,1}} := {M ∈ A-Mod : Hom(U, M) = 0 = Hom(U, M[1])}`, and
`J(U) := U^{⊥_{0,1}} ∩ A-mod`.

**Lemma 1.1 (`W_θ = J(U)` and `T_θ = T_U`).**
1. A finite module `M ∈ A-mod` (or an `(A, D)`-bimodule `M` of finite right
   `D`-dimension) is `θ`-semistable if and only if `M ∈ U^{⊥_{0,1}}`.
2. `T_U = Fac(H⁰(U))` is a functorially finite torsion class in `A-mod` equal
   to `T_θ := {M ∈ A-mod : ⟨θ, N⟩ > 0 for every nonzero quotient N of M}`.

*Proof.*
Applying `Hom(U, -[1])` to the canonical truncation triangle
`H^{-1}(U)[1] → U → H⁰(U) → H^{-1}(U)[2]` gives `Hom(U, H⁰(U)[1]) = 0` because
`Hom(U, U[1]) = 0` and `Hom(U, H^{-1}(U)[2]) = 0` by degrees. Since
`Hom(U, -[1]) = coker Hom_A(u, -)` is right exact and commutes with filtered
colimits (as `P^{-1}, P^0` are finitely generated projective), `Hom(U, X[1]) = 0`
for every quotient `X` of a coproduct `H⁰(U)^{(I)}`.

(1) If `M` is `θ`-semistable, let `T := Tr_{H⁰(U)}(M) ⊆ M` be the sum of images
of all `A`-maps `H⁰(U) → M` (an `(A, D)`-subbimodule when `M` is a bimodule).
Then `Hom(U, T[1]) = 0`. If `T ≠ 0`, then `Hom(H⁰(U), T) ≠ 0`, giving
`⟨θ, T⟩ = Σ c_l dim Hom(U_l, T) > 0`, contrary to `θ`-semistability. Hence
`T = 0`, so `Hom(U, M) = 0`. Applying the same argument over `A^op` to the dual
`D_k(M)` (respectively `M^∨ = Hom_D(M, D)`), which is `(-θ)`-semistable, and
the dual two-term presilting complex `U^* = Hom_A(U, A)[1]` (for which
`Hom_{A^op}(U^*, M^∨)` is the dual of `Hom(U, M[1])`) yields `Hom(U, M[1]) = 0`.
Conversely, if `M ∈ U^{⊥_{0,1}}`, then `⟨θ, M⟩ = 0`, and every subobject
`L ⊆ M` satisfies `Hom(U, L) ⊆ Hom(U, M) = 0`, so
`⟨θ, L⟩ = -Σ c_l dim Hom(U_l, L[1]) ≤ 0`.

(2) Applying `Hom(-, X)` to `H^{-1}(U)[1] → U → H⁰(U) → H^{-1}(U)[2]` for
`X ∈ T_U` shows `Ext¹_A(H⁰(U), X)` embeds into `Hom(U, X[1]) = 0` (since
`Hom(H^{-1}(U)[2], X) = 0`). Thus `T_U = Fac(H⁰(U))` is closed under extensions
as well as quotients, hence is a torsion class; by Smalø's characterization
(`Fac` of a finite module), `T_U` is functorially finite. Every nonzero
`N ∈ T_U` satisfies `Hom(U, N[1]) = 0` and `Hom(U, N) ≠ 0`, so `⟨θ, N⟩ > 0`,
giving `T_U ⊆ T_θ`. Conversely, every `X ∈ F̄_U = T_U^⊥` has `Hom(U, X) = 0`
and hence `⟨θ, X⟩ ≤ 0`; any nonzero map `M → X` with `M ∈ T_θ` would have an
image with both `⟨θ, -⟩ > 0` and `⟨θ, -⟩ ≤ 0`, so `Hom(T_θ, F̄_U) = 0` and
`T_θ ⊆ ^⊥(F̄_U) = T_U`. `□`

**Lemma 1.2 (Bongartz reduction and `K₀`-independence).**
There exists a finite-dimensional `k`-algebra `B_U` and a ring epimorphism
`A → B_U` identifying `B_U-Mod ≃ U^{⊥_{0,1}}` (preserving underlying `k`-vector
spaces) and `B_U-mod ≃ J(U) = W_θ`. Moreover, the simple objects
`S_1', ..., S_r'` of `W_θ` have `ℚ`-linearly independent classes in `K₀(A-mod)`,
and `r < n` whenever `U ≠ 0`.

*Proof.*
Take a right `add(U)`-approximation `U' → A[1]` in `K^b(A-proj)` and complete
it to a triangle

```text
A → V → U' → A[1].
```

Then `V` is two-term. Applying `Hom(U, -)` (using surjectivity of
`Hom(U, U') → Hom(U, A[1])`) gives `Hom(U, V[1]) = 0`; applying `Hom(-, U[1])`
and `Hom(-, V[1])` (using `Hom(A, -[1]) = 0` for two-term complexes) gives
`Hom(V, U[1]) = 0 = Hom(V, V[1])`. Thus `T^+ := U ⊕ V` is two-term silting.

For every `M ∈ U^{⊥_{0,1}}`, applying `Hom_{D(A-Mod)}(-, M)` to
`A → V → U' → A[1]` gives `Hom(V, M[1]) = 0` and `Hom(V, M) →^∼ Hom_A(A, M) = M`.
Set `Q_U := H⁰(V) / t_{T_U}(H⁰(V)) ∈ A-mod`. As in Lemma 1.1, `Hom(U, V[1]) = 0`
gives `Hom(U, H⁰(V)[1]) = 0`, hence `Hom(U, Q_U[1]) = 0` by right exactness;
and `Q_U ∈ T_U^⊥` gives `Hom(U, Q_U) = 0`. Thus `Q_U ∈ J(U) ⊆ U^{⊥_{0,1}}`,
and for every `M ∈ U^{⊥_{0,1}}` we have `Hom_A(t_{T_U}(H⁰(V)), M) = 0`, whence

```text
Hom_A(Q_U, M) ≅ Hom_A(H⁰(V), M) = Hom(V, M) ≅ M
```

functorially in `M`. Putting `B_U := End_A(Q_U)^op` (which has finite
`k`-dimension `dim_k Q_U`), the canonical map `A → Q_U ≅ B_U` is a ring
epimorphism whose restriction functor identifies `B_U-Mod` with `U^{⊥_{0,1}}`
(closed in `A-Mod` under kernels, cokernels, and arbitrary coproducts as `U` is
compact) and `B_U-mod` with `J(U) = W_θ`, preserving underlying `k`-spaces.

Let `V_1, ..., V_r` be the pairwise nonisomorphic indecomposable summands of `V`
not lying in `add(U)`, and put `Q_j := H⁰(V_j) / t_{T_U}(H⁰(V_j))`. We verify
that `Q_1, ..., Q_r` are the pairwise nonisomorphic indecomposable projectives
of `B_U-mod ≃ J(U)`:

- *Nonzero:* Suppose `Q_j = 0`, i.e., `H⁰(V_j) ∈ Fac(H⁰(U))`. Since
  `Hom(U, V_j) ↠ Hom(U, H⁰(V_j)) = Hom_A(H⁰(U), H⁰(V_j))`, there is a map
  `f: U^s → V_j` surjective on `H⁰`. The component `α: A → V_j` of `A → V`
  therefore factors as `α = f ∘ β` for some `β: A → U^s`. Because
  `Hom(U', U^s[1]) = 0`, `β` lifts along `A → V` to `β̃: V → U^s`. Then
  `1_{V_j} - (f ∘ β̃)|_{V_j}` vanishes on `A` and hence factors through `U'`.
  Thus `1_{V_j}` is a sum of two maps factoring through `add(U)`; since
  `End_{K^b}(V_j)` is local, `V_j ∈ add(U)`, contradiction.
- *Indecomposable and pairwise nonisomorphic:* For any `V_j, V_l`, the natural
  maps `Hom_{K^b}(V_j, V_l) ↠ Hom(V_j, H⁰(V_l)) ↠ Hom(V_j, Q_l) ≅ Hom_A(Q_j, Q_l)`
  are surjective (using `Hom(V_j, t_{T_U}(H⁰(V_l))[1]) = 0`, as `t_{T_U}(H⁰(V_l))`
  is a quotient of `H⁰(U)^s` and `Hom(V_j, H⁰(U)[1]) = 0`). Thus `End_A(Q_j)`
  is a nonzero quotient of the local ring `End_{K^b}(V_j)`, hence local; and
  any isomorphism `Q_j ≅ Q_l` lifts to maps whose composition is invertible in
  `End_{K^b}(V_j)`, forcing `V_j ≅ V_l`.

Ordering the simple objects `S_1', ..., S_r'` of `W_θ = J(U) ≃ B_U-mod` to
match their projective covers `Q_1, ..., Q_r`, we obtain for all `1 ≤ i, j ≤ r`:

```text
⟨g(V_j), S_i'⟩ = dim_k Hom(V_j, S_i') = dim_k Hom_A(Q_j, S_i')
                = δ_{ij} · dim_k End_A(S_i') > 0.
```

This diagonal matrix is invertible, so `[S_1'], ..., [S_r']` are `ℚ`-linearly
independent in `K₀(A-mod)`. Finally, if `U ≠ 0` then `θ ≠ 0` (since
`g(U_1), ..., g(U_m)` span a pointed cone; equivalently, `U` has a nonzero
`g`-vector because `H⁰(U)` or `H^{-1}(U)` is nonzero and `U` has no common
indecomposable projective summand in degrees `-1` and `0` as `Hom(U, U[1]) = 0`),
and all `r` independent classes `[S_i']` lie in the hyperplane `⟨θ, -⟩ = 0` of
dimension `n - 1`, forcing `r ≤ n - 1 < n`. `□`

*(Remark: for `U ≠ 0`, `θ ≠ 0` follows directly because if `Σ c_l g(U_l) = 0`
with `c_l > 0`, then `θ = 0` would put all of `A-mod` in `W_0 = J(U)`, so
`Hom(U, S_i) = 0 = Hom(U, S_i[1])` for all simples `S_i`, forcing `U = 0`!)*

---

## Section 2. Subquotient circuit extraction (any field `k`)

This section retains the extremal argument of
[2026-11-18-182758](2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md)
over an arbitrary field `k`.

**Lemma 2.1.** Over any field `k`, **(Circ) ⇔ (K₀) ⇔ (H)**. Moreover, **(H)**
implies both **(U)** and that every finite semibrick is simultaneously
`θ`-stable for some integral weight `θ ∈ K₀(A-proj)`.

*Proof.*
- **(H) ⇒ (K₀):** If a finite semibrick `{B_1, ..., B_r}` satisfies a
  nontrivial integral relation `Σ a_i [B_i] = 0`, set
  `M = ⊕_{a_i > 0} B_i^{a_i}` and `N = ⊕_{a_i < 0} B_i^{-a_i}`. Positive length
  forces `[M] = [N] ≠ 0`, and orthogonality gives `Hom_A(M, N) = 0`, contrary
  to `(H)`.
- **(K₀) ⇒ (Circ):** Immediate.
- **(Circ) ⇒ (H):** Suppose `(H)` fails.
  1. *Cancel images and split summands (gives `¬(K₀)`):* Among all pairs
     `(M, N)` of nonzero modules in `A-mod` with `[M] = [N]` and
     `Hom_A(M, N) = 0`, choose one minimizing first `ℓ(M)` and then the sum of
     squares `Σ ℓ(X)²` over all indecomposable summands `X` of `M` and `N`
     (with multiplicity).
     - `Hom_A(N, M) = 0`: if `g: C → B` is nonzero from a summand `C` of `N` to
       a summand `B` of `M`, replacing `B` by `coker g` and `C` by `ker g`
       preserves `Hom = 0` (quotient of `M`, submodule of `N`) and reduces
       `ℓ(M)` by `ℓ(im g) > 0`; the new length is nonzero since `g` cannot be
       an isomorphism when `Hom(M, N) = 0`.
     - Every summand `B` is a brick: a nonzero noninvertible endomorphism `f`
       replaces `B` by `im f ⊕ coker f` (both quotients of `B`), preserving
       two-sided orthogonality and strictly reducing `Σ ℓ²`.
     - Distinct summands `B, B'` on the same side satisfy `Hom(B, B') = 0`: if
       `f: B → B'` is nonzero and not epic, replace `B'` by `im f ⊕ coker f`;
       if `f` is epic, replace `B` by `ker f ⊕ B'`. Both preserve orthogonality
       to the opposite side and strictly reduce `Σ ℓ²`.
     Thus the distinct summand types across `M` and `N` form a finite dependent
     semibrick whose members are subquotients of the original summands.
  2. *Discard a longest brick (gives `¬(Circ)`):* Among all finite dependent
     semibricks, choose one minimizing first `d := max_{B ∈ S} ℓ(B)` and then
     `|{B ∈ S : ℓ(B) = d}|`, and pass to a minimally dependent subset (circuit)
     `S`. Pick `B_* ∈ S` with `ℓ(B_*) = d`; then `S \ {B_*}` still spans
     `span_ℚ([S])`.
     Suppose `S` has no common stability weight. In `ℝ^n / span([S])`, zero
     lies in the convex hull of the finitely many images of `[U]` for proper
     nonzero submodules `0 < U < B` (`B ∈ S`). By rationality and the spanning
     property of `S \ {B_*}`, clearing denominators gives

     ```text
     Σ_j m_j [U_j] = Σ_{B ∈ S \ {B_*}} a_B [B]    (m_j > 0, a_B ∈ ℤ),
     ```

     with nonzero left-hand side. Putting positive `a_B` copies of `B` into `X`
     and `m_j` copies of `U_j` plus `-a_B` copies of `B` (`a_B < 0`) into `Y`
     gives `[X] = [Y] ≠ 0` and `Hom_A(X, Y) = 0` (any map `B → U_j ↪ B'` has
     proper image and therefore vanishes whether `B = B'` or `B ≠ B'`).
     Applying Step 1 to `(X, Y)` produces a dependent semibrick of subquotients
     of `X, Y`, which strictly decreases `(d, |{ℓ = d}|)` since every `U_j` has
     length `< d` and `B_*` was omitted. Contradiction.
     Hence `S` admits a common real stability weight; rational perturbation and
     positive scaling gives an integral `θ ∈ K₀(A-proj)` stabilizing `S`,
     contradicting `(Circ)`.
- **(H) ⇒ simultaneous stability of every finite semibrick:** For any finite
  semibrick `S`, the exact same Farkas separation argument (without discarding
  `B_*`) either yields an integral stabilizing weight `θ` or produces an
  equal-class one-way zero-Hom pair `(X, Y)`, impossible under `(H)`.
- **(H) ⇒ (U):** Suppose `S` is an `n`-element semibrick containing a nonsimple
  brick `B`. By `(H) ⇒ (K₀)`, `[S]` is a `ℚ`-basis of `ℚ^n`. Expressing a
  proper nonzero submodule `0 < N < B` in this basis and clearing denominators
  gives `m [N] = Σ_{C ∈ S} a_C [C]` (`m > 0, a_C ∈ ℤ`); splitting signs as
  above yields `[X] = [Y] ≠ 0` with `Hom_A(X, Y) = 0`, contradicting `(H)`. `□`

---

## Section 3. Completing Tier 1 (any field `k`)

We close all remaining arrows over an arbitrary field `k`:

1. **(D) ⇒ (Circ):** If `S` is a finite semibrick simultaneously `θ`-stable
   for an integral `θ ∈ K₀(A-proj)`, then `(D)` puts `θ ∈ C°(U)` for some basic
   `U ∈ 2-psilt(A)` (`U = 0` if `θ = 0`). The members of `S` are simple objects
   of `W_θ = J(U)` (Lemma 1.1), hence `ℚ`-linearly independent in `K₀(A-mod)`
   by Lemma 1.2.
2. **(D) + (H) ⇒ (W):** Let `W ⊆ A-mod` be any wide subcategory, and let `S` be
   its set of simple objects (a semibrick with `W = Filt(S)`). By `(H)` and
   Lemma 2.1, `S` is finite (`|S| ≤ n`) and simultaneously `θ`-stable for some
   integral `θ ∈ K₀(A-proj)`. By `(D)`, `θ ∈ C°(U)` for some `U ∈ 2-psilt(A)`,
   so `W_θ = J(U) ≃ B_U-mod` (Lemma 1.2) and `S` is a subset of the ordinary
   simples of `B_U`. Thus `W = Filt(S)` is the Serre subcategory
   `(B_U / B_U e B_U)-mod` for the idempotent `e ∈ B_U` of excluded simples.
   Putting `C := B_U / B_U e B_U`, restriction along the finite-dimensional
   ring epimorphism `A → B_U ↠ C` identifies `C-mod` with `W` and has left
   adjoint `C ⊗_A -` and right adjoint `Hom_A(C, -)` in `A-mod`, so `W` is
   functorially finite.
3. **(W) ⇒ (Eno)** *(3-line proof; only covariant finiteness is used)*:
   Suppose `S` is a semibrick and `W := Filt(S)` has a left `W`-approximation
   `f: A → G` of the regular module `A`. For each `B ∈ S`, any nonzero map
   `A → B` factors through `f`, yielding a nonzero (hence surjective, as `B` is
   `W`-simple) morphism `G ↠ B` in `W`. By Jordan–Hölder / Chinese Remainder in
   the length abelian category `W`, any `r` pairwise nonisomorphic `W`-simple
   quotients of `G` give an epimorphism `G ↠ B_1 ⊕ ... ⊕ B_r`, so
   `r ≤ ℓ_W(G) ≤ dim_k G`. Hence `S` is finite.
4. **(U) ⇒ (Eno):** An infinite semibrick contains infinitely many nonsimple
   bricks (as there are only `n` simples), hence an `n`-element semibrick
   distinct from the simples.
5. **(Eno) ⇒ (SBT-endo):** Distinct `θ`-stable modules for one `θ` are
   pairwise Hom-orthogonal bricks, hence form a semibrick.
6. **(SBT-endo) ⇒ (D):** This is [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength)
   ([2026-11-18-113801](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)),
   which proves over every field `k` that any integral `g ∉ Σ(A)` produces an
   integral weight `θ` with infinitely many `θ`-stable bricks of one endolength.
7. **(D) + (H) ⇒ (Obs) ⇒ (H):**
   - Given `X, Y ∈ A-mod` with `Hom_A(X, Y) = 0`, `cone(T(X))` is generated by
     the finite set `Q` of classes of nonzero quotients of `X`, and `cone(F(Y))`
     by the finite set `B` of classes of nonzero submodules of `Y`. Under `(H)`,
     these cones meet only at `0` (clearing denominators in any rational
     intersection gives equal-class objects in `T(X)` and `F(Y)` with zero Hom).
     Strict Farkas separation and positive scaling yield an integral
     `θ ∈ K₀(A-proj)` with `θ > 0` on `Q` and `θ < 0` on `B`, so `X ∈ T_θ` and
     `Y ∈ F_θ ⊆ T_θ^⊥`. Under `(D)`, `θ ∈ C°(U)` for some `U ∈ 2-psilt(A)`, so
     `T_θ = T_U` is functorially finite (Lemma 1.1).
   - Conversely, under `(Obs)`, if `Hom_A(X, Y) = 0`, pick a functorially finite
     torsion class `T` with `X ∈ T` and `Y ∈ T^⊥`. By `τ`-tilting theory over
     arbitrary fields (Adachi–Iyama–Reiten / Demonet–Iyama–Jasso), `T = T_P`
     for a two-term silting complex `P`; taking `θ = g(P)` gives `T = T_θ`
     (Lemma 1.1), so `⟨θ, X⟩ > 0` and `⟨θ, Y⟩ ≤ 0` when `X, Y ≠ 0`, forcing
     `[X] ≠ [Y]`.
8. **(W) ⇔ (LF) ⇔ (RF) over every field `k`:** `(LF) ⇒ (W)` holds by
   Marks–Šťovíček (`W = α(T(W))` is functorially finite whenever `T(W)` is),
   and `(RF) ⇒ (W)` is dual. Conversely, `(W) ⇒ (LF)` and `(W) ⇒ (RF)` follow
   from the reflection-cone argument in
   [2026-09-08-095704](2026-09-08-095704-reflection-cone-and-left-finite-semibricks.md),
   whose steps (finite ring epimorphism `A → Γ`, degree-`0/1` cone vanishing,
   idempotent lifting modulo `rad A`, Shimpi's semibrick-generation equivalence
   in length categories, and `k`-duality) use no algebraically closed
   hypothesis. `□`

---

## Section 4. Tier 2 (infinite field `k`) and Tier 3 `(BD)`, `(GG)` (`k = k̄`)

- **Tier 2 (`k` infinite):** `(Eno) ⇒ (SBT)` is trivial (stable bricks for one
  `θ` form a semibrick), and `(SBT) ⇒ (D)` is the infinite-field statement of
  [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength)
  ([2026-11-18-113801](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)).
- **Tier 3 `(BD)` (`k = k̄`):** `(BD) ⇒ (SBT)` is trivial. Conversely,
  `(Eno) ⇒ (BD)` (equivalently `(H) ⇒ (BD)`) is Mousavand–Paquette,
  *Hom-orthogonal modules and brick-Brauer-Thrall conjectures*,
  `arXiv:2407.20877v2`, Proposition `2nd bBT gives an infinite family of
  orthogonal bricks` ([Claim 5](../CLAIMS.md#5-fixed-dimension-brick-families-yield-infinite-semibricks-covering-biserial-generalized-standard-component-and-strongly-simply-connected-algebras)):
  over `k = k̄`, infinitely many bricks of one dimension give a brick component
  without a dense orbit, hence an infinite semibrick (and in particular a
  zero-Hom pair) of that dimension.
- **Tier 3 `(GG)` (`k = k̄`):** `(GG) ⇔ (D)` is
  [Claim 17](../CLAIMS.md#17-generic-grains-characterize-failure-of-e-finiteness).

---

## Section 5. Direct minimal-rank proof of `(D) ⇒ (GB)` (`k = k̄`)

Over `k = k̄`, `(GB) ⇒ (BD)` is
[Claim 14](../CLAIMS.md#14-brick-continuity-and-commutative-generic-bricks)
([2026-09-10-210944](../../brick-conjectures/notes/2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md):
brick-continuity yields a commutative generic brick). We now give a direct
proof of **`(D) ⇒ (GB)`** using only Lemmas 1.1–1.2 and Tier 1, eliminating
the previous detour through arbitrary universal localizations and
vertex-dimension-two reductions.

*Proof of `(D) ⇒ (GB)` over `k = k̄`.*
Suppose for contradiction that some `E`-finite finite-dimensional `k`-algebra
admits a generic brick `G` (`dim_k G = ∞`, `D := End_A(G)^op` a division
`k`-algebra, `dim_D G < ∞`). Pass to a Morita-equivalent basic algebra and
choose such a pair `(A, G)` with **minimal number of simples `n`**.

First, `n ≥ 2`: if `A` is local (`n = 1`), nilpotence of `rad A` gives both a
surjection `G ↠ S_1` and an inclusion `S_1 ↪ G`, whose composite is a nonzero
finite-rank endomorphism of `G`, impossible since `End_A(G)` is a division ring
and `dim_k G = ∞`.

**Step 1 (`G` has no nonzero real semistability weight).**
For each `(A, D)`-subbimodule `L ⊆ G`, let `v(L) := (dim_D e_i L)_{i=1}^n ∈ ℤ_{≥0}^n`.
Only finitely many integer vectors `v(L)` occur (all bounded by `v(G)`), so the
set of real weights making `G` semistable is a rational polyhedral cone. If it
contained a nonzero real weight, it would contain a nonzero integral weight
`θ ∈ K₀(A-proj)`. By `(D)`, `θ ∈ C°(U)` for a nonzero basic `U ∈ 2-psilt(A)`.
By Lemma 1.1(1), `G ∈ U^{⊥_{0,1}}`. By Lemma 1.2, `U^{⊥_{0,1}} ≃ B_U-Mod`
preserving underlying `k`-spaces, so `G` remains a generic brick over `B_U`
with the same `D = End_{B_U}(G)^op` and `dim_D G < ∞`, while `rk(B_U) = r < n`.
Moreover `B_U` is `E`-finite: if `B_U` failed `(D)`, then by Tier 1
(`(D) ⇔ (Eno)`) `B_U-mod` would contain an infinite semibrick, which embeds via
`B_U-mod ≃ J(U) ⊆ A-mod` as an infinite semibrick in `A-mod`, contradicting
`(D) ⇒ (Eno)` for `A`. This contradicts the minimality of `n`.

**Step 2 (`v(G)` lies in the interior of the finite-submodule cone).**
Let `C_sub(G) ⊆ ℝ^n` be the convex cone generated by `{[N] : N ⊆ G finite A-submodule}`.
Let `θ ∈ K₀(A-proj)` satisfy `⟨θ, N⟩ ≤ 0` for every finite `A`-submodule
`N ⊆ G`. By `(D)`, `θ ∈ C(U_0)` for some basic `U_0 ∈ 2-psilt(A)`; clearing
denominators gives a positive integer `q` and `U ∈ add(U_0)` with `q θ = g(U)`.
For `T := H⁰(U)`, Lemma 1.1(2) shows every nonzero finite quotient `N` of `T`
satisfies `⟨g(U), N⟩ > 0`. Hence `Hom_A(T, G) = 0` (a nonzero map would have a
finite image `N ⊆ G` with `⟨θ, N⟩ > 0`). Therefore every `(A, D)`-subbimodule
`L ⊆ G` satisfies `Hom(U, L) = Hom_A(T, L) = 0`, whence

```text
q ⟨θ, L⟩_D = −dim_D Hom(U, L[1]) ≤ 0.
```

For any real functional `θ` nonpositive on `C_sub(G)`, approximating `θ`
coordinatewise from below by rational functionals `θ_m ≤ θ` (which remain
nonpositive on `C_sub(G) ⊆ ℝ_{≥0}^n`) and passing to the limit gives
`⟨θ, L⟩_D ≤ 0` for every `(A, D)`-subbimodule `L ⊆ G`.

Taking `L = G` shows `v(G) ∈ cl(C_sub(G))` by convex separation. Furthermore,
`v(G)` lies in `int(cl(C_sub(G))) = int(C_sub(G))`: otherwise a nonzero
supporting hyperplane `θ` with `⟨θ, G⟩_D = 0` and `θ ≤ 0` on `C_sub(G)` would
satisfy `⟨θ, L⟩_D ≤ 0` for every `(A, D)`-subbimodule `L ⊆ G`, making `G`
`θ`-semistable at a nonzero real weight `θ` and contradicting Step 1.

Since `A^op` is also minimal-rank `E`-finite and `G^∨ := Hom_D(G, D)` is a
generic right `A`-brick with `v(G^∨) = v(G)`, the same argument puts `v(G)` in
`int(C_sub(G^∨))`.

**Step 3 (Equal-class one-way zero-Hom pair).**
Since `v(G) ∈ int(C_sub(G))` is integral and `C_sub(G)` is generated by
integral vectors, rational linear feasibility writes
`m v(G) = Σ_j c_j [N_j]` for positive integers `m, c_j` and finite
`A`-submodules `N_j ⊆ G`. Because `dim_k D = ∞` and `k = k̄`, every `t ∈ D \ k`
is transcendental over `k`. For any finite `k`-subspaces `W_1, W_2 ⊆ G`,
expanding in a right `k(t)`-basis of `(W_1 + W_2)k(t)` and clearing
denominators shows `W_1 t^s ∩ W_2 = 0` for `s ≫ 0`. Since right multiplication
by `t^s` is an `A`-module automorphism of `G`, translating copies of the `N_j`
by powers of `t` embeds `X := ⊕_j N_j^{c_j}` as a finite `A`-submodule of `G`
with `[X] = m v(G)`.

Dually, `G^∨` contains a finite right `A`-submodule `X'` with `[X'] = m' v(G)`.
Fix any nonzero `k`-linear functional `λ: D → k`. The `A^op`-linear map
`G^∨ → Hom_k(G, k)`, `φ ↦ λ ∘ φ`, is injective (if `φ(g) ≠ 0` and `λ(u) ≠ 0`,
then `λ(φ(g · φ(g)^{-1} u)) ≠ 0`), so restricting to `X'` and taking
finite-dimensional `k`-duals gives a surjective left `A`-homomorphism
`G ↠ Y := Hom_k(X', k)` with `[Y] = m' v(G)`.

Now `Y^m` and `X^{m'}` are nonzero finite `A`-modules of the same class
`m m' v(G)`. Any nonzero map `Y^m → X^{m'}` would yield a nonzero finite-rank
endomorphism `G^m ↠ Y^m → X^{m'} ↪ G^{m'}` and hence a nonzero finite-rank
component `G → G`, contradicting that `End_A(G)` is a division ring and
`dim_k G = ∞`. Thus `Hom_A(Y^m, X^{m'}) = 0`, contradicting `(D) ⇒ (H)` from
Tier 1. `□`

---

## Section 6. Guard: `(Stab)` is strictly weaker

Let `(Stab)` denote the property that every finite semibrick in `A-mod` is
simultaneously `θ`-stable for some weight `θ`. Lemma 2.1 proves `(H) ⇒ (Stab)`,
so failure of `(Stab)` implies failure of all Tier 1–3 conditions. However,
**`(Stab)` does NOT imply `(H)` or `(D)`**: over the 2-arrow Kronecker algebra
`A = k(1 ⇒ 2)` (which is `E`-infinite), every finite semibrick is either a
single brick, `{S_1, S_2}` (stable at `θ = (0, 0)`), or a finite set of regular
simples `{R_{λ_1}, ..., R_{λ_r}}` (all simultaneously stable at `θ = (1, -1)`).
Thus `(Stab)` holds while `(D)`, `(Eno)`, `(W)`, `(U)`, and `(H)` all fail.
The condition equivalent to `(H)` is `(Circ)` (no *dependent* finite semibrick
is jointly `θ`-stable).

## Canonical implications

Update [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse),
[LEDGER.md](../LEDGER.md), and
[brick-conjectures/STATUS.md](../../brick-conjectures/STATUS.md) to record:
- the three-tier field-scope equivalence collapse (arbitrary field `k`,
  infinite field `k`, algebraically closed `k = k̄`), including `(U)`, `(Eno)`,
  `(Obs)`, and `(LF)/(RF)` inside the arbitrary-field Tier 1 equivalence class;
- the simplified self-contained presilting reduction and minimal-rank
  generic-brick proofs.
No open universal conjecture (Level 2 `⇒` brick-finiteness) is resolved here.
