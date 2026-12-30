# Independent audit of the short brick-finiteness equivalence proofs

Date: 2026-11-22T08:00:54+09:00
Agent: Antigravity (Gemini)
Status: proved/agent; independent proof audit passed (with one minor unstated step supplied in §5). Owner check pending.

This note audits [2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) (commit `79c5a794f`), checking every new proof step and the field hypotheses of every cited primary source. The curve-function-field construction of [Claim 14](../CLAIMS.md#14-brick-continuity-and-commutative-generic-bricks) and the arbitrary-field missing-weight theorem of [Claim 55](../CLAIMS.md#55-missing-integral-g-vectors-characterize-stable-families-of-fixed-endolength) retain their existing audit status (Claim 55 was checked in the preceding audit `2026-11-22-072854`).

**Verdict.** Every claim and sharpened field scope in `2026-11-22-074631` passes audit:
- Over **every field `k`**, all finite-module conditions of Claim 158 (including `τ`-perpendicularity of every wide subcategory and left/right finiteness of every semibrick) are equivalent to `E`-finiteness, absence of a generic brick, and absence of a generic grain.
- Over **every infinite field `k`**, these are also equivalent to ordinary brick-discreteness and fixed-class stable discreteness.
- Over **every algebraically closed field `k`**, they further characterize absence of a generic brick with curve-function-field endomorphisms.

No mathematical errors were found. One unstated step in §5 (arbitrary products in `Cogen N` needed by Schlegel's Lemma 5.2) is supplied below; two small expositional points in §4 are noted.

---

## §1. Single triple-lexicographic extraction

Checked lines 28–72.

- **Locality and decrease of the triple cost `(d, #{length-d types}, Σ ℓ²)`:** Every replacement (canceling `C → B` via `ker` and `coker`; replacing `B'` by `im f ⊕ coker f` for non-epic `f: B → B'`; replacing `B` by `ker f ⊕ B'` for epic `f: B → B'`) produces summands that are subquotients of individual original summands, preserves one-sided Hom vanishing in an admissible orientation, introduces no new type of length `≥ d`, and strictly decreases `Σ ℓ²` (including after decomposition into indecomposables, since `(a+b)² > a² + b²` for `a, b > 0`).
- **Simultaneous stability via the same minimum:** Any minimally dependent subset `S` of the resulting semibrick splits by signs into an admissible pair, so by minimality of `(d, #{length-d types})` it retains every length-`d` type of the minimizer. Omitting one length-`d` member `B⋆` from `span_ℚ([S])`, failure of strict separation yields an admissible pair `(X', Y')` with `Hom(X', Y') = 0` whose summands are proper submodules of members of `S` (all length `< d`) and members of `S \ {B⋆}` (strictly fewer length-`d` types). This immediately contradicts the first two entries of the same minimum without a second optimization loop.
- **Exclusion of `θ` from `Σ(A)` over arbitrary `k`:** Primary source field scopes checked directly: Yurikusa `arXiv:1705.07636v1` (lines 76–79: finite-dimensional over an arbitrary field `k`), Buan–Hanson `arXiv:2107.01141v3` (lines 195–197: basic finite-dimensional over an arbitrary field `K`), and Asai `arXiv:1610.05860v5` (lines 321–333, 458–471, 620–626: arbitrary field). Morita equivalence and `A^op` match the left-module convention. Passes.

## §2. Finite-module equivalences and infinite-field brick-discreteness

Checked lines 74–126.

- **Tier 1 loop (`(D) ⇒ (H) ⇒ (K₀), (U) ⇒ (Eno) ⇒ (SBT-endo) ⇒ (D)`):** All arrows check out cleanly over every field `k`, using the positive diagonal scaling `d_i = dim_k End_A(S_i) ≥ 1` to lift rational functionals to integral projective weights.
- **Quotient-profile proof of `(Eno) ⇒ (BD)` over every field `k` (lines 93–105):** Suppose `d` is the *least* ordinary `k`-dimension admitting infinitely many bricks. Then there are only finitely many isomorphism classes of bricks of dimension `< d`, hence finitely many possible sets of proper nonzero brick quotients of a dimension-`d` brick. An infinite fiber `P` of this partition must be a semibrick: for distinct `B_1, B_2 ∈ P`, any nonzero map `f: B_1 → B_2` of smallest nonzero image `I = im f` has `I` a brick (any nonzero endomorphism of `I` must be invertible by minimality of `dim_k I`) and `dim_k I < d` (since `B_1 ≇ B_2` have the same dimension `d`); thus `I` is a proper brick quotient of `B_1`, hence also of `B_2` as `B_1, B_2 ∈ P`, yielding a nonzero noninvertible endomorphism `B_2 ↠ I ↪ B_2`, contradiction. This uses no algebraic geometry and no algebraic closure; paired with Claim 55 over infinite fields, it places ordinary brick-discreteness `(BD)` in the infinite-field tier. Passes.
- **Observational density (lines 116–125):** Polyhedrality of quotient/submodule cones, strict separation, and numerical torsion pairs over arbitrary fields (Asai `arXiv:2604.04505v2`, lines 696–718) check out. Passes.

## §3. Wide subcategories, `τ`-perpendicularity, and one-sided finiteness

Checked lines 127–160.

- **`W = J(U)`:** Under Tier 1, every wide `W = Filt(S)` has finite `S` jointly stable at a covered weight `θ ∈ C°(U_0)`, so `W` is Serre in `J(U_0)`, hence Serre in a left finite wide category; Buan–Hanson Theorem A (valid over any field) identifies `W = J(U)` as `τ`-perpendicular, and Jasso reduction gives functorial finiteness. The 3-line converse from covariant finiteness (`A → G` has every `W`-simple as a composition factor) holds over every field.
- **Right/left finiteness from `W = J(U)` (lines 139–159):** For `K = F * T[-1]` with `F = F(S)`, Shimpi (`arXiv:2502.05146v2`, Prop. 5.4 and dual, valid in any abelian length category) gives simple quotients throughout `K`, and inverse tilt on the finite-length Serre subcategory `L ⊆ K` makes `W = thick(L) ∩ A-mod` wide with `thick(W) = thick(L)`. Writing `W = J(U)` with two-term `U`, `Hom(U, Y[j]) = 0` holds for `j = 0, 1` by definition of `J(U)` and for `j ∉ {0, 1}` by degrees of `U ∈ K^{[-1,0]}(proj)` and `Y` in degree `0`. Hence `Hom(U, D') = 0` for `D' = thick(L)`. Any nonzero `U` has a highest nonzero `K`-cohomology `H^b_K(U)` mapping onto a `K`-simple `E ∈ L`, yielding a nonzero map `U → E[-b]` (since `Hom(τ_{<b} U, E[-b]) = 0`), contradiction. Thus `U = 0`, `W = A-mod`, `K = L`, and Asai (*Semibricks*, lines 2544–2575, valid over any field) gives right finiteness of `S`; `k`-duality gives left finiteness. Passes.

## §4. Generic bricks over every field

Checked lines 161–213.

- **Sphere compactness and `n = 1`:** For `n = 1` (local `A`), `G` has the unique simple `S_1` as both a quotient and a submodule (by nilpotence of `rad A`), immediately contradicting `Hom(Q, N) = 0` at line 165. For `n ≥ 2`, finite lists of finite quotients `Q` and submodules `N` of `G` satisfy `Hom(Q, N) = 0` and therefore admit a strictly separating nonzero weight (even directly by cone separation as in §2, without needing a chamber weight); compactness of `S^{n-1}` yields a nonzero real `θ` with `θ(Q) ≥ 0` and `θ(N) ≤ 0` for all finite `Q, N`.
- **Dual Euler inequality for infinite `G` (lines 180–188):** Checked signs and infinite-module duality directly. For `V = (P_1 →^u P_0)` presilting with `g(V) = m β` (`m > 0`), `Hom_A(P, G) ≅ Hom_A(P, A) ⊗_A G` for f.g. projective `P`, so `D_k Hom_A(P, G) ≅ Hom_A(G, νP)` by tensor–Hom adjunction for *arbitrary* `G`. Applying `D_k` to `Hom_A(P_0, G) →^{u^*} Hom_A(P_1, G) → Hom(V, G[1]) → 0` gives `D_k Hom(V, G[1]) ≅ Hom_A(G, ker(νu))`. For any nonzero `L ⊆ ker(νu)`, `Hom_A(H⁰(V), ker(νu)) ≅ D_k Hom(V, H⁰(V)[1]) = 0` (by presilting), so `Hom(V, L) = 0` and `m β(L) = -dim_k Hom_A(L, ker(νu)) < 0`. Thus any nonzero `G → ker(νu)` has a finite image `L` that is both a quotient of `G` (`β(L) ≥ 0`) and a submodule of `ker(νu)` (`β(L) < 0`), contradiction. Hence `Hom(V, G[1]) = 0` and `m β^D(G) = dim_D Hom(V, G) ≥ 0`. Because projective-Hom vectors `w_i(L) = dim_D Hom(P_i, L)` and `w_i(M) = dim_k Hom(P_i, M)` have nonnegative entries, approximating `θ` from below and above gives `θ^D(L) ≤ 0` and `θ^D(G) = 0`.
- **Directed-union Jasso reduction (lines 198–212):** Every `A → G` lifts along `A → V` (from the Bongartz triangle `A → V → U' → A[1]` with `Hom(U', G[1]) = 0`), so images of finite sums `H⁰(V)^m → G` exhaust `G` and lie in `J(U)` (`Hom(U, -) = 0` as submodules of `G`, `Hom(U, -[1]) = 0` as quotients of `H⁰(V)^m`). Thus `G ∈ lim→ J(U) ≃ B-Mod` with the same endomorphisms, finite `D`-rank, infinite `k`-dimension, `E`-finite `B`, and `rk(B) < n`. Passes.

## §5. Free-division-ring generic grains over every field

Checked lines 215–263 against [2026-09-24-053738](2026-09-24-053738-free-division-rings-produce-generic-grains.md), Asai `arXiv:2604.04505v2` (lines 301–321), and Schlegel `arXiv:2606.23297v1` (lines 693–731).

- **Signs and non-degeneracy (`m ≥ 1`):** For a missing `γ = [P_+] - [P_-]` with `I_0 = ν P_-`, `I_1 = ν P_+`, we automatically have `m = dim_k Hom(I_0, I_1) = dim_k Hom(P_-, P_+) ≥ 1` (otherwise `P_+ ⊕ P_-[1]` is presilting of class `γ`). The alternating `D`-dimension formula gives `γ(X) = dim_D Hom_A(X, I_1 ⊗ D) - dim_D Hom_A(X, I_0 ⊗ D) = dim_D coker Hom(X, d) - dim_D Hom(X, N)`, matching line 245.
- **Cohn splitting and arbitrary-field scope:** Cohn's theorem for the universal skew field of fractions `D` of `k⟨x_1, ..., x_m⟩` holds over every field `k`, giving `b_j = t L_{x_j} - L_{x_j} t` and `Hom_{K(Inj A)}(C, C[1]) = 0`.
- **Unstated step supplied for Schlegel Lemma 5.2 (lines 237–239 and 259):** Lines 237–239 verify `Ext¹_A(X, N) = 0` on submodules of *finite* sums of `N` (`cogen N`), whereas Schlegel's Lemma 5.2 (`\label{genericbrick}`, lines 701–731, explicitly valid over any Artin algebra) forms the reject sequence `0 → S → G → Y → 0` with `Y ⊆ ∏ G` (an *arbitrary* product) and requires `Ext¹_A(Y, G) = 0`. This holds immediately here because `dim_D N ≤ dim_k I_0 < ∞` makes `N^J ≅ N ⊗_D D^J` isomorphic as an `A`-module to a direct sum of copies of `N` (as recorded in `2026-09-24-053738`, lines 127–146), so `Ext¹_A(Cogen N, N) = 0` holds for arbitrary products as well, hence `Ext¹_A(Y, G) = 0` for every summand `G` of `N` and `Y ∈ Cogen G ⊆ Cogen N`.
- **Asai Theorem 1.4(f)⇒(a):** Checked directly in `references/items/arxiv/2604.04505v2/source/bicompact_tors4_arXiv2.tex`, lines 301–321: conditions `(a)–(g)` (including `(f)`: `T̄_γ` is cocompact `⇒` `(a)`: `γ` is rigid) are proved over an **arbitrary field `K`** (only `(h)–(i)` carried the algebraically closed assumption in Asai's paper). Passes.

## Canonical implications

Update [Claim 158](../CLAIMS.md#158-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse) to record that the short proof (`2026-11-22-074631`) and its sharpened field scopes have passed independent proof audit.
