# Additional arbitrary-field equivalences, endomorphism-ring divisibility, and base change for E-finite algebras

Date: 2026-11-22T08:10:58+09:00
Agent: Antigravity (Gemini)
Status: proved/agent; independent audit pending, not owner-checked.

## Summary

Building on the audited arbitrary-field equivalence collapse in
[Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse)
([2026-11-22-074631](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)),
this note establishes five further structural results over **every field `k`**
(including finite and imperfect fields):

1. **Endomorphism-ring divisibility & endolength brick-discreteness (`Theorem A`):**
   If `A` is `E`-finite over any field `k`, the endomorphism-ring dimensions of
   all bricks are uniformly constrained by the simple endomorphism dimensions
   `d_1, ..., d_n` (`g | dim_k End_A(B)` and `dim_k End_A(B) | g · ∏ (d_s / g)`
   where `g = gcd(d_1, ..., d_n)`). In particular, over a **split** `E`-finite
   algebra over **any** field `k`, every brick is a Schur brick (`End_A(B) = k`).
   Consequently, **endolength brick-discreteness `(BD-endo)`** ("only finitely
   many bricks of each endolength `r`") is equivalent to `E`-finiteness over
   **every field `k`**, even finite fields and non-split algebras.
2. **Universal localizations, two-term thick subcategories, and ring
   epimorphisms (`Theorem B`):** Over **every field `k`**, `E`-finiteness is
   further equivalent to each of:
   - **(Thick2)** every thick subcategory of `K^{[-1,0]}(A-proj)` is generated
     by a two-term presilting complex (upgrading [Claim 19](../CLAIMS.md#19-e-finiteness-gives-presilting-generators-and-finite-height-for-two-term-thick-subcategories) to a two-way equivalence over every field via a self-contained 9-line arbitrary-field proof of Zwara's DVR splitting);
   - **(UL-fin)** every universal localization `A_Σ` (equivalently every
     single-map universal localization `A_p`) is finite-dimensional
     (equivalently has finitely many simple modules), upgrading
     [Claim 18](../CLAIMS.md#18-e-finiteness-makes-every-universal-localization-finite-and-finitely-determined);
   - **(ResFin-Epi)** every residually finite-dimensional ring epimorphism
     `A → Γ` is finite-dimensional (equivalently every full replete exact
     abelian subcategory of `A-mod` is functorially finite);
   - **(SA-Epi)** every simple Artinian ring epimorphism `A → Γ` is
     finite-dimensional.
3. **Exact base-change behavior and rigid field descent (`Theorem C`):**
   - `E`-finiteness and brick-finiteness **always descend** along any field
     extension `L/k`.
   - Both **ascend** along `L/k` whenever `Z(End_A(S_i))/k` is purely
     inseparable for every simple `S_i` (in particular, for every **split**
     algebra and arbitrary `L/k`, and for every algebra under every **purely
     inseparable** extension such as `k^{perf}/k`).
   - For a **split `E`-finite** algebra `A` over any field `k` and any field
     extension `L/k`, `- ⊗_k L` induces **bijections** on bricks, semibricks,
     wide subcategories, and two-term presilting complexes, with `Σ(A) = Σ(A_L)`.
   - General separable ascent **fails** already for a 6-dimensional local
     (1-simple!) brick-finite algebra `A = L⟨x, y; c⟩/(x, y)^2` over `k = ℝ`
     (`L = ℂ`) or `k = F_q` (`L = F_{q^2}`).

---

## Theorem A. Endomorphism-ring divisibility and `(BD-endo)` over every field `k`

Let `A` be a finite-dimensional algebra over an arbitrary field `k` with `n`
simple left modules `S_1, ..., S_n` and `d_s := dim_k End_A(S_s)`. Put
`g := gcd(d_1, ..., d_n)`.

**Proposition A.1 (Endomorphism-ring divisibility).**
Let `B ∈ A-mod` be any brick belonging to a two-term simple-minded collection
`X = {X_1, ..., X_n}` in `D^b(A-mod)` (in particular, any simple object of a
`τ`-perpendicular category `J(U)`). Then:

```text
g  |  dim_k End_A(B)  |  g · ∏_{s=1}^n (d_s / g).
```

In particular, if `A` is split (`d_1 = ... = d_n = 1`) and `E`-finite over any
field `k`, then **`End_A(B) = k` for every brick `B ∈ A-mod`**.

*Proof.*
Let `T = T_1 ⊕ ... ⊕ T_n` be the basic two-term silting complex dual to `X`
(Koenig–Yang, Theorem 6.1; Asai, *Semibricks*, Theorem 2.3, valid over any
field `k`). Both `{[T_1], ..., [T_n]}` and `{[X_1], ..., [X_n]}` are `ℤ`-bases
of `K₀(A-proj)` and `K₀(A-mod)` respectively (Aihara–Iyama, Theorem 2.27; and
Jordan–Hölder in the bounded length heart `H_X` with simples `X_1, ..., X_n`).
For the Euler pairing `⟨[T_j], [X_l]⟩ := Σ_m (-1)^m dim_k Hom_{D^b}(T_j, X_l[m])`,
the projective cover `H^0_{H_X}(T_j)` of `X_j` in `H_X` gives

```text
⟨[T_j], [X_l]⟩ = dim_k Hom_{H_X}(H^0_{H_X}(T_j), X_l) = δ_{jl} · dim_k End_{D^b}(X_j).
```

Therefore the `n × n` diagonal matrix `M(T, X) = diag(e_1, ..., e_n)` with
`e_j := dim_k End_{D^b}(X_j)` satisfies `M(T, X) = P · diag(d_1, ..., d_n) · Q`
for unimodular matrices `P, Q ∈ GL_n(ℤ)`. Since `g` divides every entry of
`diag(d_1, ..., d_n)`, `g` divides every `e_j`. Taking determinants yields

```text
∏_{j=1}^n (e_j / g) = |det(M(T, X) / g)| = ∏_{s=1}^n (d_s / g),
```

so each positive integer `e_j / g` divides `∏_{s=1}^n (d_s / g)`.

Finally, if `A` is `E`-finite, every brick `B ∈ A-mod` is `θ`-stable for some
integral weight `θ ∈ Σ(A)` (by [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse)),
hence is a simple object of some `J(U)` (`U ∈ 2-psilt(A)`), and hence extends
to a two-term simple-minded collection (Buan–Hanson Theorem A + Asai). When
`d_1 = ... = d_n = 1`, this forces `dim_k End_A(B) = 1`, i.e., `End_A(B) = k`. `□`

**Corollary A.2 (`(BD-endo)` joins Tier 1 over every field `k`).**
Over **every field `k`** (including finite fields and non-split algebras), `A`
is `E`-finite if and only if for every integer `r ≥ 1`, `A-mod` has only
finitely many isomorphism classes of bricks of endolength
`dim_{End_A(B)} B = r`.

*Proof.*
`(⇐)` is [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength):
a missing integral `g`-vector produces infinitely many `θ`-stable bricks of one
endolength.
`(⇒)` Assume `A` is `E`-finite. By Proposition A.1, every brick `B ∈ A-mod`
satisfies `dim_k End_A(B) ≤ D_A := ∏_{s=1}^n d_s`. Hence every brick of
endolength `r` has ordinary `k`-dimension `dim_k B ≤ r D_A`. By the
quotient-profile argument in
[2026-11-22-074631 §2](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md#2-the-finite-module-consequences)
(which proves `(Eno) ⇒ (BD)` over every field `k`, and is automatic over finite
fields), only finitely many bricks have `k`-dimension `≤ r D_A`. `□`

---

## Theorem B. Two-term thick subcategories, universal localizations, and ring epimorphisms (every field `k`)

Over **every field `k`**, the Tier 1 conditions of
[Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse)
are equivalent to each of the following:

- **(Thick2)** Every thick subcategory of `K^{[-1,0]}(A-proj)` (closed under
  finite sums, summands, and triangles staying in `K^{[-1,0]}(A-proj)`) is
  equal to `thick2(U)` for some `U ∈ 2-psilt(A)`.
- **(UL-fin)** Every universal localization `A_Σ` at a set `Σ` of maps between
  finitely generated projectives is finite-dimensional (equivalently, every
  single-map localization `A_p` is finite-dimensional, or every `A_Σ` has
  finitely many simple modules).
- **(ResFin-Epi)** Every residually finite-dimensional ring epimorphism
  `A → Γ` is finite-dimensional (equivalently, every full replete exact abelian
  subcategory of `A-mod` is functorially finite).
- **(SA-Epi)** Every simple Artinian ring epimorphism `A → Γ` is
  finite-dimensional.

*(Remark on guards: `A = k[x, y]/(x, y)^2` is local, brick-finite, and
`E`-finite over any field `k`, yet its separated quiver is the 2-Kronecker
quiver so `A` admits a generic module. Thus `(GB)` and `(GG)` in Claim 158
cannot be weakened to absence of generic modules.)*

### Proof of Theorem B

**Step 1. Arbitrary-field degeneration lemma (`M ∈ thick2(X')`).**
Let `X', M ∈ K^{[-1,0]}(A-proj)` have identical projective terms
`(P^{-1}, P^0)` and assume `Hom_{K^b}(M, M[1]) = 0`. We prove `M ∈ thick2(X')`
over **any field `k`**.

View two-term complexes `(P^{-1} →^d P^0)` as modules over the finite-dimensional
triangular matrix algebra `T_2(A) := [[A, A], [0, A]]`. Let `G := Aut_A(P^{-1}) × Aut_A(P^0)`
act on the affine space `V := Hom_A(P^{-1}, P^0)` by `(s, t) · d = t d s^{-1}`.
The differential of the orbit map `μ: G → V` at `(1, 1)` sends
`(a, b) ↦ b d_M - d_M a`, whose cokernel is `Hom_{K^b}(M, M[1]) = 0`. Hence
`μ` is smooth at `(1, 1)` (and everywhere on `G` by translation) in every
characteristic, so its image `O_M := μ(G) ⊆ V` is a Zariski-open subscheme
containing `d_M`.

Over the polynomial ring `k[t]`, form the pencil `d(t) := (1 - t) d_{X'} + t d_M`
and pass to `K := k(t)`. Since `d(1) = d_M ∈ O_M(k)`, the generic point `d(t)`
lies in `O_M(K̄)`, so `C_{d(t)} ⊗_K K̄ ≅ M ⊗_k K̄` as `T_2(A)_{K̄}`-modules. By
the **Noether–Deuring theorem** over `K`, `C_{d(t)} ≅ M ⊗_k K` already over `K`.

Let `R := k[t]_{(t)}` be the discrete valuation ring with uniformizer `t` and
residue field `k`, and let `𝒞 := (P^{-1} ⊗_k R →^{d(t)} P^0 ⊗_k R)`. Scaling an
isomorphism `M ⊗_k K ≅ 𝒞 ⊗_R K` by a power of `t` yields a `T_2(A) ⊗_k R`-lattice
inclusion `ℒ := M ⊗_k R ⊆ 𝒞` with `t^h 𝒞 ⊆ ℒ ⊆ 𝒞` for some `h ≥ 0`. Put
`W := 𝒞 / ℒ` (finite-dimensional over `k`, with `t^h W = 0`).

*Self-contained arbitrary-field Zwara splitting (`𝒞 / t ℒ ≅ W ⊕ M`):*
Consider the short exact sequence of `T_2(A) ⊗_k k[t]`-modules

```text
0 → ℒ / t^{h+1} ℒ → 𝒞 / t^{h+1} ℒ → W → 0.
```

As a `T_2(A)`-module, `ℒ / t^{h+1} ℒ = ⊕_{j=0}^h (M · t^j)`, with `t` shifting
`M · t^j → M · t^{j+1}` and `t^{h+1} = 0`. Let
`α = (α_0, ..., α_h) ∈ ⊕_{j=0}^h Ext¹_{T_2(A)}(W, M · t^j)` be its extension
class. Because multiplication by `t` is an endomorphism of the sequence,
`(t^h)_*(α) = (t^h)^*(α)`. Since `t^h = 0` on `W`, `(t^h)^*(α) = 0`. On the
other hand, `(t^h)_*(α_0, ..., α_h) = (0, ..., 0, α_0)`, forcing **`α_0 = 0`**.
The pushout of the sequence along the projection
`π_0: ℒ / t^{h+1} ℒ ↠ ℒ / t ℒ = M` is `0 → M → 𝒞 / t ℒ → W → 0`, whose
extension class is `π_{0,*}(α) = α_0 = 0`. Hence `𝒞 / t ℒ ≅ W ⊕ M` as
`T_2(A)`-modules! The exact sequence `0 → t 𝒞 / t ℒ → 𝒞 / t ℒ → 𝒞 / t 𝒞 → 0`
therefore becomes a degreewise split exact sequence of two-term projective
complexes

```text
0 → W →^{(f, g)} W ⊕ M → X' → 0.
```

*Fitting-nilpotence extraction (`M ∈ thick2(X')`):*
By Fitting's lemma on `f: W → W`, write `W = W_0 ⊕ W_1` with `f|_{W_0}`
nilpotent (`f^r = 0`) and `f|_{W_1}` invertible; canceling `W_1` yields
`0 → W_0 →^{(f, g)} W_0 ⊕ M → X' → 0` with `f^r = 0`. Define monomorphisms
`φ_1 := (f, g): W_0 → W_0 ⊕ M` and
`φ_{j+1} := (φ_j ⊕ 1_M) ∘ φ_1 = (f^{j+1}, g f^j, ..., g): W_0 → W_0 ⊕ M^{j+1}`,
with cokernels `X_j := coker(φ_j)`. The third isomorphism theorem on
`im(φ_{j+1}) ⊆ im(φ_j ⊕ 1_M) ⊆ W_0 ⊕ M^{j+1}` gives degreewise split exact
sequences `0 → X' → X_{j+1} → X_j → 0`, so `X_r ∈ thick2(X')`. Since `f^r = 0`,
`φ_r` has zero first component, so `W_0` is a direct summand of `X_r`, giving
`W_0 ∈ thick2(X')`. Finally `0 → W_0 → W_0 ⊕ M → X' → 0` puts
`W_0 ⊕ M ∈ thick2(X')`, hence `M ∈ thick2(X')`.

**Step 2. `(D) ⇒ (Thick2)`.**
Given a nonzero thick subcategory `H ⊆ K^{[-1,0]}(A-proj)` and `0 ≠ X ∈ H`:
- If `[X] = 0`, the radical-differential self-extension `[[f, 1], [0, f]] ~ [[1, 0], [0, -f²]]`
  (pure row/column operations over any field `k`, as in `2026-09-24-074857`)
  produces a nonzero projective summand `P ∈ H`.
- If `[X] ≠ 0`, `E`-finiteness puts `[X] ∈ C(U_0)` for some `U_0 ∈ 2-psilt(A)`;
  clearing denominators gives `q ≥ 1` and `U ∈ add(U_0)` with `[U] = [X^q]`.
  Adding a contractible summand makes `X' = X^q ⊕ (Q →^1 Q) ∈ H` and
  `M = U ⊕ (Q' →^1 Q')` share projective terms, so Step 1 puts `U ∈ H`.

The two-term silting reduction step in `2026-09-24-074857` (lines 101–165,
using only Iyama–Yang silting reduction and `E`-finiteness of `B_U`, both valid
over every field `k` by Tier 1) now extends any basic presilting `U ∈ H` to a
basic presilting `V ∈ H` with `H = thick2(V)`.

**Step 3. `(Thick2) ⇒ (UL-fin)`.**
For any set `Σ` of projective maps, put `H := thick2({C_σ : σ ∈ Σ}) = thick2(U)`
with `U ∈ 2-psilt(A)`. For every `M ∈ A-Mod`, the class
`{X ∈ K^{[-1,0]}(A-proj) : Hom_{D(A-Mod)}(X, M) = 0 = Hom_{D(A-Mod)}(X, M[1])}`
is thick in `K^{[-1,0]}(A-proj)` (since `Hom(X, M[-1]) = 0 = Hom(X, M[2])` by
degrees). Hence `Mod(A_Σ) = U^{⊥_{0,1}} = Mod(B_U)` by the Bongartz reduction
of `2026-11-22-071911` Lemma 1.2 (audited in `2026-11-22-072854`, valid over
every field `k`), so `A_Σ ≅ B_U` is finite-dimensional.

**Step 4. `(UL-fin) ⇒ (D)` and `(ResFin-Epi) ⇒ (D)` over every field `k`.**
Suppose `A` fails `(D)`, so there is a missing `γ ∈ K₀(A-proj) \ Σ(A)`. By the
proof of [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength)
([2026-11-18-113801](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)),
there is a `k`-defined integral weight `θ = [P_0] - [P_1] ∈ K₀(A-proj)` and a
dimension vector `b` over `k̄` such that the Zariski-open `θ_{k̄}`-stable locus
in `rep(A_{k̄}, b)` has an irreducible component `Z` containing infinitely many
`GL_b`-orbits, hence `dim Z > dim GL_b - 1` (since every point is a brick with
1-dimensional stabilizer).

Pick `B_0 ∈ Z(k̄)`. Passing to a basic Morita model `k̄ Q / I` of `A_{k̄}` and
viewing `B_0` as a `θ_{k̄}`-semistable `k̄ Q`-module, King's theorem (1994,
Prop. 3.1) together with the arbitrary-characteristic determinantal spanning
theorem of Domokos–Zubkov (2001, Theorem 3.2) yields `m ≥ 1` and a projective
morphism `p̃ ∈ Hom_{A_{k̄}}(P_1^m ⊗ k̄, P_0^m ⊗ k̄)` (reduced modulo `I`) such
that `Hom_{A_{k̄}}(p̃, B_0)` is an isomorphism. We obtain a **`k`-rational**
projective map `p ∈ Hom_A(P_1', P_0')` with `Hom_{A_{k̄}}(p ⊗ 1, B_0)`
invertible as follows:
- If `k` is **infinite**, `Hom_A(P_1^m, P_0^m)` is Zariski-dense in
  `Hom_{A_{k̄}}(P_1^m ⊗ k̄, P_0^m ⊗ k̄)`, so a `k`-rational `p` exists directly.
- If `k = F_q` is **finite**, `B_0` is defined over some `F_{q^r}`, so the
  Frobenius-orbit sum `M_0 := ⊕_{j=0}^{r-1} B_0^{F^j}` is `θ_{F̄_q}`-semistable.
  Apply King + Domokos–Zubkov to `M_0` to get `p̃` (defined over some `F_{q^s}`)
  such that `Hom(p̃, B_0^{F^j})` is invertible for all `j`. Restricting scalars
  gives `p := Res_{F_{q^s}/F_q}(p̃) ∈ Hom_A((P_1^m)^s, (P_0^m)^s)` over `F_q`;
  its base change `p ⊗ 1 ≅ ⊕_{t=0}^{s-1} p̃^{F^t}` is invertible on `B_0`.

Now `U_p := {M ∈ Z : det Hom_{A_{k̄}}(p ⊗ 1, M) ≠ 0}` is a nonempty
Zariski-open subset of `Z`, hence has `dim U_p = dim Z > dim GL_b - 1` and
contains infinitely many pairwise nonisomorphic `θ_{k̄}`-stable bricks
`{B_α} ⊆ Mod((A_{k̄})_{p ⊗ 1}) = Mod(A_p ⊗_k k̄)`. Every `B_α ∈ U_p` is a
**simple** `(A_p ⊗_k k̄)`-module: any proper nonzero `(A_p ⊗_k k̄)`-submodule
`0 < L < B_α` would have `Hom(p ⊗ 1, L)` invertible and hence
`⟨θ_{k̄}, L⟩ = 0`, contradicting `θ_{k̄}`-stability of `B_α`. Thus `A_p ⊗_k k̄`
has infinitely many pairwise nonisomorphic simple modules, so
`dim_k A_p = dim_{k̄}(A_p ⊗_k k̄) = ∞` (refuting `(UL-fin)`).

Moreover, let `J := ∩_{M ∈ A_p-mod} ann_{A_p}(M)` and `Γ := A_p / J`. Then
`A → A_p ↠ Γ` is a residually finite-dimensional ring epimorphism. Each
`B_α ∈ U_p ⊆ Z(k̄)` is defined over a finite extension `L_α / k`, so its
restriction `B_α|_{A_p}` is finite-dimensional over `k` and killed by `J`.
Since `(B_α|_{A_p}) ⊗_k k̄ ↠ B_α` is surjective, `J ⊗_k k̄` kills every `B_α`,
so `Γ ⊗_k k̄` still has all infinitely many simple modules `B_α`, giving
`dim_k Γ = ∞` (refuting `(ResFin-Epi)`).

**Step 5. `(D) ⇒ (ResFin-Epi)` and `(GB) ⇔ (SA-Epi)`.**
- `(D) ⇒ (ResFin-Epi)`: The proof in
  [2026-11-18-121805](2026-11-18-121805-abelian-subcategories-and-residually-finite-dimensional-epimorphisms.md)
  (lines 16–65) uses only `(W)` (all wide subcategories are functorially finite
  with finite algebra models), which holds under `(D)` over **every field `k`**.
- `(GB) ⇔ (SA-Epi)`: If `A → Γ ≅ Mat_r(D)` is an infinite-dimensional simple
  Artinian ring epimorphism, restriction is fully faithful so the unique simple
  `Γ`-module `S` has `End_A(S) = D^op`, `dim_D S = r < ∞`, and `dim_k S = ∞`,
  i.e., `S` is a generic brick. Conversely, if `S` is a generic brick with
  `D = End_A(S)^op` and `r = dim_D S < ∞`, put `Γ := End_D(S) ≅ Mat_r(D)`
  (`dim_k Γ = ∞`). Every `Γ`-module is a coproduct `S^{(I)}`, and for any brick
  `S` we have `Hom_A(S, S^{(J)}) = Hom_A(S, S)^{(J)}` (every nonzero component
  `π_j ∘ f ∈ End_A(S)` is bijective, so for a fixed nonzero `x ∈ S`, `π_j(f(x)) ≠ 0`
  can occur for only finitely many `j`). Thus `Γ-Mod → A-Mod` is fully faithful,
  so `A → Γ` is an infinite-dimensional simple Artinian ring epimorphism. `□`

---

## Theorem C. Exact base-change behavior and rigid field descent

Let `A` be a finite-dimensional algebra over a field `k` with simples
`S_1, ..., S_n`, and let `L/k` be any field extension (`A_L := A ⊗_k L`).

1. **Universal descent:**
   - If `A_L` is `E`-finite, then `A` is `E`-finite.
   - If `A_L` is brick-finite, then `A` is brick-finite.
2. **Ascent criterion:** Assume `Z(End_A(S_i)) / k` is purely inseparable for
   every `i = 1, ..., n` (in particular, this holds for **every split algebra
   `A`** and arbitrary `L/k`, and for **every algebra `A`** under every **purely
   inseparable** extension `L/k`, such as `k^{perf}/k`). Then:
   - `A` is `E`-finite `⇔` `A_L` is `E`-finite.
   - `A` is brick-finite `⇔` `A_L` is brick-finite.
3. **Rigid field descent for split `E`-finite algebras:** If `A` is **split**
   (`End_A(S_i) = k` for all `i`) and `E`-finite over `k`, then for **every**
   field extension `L/k`, `- ⊗_k L` induces bijections:
   - `brick(A) →^∼ brick(A_L)`,
   - `sbrick(A) →^∼ sbrick(A_L)` and `wide(A) →^∼ wide(A_L)`,
   - `2-psilt(A) →^∼ 2-psilt(A_L)`, with `Σ(A) = Σ(A_L)`.
   In particular, every brick, wide subcategory, and functorially finite torsion
   class of `A_L` is already defined over `k`.
4. **Sharp 6-dimensional counterexample to general separable ascent:**
   Let `L/k` be a quadratic Galois extension with nontrivial automorphism `c`
   (e.g., `ℂ/ℝ` or `F_{q^2}/F_q`), and let `A := L ⊕ L x ⊕ L y` be the
   6-dimensional `k`-algebra with `x² = y² = xy = yx = 0` and
   `x z = c(z) x`, `y z = c(z) y` for all `z ∈ L`. Then `A` is **local**
   (`A / rad A = L`, 1 simple, 1 brick), hence **brick-finite and `E`-finite**
   over `k`, whereas `A ⊗_k L ≅ L(+ ⇉ ⇇ -)/J²` surjects onto the 2-arrow
   Kronecker algebra `L(+ ⇒ -)` and is **brick-infinite and `E`-infinite**
   over `L`.

### Proof of Theorem C

1. *Universal descent:* If `A` fails `E`-finiteness, Tier 1 supplies nonzero
   `M, N ∈ A-mod` with `[M] = [N]` and `Hom_A(M, N) = 0`. Exactness of `- ⊗_k L`
   gives `[M_L] = [N_L] ≠ 0` in `K₀(A_L-mod)` and `Hom_{A_L}(M_L, N_L) = Hom_A(M, N) ⊗_k L = 0`,
   so `A_L` fails `(H)` and hence fails `E`-finiteness. For brick-finiteness,
   the map `tors(A) → tors(A_L)`, `T ↦ T(T ⊗_k L)`, is injective: if
   `X ∈ T_1 \ T_2`, then `Y := X / t_{T_2}(X) ≠ 0` lies in `T_1 ∩ T_2^⊥`, so
   `Hom_{A_L}(T_2 ⊗_k L, Y ⊗_k L) = 0`, whence `Y ⊗_k L ∈ T(T_1 ⊗_k L) \ T(T_2 ⊗_k L)`.
   Thus finiteness of `tors(A_L)` implies finiteness of `tors(A)`.
2. *Ascent criterion:* Put `Δ_i := End_A(S_i)` and `Z_i := Z(Δ_i)`. Because
   `Z_i / k` is purely inseparable, `Z_i ⊗_k L` is local with residue field
   `F_i := (Z_i ⊗_k L)/rad`, so `(Δ_i ⊗_k L)/rad` is a central simple
   `F_i`-algebra (hence simple Artinian, with a **unique** simple module).
   Therefore `A_L` still has exactly `n` simple modules, and each indecomposable
   projective `P_i` of `A` extends to `P_i ⊗_k L ≅ (P_i')^{r_i}` for a unique
   indecomposable projective `P_i'` of `A_L` (`r_i ≥ 1`). Thus `- ⊗_k L` maps
   `K₀(A-proj)` onto a full-rank sublattice of `K₀(A_L-proj)` and sends `Σ(A)`
   into `Σ(A_L)`. Because `Σ(A_L)` is a cone, `K₀(A-proj) ⊆ Σ(A)` forces
   `K₀(A_L-proj) ⊆ Σ(A_L)` (and `Σ(A) = ℝ^n` forces `Σ(A_L) = ℝ^n`).
3. *Rigid field descent:* Assume `A` is split and `E`-finite over `k`. By (2),
   `A_L` is split and `E`-finite over `L`, with `K₀(A-proj) = K₀(A_L-proj)` and
   `Σ(A) ⊆ Σ(A_L)`.
   - *Presilting bijection:* For any indecomposable `W ∈ 2-psilt(A_L)`, put
     `θ := g(W) ∈ K₀(A-proj)`. By `E`-finiteness of `A`, `θ ∈ C°(U)` for a basic
     `U ∈ 2-psilt(A)`, so `θ ∈ C°(W) ∩ C°(U_L)`. Because two-term presilting
     cones form a fan over any field (Demonet–Iyama–Jasso / Asai),
     `add(W) = add(U_L)`, so `W ≅ U_L` (and injectivity holds by Noether–Deuring).
     Thus `2-psilt(A) →^∼ 2-psilt(A_L)` and `Σ(A) = Σ(A_L)`.
   - *Brick bijection:* Let `C ∈ brick(A_L)`. By Tier 1 over `L`, `C` is
     `θ`-stable for some `θ ∈ K₀(A-proj)`. By `E`-finiteness of `A`, `θ ∈ C°(U)`
     for some `U ∈ 2-psilt(A)`. By Proposition A.1, every simple of
     `W_θ(A) = J(U) ≃ B_U-mod` has endomorphism ring `k`, so `B_U` is **split**
     over `k`. Since the Bongartz triangle `A → V → U' → A[1]` and the trace
     `t_{Fac H⁰(U)}(H⁰(V))` commute with flat base change `- ⊗_k L`, we have
     `W_θ(A_L) = J(U_L) ≃ (B_U ⊗_k L)-mod`. Because `B_U` is split over `k`,
     the simple objects of `B_U ⊗_k L` are precisely `S' ⊗_k L` for the simples
     `S'` of `B_U`. Thus `C ≅ S' ⊗_k L` for a unique `S' ∈ brick(A)` (uniqueness
     by Noether–Deuring), and `- ⊗_k L` preserves Hom-orthogonality, giving the
     semibrick and wide bijections as well.
4. *Counterexample:* Let `L = k(α)` with `c(α) ≠ α`. Then `L ⊗_k L ≅ L × L`
   via the two orthogonal primitive idempotents `e_+`, `e_-` on which `z ⊗ 1`
   acts as `1 ⊗ z` and `1 ⊗ c(z)` respectively (explicitly, for `ℂ/ℝ`,
   `e_± = ½(1 ⊗ 1 ∓ i ⊗ i)`). Since `x z = c(z) x` and `y z = c(z) y`, we get
   `(x ⊗ 1) e_+ = e_- (x ⊗ 1)` and `(x ⊗ 1) e_- = e_+ (x ⊗ 1)` (and similarly
   for `y ⊗ 1`). Hence `A ⊗_k L ≅ L(+ ⇉ ⇇ -)/J²`, whose quotient killing the
   two arrows `- → +` is the 2-arrow Kronecker algebra `L(+ ⇒ -)`. `□`

## Canonical implications

Record Theorems A–C as a new catalog entry (Claim 173) in
[CLAIMS.md](../CLAIMS.md) and note them in [LEDGER.md](../LEDGER.md). Together
with [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse),
this expands the arbitrary-field Tier 1 equivalence class to include
`(BD-endo)`, `(Thick2)`, `(UL-fin)`, `(ResFin-Epi)`, and `(SA-Epi)`, proves
Schur-brickness and full field-extension rigidity for split `E`-finite algebras,
and settles the exact base-change boundary with a 6-dimensional local
counterexample.
