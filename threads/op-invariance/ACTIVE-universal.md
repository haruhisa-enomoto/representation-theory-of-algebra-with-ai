# Active state: op-invariance — universal campaign

Mode: frozen historical checkpoint (superseded as active state by the merged
mechanism-selection mandate of 2026-07-16)
Target: Prove graded OP for every basic finite-dimensional
representation-finite algebra over an algebraically closed field, prove weak
OP at that scope, or produce a certified counterexample.
Last updated: 2026-07-16T22:56:29+09:00 by codex (status only)
Coordinator: none; codex coordinates the merged campaign in `ACTIVE.md`
Ledger baseline: 2026-07-16-064315-claude-new-chain-audit-two-kernel-platform.md

This file preserves the last separately coordinated universal-campaign state.
Its Gate A material is an input to the merged campaign, but the route registry
below is no longer an independent active queue.

## Current mathematical position

Universal OP and weak OP remain open. The general boundary is `n<=9`
(claims 10/29/35); the representation-directed sieve (claim 73) does not
apply outside the directed scope, so the first open general size is `n=10`.
The absorbed six-note chain plus this campaign's audits give the two-kernel
platform (claim 76): OP is the Hamming-weight equality of the right- and
left-reflexive coordinate idempotent ideals of the Auslander algebra,
equivalently of the vanishing loci of the two canonical second-syzygy
defects, inside one Boolean family of support-tau-tilting pairs with exact
Serre/hidden-top recognition and the faithful-endpoint weakening. All rigid
mechanisms are excluded (claim 77): every tested local statistic separates
the two sides on every non-self-opposite control, while the faithful
boundary rows agree.

## Route registry

