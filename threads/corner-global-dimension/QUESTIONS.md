# Corner global dimension: question catalog

Date: 2026-12-04T23:55:00+09:00
Agent: Antigravity

This catalog records 30 natural representation-theoretic questions (`CGD-001`–`CGD-030`) on **corner global dimension** `c.gldim(R)` and its closely related invariants. Current statuses are tracked in [STATUS.md](STATUS.md).

The priority rationales and question contexts below describe the initial state on December 4. Subsequent answers are in the status table.

**Priority labels (agent-ranked, 2026-12-04):** Questions are labeled `High`, `Medium`, or `Low` by conceptual representation-theoretic impact and structural leverage.

Unless stated otherwise, `k` is a field, `R` is a finite-dimensional `k`-algebra, `mod R` (resp. `Mod R`) is the category of finitely generated (resp. all) right `R`-modules, `n(R)` is the number of simple `R`-modules up to isomorphism, `J = rad R`, and `Loewy(R)` is the Loewy length of `R`. Define:

- `c.gldim(R) := min { gl.dim B : B is a finite-dimensional k-algebra and R ≅ eBe for an idempotent e ∈ B }`;
- `gen.dim(R) := min { gl.dim End_R(G) : G ∈ mod R with R ∈ add(G) }`;
- `d.gldim(R) := min { gl.dim B : per R embeds fully faithfully into per B }`;
- `c.gldim_qh(R)` (resp. `c.gldim_acyc(R)` for triangular `R`): the same minimum restricting `B` to be quasi-hereditary (resp. acyclic).

