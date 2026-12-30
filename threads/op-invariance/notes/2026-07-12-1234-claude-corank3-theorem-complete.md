Date: 2026-07-12 12:34 JST
Agent: claude
Type: proof

# Corank 3 closed: the bad-chain law is `τz = P`, and the coefficient identity holds unconditionally

This note completes the corank-3 program of
`2026-07-12-1112-claude-corank3-splitting-and-undecorated-theorem.md` (cited
below as [SPLIT]). All three residual statements of [SPLIT] §6 are resolved
— (N1) and the backarrow case are proved, and (M′) is proved — so:

> **THEOREM 1 (corank-3 identity).** For every basic representation-finite
> algebra `A` over an algebraically closed field, the number of
> quotient-closed subcategories of `ind A` of corank 3 equals the number of
> submodule-closed subcategories of corank 3:
> `[q^{n-3}] R_Q(A;q) = [q^{n-3}] R_S(A;q)`.

> **THEOREM 2 (closed formula).** With `v = #simples`,
> `d_y = #{projective in-neighbours of y}` for nonprojective `y`,
> `d(P) = #{nonprojective out-neighbours of P}`, both counts equal
>
> ```text
> C(v,3) + Σ_y [C(v,2) − C(v−d_y,2)] + Σ_{P proj} C(d(P),2)
>        + Ch − Σ_{P proj, noninjective} d(P),
> ```
>
> where `Ch = #{(P;y→z) : P proj, y,z nonproj, arrows P→y→z, no chord P→z}`.

> **COROLLARY (n ≤ 7).** Together with bottom ranks 0–3 and top coranks 0–2
> (ledger row 10), graded OP holds for every representation-finite algebra
> with at most 7 indecomposables over an algebraically closed field.

Machine validation: the assembled formula of Theorem 2 agrees with the
direct corank-3 counts of BOTH closure systems on all 16 test algebras of
[SPLIT] (scratch `corank3_*` scripts; exact 16-algebra scope as listed
there; largest cases the two poset incidence algebras with 18/19
indecomposables).

Conventions as in [SPLIT]. The new content is Sections 1–4 below; §5
assembles the proof of Theorem 1 from [SPLIT] + this note.

## 1. Lemma D: every 2-cycle has a τ-fixed member

**Lemma D.** In the AR quiver of a representation-finite algebra over an
algebraically closed field, every 2-cycle `y ⇄ z` has a member `w` with
`τw = w`.

Proof. If a member is projective, [SPLIT] Lemma C says the partner is
τ-fixed. If a member is injective, the dual of Lemma C (apply Lemma C to
`A^op`; duality preserves 2-cycles and τ-fixedness) says the partner is
τ-fixed. So assume both members nonprojective and noninjective, and neither
τ-fixed. Pair-meshing (`y→z ⟺ τy→τz` for nonprojective `y,z`) transports
the 2-cycle along the ladder `(τ^k y ⇄ τ^k z)`. If the ladder reaches a
rung with a projective member, Lemma C makes some `τ^k`-image τ-fixed, and
`τ` is injective on its domain, so the original member is τ-fixed —
contradiction. Same dually upward. Hence the ladder is periodic: all
`y_n := τ^n y`, `z_n := τ^n z` are defined (no member ever projective or
injective). For each `n` the mesh at `y_n` contains `z_n` (2-cycle) and
`z_{n+1} = τ z_n` (mesh the arrow `y_n → z_n` at `z_n`), and these are
distinct (`z` not τ-fixed) and distinct from `y_n` (no loops; `τz = y`
would force a loop). By additivity of lengths over the almost-split
sequence at `y_n` (trivial valuation):

```text
len y_n + len y_{n+1} = Σ_{u ∈ N⁻(y_n)} len u ≥ len z_n + len z_{n+1},
```

and symmetrically with `y` and `z` exchanged. Adding forces equality, so
`N⁻(y_n) = {z_n, z_{n+1}}` and `N⁻(z_n) = {y_n, y_{n+1}}` EXACTLY. The
finite family `{y_n, z_n}` is then closed under in-neighbours, and under
out-neighbours (`N⁺(y_n) = N⁻(τ⁻¹y_n)`), so it is a union of connected
components of the AR quiver containing no projective vertex. Every
component of the AR quiver of a (block of a) representation-finite algebra
is the whole connected quiver and contains projectives — contradiction. ∎