| Route | Present leverage | Exact obstruction | Status | Sources |
|---|---|---|---|---|
| G6: Hom-matrix pivot criterion + mesh reciprocity | Claim 93: closure is numerically characterized by the Hom matrix on all eighteen tested controls (exhaustive on sixteen, ~90k subsets, every chirality witness); conditional on the knitting lemma, OP = matrix reciprocity `Q_num(H,q)=Q_num(H^T,q)` of the AR-mesh matrix `H^{-1}` — no normalization, no ownership data needed. Forward directions proved (claim 92-93; unimodularity via qh-bridge). | Two open gates: (A) knitting lemma — realizability enters only here on current evidence; (B) VALID-MESH RECIPROCITY CONJECTURE: `K^T` is the mesh matrix of the reversed quiver, and reciprocity = reversal-invariance of the graded numerical family, exact on 660 valid Definition-1.7 quivers with ZERO failures (601 of them non-realizable) while every failure ever seen breaks translation incidence — a purely combinatorial integer-matrix target (note 2026-07-16-115905). Untested: valuations, loops, tubes; next: exhaustive small-n enumeration. | leading | claims 92--93; O14; `2026-0716-113300-chatgpt-independent-new-response.md`; `2026-07-16-114425-claude-hom-matrix-criterion-verified-battery.md` |
| G3: legal-exchange normalization | v3 (unified legality: right-minimal epi approximations from remaining summands plus F-vertex projectives) gives A2 6/6 complete, inward A3 18/24, linear A3 15/24, lollipop 3/20; quotient-module Hom/subquotient machinery unit-tested in `lib/python/subcat/auslander_category.py`. | F-as-input acceptance search REFUTED by automorphism equivariance (sigma-conjugate E's force the same sigma-fixed F; note 2026-07-16-081607); endpoint acceptance saturated and non-injective (note 081402); loop-sector pieces hom-orthogonal, exchange must be complex-level (note 081019). v4 design: intrinsic terminal normal form with shifted stalks at E-vertices, partner READ OFF the terminal object; content = termination + confluence. | fallback (superseded as leading by G6) | O13; claims 76--77; `2026-07-16-072508-...md`; `2026-07-16-073213-...md`; `2026-07-16-080610-claude-legal-exchange-v3-results.md` |
| G4: signed surplus-toggle involution | Balanced case is Nakayama transpose of approximation matrices; the D4 and extended failure maps say exactly which statistics the toggle must break. | Involutivity of the first-surplus toggle unproved; no radical-compatible order constructed. | active | claims 76--77; `_new2.md` sections 4--5 |
| L1: literature pinning | Auslander--Smalo, Adachi--Iyama--Reiten (faithful lemma, torsion correspondence), Crawley-Boevey--Sauter (full package), and the morphism-category tilting correspondence are exact-source-checked to file/line ranges. | Completed for these four imports; reopen only for new imports (e.g. Gorsky--Nakaoka--Palu mutation details). | done 2026-07-16 | `2026-07-16-065433-claude-two-kernel-platform-literature-pinning.md` |
| G5: rejective chains / quasi-hereditary towers | Quotient-closed = right rejective (trace inclusion is a monic right approximation); maximal chains of `L_Q`/`L_S` are complete right/left rejective chains carrying quasi-hereditary endomorphism towers (Iyama, math/0308010); chain-level statements are not excluded by claim 77's subset-level refutations. | Chain COUNTS already differ (lollipop 33 vs 35), so only weighted chain identities are possible; no tower invariant selected yet. | exploratory | counterexample `2026-07-16-065948` |
| R1: general counterexample search | First open size `n=10`; must be non-directed (else claim 73 scope), non-self-injective (claim 12), outside proved classes and closed censuses; the chirality profiles are a cheap prescreen (a boundary-row failure would refute the faithful identity first). | No candidate family isolated; census extension is out of scope. | conditional | universal mandate; claim 19 guardrails |

## Active discriminators

- GATE A NEXT (claims 112-113 program).  The corepresentability
  theorem (claim 113, gate-free: `Hom(K,N) ~= Ext^1(Q,N)` for all
  `N` in E-perp) reduces Gate A to exactly three statements at full
  gates, at minimal-dimension missing quotients:
    (A1) E-orthogonality `Hom(add E, K) = 0`;
    (A2') perpendicular law `Ext^1(add E, K) = 0`;
    (A3') `Ext^1(K,K) < [K,K]` (empirically rigidity, = 0).
  Attack order: (1) perpendicular-simples conjecture — K is a
  multiplicity-free sum of E-perp-simples (then semibrick + rigid in
  the wide subcategory); (2) route the Schur gate into (A2') via the
  anatomy identity (200252) — Wakamatsu gives (A2') when add E is
  extension-closed, and the G1-only failures show the gate content;
  (3) brick-label literature bridge
  (Demonet--Iyama--Reading--Reiten--Thomas; Asai; Jasso reduction) for
  the (E, Q, K) datum; (4) the wall-avoiding window `Hom(E,K) = 0 =
  Hombar(K, tau E)` is the same geometry as claim 109's Gate B
  windows — coordinate with the codex campaign.
- Iyama's tau-category calculus (math/0307392, absorbed
  `2026-07-16-121456`) is the native home of both gates: `phi^+` = mesh
  matrix, `H`-columns = total ladders, additive cone freely generated by
  projective `H`-rows, Theorem 4.4 realization criteria simpler than IT
  A--D. Attack the knitting lemma with the [I3] ladder/Nakayama-pair
  theorems; attack reciprocity through the additive-cone description and
  the right/left ladder symmetry of Theorem 4.4.

- Implement the LEGAL approximation exchange: repair bad Tr pieces by the
  minimal right approximation by the remaining summands (not the bare
  syzygy); the naive law's A2 success and A3 faithfulness failures are
  exactly legal vs illegal mutations
  (`2026-07-16-073213-claude-repair-is-approximation-exchange-synthesis.md`).
  Test lollipop first (naive law collapses 2/20 there).
- Re-examine the ambiguity pairs after the legal-exchange correction;
  illegal exchanges can create accidental accepted options.
- The support-perpendicularity-only skeleton is refuted
  (`2026-07-16-073056-...md`): middle layers starve; module data is
  essential. Do not spend waves on support-only pairings.
- If the corrected law is unique on A2/A3/lollipop: attack the theorem
  that legal exchanges from the dual-rotated object terminate at a unique
  faithful endpoint (= the USO lemmas with claim-76 acceptance
  surrogates).

## Campaign-specific cautions

- Handedness: with `Gamma = End_A(G)^op` and right modules = covariant
  functors, the right side detects SUBMODULE closure; the chain's formulas
  are side-swapped (claim 76 (ii)).
- Anything preserving violation counts, cover degrees, or defect
  multiplicities is dead on arrival (claim 77); do not spend waves on rigid
  bijections.
- The boundary (faithful) identity is not a free positive signal: its
  general equality is FL1-adjacent and open beyond `r<=5` (claims 22, 43).
- Self-opposite controls prove nothing about the mechanism; always include
  inward A3, lollipop, loop-two-exits, star-tail in any test battery.
- Respect the standing guardrails of the 2026-07-15 universal mandate
  (no census extension, no corank-five revival, parked Brauer/`q=-1` routes
  stay closed absent a new global mechanism).

## 2026-07-16 afternoon consolidation (claude; notes 140215-181040)

The campaign's two gates were restructured into sharp named targets.

### Gate A (knitting converse) — state

- PROVED: tube exclusion theorem (untwisted A-components, all n, l:
  mesh Laplacian + path Green's integrality; note 140215); BCFG
  folding law + resonance criterion (det M_omega over Coxeter
  spectrum; notes 140739, 142615, experiments folded_cartan_*,
  realizable_component_atlas, singular_affine_exactness).
- KILLED COMPUTATIONALLY (exact, complete): U = 0 periodic corner on
  every realizable Asashiba family (frequency >= 1 all dead; E8 n=29
  dead by positivity); full-trace sweep (46205 E8 distributions, all
  singular/Moebius cases) — sole survivors = (D_{3m}, s/3, 1) core,
  killed at the E-layer on the actual (D6,1/3,1) algebra (m=2, all
  configurations, all traces incl. projective mass); (D4,1,1) n=5
  killed at residue level (d4_full_base_case_kill).
- PROVED (uniform strata): singleton knitting converse for ALL
  rep-finite algebras (E = {X} passes gates iff X simple; top-socle
  Schur collision; notes 174508/174643) — subsumes singleton Lemma
  A'/B.  Non-rigidity of violations, tower persistence, limit
  profile, orbit parity (morning chain).
- CURRENT REDUCTION (claims 111-112, notes 211331/211405; supersedes
  the bare budget-lemma form): Gate A = (A1) E-ORTHOGONALITY at
  minimal missing quotients (Hom(add E, K) = 0 for the minimal-cover
  kernel; ~85,000 verified instances at G0+G1 across 44 algebras,
  zero failures) + (A2) END-DOMINANCE [K,K] > Ext^1(K,K) at FULL
  gates.  Proved infrastructure: trace-summand descent (minimal
  counterexample indecomposable + generated); mesh-trap equivalences
  (E-orth <=> AR monos preserve E-tops; G1 = numerical prerequisite
  of the split residue step); trap-transfer identity d|_F = Schur^T y
  (gates numerically consistent with any trap pattern — content is
  module-theoretic); kernel LES package (E-orth at Q gives
  Hom(T_0,K) = Hom(Q,K) = 0, all extension components xi_j nonzero,
  canonical kappa: K -> tau Q; + cover-rigidity Ext^1(T_0,K) = 0
  gives Hom(K,K_j) ~= Ext^1(Q,K_j); + stable-once
  dim Ext^1(Q,K_j) = 1 forces K SEMIBRICK); chain closure at full
  gates.  EMPIRICAL LAW (G0+G1 stratum; full-gates-non-closed
  subsets are EMPTY by criterion exactness, so batteries cannot
  witness the contradiction configuration — vacuity correction
  213214): kernels are rigid bricks on all 3,418 serial instances;
  rigid semibrick + Ext^1(T_0,K) = 0 + dim Ext^1(Q,K_j) = 1 +
  perpendicular law on 3,611/3,660 QPA instances.  G2 IS
  LOAD-BEARING for (A2): the laws are FALSE at G0+G1 strength (49
  witnesses; lollipop loop K = S_2 kills G1-only End-dominance), so
  their derivation in the contradiction configuration must use the
  Schur gate; E-orth itself has no G0+G1 exception anywhere.
- Corrections filed: Theorem P proved->withdrawn->REFUTED (152316,
  152457); mesh-exactness trap (150748); timestamp incident (180830).
  Scope note: prior "gap = 1 universally" (194756/200006) is the
  serial/indecomposable shadow of the semibrick count and needs the
  Schur gate in its hypothesis set.

### Gate B (mesh reciprocity) — state

- PROVED: K-side co-package reformulation (153224); peeling recursion
  (four equivalences, mechanically verified on A2/A3lin/A3in/D4sub;
  153450 + experiment peeling_recursion_verification); (STAR) form
  verified on all six sinks (154636); four-term reduced ledger with
  census populations.
- OPEN: the (STAR) matching bijection (tau-z adjunction = A-type
  corridors only, 5/72 on D4sub — correction 173416; arm move
  unknown); orbit-peeling for tubes.

### Standing background

- d5_kill (D5 n=7 complete kill) running in the owner background
  (job tmp/d5_kill.log); freq1 sweep COMPLETE (all dead).
- ChatGPT counterexample campaign (owner note 180000): 613 runs OP
  held; criterion pointwise-exact on 127 categories incl. Pi(A_3),
  Brauer tree — endorses the budget route.