As recorded in [LEDGER.md](LEDGER.md), we have the baseline bounds `d.gldim(R) ≤ c.gldim(R) ≤ min(gl.dim R, gen.dim R, rep.dim R, Loewy R) < ∞`, the collapse `c.gldim(R) ≤ 1 ⇔ gl.dim R ≤ 1`, and the `proved/agent` baseline theorems in [`self-orthogonal-pathologies`](../self-orthogonal-pathologies/CLAIMS.md) ([Claim 150](../self-orthogonal-pathologies/CLAIMS.md#150-second-syzygies-obstruct-both-forms-of-homological-universality), [Claim 28](../self-orthogonal-pathologies/CLAIMS.md#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two), [Claim 27](../self-orthogonal-pathologies/CLAIMS.md#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras), [Claim 32](../self-orthogonal-pathologies/CLAIMS.md#32-sharp-bounds-from-torsionless-finite-cores-and-first-syzygy-layers), [Claim 35](../self-orthogonal-pathologies/CLAIMS.md#35-primitive-module-bounds-with-a-euclidean-hereditary-middle)).

---

## I. Unboundedness, obstructions, and the `c.gldim` / `gen.dim` / `rep.dim` hierarchy

<a id="cgd-001"></a>

### CGD-001: Existence of `c.gldim(R) ≥ 4` and unboundedness of `c.gldim`

Priority: **High** — flagship foundational question; currently no algebra with `c.gldim ≥ 4` is known.

Does there exist a finite-dimensional algebra `R` with `c.gldim(R) ≥ 4`? More generally, is `c.gldim(R)` unbounded over all finite-dimensional algebras, or is there a universal finite upper bound (such as `3`)?

Context: `c.gldim(R) ≤ min(gl.dim R, rep.dim R, Loewy R) < ∞` always, `c.gldim(R) ≤ 1 ⇔ gl.dim R ≤ 1`, and `c.gldim(Beilinson(ℙ³)) = 3` ([self-orthogonal-pathologies:150](../self-orthogonal-pathologies/CLAIMS.md#150-second-syzygies-obstruct-both-forms-of-homological-universality)). Unlike `rep.dim` (which Rouquier proved unbounded on exterior algebras `Λ(k^n)`), no obstruction to `c.gldim(R) ≤ 3` is presently known. Natural candidate families include exterior algebras `Λ(k^n)`, commutative truncated algebras `k[x_1, …, x_n]/(x_1², …, x_n²)`, Beilinson algebras of `ℙ^n`, higher Auslander algebras of type `A`, and incidence algebras of Boolean lattices `B_n`. [Current status](STATUS.md#cgd-001).

<a id="cgd-002"></a>

### CGD-002: Higher obstructions to `c.gldim(R) ≤ d` for `d ≥ 3`

Priority: **High** — prerequisite for any lower bound `c.gldim(R) ≥ 4`.

What intrinsic homological or triangulated invariant of `mod R` or `D^b(mod R)` obstructs `c.gldim(R) ≤ d` for `d ≥ 3`? In particular, does `c.gldim(R) ≤ d` bound the Rouquier dimension of `D^b(mod R)` or `D_sg(R)`, the rank of `Ext_R^{\ge d+1}` dimension matrices, or a suitable syzygy-generation length?

Context: For `d = 2`, lifting a projective presentation `P_1 → P_0` from `proj R ≃ add(eB)` forces `Ω²_R(X) ∈ add(Be)` and bounds the nonnegative integral factorization rank of `Ext_R^{\ge 3}` matrices by `n(B) − n(R)` ([self-orthogonal-pathologies:28](../self-orthogonal-pathologies/CLAIMS.md#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two)). For `d = 3`, the `B`-kernel of a lifted presentation has `pd_B ≤ 1` rather than being projective, and the next map `P_2 → P_1` does not automatically lift to a projective cover of that `B`-kernel, so the `d = 2` mechanism does not extend directly. [Current status](STATUS.md#cgd-002).

<a id="cgd-003"></a>

### CGD-003: Intrinsic characterization of `c.gldim(R) ≤ 2` and equivalence with `Ω²`-finiteness

Priority: **High** — central structural characterization at the first non-hereditary level.

Is `c.gldim(R) ≤ 2` equivalent to both `Ω²(mod R)` and `Ω²(mod R^op)` having finite representation type (or even to one-sided `Ω²`-finiteness)? If not, give an intrinsic module-theoretic or exact-categorical characterization of `c.gldim(R) ≤ 2`.

Context: Every right or left torsionless-finite (`Ω¹`-finite) algebra satisfies `c.gldim(R) ≤ 2` via `End_R(G)` for `add(G) = Sub(proj R)`. Conversely, `c.gldim(R) ≤ 2` forces `Ω²(mod R) ⊆ add(Be)` and `Ω²(mod R^op) ⊆ add(eB)`, so both `Ω²`-categories have finite type. All monomial algebras have `c.gldim ≤ 2` ([self-orthogonal-pathologies:27](../self-orthogonal-pathologies/CLAIMS.md#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras)) even when `Ω¹` is wild, so `c.gldim ≤ 2` sits strictly above `Ω¹`-finiteness and inside two-sided `Ω²`-finiteness. [Current status](STATUS.md#cgd-003).

<a id="cgd-004"></a>

### CGD-004: Separation in the hierarchy `c.gldim(R) ≤ gen.dim(R) ≤ rep.dim(R)`

Priority: **High** — clarifies how much extra flexibility arbitrary corners have over generator endomorphism algebras and Auslander generators.

Can `c.gldim(R) < gen.dim(R)` hold strictly (for example, is there a monomial algebra with `gen.dim(R) ≥ 3`), and can `c.gldim(R) = 2` occur alongside `rep.dim(R) ≥ 4`? More generally, can the differences `gen.dim(R) − c.gldim(R)` and `rep.dim(R) − c.gldim(R)` be arbitrarily large?

Context: For `R = eBe`, the natural homomorphism `B → End_R(Be)` need not be surjective; in the monomial construction ([self-orthogonal-pathologies:27](../self-orthogonal-pathologies/CLAIMS.md#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras)), `B` is generally a proper subalgebra of `End_R(Be)`. Note also that `gen.dim(R) ≤ Loewy(R)` always via the ADR algebra, whereas `rep.dim(R)` requires a cogenerator summand (`dom.dim ≥ 2`). [Current status](STATUS.md#cgd-004).

<a id="cgd-005"></a>

### CGD-005: Quasi-hereditary and acyclic corner global dimensions

Priority: **Medium** — tests whether oriented cycles in `B` are genuinely needed to lower global dimension.

Can `c.gldim(R) < c.gldim_qh(R)` hold strictly (for example, does every monomial algebra admit a *quasi-hereditary* ambient algebra `B` of `gl.dim B ≤ 2`)? Likewise, for a triangular (acyclic) algebra `R`, can `c.gldim(R) < c.gldim_acyc(R)` hold strictly?

Context: Dlab–Ringel proved `c.gldim_qh(R) ≤ Loewy(R) < ∞` for every finite-dimensional algebra `R`. Every acyclic ambient `B` forces any corner `eBe` to be acyclic as well, so `c.gldim_acyc(R)` applies only to triangular algebras `R`. In the monomial corner construction ([self-orthogonal-pathologies:27](../self-orthogonal-pathologies/CLAIMS.md#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras)), `B` has oriented cycles whenever `R` has cycles (and in general is not obviously quasi-hereditary even when `R` is triangular). [Current status](STATUS.md#cgd-005).

<a id="cgd-006"></a>

### CGD-006: Invariance under derived equivalence and stable equivalence of Morita type

Priority: **Medium** — fundamental equivalence-invariance test for the new invariant.

Is `c.gldim(R)` invariant under derived equivalence, or under stable equivalence of Morita type (between algebras without semisimple blocks)? In particular, if `R` and `R'` are derived equivalent and `c.gldim(R) ≤ 2`, must `c.gldim(R') ≤ 2`?

Context: Stable equivalence of Morita type preserves `rep.dim(R)` (Xi) and preserves self-orthogonal excess ([SOP-036](../self-orthogonal-pathologies/QUESTIONS.md#sop-036)), while ordinary self-orthogonal Boundedness fails derived invariance in infinite global dimension ([SOP-036](../self-orthogonal-pathologies/QUESTIONS.md#sop-036)). Comparing `c.gldim` with the automatically derived-invariant `d.gldim` ([CGD-027](#cgd-027)) makes derived invariance of `c.gldim ≤ 2` especially sharp. [Current status](STATUS.md#cgd-006).

<a id="cgd-007"></a>

### CGD-007: Field extensions, tensor products, and one-point extensions

Priority: **Medium** — basic algebraic functoriality and closure operations.

(a) Does `c.gldim_k(R)` change under field extensions `k ⊆ K` (i.e., `c.gldim_K(R ⊗_k K)` vs `c.gldim_k(R)`), or when `R` is split basic and `B` is restricted to be split basic?
(b) For a one-point extension `R[M]`, we always have `c.gldim(R[M]) ≤ c.gldim(R) + 1`, and `Beilinson(ℙ³)` shows that a single one-point extension of a `gl.dim = 2` algebra can raise `c.gldim` from `2` to `3`. Characterize which modules `M` over a `c.gldim ≤ 2` algebra preserve `c.gldim(R[M]) ≤ 2`, and determine how `c.gldim(R_1 ⊗_k R_2)` behaves under tensor products (in particular tensor powers `R^{⊗m}`).

Context: Source extensions of torsionless-finite algebras and regular/preprojective source extensions of Euclidean hereditary algebras preserve `c.gldim ≤ 2` ([Claim 32](../self-orthogonal-pathologies/CLAIMS.md#32-sharp-bounds-from-torsionless-finite-cores-and-first-syzygy-layers), [Claim 35](../self-orthogonal-pathologies/CLAIMS.md#35-primitive-module-bounds-with-a-euclidean-hereditary-middle)). For algebras with at least one minimizing host having separable semisimple quotient ([correction to the initial split-algebra assertion](notes/2027-01-01-022300-arbitrarily-fast-growth-of-tensor-powers-at-corner-dimension-two.md)), `c.gldim(R_1 ⊗_k R_2) ≤ c.gldim(R_1) + c.gldim(R_2)`, while `(k[x]/(x²))^{⊗2} = k[x, y]/(x², y²)` has `c.gldim = 3 < 2 + 2 = 4`. [Current status](STATUS.md#cgd-007).

---

## II. Finite global dimension: `gl.dim = 3`, posets, Koszul, and `τ`-tilting finite

<a id="cgd-008"></a>

### CGD-008: Which algebras of global dimension three have `c.gldim = 2` vs `c.gldim = 3`?

Priority: **High** — cleanest finite-global-dimension boundary directly above `gl.dim = 2`.

Characterize which finite-dimensional algebras `R` with `gl.dim R = 3` drop to `c.gldim(R) = 2` and which remain at `c.gldim(R) = 3`. In particular, what is the minimum number of simples `n(R)` and minimum dimension of a `gl.dim = 3` algebra with `c.gldim(R) = 3`?

Context: Every monomial algebra of `gl.dim = 3` drops to `c.gldim = 2`, whereas the 4-simple `Beilinson(ℙ³)` algebra has `c.gldim = gl.dim = 3` ([Claim 150](../self-orthogonal-pathologies/CLAIMS.md#150-second-syzygies-obstruct-both-forms-of-homological-universality), [Claim 27](../self-orthogonal-pathologies/CLAIMS.md#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras)). Note that `gl.dim = 3` with `n(R) ≤ 3` (if acyclic, `gl.dim ≤ 2`, so cycles are needed) is an explicit minimal-rank test case. [Current status](STATUS.md#cgd-008).

<a id="cgd-009"></a>

### CGD-009: Incidence algebras of finite posets

Priority: **High** — combinatorial finite-global-dimension testbed with known Boundedness failures.

Which finite posets `P` have incidence algebra `kP` satisfying `c.gldim(kP) ≤ 2`? In particular, what is the smallest poset `P` (and minimum `gl.dim kP`) with `c.gldim(kP) ≥ 3` (for example, does the 3-dimensional Boolean lattice `B_3` or a 3-dimensional grid already have `c.gldim = 3`), and is `c.gldim(kP)` unbounded as `P` ranges over all finite posets?

Context: Because incidence algebras of finite posets (and Boolean lattices) admit infinite self-orthogonal families ([SOP-010](../self-orthogonal-pathologies/QUESTIONS.md#sop-010), [SOP-014](../self-orthogonal-pathologies/QUESTIONS.md#sop-014)), they cannot all satisfy `c.gldim ≤ 2` by [self-orthogonal-pathologies:28](../self-orthogonal-pathologies/CLAIMS.md#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two). Posets provide a concrete family of triangular algebras where `c.gldim(kP)` can be tested against order-complex topology and `gl.dim kP`. [Current status](STATUS.md#cgd-009).

<a id="cgd-010"></a>

### CGD-010: Finite-global-dimension `τ`-tilting finite (brick-finite) algebras

Priority: **High** — tests whether `c.gldim ≤ 2` explains Boundedness for finite-gl.dim brick-finite algebras (`SOP-011`).

Does every finite-dimensional algebra `R` of finite global dimension that is `τ`-tilting finite (equivalently brick-finite) satisfy `c.gldim(R) ≤ 2`? More generally, is `c.gldim(R)` uniformly bounded on finite-global-dimension `τ`-tilting finite algebras?

Context: In infinite global dimension, the local algebra `k[x, y]/(x², y²)` is `τ`-tilting finite and self-injective representation-infinite, hence already has `c.gldim = 3`. In finite global dimension, every representation-finite algebra has `c.gldim ≤ 2`, while Boundedness for general finite-gl.dim `τ`-tilting finite algebras remains open ([SOP-011](../self-orthogonal-pathologies/QUESTIONS.md#sop-011)). An affirmative answer here would settle the finite-gl.dim part of `SOP-011` at once via [self-orthogonal-pathologies:28](../self-orthogonal-pathologies/CLAIMS.md#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two). [Current status](STATUS.md#cgd-010).

<a id="cgd-011"></a>

### CGD-011: Finite-global-dimension special biserial and tame algebras

Priority: **High** — tests whether `c.gldim ≤ 2` captures all finite-gl.dim tame and special biserial algebras (`SOP-008`).

Does every special biserial algebra of finite global dimension satisfy `c.gldim(R) ≤ 2`? More generally, does every tame algebra of finite global dimension over an algebraically closed field satisfy `c.gldim(R) ≤ 2`?

Context: All string algebras (in particular gentle algebras), all special biserial algebras with socle binomials concentrated at sources or at sinks, and all canonical/tubular algebras (`gl.dim ≤ 2`) satisfy `c.gldim ≤ 2` ([Claim 27](../self-orthogonal-pathologies/CLAIMS.md#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras), [Claim 32](../self-orthogonal-pathologies/CLAIMS.md#32-sharp-bounds-from-torsionless-finite-cores-and-first-syzygy-layers)). By contrast, representation-infinite self-injective special biserial algebras (such as `k[x, y]/(x², y²)` and Brauer graph algebras) have `c.gldim ≥ 3`. Settling finite-gl.dim special biserial or tame algebras would also resolve the finite-gl.dim case of [SOP-008](../self-orthogonal-pathologies/QUESTIONS.md#sop-008). [Current status](STATUS.md#cgd-011).

<a id="cgd-012"></a>

### CGD-012: Koszul algebras, Koszul duality, and higher Auslander algebras

Priority: **Medium** — tests Koszul symmetry and higher-homological-algebra families.

(a) For a finite-dimensional Koszul algebra `R` whose Koszul dual `R^!` is also finite-dimensional, how do `c.gldim(R)` and `c.gldim(R^!)` compare? (For example, `Beilinson(ℙ³)` has `c.gldim = 3`; what is `c.gldim` of its quadratic/Koszul dual?)
(b) For Iyama's `d`-dimensional type `A` higher Auslander algebras (`gl.dim = dom.dim = d ≥ 3`), how does `c.gldim` behave with `d` and size?

Context: Both Koszul algebras and higher Auslander algebras admit infinite self-orthogonal families ([SOP-012](../self-orthogonal-pathologies/QUESTIONS.md#sop-012), [SOP-013](../self-orthogonal-pathologies/QUESTIONS.md#sop-013)), so they cannot all have `c.gldim ≤ 2`. Koszul duality exchanges `gl.dim` and `Loewy` length on quadratic monomial algebras, whereas `c.gldim ≤ 2` holds on both sides for monomial Koszul pairs. [Current status](STATUS.md#cgd-012).

<a id="cgd-013"></a>

### CGD-013: Two-simple algebras of finite global dimension

Priority: **Medium** — minimal-rank finite-gl.dim testbed tied to `SOP-004`.

Does every two-simple (`n(R) = 2`) finite-dimensional algebra of finite global dimension satisfy `c.gldim(R) ≤ 2`? If not, what is the minimum global dimension of a two-simple finite-gl.dim algebra with `c.gldim(R) ≥ 3`?

Context: Every two-simple monomial algebra, every two-simple `gl.dim ≤ 2` algebra, and every split two-simple `rad³ = 0` algebra of finite global dimension satisfies `c.gldim ≤ 2`. An affirmative answer would immediately resolve the finite-gl.dim part of [SOP-004](../self-orthogonal-pathologies/QUESTIONS.md#sop-004). [Current status](STATUS.md#cgd-013).

---

## III. Infinite global dimension: self-injective, local, radical-cube-zero, and tame algebras

<a id="cgd-014"></a>

### CGD-014: Representation-infinite self-injective algebras (`c.gldim = 3` vs `≥ 4`)

Priority: **High** — sharp level-three boundary where `c.gldim ≤ 2` is provably impossible.

Every representation-infinite self-injective algebra satisfies `c.gldim(R) ≥ 3` (since `Ω²` is an autoequivalence of `mod_st R`). Which representation-infinite self-injective algebras satisfy `c.gldim(R) = 3`, and do any achieve `c.gldim(R) ≥ 4`? In particular, what is `c.gldim(R)` for `k[x, y]/(x³, y³)` (`Loewy = 5`), for wild symmetric algebras of Loewy length `≥ 4`, and for arbitrary tame self-injective algebras?

Context: Every representation-infinite self-injective special biserial algebra (in particular every representation-infinite Brauer graph algebra, including `k[x, y]/(x², y²)`) satisfies `c.gldim(R) = 3` because `3 ≤ c.gldim(R) ≤ rep.dim(R) ≤ 3` (Erdmann–Holm–Iyama–Schröer). Moving to wild self-injective algebras of Loewy length `≥ 4` is the cleanest arena to test whether `c.gldim ≥ 4` occurs among Frobenius algebras. [Current status](STATUS.md#cgd-014).

<a id="cgd-015"></a>

### CGD-015: Exterior algebras `Λ(k^n)` and commutative Artinian local rings

Priority: **High** — Rouquier's benchmark family where `rep.dim(Λ(k^n)) = n + 1` grows without bound.

Compute `c.gldim(Λ(k^n))` for `n ≥ 3` (starting at `Λ(k³)`, where `Loewy = rep.dim = 4`) and `c.gldim(k[x_1, …, x_n]/(x_1², …, x_n²))` for `n ≥ 3`. More generally, for commutative Artinian local algebras `(R, m)`, which ones have `c.gldim(R) ≤ 2`, and is `c.gldim(R)` unbounded as `n` or embedding dimension grows?

Context: Both `Λ(k^n)` and `k[x_1, …, x_n]/(x_1², …, x_n²)` are self-injective and representation-infinite for `n ≥ 2`, so `3 ≤ c.gldim ≤ n + 1`. By Rouquier's theorem, `rep.dim(Λ(k^n)) = n + 1`; determining whether `c.gldim(Λ(k^n))` also grows with `n` or collapses to `3` is a direct test of [CGD-001](#cgd-001) and [CGD-004](#cgd-004). [Current status](STATUS.md#cgd-015).

<a id="cgd-016"></a>

### CGD-016: Modular group algebras `kG`

Priority: **Medium** — classical self-injective family with rich Sylow-subgroup structure.

For a finite group `G` and a field `k` of characteristic `p > 0`, how does `c.gldim(kG)` depend on a Sylow `p`-subgroup `P` of `G`? In particular, what is `c.gldim(k[C_p^r])` for elementary abelian `p`-groups (`r ≥ 2`), and does `c.gldim(kG) = c.gldim(kP)`?

Context: `c.gldim(kG) ≤ 2` holds if and only if `P` is cyclic (the representation-finite case). When `P` is dihedral, semidihedral, or generalized quaternion (`p = 2`), `kG` is tame and has `rep.dim ≤ 3` (Holm), so `c.gldim(kG) = 3`. For `P = C_p^r` with `r ≥ 3` (or `r = 2, p ≥ 3`), `c.gldim(kG) ≥ 3`; because `kP` is a direct summand of `kG` as a `(kP, kP)`-bimodule rather than automatically an idempotent corner, comparing `c.gldim(kG)` directly with `c.gldim(kP)` is a clean structural test. [Current status](STATUS.md#cgd-016).

<a id="cgd-017"></a>

### CGD-017: Radical-cube-zero algebras (`(rad R)³ = 0`)

Priority: **Medium** — exact boundary layer where `c.gldim(R) ∈ {2, 3}` automatically.

Every algebra with `(rad R)³ = 0` satisfies `c.gldim(R) ≤ 3` via its ADR algebra. Characterize which radical-cube-zero algebras satisfy `c.gldim(R) ≤ 2` versus `c.gldim(R) = 3` — especially for finite-global-dimension `rad³ = 0` algebras (compare [SOP-005](../self-orthogonal-pathologies/QUESTIONS.md#sop-005)) and for commutative local `m³ = 0` algebras.

Context: Every `(rad R)² = 0` algebra is monomial (up to Morita equivalence in the split case) and has `c.gldim ≤ 2`. At `rad³ = 0`, `k[x, y]/(x², y²)` and `k[x₁, x₂, x₃, x₄]/(x₁, x₂, x₃, x₄)³` are non-`Ω²`-finite and have `c.gldim = 3` (whereas `k[x, y, z]/(x, y, z)³` is `Ω²`-finite with `gen.dim = 3` and `c.gldim ∈ {2, 3}` open, [Claim 21](CLAIMS.md)), while split `rad³ = 0` algebras of finite global dimension with `n(R) = 2` already have `gl.dim ≤ 2` ([SOP-004](../self-orthogonal-pathologies/QUESTIONS.md#sop-004)). [Current status](STATUS.md#cgd-017).

<a id="cgd-018"></a>

### CGD-018: Tame algebras of infinite global dimension

Priority: **Medium** — tests whether `c.gldim ≤ 3` holds for all tame algebras and classifies the `c.gldim = 2` locus.

Does every tame finite-dimensional algebra over an algebraically closed field satisfy `c.gldim(R) ≤ 3`? Among non-self-injective tame algebras of infinite global dimension (such as nonmonomial special biserial algebras or clannish/biserial algebras), which ones satisfy `c.gldim(R) ≤ 2`?

Context: Every special biserial algebra satisfies `c.gldim(R) ≤ rep.dim(R) ≤ 3`, while representation-infinite self-injective tame algebras have `c.gldim(R) ≥ 3`. For general tame algebras, even `rep.dim ≤ 3` is open, making `c.gldim ≤ 3` a natural weaker benchmark. [Current status](STATUS.md#cgd-018).

<a id="cgd-019"></a>

### CGD-019: Trivial extensions `R ⋉ DR` and repetitive-category quotients

Priority: **Low** — symmetric algebras built directly from finite-gl.dim algebras.

How does `c.gldim(R ⋉ DR)` relate to `c.gldim(R)` or `gl.dim R`? For instance, if `H = kQ` is a wild hereditary path algebra (`gl.dim H = 1`), does its trivial extension `H ⋉ DH` satisfy `c.gldim(H ⋉ DH) = 3` or can it exceed `3`?

Context: For any non-Dynkin hereditary `H`, `H ⋉ DH` is a representation-infinite symmetric algebra, so `c.gldim(H ⋉ DH) ≥ 3`. Moreover, for wild `H` with `Loewy(H) ≥ 3`, `H ⋉ DH` can have arbitrarily large Loewy length and wild representation type while remaining `D^b(mod H)`-controlled via the repetitive algebra. [Current status](STATUS.md#cgd-019).

---

## IV. Homological conjectures and self-orthogonal consequences

<a id="cgd-020"></a>

### CGD-020: Sharp Boundedness (`|M| ≤ n(R)`) for `c.gldim(R) ≤ 2` in infinite global dimension

Priority: **High** — closes the remaining Cartan-kernel gap in `self-orthogonal-pathologies:28`.

If `c.gldim(R) ≤ 2`, must every basic self-orthogonal `R`-module `M ∈ mod R` satisfy the sharp bound `|M| ≤ n(R)` even when `gl.dim R = ∞` and `ker C_R ∩ ker C_R^T ≠ 0`?

Context: By [self-orthogonal-pathologies:28](../self-orthogonal-pathologies/CLAIMS.md#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two), `c.gldim(R) ≤ 2` gives `|M| ≤ min(n(B), n(R) + dim_ℚ(ker C_R ∩ ker C_R^T))`, which already yields the sharp bound `|M| ≤ n(R)` whenever `gl.dim R < ∞` or `det C_R ≠ 0`, and for all monomial algebras ([Claim 27](../self-orthogonal-pathologies/CLAIMS.md#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras)) the sharp bound holds even when `det C_R = 0`. Whether a singular-Cartan corner in `gl.dim ≤ 2` can ever violate `|M| ≤ n(R)` is open. [Current status](STATUS.md#cgd-020).

<a id="cgd-021"></a>

### CGD-021: Classical homological conjectures under `c.gldim(R) ≤ 2`

Priority: **High** — major homological-conjecture payoff for the `c.gldim ≤ 2` class.

Every algebra with `c.gldim(R) ≤ 2` satisfies `findim(R) ≤ Findim(R) < ∞` on both sides and is CM-finite. Does `c.gldim(R) ≤ 2` also imply the **Auslander–Reiten Conjecture (ARC)**, **Tachikawa Conjectures (TC1/TC2)**, **Gorenstein Symmetry (GSC)**, or the **Wakamatsu Tilting Conjecture (WTC)**?

Context: Monomial algebras and torsionless-finite algebras are known to satisfy strong homological properties (including ARC for monomial algebras), whereas ARC, GSC, and WTC are refuted over every field in general (`hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`, `hexagon:2612.01488v1` / `PALOMAR-2026-12-23-000024`; `threads/homological-implications/`). Testing whether `c.gldim(R) ≤ 2` — or equivalently lifting modules to an ambient `gl.dim ≤ 2` algebra — protects against all these counterexamples asks how far the `c.gldim ≤ 2` umbrella extends. [Current status](STATUS.md#cgd-021).

<a id="cgd-022"></a>

### CGD-022: Finitistic dimension and Boundedness at `c.gldim(R) ≤ 3`

Priority: **High** — corner-global-dimension strengthening of Igusa–Todorov (`rep.dim ≤ 3 ⇒ findim < ∞`) and `SOP-001` (`gl.dim ≤ 3`).

(a) Does `c.gldim(R) ≤ 3` imply `findim(R) < ∞` (or `Findim(R) < ∞`)?
(b) Does `c.gldim(R) ≤ 3` together with `gl.dim R < ∞` imply self-orthogonal Boundedness (`|M| ≤ n(R)`)?

Context: Igusa–Todorov proved `rep.dim(R) ≤ 3 ⇒ findim(R) < ∞`, and every `rad³ = 0` algebra has `c.gldim(R) ≤ 3` and `findim(R) < ∞`. Part (a) asks whether the cogenerator and fullness hypotheses in Igusa–Todorov can be dropped entirely; note that if a little-FDC counterexample (such as the audited 336-dimensional witness in `openai-homological-counterexample-audit`) has `c.gldim = 3`, part (a) fails, whereas if part (a) holds, any little-FDC counterexample automatically has `c.gldim ≥ 4` (resolving [CGD-001](#cgd-001)!). Part (b) directly generalizes the open `gl.dim ≤ 3` case of [SOP-001](../self-orthogonal-pathologies/QUESTIONS.md#sop-001). [Current status](STATUS.md#cgd-022).

<a id="cgd-023"></a>

### CGD-023: Converse to the `Ext^{\ge 3}` factorization-rank obstruction

Priority: **Medium** — tests whether `Ext^{\ge 3}` rank alone detects `c.gldim ≤ 2`.

By [self-orthogonal-pathologies:28](../self-orthogonal-pathologies/CLAIMS.md#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two), `c.gldim(R) ≤ 2` implies that all matrices `(dim_k Ext_R^{s_j}(X_i, Y_j))` (`s_j ≥ 3`) have uniformly bounded nonnegative integral factorization rank. Does uniformly bounded rational rank (or nonnegative integral rank) of `Ext_R^{\ge 3}` dimension matrices conversely imply `Ω²`-finiteness or `c.gldim(R) ≤ 2`?

Context: If `gl.dim R ≤ 2`, `Ext_R^{\ge 3} = 0` trivially; at `gl.dim R = 3`, `Beilinson(ℙ³)` has unbounded `Ext³` rank ([self-orthogonal-pathologies:150](../self-orthogonal-pathologies/CLAIMS.md#150-second-syzygies-obstruct-both-forms-of-homological-universality)). Whether there exists a non-`Ω²`-finite algebra whose `Ext_R^{\ge 3}` rank is nonetheless uniformly bounded (for instance because infinitely many indecomposable second syzygies share finitely many `Ext`-profiles) is open. [Current status](STATUS.md#cgd-023).

<a id="cgd-024"></a>

### CGD-024: Resolving subcategories and relative projective/injective counts under `c.gldim(R) ≤ 2`

Priority: **Medium** — bridges `c.gldim` to `resolving-pic` and exact-category approximation theory.

If `c.gldim(R) ≤ 2`, does every resolving subcategory `𝒳 ⊆ mod R` with enough relative injectives satisfy Resolving PIC (`# ind(Proj 𝒳) = # ind(Inj 𝒳) = n(R)`), or at least have finitely many indecomposable relative injectives?

Context: Compare `threads/resolving-pic/LEDGER.md` and [SOP-020](../self-orthogonal-pathologies/QUESTIONS.md#sop-020), where `gl.dim R < ∞` already forces `# ind(Inj 𝒳) = n(R)` for resolving `𝒳` with enough injectives. For **contravariantly finite** resolving `𝒳`, Resolving PIC holds for all split pairs and over every algebraically closed field in every characteristic without any `c.gldim` hypothesis (`resolving-pic:148, 154`, audited, Lean-submitted `hun1emyo1gtm`); without contravariant finiteness, unrestricted infinite global dimension allows infinitely many relative injectives (`enomoto-questions:38`), while whether `c.gldim(R) ≤ 2` prevents this (and resolves nonsplit contravariantly finite PIC) remains open. [Current status](STATUS.md#cgd-024).

<a id="cgd-025"></a>

### CGD-025: Bounding `findim(R)` and `# ind(add Be)` in terms of `n(B)` when `c.gldim(R) ≤ 2`

Priority: **Medium** — quantitative control of `findim(R)` and `gl.dim R` by ambient simple count.

When `R = eBe` with `gl.dim B ≤ 2`, we have `findim(R) ≤ Findim(R) ≤ 2 · (# ind(add Be)) + 2 < ∞`. Can `# ind(add Be)` — and hence `findim(R)` (or `gl.dim R` when finite) — be bounded solely as a function of `n(B)` (or `n(B) − n(R)` and `n(R)`), or can indecomposable `B`-projectives `Ue` split into arbitrarily many indecomposable `R`-summands at fixed `n(B)`?

Context: Because `Ue` need not be indecomposable over `R`, `n(B)` bounds the number of projective summand types of `B` without immediately bounding `# ind(add Be)`. Resolving this tests whether `n(B)` alone controls the homological complexity of the corner `R`. [Current status](STATUS.md#cgd-025).

---

## V. Ambient complexity, derived/exact embeddings, and algorithms

<a id="cgd-026"></a>

### CGD-026: Minimum ambient rank `n_2(R)` ("level-two corner rank")

Priority: **High** — measures the minimal cost of resolving `R` into `gl.dim ≤ 2`.

For algebras with `c.gldim(R) ≤ 2`, study the **corner rank** `n_2(R) := min { n(B) : R ≅ eBe, gl.dim B ≤ 2 }`. In particular:
(a) For monomial algebras, [self-orthogonal-pathologies:27](../self-orthogonal-pathologies/CLAIMS.md#27-the-sharp-self-orthogonal-summand-bound-for-all-monomial-algebras) achieves `n(B) = dim_k R`. How much smaller can `n_2(R)` be? Can `n_2(R)` grow with `dim_k R` even when `n(R)` and the number of nonprojective indecomposable second syzygies are fixed?
(b) Compare `n_2(R) − n(R)` with the number of nonprojective indecomposable summands in `Ω²(mod R)` and with the supremal nonnegative integral rank of `Ext_R^{\ge 3}` matrices.

Context: By [self-orthogonal-pathologies:28](../self-orthogonal-pathologies/CLAIMS.md#28-self-orthogonal-summand-bounds-over-corners-in-global-dimension-two), `n_2(R) − n(R)` is bounded below by the nonnegative integral factorization rank of every `Ext_R^{\ge 3}` dimension matrix. Understanding `n_2(R)` reveals how tightly `B` can be compressed around `mod R`. [Current status](STATUS.md#cgd-026).

<a id="cgd-027"></a>

### CGD-027: Derived-embedding global dimension `d.gldim(R)` vs `c.gldim(R)`

Priority: **High** — compares corner realizations with full derived embeddings (`per R ↪ per B`).

We always have `d.gldim(R) ≤ c.gldim(R)` (via `- ⊗_R^L eB : per R ↪ per B`), and `d.gldim(R)` is automatically derived invariant. Can `d.gldim(R) < c.gldim(R)` hold strictly? In particular:
(a) Is there an algebra `R` with `c.gldim(R) ≥ 3` that admits a fully faithful triangulated embedding `per R ↪ per B` (or `D^b(mod R) ↪ D^b(mod B)`) with `gl.dim B ≤ 2`?
(b) Does `d.gldim(R) ≤ 2` hold for any finite-gl.dim Boundedness counterexample (note that an affirmative answer would immediately produce an oversized presilting complex in `gl.dim = 2`, resolving [SOP-003](../self-orthogonal-pathologies/QUESTIONS.md#sop-003)!)?

Context: For `Beilinson(ℙ³)`, [self-orthogonal-pathologies:150](../self-orthogonal-pathologies/CLAIMS.md#150-second-syzygies-obstruct-both-forms-of-homological-universality) already proves `d.gldim(Beilinson(ℙ³)) = 3`. By contrast, if `c.gldim` fails derived invariance ([CGD-006](#cgd-006)), any derived partner of a `c.gldim ≤ 2` algebra with `c.gldim ≥ 3` immediately witnesses `d.gldim < c.gldim`. [Current status](STATUS.md#cgd-027).

<a id="cgd-028"></a>

### CGD-028: Recollements and singularity categories `D_sg(R)` under `c.gldim(R) ≤ 2`

Priority: **Medium** — connects corner realizations to recollements and singularity categories.

When `R = eBe` with `gl.dim B ≤ 2`, the quotient `B / BeB` sits in the idempotent-ideal recollement with `B` and `R`. How does `c.gldim(R) ≤ 2` constrain the singularity category `D_sg(R) = D^b(mod R) / per R` (for example, its Rouquier dimension, finite thick generation, or equivalence with a triangulated quotient of `D^b(mod(B/BeB))`)? Conversely, does `D_sg(R)` obstruct `c.gldim(R) ≤ 2` beyond CM-finiteness?

Context: Since `c.gldim(R) ≤ 2` forces `R` to be CM-finite, for Iwanaga–Gorenstein `R` it forces `D_sg(R) ≃ \underline{GP}(R)` to have only finitely many indecomposable objects up to isomorphism. For non-Gorenstein `R` (such as cyclic monomial algebras with infinite global dimension), `D_sg(R)` is still highly structured (compare Chen's theorem on singularity categories of monomial algebras). [Current status](STATUS.md#cgd-028).

<a id="cgd-029"></a>

### CGD-029: Exact-category and extriangulated realization of `c.gldim(R)`

Priority: **Medium** — intrinsic exact-categorical interpretation aligned with Auslander exact structures.

When `R = eBe` with `gl.dim B ≤ 2`, the exact functor `(-)e : mod B → mod R` projects a `gl.dim ≤ 2` abelian category onto `mod R` with `proj R ≃ add(eB)`. Describe `c.gldim(R) ≤ d` purely in terms of exact or extriangulated structures on `mod R` or on a finite-type resolving/additive subcategory `add(G) ⊇ proj R` (for example via Auslander exact structures or relative homological resolutions).

Context: For `gen.dim(R) ≤ 2`, Auslander's correspondence relates `gl.dim End_R(G) ≤ 2` directly to closure properties of `add(G)` under kernels of morphisms in `add(G)`. Extending this dictionary to arbitrary non-full corners `R = eBe` (where `B → End_R(Be)` need not be an isomorphism) would clarify the exact-categorical meaning of `c.gldim(R)`. [Current status](STATUS.md#cgd-029).

<a id="cgd-030"></a>

### CGD-030: Decidability and explicit computation of `c.gldim(R)`

Priority: **Low** — algorithmic complexity of detecting `c.gldim ≤ 2`.

Given a finite-dimensional algebra `R` over `ℚ` or `𝔽_p` by structure constants or quiver with relations, is the property `c.gldim(R) ≤ 2` algorithmically decidable? More generally, is `c.gldim(R)` computable, or is there an effective upper bound on `n_2(R)` (and `dim_k B`) in terms of `dim_k R`?

Context: An effective bound on `dim_k B` when `c.gldim(R) ≤ 2` would reduce `c.gldim(R) ≤ 2` over algebraically closed fields to a finite existential first-order decision problem (as in [SOP-045](../self-orthogonal-pathologies/QUESTIONS.md#sop-045)). Over `ℚ`, undecidability phenomena from finite-dimensional algebra realization problems remain a live possibility if `n_2(R)` is uncomputably large. [Current status](STATUS.md#cgd-030).

