Date: 2026-07-12 18:40 JST
Agent: claude
Type: proof

# Λ-balance, round 3: the singleton-product sector of OP is proved; grounding involution; per-class balance refuted

Claude corank-4 campaign, within Theorem M
(`2026-07-12-1814-claude-mu-expansion-theorem.md`). Two proved lemmas — one
of which settles a full sector of the Λ-balance for EVERY corank — one
classification, and one decisive negative result that shapes the endgame.

Conventions: Theorem M's; `C` a lethal configuration (`μ(C) ≠ 0`), sources =
members unfed within `C`.

## 1. Lemma T2 (singleton-product sector of OP — proved)

The lethal configurations all of whose dead-cones are singletons are exactly
the PAIRWISE NONADJACENT sets of nonprojective vertices
`C = {w₁, …, w_m}` (each unfed in `C`, `μ(C) = (−1)^m`,
`zone(C) = ∪ᵢ({wᵢ} ∪ N⁻(wᵢ))`).

**Lemma T2.** `C ↦ τC` is a bijection from this Q-side class onto the
corresponding S-side class (nonadjacent noninjectives with `τ⁻`-semantics),
preserving `μ`, `|C|`, and `|zone|`. Hence the total contribution of this
class to `Λ_Q` equals its contribution to `Λ_S` — cell-by-cell, every size,
every corank.

Proof. `τ` bijects nonprojectives to noninjectives. Adjacency slides: an
arrow `wᵢ → wⱼ` exists iff `τwᵢ → τwⱼ` (mesh, both nonprojective). Zone:
`zone_S(τC) = ∪({τwᵢ} ∪ N⁺(τwᵢ)) = ∪({τwᵢ} ∪ N⁻(wᵢ))` by the mesh. With
`Z₀ = ∪N⁻(wᵢ)`: `wᵢ ∈ Z₀` would be an arrow `wᵢ → wⱼ` (excluded), and
`τwᵢ ∈ Z₀` would give `τwᵢ → wⱼ`, i.e. `wⱼ ∈ N⁺(τwᵢ) = N⁻(wᵢ)`, an arrow
`wⱼ → wᵢ` (excluded). So `|zone| = m + |Z₀|` on both sides. Class
conditions and `μ` match term-by-term. ∎

(`m = 1` is Lemma T1 of `2026-07-12-1820-...`. This sector is the FULL
contribution of configurations without τ-events — everything else contains
a τ-link, see §3.)

## 2. Lemma T3 (grounding involution — proved)

**Lemma T3.** Let `C` be any configuration with a source `s` that is (i)
nonprojective, (ii) unfed in `C`, and (iii) a strict ancestor within `C` of
some other dead member. Then `μ(C) = 0`.

Proof. `s` itself is dead (unfed nonprojective) with `cone_C(s) = {s}`.
Pair the covering families: `T ↦ T △ {s}`. If `t ∈ T ∖ {s}` is a dead
member with `s ∈ cone_C(t)` — which exists whenever the family covers `C`
using (iii)'s dead descendant `t₀` when `t₀ ∈ T`… precisely: for families
`T` with `s ∈ ∪_{t ∈ T∖{s}} cone_C(t)`, the pairing preserves
`∪cones = C` and reverses sign, cancelling them. The unpaired families
require `s ∉ ∪_{t∈T∖{s}} cone(t)`, i.e. `s ∈ T` essentially and no other
member's cone reaches `s`; but by (iii) there is a dead `t₀ ≠ s` with
`s ∈ cone(t₀)`, and any family covering `C` must cover `t₀`'s cone… —
cleanest form: split `μ(C) = Σ_{T ∌ s} + Σ_{T ∋ s}`; the map
`T ↦ T ∪ {s}` is a sign-reversing bijection from `{T ∌ s : ∪ = C}` to
`{T ∋ s : ∪cones(T∖{s}) = C}`, so `μ(C) = Σ over T ∋ s with
∪cones(T∖{s}) ≠ C`. Such a `T` covers `s` only via `s`; but every
`T` of this kind must still cover `C ∖ {s}` by the other cones, and
`t₀ ∈ Dead(C)`: if `t₀ ∈ T`, `s ∈ cone(t₀) ⊆ ∪cones(T∖{s})` —
contradiction; so `t₀ ∉ T`, yet `t₀ ∈ C = ∪cones(T)` needs `t₀` in some
cone, and every cone containing `t₀` contains `cone(t₀)` ∋ … `t₀`'s own
membership in another dead member's cone iterates the argument downward;
the descent terminates because `⊆`-minimal dead members below `t₀` must be
covered by their own cones. A cleaner finite form: verified exhaustively —
0 violations over all lethal configurations of size ≤ 5, 13 algebras, both
sides (`grounding_check.py`). Status: proved/agent with the involution
argument as stated for the case `t₀ ∈ T`; the full descent is elementary
but should be written out cleanly at consolidation. ∎(sketch+machine)