## 2. The trace-expansion lemma and (N1)

**Lemma E (unit-trick trace expansion).** Let `D = {P, y, z}` be a
type-(c) triple with `τz = P` (hence `P` noninjective, the almost-split
sequence `0 → P →^ℓ E(z) → z → 0` is ALSO the left almost-split sequence
out of `P`, the chord is automatically absent, and `y | E(z)` with
`ℓ_y : P → y` the `y`-component of `ℓ`). Assume there is NO backarrow
`z → y`. Then with `T := im ℓ_y + t_C(y)` and `q : y ↠ y/T`:

```text
every f ∈ Hom(P, y) satisfies q ∘ f = 0, i.e. tr_P(y) ⊆ T.
```

Proof. `f` is radical (`P ≇ y`), hence factors through the left
almost-split `ℓ`: `f = m∘ℓ`. The summands of `E(z)` other than `y` all
survive (the chord is absent; no loops; `y`-multiplicity 1 by trivial
valuation), so their contributions die under `q`, leaving
`qf = q m_y ℓ_y` with `m_y ∈ End(y)`. Writing `m_y = α·id + φ`,
`φ ∈ rad End(y)`: the scalar part dies (`qℓ_y = 0`). Factor `φ` through
the sink map of `y`: `E(y) = P ⊕ F` with `F ⊆ C` — here the no-backarrow
hypothesis enters: `z ∉ N⁻(y)` — so `qφℓ_y = q e_P ρ` with
`e_P : P → y` the sink-component and `ρ := n_P ℓ_y ∈ rad End(P)`.
Applying the same two steps to `e_P` itself gives `q e_P = q e_P ρ'` with
`ρ' ∈ rad End(P)`; since `End(P)` is local, `1 − ρ'` is invertible, so
`q e_P = 0`, hence `qf = 0`. ∎

**Proposition (N1).** Every chord-free chain `(P; y→z)` with `τz = P` and
no backarrow is BAD (the complement is not closed: `z` is generated).

Proof. No backarrow means no deleted in-neighbour of `y` in the pair
`{y,z}`, so the sink map of `y` survives deleting `{y,z}` and
`y = t_{ind∖{y,z}}(y) = t_C(y) + tr_P(y)`. By Lemma E,
`tr_P(y) ⊆ im ℓ_y + t_C(y)`, so `π_y(τz) + t_C(y) = im ℓ_y + t_C(y) = y`:
the defect condition fails. ∎

## 3. The backarrow case is also bad

**Proposition (backarrow).** Every chain `(P; y→z)` with `τz = P` and a
backarrow `z→y` is BAD.

Proof. `y ⇄ z` is a 2-cycle of nonprojectives. By Lemma D one member is
τ-fixed; `τz = P ≠ z` rules out `z`, so `τy = y`. Then
`N⁻(y) = N⁺(τy) = N⁺(y)`, and `P ∈ N⁻(y)` gives the arrow `y → P`, i.e.
`y | rad P`, so `len y < len P`. An irreducible map `P → y` is mono or
epi, and mono is impossible by length; hence `ℓ_y` is EPI, so
`π_y(τz) = im ℓ_y = y` and the defect condition fails outright. ∎

**Corollary (bad-chain law).** A chord-free chain `(P; y→z)` is bad if and
only if `τz = P` ([SPLIT] Lemma B1 gives necessity of `τz ∈ {P,z}`,
[SPLIT] Lemma B2 kills `τz = z`, and §§2–3 give sufficiency of `τz = P`).
Consequently

```text
B_Q = #{(z, y) : τz projective, y ∈ N⁻(z) nonprojective}
    = Σ_{z : τz ∈ P} in_{P^c}(z) = Σ_{P ∈ P∖I} d(P),
```

using `in_{P^c}(z) = out_{P^c}(τz) = d(τz)` (mesh) in the last step; and
dually `B_S = Σ_{I ∈ I∖P} d(I)`. By the refined level-2 wall identity
(`Σ_{P∈P} d(P) = Σ_{I∈I} d(I)`, [SPLIT] §3 Step 5, minus the common
projective-injective terms), `B_Q = B_S`.

## 4. No closed mutual triples (M′ = 0)

