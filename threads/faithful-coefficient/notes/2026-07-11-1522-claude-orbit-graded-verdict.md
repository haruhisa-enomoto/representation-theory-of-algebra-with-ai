# Orbit-graded faithful identity: bottom-exact, mid-stratum cross-orbit currents; orbit-graded Ringel survives

Date: 2026-07-11
Time: 15:22 JST
Agent: claude
Type: computation

Owner authorized (2026-07-11) the orbit-graded faithful identity program.
Verdict delivered in one experiment:
`experiments/faithful-coefficient/faithful_orbit_graded_qpa.py` +
`data/faithful-coefficient/faithful_orbit_graded.json` +
`results/faithful-coefficient/faithful_orbit_graded.md` (paired). The QPA
oracle and the 16-case library were promoted to
`lib/python/subcat/faithful_oracle.py` (third consumer; unit test
`lib/python/tests/test_faithful_oracle.py`; the frozen certificate copy inside
the hypergraph experiment is untouched).

Setup: for each algebra, BOTH faithful strata `[K_Q, ind]` and `[K_S, ind]`
are enumerated natively on one module list (trace closure / reject closure);
`gamma(C)` = per-tau-orbit element counts of a faithful closed `C`. Asserted
cross-checks: Ringel core sizes; the size-(m+1) stratum coefficient equals the
independently computed kill-free count on both sides. Scope: the 16 row-25
algebras, GF(2).

## Results

1. **Level 0 — orbit-graded Ringel: SURVIVES 16/16.** `gamma(K_Q) = gamma(K_S)`
   on every algebra: the minimal faithful cores have identical tau-orbit
   content, orbit by orbit.
2. **Plain faithful identity per algebra: 16/16.** `F_Q(A;q) = F_S(A;q)` as
   polynomials on every case — including hereditary D5 with 1176 faithful
   closed sets per side (largest faithful-stratum verification to date),
   A5-linear (120 = 5!, matching the known linear count), Auslander of
   `k[x]/x^3` (81/81). New per-algebra evidence for the annihilator/bi-closure
   refinement (op-invariance row 20).
3. **Full orbit grading: FAILS mid-stratum at exactly the five divergent-mesh
   algebras** and survives at the other eleven:
   - D4 (m=4): breaks at ranks 7-9; loop_two_exits (m=4): 7-8; star_tail
     (m=6): 9-11; string_cycle (m=4): 6-8; D5 (m=5): 7-17.
   - Ranks m and m+1 are orbit-graded-invariant ALWAYS (consistent with
     level-0 above and FL1-orbit, row 30); rank m+2 survives at
     D4/loop/star_tail and fails first at string_cycle/D5.
4. **Break anatomy: unit cross-orbit charge migrations.** At each first
   breaking rank the differing content vectors trade exactly one element
   between two orbits, rank totals conserved. Witness D4 rank 7: Q-side
   `{(2,1,2,2),(2,2,1,2),(2,2,2,1)}` vs S-side `(1,2,2,2)x3` — one unit
   leaves the P0-orbit for one arm orbit, three symmetric ways. Same shape at
   loop_two_exits `(4,1,2),(4,2,1)` vs `(3,2,2)x2`, star_tail, string_cycle
   `(2,1,3)` vs `(1,1,4)`, D5.

## Interpretation (answers the "one level vs the entire" question)

The tau-orbit flow GOVERNS the bottom of the faithful stratum (levels 0 and 1
unconditionally; sometimes m+2) and is NOT the uniform law of the entire
identity: from mid-stratum on, the identity holds only through cross-orbit
currents that conserve rank totals. So the level-1 alternation (row 30) is a
boundary phenomenon of the stratum, not the shadow of a full grading; a proof
of the full identity must handle genuine orbit mixing in the middle ranks.
Refinement discipline: the full grading is REFUTED as stated (witnesses
above); do not re-propose it.

## Proved reformulation: OGR (orbit-graded Ringel) in uniform Ext form

**Lemma R1.** For every tau-orbit O (linear or cyclic):
`|K_Q ∩ O| = #{z ∈ O : Ext^1(z, A) = 0}` and
`|K_S ∩ O| = #{z ∈ O : Ext^1(DA, z) = 0}`.
Proof: for z noninjective, `z ∈ K_Q ⟺ Ext^1(τ^- z, A) = 0` (ledger row 24
with `N = τ^- z`); reindexing along the orbit turns the count of K_Q-members
into the count of `Ext^1(−, A)`-vanishing positions, the left endpoint
`Ext^1(P, A) = 0` exactly compensating the right endpoint `I ∈ K_Q`. Dually
`z ∈ K_S ⟺ Ext^1_{A^op}(Tr z, A^op) = 0` (Auslander-Bridger four-term
sequence: that group is `ker(z → z**)`) `⟺ Ext^1(DA, τz) = 0` (exact duality
D plus `DTr = τ`); reindexing dually. Cyclic orbits: τ permutes O, no
endpoint terms. ∎

**Conjecture OGR** (verified 16/16, all orbits): for every tau-orbit O,
`#{z ∈ O : Ext^1(z, A) = 0} = #{z ∈ O : Ext^1(DA, z) = 0}`.
Equivalently `|X_Q ∩ O| = |X_S ∩ O|`: the supports of the two boundary
functors `\overline{Hom}(A, −)` and `\overline{Hom}(−, τDA)` are equinumerous
on every orbit. Ringel's theorem is the sum over orbits; the pointwise version
is the REFUTED row-4 tau-bijection (lollipop: `τS2 = E ∉ K_Q`, `S2 ∈ K_S`,
orbit totals 3 = 3) — so OGR is aggregate-per-orbit, the clean homological toy
case of the whole index problem (no cover decorations, pure Ext-vanishing).

Proof route (next): for standard rep-finite algebras, `\overline{mod} A` is
the mesh category of the costable AR quiver; the two supports become hammock
supports (maps out of projective classes / into τ-shifted injective classes),
and OGR becomes finite translation-quiver combinatorics per orbit — hammock
endpoint theory (Brenner; Ringel-Vossieck) is the natural input. Literature
to pull: hammocks; standardness (Bautista-Gabriel-Roiter-Salmerón,
Riedtmann); char-2 caveats for GF(2) computations vs standardness.

## Proposed ledger changes

- New row (open; verified-computationally): **OGR — orbit-graded Ringel**,
  uniform Ext form as above, scope: every tau-orbit of the 16 row-25 algebras,
  GF(2); Lemma R1 (proved/agent) as the reformulation; flag as the new
  tractable theorem target of the orbit program (owner "go" 2026-07-11).
- New row (refuted): the FULL orbit-graded faithful identity — breaks
  mid-stratum at D4/loop_two_exits/star_tail/string_cycle/D5 with unit
  cross-orbit migration anatomy; ranks m, m+1 always orbit-graded (m+2
  sometimes). Do not re-propose the full grading.
- New row (verified-computationally): per-algebra faithful identity
  `F_Q = F_S` on all 16 algebras (D5: 1176/1176; A5: 120; Auslander: 81) —
  strengthens the op-invariance row 20 evidence; cross-link.
- Update row 26 evidence: oracle library promoted to
  `lib/python/subcat/faithful_oracle.py` with unit test (housekeeping).
- Frontier: replace "orbit-graded faithful identity (test)" by "prove OGR via
  the hammock/mesh route (standard algebras first)"; keep T1-T3 (row 30)
  as background.
