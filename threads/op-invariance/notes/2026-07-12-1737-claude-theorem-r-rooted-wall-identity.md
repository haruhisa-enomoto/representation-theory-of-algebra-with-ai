Date: 2026-07-12 17:37 JST
Agent: claude
Type: proof

# Theorem R: the rooted wall-profile identity, proved for every k and every finite translation quiver

Claude corank-4 campaign (`2026-07-12-1717-claude-corank4-campaign-mandate.md`),
route 3, resolved uniformly. This proves — by a mechanism different from the
rotation proposed there — the "rooted wall-profile conjecture" that the codex
inspection note (`2026-07-12-1654-codex-corank4-first-inspection.md` §3) posed
at all sizes, and it reduces graded OP to a kill-count identity (§5).

Throughout, Γ is a finite translation quiver: no loops, finitely many
vertices `V` (`n = |V|`), walls `P` (projective, `τ` undefined) and `I`
(injective, `τ⁻` undefined), `τ: V∖P → V∖I` bijective, mesh axiom
`N⁻(w) = N⁺(τw)` (as sets) for `w ∉ P`. Multiple arrows are irrelevant here
(only adjacency enters). No AR-realizability is assumed.

## 0. Statement

For `D ⊆ V`, call `D` **rooted** if every `w ∈ D` is reachable from `D ∩ P`
by a directed path inside `D` (equivalently: fed + founded — `D` has no
nonempty "top part" `S ⊆ D∖P` receiving no arrow from `D∖S`). Call `D`
**corooted** if every `w ∈ D` reaches `D ∩ I` inside `D`.

> **THEOREM R.** For every finite translation quiver and every `k ≥ 0`:
> `#{D ⊆ V : |D| = k, D rooted} = #{D ⊆ V : |D| = k, D corooted}`.

(`k = 1` is `|P| = |I|`; `k = 2` refines the level-2 wall identity.)

## 1. Atoms and the free inclusion–exclusion

Fix `D`. A **top part** of `D` is `S ⊆ D` with `S ∩ P = ∅` and no arrow from
`D∖S` into `S`. Top parts are closed under union and intersection; `D` is
rooted iff its only top part is `∅` (the set of `P`-unreachable vertices is
the unique maximal top part).

**Lemma 1 (atoms).** The minimal nonempty top parts of `D` ("atoms") are
exactly the subsets `S ⊆ D∖P` such that (i) the induced digraph on `S` is
strongly connected and (ii) no arrow enters `S` from `D∖S`. Distinct atoms
are disjoint, and `D` is rooted iff `D` has no atom.

Proof. If `S` is a top part and `∅ ≠ S₀ ⊊ S` receives no arrow from `S∖S₀`,
then `S₀` is a smaller top part (it receives nothing from `D∖S ⊆ D∖S₀`
either); so a minimal top part has "every nonempty proper subset receives an
arrow from its complement inside `S`", which is strong connectivity (and
conversely, a strongly connected unfed `S` contains no smaller top part,
since a proper subset receives an internal arrow). Two atoms intersect in a
top part contained in both, which by minimality is empty or both. A nonempty
maximal top part contains a minimal one; hence rooted ⟺ no atoms. ∎

Because atoms are pairwise disjoint and every subfamily of atoms consists of
atoms, `[D rooted] = (1−1)^{#atoms(D)} = Σ_{F ⊆ atoms(D)} (−1)^{|F|}`.
Summing over all `k`-subsets `D` and exchanging the sums, a family
`F = {S₁, …, S_m}` occurs in exactly those `D = S₁ ⊔ … ⊔ S_m ⊔ T` for which
every `Sᵢ` is unfed from the rest of `D`; writing `W = S₁ ∪ … ∪ S_m`, this
says: no arrows between distinct `Sᵢ` (in either direction), and
`T ∩ N⁻(W) = ∅`. The residual `T` is otherwise FREE. Call `W ⊆ V∖P`
**shaped** if the induced digraph on `W` is a disjoint union of its strongly
connected components with no arrows between distinct components, and write
`c(W)` for the number of components. Then

```text
R_k := #{rooted k-sets}
     = Σ_{W ⊆ V∖P shaped} (−1)^{c(W)} · C(n − |W ∪ N⁻(W)|, k − |W|).   (IE)
```

(The `W = ∅` term is `C(n,k)`; `C(a,b) = 0` for `a < b`.)

## 2. The τ-slide

**Lemma 2 (τ is a digraph isomorphism off the walls).** For `u, v ∉ P`:
there is an arrow `τu → τv` iff there is an arrow `u → v`.

Proof. `τu → τv ⟺ τv ∈ N⁺(τu) = N⁻(u) ⟺ τv → u` (mesh at `u`), and
`τv → u ⟺ u ∈ N⁺(τv) = N⁻(v) ⟺ u → v` (mesh at `v`). ∎

**Lemma 3 (zone invariance).** For `W ⊆ V∖P`: `N⁺(τW) = N⁻(W)` (mesh at
each `w ∈ W`), and if `W` is shaped then `|W ∪ N⁻(W)| = |τW ∪ N⁻(W)|`.

Proof. Set `Z = N⁻(W)`. Then `|W ∪ Z| − |τW ∪ Z| = |τW ∩ Z| − |W ∩ Z|`
(as `|W| = |τW|`). Now `W ∩ Z = {w ∈ W : w has an arrow into W}` = tails of
the induced digraph on `W`; and `τu ∈ Z ⟺ ∃w ∈ W: τu → w ⟺ w → u`
(mesh at `u`), so `τW ∩ Z = τ(heads of the induced digraph on W)`. In a
shaped `W`, arrows exist only inside strongly connected components, and in a
strongly connected component with ≥ 2 vertices every vertex is both a head
and a tail, while a singleton component (no loops) is neither; hence
heads = tails = the union of the non-singleton components, and the two
intersections have equal size. ∎

