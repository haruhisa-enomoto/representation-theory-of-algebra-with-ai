# The faithful relative defect hypergraph: construction, refutation battery, and the coverability marginal

Date: 2026-07-11
Time: 14:12 JST
Agent: claude
Type: computation

## Summary

The faithful relative AR-defect hypergraph proposed in
`archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2119-faithful-first-layer.md`
("Revised proof target") existed only as a proposal; this session built it. New
experiment `experiments/faithful-coefficient/faithful_defect_hypergraph_qpa.py`
computes, on all nine FL1 battery algebras AND their opposites (GF(2)):

- both faithful cores on the SAME algebra (Q-side by the canonical trace test,
  S-side directly by joint-kernel rejects — first time the S-side is computed
  natively rather than as Q(A^op));
- all defects `D(y) = y/Tr_I(y)` and `r_P(y)` with graded dimensions;
- the full kill digraphs (`x -> y` iff `y ∈ Gen(I ⊕ x)`, dually), minimal
  covering families (the hypergraph), closure cone sizes;
- transport data: tau, tau^-, and SigmaTau `= CoKernel(InjectiveEnvelope(DTr))`
  (Ringel's `Dη = Στ`).

Certificates: `data/faithful-coefficient/faithful_defect_hypergraph.json` +
`results/faithful-coefficient/faithful_defect_hypergraph.md` (paired). Built-in
assertions: trace-core == closure-core, kill-free == closure-singleton, and all
S(A)-vs-Q(A^op) aggregate duality checks pass on every case; f^1 values
reproduce `data/faithful_second_coefficient_qpa.json` exactly.

Headline mathematical outcomes:

1. **FL1 re-verified 9/9** with full hypergraph structure.
2. **Every refined aggregate of the hypergraph is refuted as an op-invariant**
   (victim count, kill-edge count, defect-dim multiset, defect-top-dim
   multiset, cone multiset, min-cover profiles and totals) — with named
   witnesses. FL1's invariant content is exactly the killer count.
3. **New surviving aggregate**: the number of *coverable* outsiders (defect
   covered by the full family of other outsiders) matches 9/9 — and this is
   NOT a new mystery: I prove it reduces to the corank-1 coefficient theorem
   (op-invariance ledger row 10) via a new short lemma (irreplaceable
   injectives = projective-injectives). The killer/coverable 2x2 cell counts
   provably flip (D4), yet both marginals are invariant.
4. **Pointwise transports refuted**: naive Στ maps S-outsiders into the Q-core
   (lollipop); τ^- transports Q-killers to S-killers exactly on 5/9 cases
   (including all divergent mesh cases!) and the refined
   "nonprojective killers via τ^-, projective killers ↔ injective killers"
   law survives 8/9 but fails at Auslander_kx3 ({17,18} vs {8,21}).

## Conventions

As the thread ledger: right modules over GF(2); `K_Q = ind Fac(inj)`,
`X_Q = ind ∖ K_Q`; quotient closure = quotients of direct sums (trace test;
never single-module tests). "x kills y" (Q-side): `Tr_I(y) + Tr_x(y) = y`,
i.e. `y ∈ Gen(I ⊕ x)`; addable = kills nothing = outer fringe of `K_Q`;
`f_Q^1 = #addable`. "y coverable": some family `F ⊆ X_Q ∖ {y}` has
`Tr_I(y) + Σ_F Tr_x(y) = y`; equivalently (see L5) `ind ∖ {y}` is NOT
quotient-closed. Dually on the S-side via rejects.

## Proved lemmas (proofs included, short)

**L1 (defect = Auslander-algebra corner).** For `y ∈ X_Q` the corner
`p B_Q e_y` of the boundary algebra `B_Q = Γ/ΓiΓ` is canonically `D(y) =
y/Tr_I(y)`: `Hom(A, y) = y`, and the maps `A → y` factoring through `add I`
have image exactly `Tr_I(y)`. Dually `e_y B_S i ≅ D(r_P(y))` (linear dual).
So the kill relation is two-sided-ideal generation in `B_Q`:
`x kills y ⟺ pB_Qe_y = pB_Q e_x B_Q e_y`, matching the one-vertex
nonseparation formulation of the opening memo.

**L2 (top form; Nakayama).** `Tr_I(y) + Σ_F Tr_x(y) = y` iff the images of
these traces in `top(y)` jointly span `top(y)`. Hence the hypergraph is a
cover structure on the semisimple `V(y) = top(y)/t_I(y)`, `t_I` = top-image
of `Tr_I(y)`. (Nakayama; note `Tr_I(y) ⊆ rad y` is FALSE in general — only
`Tr_I(y) + rad y ≠ y` holds for outsiders.) Verified against closure
iteration on all cases.

**L3 (defect = AR defect).** `D(y) = \overline{Hom}(A, y) ≅ D Ext^1(τ^- y, A)`
by the Auslander-Reiten formula `D\overline{Hom}(X, τU) ≅ Ext^1(U, X)` with
`X = A`, `τU = y`. This identifies the defect space with the raw AR-defect of
ledger row 11 (whose POINTWISE use stays refuted) and gives
`X_Q = τ{u nonprojective : Ext^1(u, A) ≠ 0}`. Numerically consistent with the
old `ar_predecessor_ext1_to_regular_dimension` data (lollipop `1,1,1` vs
opposite `1,2,2`).

**L4 (projective outsiders are never victims).** If `P` projective and
`Tr_I(P) + Σ_F Tr_x(P) = P` then the corresponding epi from a sum of
injectives and outsiders splits, making `P` a summand of that sum — so `P`
is injective or some `x ∈ F` — contradiction. Dually injective S-outsiders
are never S-victims. (Also: projectives in `K_Q` are exactly the
projective-injectives, since an epi `I^k ↠ P` splits.)

**L5 (coverability = corank-1 geometry).** `y` coverable ⟺ `y ∈ Fac(ind∖y)`
⟺ `ind∖{y}` is NOT closed in `L_Q`. Hence
`coatoms(L_Q) = {ind∖y : y uncoverable outsider} ⊔ {ind∖I : I injective, I ∉ Fac(ind∖I)}`.

**L6 (irreplaceable injectives = projective-injectives).** For `I` injective
NONprojective, the minimal right almost split map `E(I) → I` is the AR-sequence
epi and `E(I) ∈ add(ind∖I)`; every map `z → I` (`z ≇ I`) factors through it, so
`I ∈ Fac(ind∖I)`. For `I` projective-injective the minimal right almost split
map is `rad I ↪ I`, not epi, so `Tr_{ind∖I}(I) ⊆ rad I` and `I ∉ Fac(ind∖I)`.
Hence `#{I injective : ind∖I closed} = #(projective-injectives)`, and dually
`#{P projective : ind∖P closed in L_S} = #(projective-injectives)` — the SAME
number.

**Theorem (coverability marginal).** For every rep-finite `A`:
`#uncoverable Q-outsiders = #coatoms(L_Q) − #(proj-inj)` and
`#uncoverable S-outsiders = #coatoms(L_S) − #(proj-inj)`.
Consequently, GIVEN the corank-1 coefficient theorem
(`#coatoms(L_Q) = #coatoms(L_S)`, op-invariance ledger row 10, proved/agent,
audit queue Q2), the coverable-outsider count is op-invariant. This exactly
explains the observed 9/9 match and makes the battery a consistency check of
row 10.

## Computational results (all certified in the paired JSON)

Battery table (Q/S on the same algebra):

| case | n | m | #X | f1 | edges | victims | coverable |
|---|---|---|---|---|---|---|---|
| A3_zigzag | 6 | 3 | 3 | 3/3 | 0/0 | 0/0 | 0/0 |
| D4_hereditary | 12 | 4 | 8 | 7/7 | 4/3 | 4/3 | 4/4 |
| comm_square | 11 | 5 | 6 | 3/3 | 4/4 | 2/2 | 3/3 |
| lollipop_r3 | 7 | 4 | 3 | 2/2 | 1/1 | 1/1 | 1/1 |
| loop_two_exits | 11 | 4 | 7 | 6/6 | 4/3 | 4/3 | 4/4 |
| star_tail | 14 | 6 | 8 | 7/7 | 4/3 | 4/3 | 4/4 |
| bowtie | 11 | 7 | 4 | 1/1 | 5/5 | 3/3 | 3/3 |
| string_cycle_beta_delta | 11 | 4 | 7 | 3/3 | 5/6 | 3/3 | 4/4 |
| Auslander_kx3 | 21 | 7 | 14 | 2/2 | 40/40 | 12/12 | 12/12 |

Refuted aggregate invariants (Q-vs-S on one algebra), with witnesses:

- victim count: D4 (4 vs 3), loop_two_exits, star_tail;
- kill-edge count: D4, loop_two_exits, star_tail, string_cycle (5 vs 6);
- defect-dim multiset: lollipop ({1,1,1} vs {1,2,2}), A3_zigzag, others;
- defect-TOP-dim multiset: D4 ({1^7,2} vs {1^4,2,2,2,3}), loop, star_tail;
- cone-size multiset: D4 ({1^7,5} vs {1^7,4}; consistent with the known
  relative-geometry refutation), loop, star_tail, string_cycle;
- min-cover size profile: D4, loop, star_tail, string_cycle; min-cover TOTAL:
  string_cycle;
- killer/coverable 2x2 cell counts: D4 Q=(0,1,4,3) vs S=(1,0,3,4) — both
  marginals match, the cells do not.

Structural reading: the Q-side "universal donor" in the divergent cases is a
big projective (P0 for D4/star/loop) killing every outsider with S0-isotypic
defect top, including the big middle; on the S-side the donor IS the big
middle (τ^- P0 there), which cannot kill itself — hence 4 vs 3 edges with
equal killer counts. L4 is the general form of this boundary asymmetry.

Transport refutations:

- **Στ (Ringel's Dη) on outsiders**: on the lollipop, Στ maps ALL of X_S into
  the Q-CORE (e.g. Στ[1,3] = [core noninj] ⊕ [injective]); the Ringel core
  bijection itself verifies exactly on every case
  (`ringel_stau_bijection_on_cores: true` — apparatus validation).
- **τ^- killer transport**: exact on D4, loop_two_exits, star_tail,
  string_cycle, A3(vacuous); fails on lollipop (τ^-(P1) = S2 lands in the
  S-core; the true S-killer is I2), comm_square, bowtie, Auslander_kx3.
- **Refined law** (nonprojective Q-killers ↦ τ^- ↦ S-killers; projective
  Q-killers ↔ injective S-killers): survives 8/9 (comm_square: {P2,P3}↔{I2,I3}
  and τ^-(10)=11 ✓; bowtie: P3↔I3, τ^-{10,11}={8,9} ✓) but FAILS at
  Auslander_kx3: τ^-(nonproj Q-killers) produces {8,21} where the S-killers
  have {17,18}. Pointwise laws remain dead, consistent with the thread
  checklist.

## Corrected working picture for FL1

FL1's content is precisely: **the killer marginal of the defect hypergraph is
op-invariant**, while the hypergraph itself, its victim marginal refinements,
and its pointwise transports are all non-invariant. The coverability marginal
is invariant but for a REDUCIBLE reason (corank-1 theorem + L6). The proof
target should therefore be an aggregate/index argument for the killer count —
plausibly an AR-mesh-local computation in the style of the corank-1 theorem
(every kill certificate factors through the mesh `E(y) → y`, so the kill
relation is a decorated flow in the AR quiver; the killer count should be a
mesh-local index stable under the τ/proj-inj boundary corrections that
provably flip the finer statistics). The Ext-form of the two sides
(via L3): Q-killers live on `U = {u nonproj : Ext^1(u,A) ≠ 0}` with kill =
joint-injectivity of pullbacks along stable maps; S-side dually with
`Ext^1(DA, −)`; a same-algebra index equating the two counts is the missing
theorem.

FL1 also HOLDS unconditionally on every quotient-closed class where OP is
proved (Nakayama, rad-square-zero, in-degree-one no-cycle strings), by the
localization theorem: OP for all quotients gives the full faithful identity
there. The open content of FL1 is general rep-finite `A`.

## Proposed ledger changes

- Row 5 (FL1) evidence: add this note and the paired
  `data/faithful-coefficient/faithful_defect_hypergraph.json` /
  `results/faithful-coefficient/faithful_defect_hypergraph.md` as the current
  certificate of the 9/9 battery WITH hypergraph structure; scope: exactly the
  nine battery algebras + opposites, GF(2).
- New row (proved/agent): L1-L6 + coverability-marginal theorem: uncoverable
  outsiders = coatoms minus projective-injectives (L5, L6); coverable-count
  op-invariance CONDITIONAL on op-invariance row 10 (corank-1), cross-link.
  Repo script exists (unlike rows 15-22 scratchpad caveat).
- New row (refuted, verified-computationally): the seven listed hypergraph
  aggregates and the 2x2 cell counts are NOT op-invariant; witnesses D4,
  lollipop, string_cycle, loop_two_exits, star_tail as tabled.
- New row (refuted): pointwise τ^- killer transport and its proj/inj-refined
  version (Auslander_kx3 witness); Στ outsider transport (lollipop witness).
  These join the dead-end list: any FL1 proof must be aggregate.
- Frontier 2 update: replace "build the defect hypergraph" (done) by "prove
  the killer-marginal index theorem"; note the corank-1-style AR-mesh route
  and the Ext^1(−,A)/Ext^1(DA,−) same-algebra formulation as the two live
  shapes.
- Dead ends: add "hereditary-descent-style pointwise transport of the level-1
  kill structure (τ^-, Στ)" with witnesses.