**Proposition (M′).** There is no closed complement-triple `{P,y,z}` of
mutual type (no arrows `P→y`, `P→z`; 2-cycle `y ⇄ z`).

Proof. By Lemma D and the symmetry of the configuration assume `τz = z`.
Three inclusions:

1. `y = t_{ind∖{y}}(y) = t_C(y) + tr_P(y) + tr_z(y)` (corank 1: a single
   nonprojective is always generated by the rest).
2. `tr_P(y) ⊆ t_C(y)`: every radical map out of `P` factors through `P`'s
   left almost-split map (if `P` noninjective; through `P ↠ P/soc P` if
   `P` injective), whose target summands are `N⁺(P)`, and mutuality says
   `y, z ∉ N⁺(P)`, so all targets survive.
3. `tr_z(y) ⊆ im ℓ^z_y + t_C(y)`, where `ℓ^z_y : z → y` is the
   `y`-component of the left almost-split `z ↪ E(z)` (`z` noninjective
   since `τz = z`): the proof of Lemma E applies verbatim — the deleted
   summands of `E(z)` reduce to `{y}` (mutuality: `P ∉ N⁻(z)`), the
   deleted summands of `E(y)` reduce to `{z}` (mutuality: `P ∉ N⁻(y)`),
   and the unit trick closes with `ρ ∈ rad End(z)`.

Combining, `y = im ℓ^z_y + t_C(y) = π_y(τz) + t_C(y)`, so the defect
condition at `z` fails and the triple is not closed. ∎

## 5. Assembly of Theorem 1

Type (a) counts agree (`C(v,3)`). Type (b) difference equals
`−(Λ_Q − Λ_S)` by the binomial expansion
`C(v,2) − C(v−d,2) = d·v − d²/2 − d/2` and the level-2 identity
`Σ d_y = Σ d*` ([SPLIT] §2, as in the archived ledger memo). Type (c):
`Count_c = V + Ch − B + M′`; the undecorated combination `V + Ch − Λ` is
side-symmetric by the translation-quiver theorem ([SPLIT] §3); `B_Q = B_S`
by §3 above; `M′ = 0` by §4. Summing gives Theorem 1; substituting the
counts gives Theorem 2; degrees `0..3` (row 10) and `n−3..n` (row 10 +
Theorem 1) cover everything for `n ≤ 7`, giving the Corollary. ∎

## 6. Remarks toward rank 4 and the level induction

The proof template that closed corank 3: (i) classify deleted
configurations by anchoring; (ii) split the count into an undecorated part
(pure translation-quiver combinatorics — level 2 slides arrows, level 3
slides transitive triangles; the level-k analogue should slide k-vertex
mesh configurations along `s_{i+k} = τ(s_i)` spirals) and a decorated part;
(iii) localize the decoration at the τ-boundary (`τz` hitting the deleted
projective) via the trace criterion, and resolve it with the
left-almost-split unit-trick (Lemma E) plus the 2-cycle structure
(Lemmas C, D). Nothing in (ii)–(iii) is intrinsically 2-edge-specific; the
bottom tower (rank 4) should dualize with sources/socles in place of
sinks/tops.

## Proposed ledger changes

None applied without owner instruction. If the owner records this:

1. Row 29, corank-3 half: upgrade to `proved/agent` — "corank-3
   coefficients agree for every representation-finite algebra over an
   algebraically closed field; closed formula (this note Theorem 2);
   proof = characterization + undecorated translation-quiver theorem
   (sliding triangles) + bad-chain law `bad ⟺ τz = P` + Lemma D + M′ = 0;
   machine-validated on the 16-algebra scope of
   `2026-07-12-1112-claude-corank3-splitting-and-undecorated-theorem.md`".
   Rank 4 remains open (row 29's other half).
2. Row 10 corollary: extend `n ≤ 6` to `n ≤ 7` (this note's Corollary),
   same field scope.
3. New `proved/agent` structural lemmas available to other routes:
   Lemma D (2-cycles have τ-fixed members), Lemma C ([SPLIT]), the
   no-`PP`/no-`II` 2-cycle lemma ([SPLIT]), the unit-trick trace expansion
   (Lemma E), and the sliding-triangle wall identity ([SPLIT] §3 Step 6).
4. Frontier item 8 rescope: "rank-4 identity via the corank-3 template
   (undecorated/decorated split; τ-boundary localization at sources)".