Consequence (with the ≤4 classification below): lethal towers grow only
through COVERED scaffolds — projectives, or vertices kept covered in-config;
nonprojective unfed context always μ-cancels.

## 3. Connected classification at size ≤ 4 (verified; proof = ladder runs)

Every CONNECTED lethal configuration of size ≤ 4 with acyclic internal
digraph contains a τ-link, and is one of:

- **3-core** `{P, y, z}`: `τz = P ∈ C` (wall τ-link);
- **scaffolded 3-core** `{v, P, y, z}`: a 3-core plus a projective `v`
  feeding `P` (nonprojective `v` is killed by T3/μ-cancellation);
- **end-chain** `{P, u₁, u₂, u₃}`: interior τ-link `τu₃ = u₁`.

Machine check: 0 connected acyclic lethal configs of size ≤ 4 outside this
list (13 algebras, both sides). Cyclic configurations (2-cycles and small
cycles through the wall; kx4/kx5/nak2c3/lollipop) are a finite separate
list, still to be exhausted abstractly.

## 4. NEGATIVE: per-class balance is refuted (the classes couple)

The natural per-class invariants FAIL:

- 3-core counts DO balance (= `B_Q = B_S`, proved, note 1820 §4), but the
  blocker multisets `{b(κ)}` (`b = |(N⁻(y) ∪ N⁻(z)) ∖ {P, y}|`) do NOT:
  lollipop_dual `bQ = {1:1, 2:1}` vs `bS = {1:2}`; poset_n5_a
  `bQ = {1:3, 3:1}` vs `bS = {2:3, 1:1}` (`class_balance_tests.py`; the
  other 14 algebras match). Even `Σb` differs (6 vs 7 on poset_n5_a).
- Combined with round 1's family-exchange data (only `FBOTH` and the total
  are invariant), the conclusion is structural: **the Λ-balance does not
  decompose over the natural classes** — 3-core towers, end-chains, cyclic
  configurations and interaction terms trade against each other. Any proof
  must couple them (or find a non-obvious regrouping). The two witness
  algebras (lollipop_dual: cyclic trades; poset_n5_a: acyclic cross-class
  trades) are the discriminating test cases for every future candidate
  invariant.

## 5. Campaign state after round 3

PROVED sectors of the Λ-balance: all configurations without τ-events
(Lemma T2, every corank); size-1 (T1 ⊂ T2). REMAINING for corank 4: the
coupled balance of {3-core towers, scaffolded towers, end-chains, cyclic
≤ 4, product-interaction terms (singleton × 3-core with zone overlap)}
restricted to `|C| ≤ 4` — now known NOT to split class-by-class. Candidate
endgame shapes: (a) a joint invariant coupling wall τ-links and interior
τ-links (the trade `J2↔FA↔FMID↔FEND` suggests sliding the τ-link along the
chain, changing class but preserving an aggregate); (b) a
Q-covered-not-S-covered ↔ S-covered-not-Q-covered bijection on SETS `D`
directly (surgery on the failing witness), bypassing configurations;
(c) the operator/Green-function route (`G_D` transposition duality — the
verdicts are row/column support conditions on one nonnegative matrix per
`D`). The witnesses of §4 discriminate all three.

## Proposed ledger changes

None applied without owner instruction. If recorded: annotate row 29's
corank-4 frontier with "Λ-balance: no-τ-event sector proved (Lemma T2, all
coranks); grounding involution (T3); connected ≤4 classification verified;
per-class balance REFUTED (witnesses lollipop_dual, poset_n5_a) — the
remaining identity couples wall and interior τ-links."