**Proof of Theorem R.** The mirror of (IE) is
`R*_k = Σ_{W′ ⊆ V∖I shaped in Γ*} (−1)^{c(W′)} C(n − |W′ ∪ N⁺(W′)|, k − |W′|)`
(reversal swaps arrows, `P ↔ I`, `τ ↔ τ⁻`; "shaped in `Γ*`" = same condition
on the reversed induced digraph = the same condition, since reversing a
disjoint-scc digraph preserves the shape and the components). The map
`W ↦ τW` is a bijection from shaped subsets of `V∖P` to shaped subsets of
`V∖I` (τ is injective with image `V∖I`; shape and `c` are preserved by
Lemma 2). By Lemma 3 the corresponding binomials agree term by term:
`C(n − |W ∪ N⁻(W)|, k−|W|) = C(n − |τW ∪ N⁺(τW)|, k−|τW|)`. Hence
`R_k = R*_k`. ∎

## 3. Machine verification (supporting, not load-bearing)

- Formula (IE) vs direct rooted counts: all 16 battery algebras
  (mesh data of `data/op-invariance/ladder_law_full_verification_v1.json`),
  `k ≤ 6`, both sides: exact agreement, including the two `n = 18, 19`
  posets. Lemma 2 asserted and checked on all 16 quivers.
- Symmetry `R_k = R*_k` directly: 16 algebras `k ≤ 7`; 372 synthetic knitted
  translation quivers (`n ≤ 14`, `k ≤ 5`, generator
  `.research-scratch/op-invariance/fable-20260712-opweak/random_tq_kcheck.py`);
  0 mismatches. Session scratch:
  `.research-scratch/op-invariance/claude-9041fb26-c4/`
  (`theorem_r_check.py`, `decomposition_symmetry.py`,
  `synthetic_tq_decomposition.py`).

## 4. Position in the tower

With Theorem L (`2026-07-12-1725-claude-ladder-reading-answers.md`), the
corank-`k` coefficient of `R_Q` is `N_k = R_k − K_k`, where `K_k` counts
ROOTED-BUT-LADDER-KILLED `k`-sets (a member's factor-ladder dies by the
`−τ̄⁺` subtraction before reaching a deleted projective). Machine data
(`decomposition_symmetry.py`): `K_k(Γ) = K_k(Γ*)` separately on all 16
algebras for `k ≤ 7` AND on the 372 synthetic quivers (`k ≤ 5`) — the kill
identity also looks like a pure translation-quiver theorem.

Battery structure of kills at `k = 4`: kills occur ONLY in the strata
`|D ∩ P| ∈ {1, 2}`; for `|D ∩ P| ≥ 3` coverage = fed (a projective feeder
covers at ladder step 1, before any subtraction), giving the closed strata
formulas `C(v,4)` and `Σ_w [C(v,3) − C(v−d_w,3)]` (verified exactly on the
battery, `stratum_tables.py`).

## 5. Consequences

1. **Corank-4 campaign target reduces to the kill identity at `k = 4`:**
   `[q^{n−4}]R_Q = [q^{n−4}]R_S ⟺ K₄(Γ_A) = K₄(Γ_A*)`.
2. **Graded OP itself** (all coefficients, hence `R_Q = R_S`) is equivalent,
   over any rep-finite `A`, to: `K_k(Γ_A) = K_k(Γ_A*)` for every `k` —
   the kill counts are now THE whole conjecture. This supersedes the local
   target if proved; per the mandate it is the declared ambition.
3. Codex's route-2 backbone (rooted wall-profile conjecture, all sizes) is
   settled affirmatively; their exploratory diagnostics are explained.

## 6. A warning discovered en route (for any L4-style route)

Exhausting abstract mesh-consistent decorated patterns
(`pattern_typology.py`; constraints: no loops, CBHR no-transitive-triangle,
Lemma D on 2-cycles, τ-injectivity, mesh restriction `in_D(w) = out_D(τw)`)
shows that ALREADY AT SIZE 3 there are patterns where conjecture L4
(fed+founded+chain-τ-kill, note `2026-07-12-1712-...`) disagrees with the
proved ladder verdict: e.g. `E = {0→1, 0→2, 1→0, 2→0}`, `Π = {1}`,
`τ0 = 0`, `τ2 = 1` — L4 says deletable, the ladder kills `2` via the
mesh subtraction at the multi-fed τ-fixed vertex `0`. This pattern passes
the naive length-feasibility LP (a.s. subadditivity on internal parts), so
L4's empirical correctness on real AR quivers depends on finer
non-realizability facts. Any proof of corank-4 THROUGH L4 must close this
gap; the present campaign's route avoids L4 entirely (Theorem L is the
characterization; only `K₄` symmetry remains).

## Proposed ledger changes

None applied without owner instruction. If recorded:

1. New row (proved/agent): "Theorem R — rooted/corooted `k`-subset counts of
   any finite translation quiver agree, for every `k` (this note §§1–2:
   atom inclusion–exclusion + τ-slide). Verified: formula and symmetry exact
   on the 16-algebra battery (`k ≤ 6/7`) and 372 synthetic knitted quivers."
2. Row 33 annotation: Theorem R extends the wall-pairing engine from
   `k`-cliques to arbitrary rooted `k`-subsets, uniformly in `k`.
3. Frontier rewrite for row 29 / corank tower: "graded OP ⟺ kill-count
   identity `K_k(Γ) = K_k(Γ*)` for all `k` (Theorems L + R); corank 4 needs
   only `k = 4`."
