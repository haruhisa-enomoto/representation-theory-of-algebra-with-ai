Date: 2026-10-07T08:02:56+09:00
Agent: claude (refactor helper)
Type: canonical record curation and citation crosswalk

# pretorsion-partner claim catalog curation (2026-10-07)

The owner asked to refactor long ledgers and catalogs.  This checkpoint curates
existing records only.  It adds no mathematics and upgrades no status.

The catalog goes from 124 headings (ids 0--128 with `14a`/`14b` and six
inherited gaps) to 89 consecutive claims in seven subject groups.  The previous
catalog and ledger are copied verbatim in
`2026-10-07-080256-claim-catalog-before-compaction.md` and
`2026-10-07-080256-ledger-history-before-compaction.md`.

## Curation decisions

- Every entry now has only Status, Statement, Evidence, and Dependencies.
  Proof sketches, census counts that are not themselves the claim, witnesses,
  audit provenance, and route history stay in the cited evidence and in the
  before-compaction note.  Abbreviations of old evidence (PM, RM, HM, RES,
  DATA, SCRIPT, NOTE, codex/..., TGI, tex) are expanded to repository paths.
  PM = `archive/2026-07-11-structural-reset/agents/codex/2026-07-12-pretorsion-partner-theorem.md`;
  RM = `.../2026-07-10-2223-pretorsion-residual-rigidity.md`;
  HM = `.../2026-07-10-2320-pretorsion-refactor-handoff.md`;
  RES = `results/pretorsion_residual_qpa.md` (with the `_a5_linear` file);
  DATA = `data/pretorsion_residual_qpa.json`;
  SCRIPT = `experiments/pretorsion-partner/pretorsion_residual_qpa.py`.
- Merges of old claims keep each source's status split by clause: 1+2, 4+5+6+15, 11+26,
  9+10+27, 25+39, 21+31, 32(height)+50, 88+89, 97+84(AS formula),
  100+101, 109+110, 112+113, 116+117.
- The six partner-map refutations (8, 14b, 16, 17, 18, 20) and the retained
  inequality 14a form one claim (7), because the ledger uses them as
  guardrails.  The census values of old 18 moved into claim 9.
- Removed as subsumed: 12 (by 1 and 10), 13 (by 10), 28 (by 4, 11, 28),
  29 (by 10, 35, 37), 33 (by 35 and `type-a-pretorsion-combinatorics:11`).
  Removed as not a newcomer result: 19 (single example), 22 (implementation
  guard, kept as a ledger correction), 23 (proof-internal lemmas), the census
  clauses of 32, and 126 (frozen paper status, kept in owner direction).
- Cross-thread duplicates now cite one primary owner: old 84 is split among
  `qh-bridge:1`, `qh-bridge:2`, `qh-bridge:3`, `trace-top-peck:1`,
  `op-invariance:8`, and current claims 70 and 72; old 85 is
  `qh-bridge:4`; old 86 is `qh-bridge:9` and `qh-bridge:10` (its
  local/colocal clause follows with current claim 64); old 93 is
  `op-invariance:8`; old 108 is `qh-bridge:11`.  Statuses there match or
  exceed the removed copies (old 84's owner-checked clauses are OC-01 and
  OC-09, recorded at `qh-bridge:1` and `qh-bridge:2`).
- Dependencies were filled from each entry's conditionality and old
  dependency lines, translated to current numbers.  The evidence notes still
  own the detailed proof dependency graph.
- The inherited two-geometries claims lost the `new = old + 83` rule.  The
  deprecated `two-geometries:*` aliases remain; their successor pointers are
  updated to the current numbers.

## Old-to-current claim coordinates

| Old claim | Current claim | Where the content lives |
|---|---|---|
| 0 | 1 | CLAIMS.md claim 1 (CFY literature baseline) |
| 1 | 2 | CLAIMS.md claim 2 (Trace/reject pair criterion) |
| 2 | 2 | CLAIMS.md claim 2 (Trace/reject pair criterion) |
| 3 | 3 | CLAIMS.md claim 3 (Canonical Z-exact sequence and functorial flag) |
| 4 | 5 | CLAIMS.md claim 5 (Residual rigidity) |
| 5 | 5 | CLAIMS.md claim 5 (Residual rigidity) |
| 6 | 5 | CLAIMS.md claim 5 (Residual rigidity) |
| 7 | 6 | CLAIMS.md claim 6 (Nested torsion pairs) |
| 8 | 7 | CLAIMS.md claim 7 (Partner-map identities) |
| 9 | 9 | CLAIMS.md claim 9 (Reference pretorsion census) |
| 10 | 9 | CLAIMS.md claim 9 (Reference pretorsion census) |
| 11 | 8 | CLAIMS.md claim 8 (Duality and profile asymmetry) |
| 12 | REMOVED | subsumed: nonemptiness is in claim 1 (CFY appendix, exact-source matched) and claim 10 |
| 13 | REMOVED | subsumed by claim 10 (arbitrary intersections, every finite-dimensional A) |
| 14a | 7 | CLAIMS.md claim 7 (Partner-map identities) |
| 14b | 7 | CLAIMS.md claim 7 (Partner-map identities) |
| 15 | 5 | CLAIMS.md claim 5 (Residual rigidity) |
| 16 | 7 | CLAIMS.md claim 7 (Partner-map identities) |
| 17 | 7 | CLAIMS.md claim 7 (Partner-map identities) |
| 18 | 7 | CLAIMS.md claim 7 (Partner-map identities) |
| 19 | REMOVED | single certificate example; data/pretorsion_residual_qpa.json and the archived residual-rigidity memo |
| 20 | 7 | CLAIMS.md claim 7 (Partner-map identities) |
| 21 | 26 | CLAIMS.md claim 26 (Bell projection theorem) |
| 22 | REMOVED | implementation guard; ledger Corrections (Gen criterion) and the archived partner/handoff memos |
| 23 | REMOVED | proof-internal lemmas of the intersection theorem; notes/2026-07-11-1700-claude-partner-intersection-theorem.md §§2,5 and results/pretorsion-partner/pretorsion_meet_lemmas_qpa.md; radical-sum failure cited in ledger Corrections |
| 24 | 4 | CLAIMS.md claim 4 (Reconstruction from two of T, F, Z) |
| 25 | 10 | CLAIMS.md claim 10 (Complete pretorsion lattice) |
| 26 | 8 | CLAIMS.md claim 8 (Duality and profile asymmetry) |
| 27 | 9 | CLAIMS.md claim 9 (Reference pretorsion census) |
| 28 | REMOVED | subsumed by claims 4, 11, 28 (census data in notes/2026-07-11-1700-claude-partner-intersection-theorem.md §6 and data/pretorsion-partner/pretorsion_pair_lattice_probe*.json) |
| 29 | REMOVED | subsumed by claims 10 (lattice), 35 (realized middles), 37 (Z_min=0 iff torsion); notes/2026-07-11-1730-claude-partner-lattice-structure.md |
| 30 | 25 | CLAIMS.md claim 25 (Linear `A_n` partner theorem) |
| 31 | 26 | CLAIMS.md claim 26 (Bell projection theorem) |
| 32 | 22 (height clause only) | census lattice-law clauses superseded by claims 23 and 21; notes/2026-07-11-1730-claude-partner-lattice-structure.md §5 |
| 33 | REMOVED | gradedness subsumed by claim 35; n! minimum middles proved as type-a-pretorsion-combinatorics:11; open distributivity conjecture recorded in notes/2026-07-11-1730-claude-partner-lattice-structure.md §§5-6 and ledger O8 |
| 34 | 11 | CLAIMS.md claim 11 (Image-closed middles) |
| 35 | 28 | CLAIMS.md claim 28 (Median Genocchi middle count) |
| 36 | 18 | CLAIMS.md claim 18 (Stable-quotient boundary) |
| 37 | 13 | CLAIMS.md claim 13 (Fixed-middle concept lattices) |
| 38 | 14 | CLAIMS.md claim 14 (Outer rectangle and fiber geometry) |
| 39 | 10 | CLAIMS.md claim 10 (Complete pretorsion lattice) |
| 40 | 15 | CLAIMS.md claim 15 (Complete semidistributivity of fixed-middle fibers) |
| 41 | 19 | CLAIMS.md claim 19 (Stable image theorem) |
| 42 | 35 | CLAIMS.md claim 35 (Fixed-half convex geometries) |
| 43 | 16 | CLAIMS.md claim 16 (Fixed-middle irreducibles and congruences) |
| 44 | 12 | CLAIMS.md claim 12 (Image-closed middle lattice) |
| 45 | 20 | CLAIMS.md claim 20 (Lattice architecture) |
| 46 | 27 | CLAIMS.md claim 27 (Linear-A pair criterion and Genocchi sum) |
| 47 | 21 | CLAIMS.md claim 21 (Global irreducibles) |
| 48 | 34 | CLAIMS.md claim 34 (Intrinsic partner forcing) |
| 49 | 17 | CLAIMS.md claim 17 (Relative brick labels) |
| 50 | 22 | CLAIMS.md claim 22 (Covers, height, and canonical congruences) |
| 51 | 30 | CLAIMS.md claim 30 (Signed forcing boundary) |
| 52 | 23 | CLAIMS.md claim 23 (Global semidistributivity and distributive classification) |
| 53 | 24 | CLAIMS.md claim 24 (Quotient functoriality) |
| 54 | 29 | CLAIMS.md claim 29 (Nakayama model) |
| 55 | 33 | CLAIMS.md claim 33 (Coxeter dictionary) |
| 56 | 31 | CLAIMS.md claim 31 (Faithful deletion and congruence-uniform linear lattices) |
| 57 | 32 | CLAIMS.md claim 32 (Hereditary `D_4` signed forcing) |
| 58 | 36 | CLAIMS.md claim 36 (Minimum-partner `τ` formula) |
| 59 | 37 | CLAIMS.md claim 37 (Seeded AR hulls and fixed-half irreducibles) |
| 60 | 38 | CLAIMS.md claim 38 (AR-seed circuits and relative-socle separation) |
| 61 | 39 | CLAIMS.md claim 39 (Relative isotypicity and the nonsplit `B₂` counterexample) |
| 62 | 40 | CLAIMS.md claim 40 (Algebraic fixed-half partner lattices) |
| 63 | 41 | CLAIMS.md claim 41 (Relative separation polymatroids) |
| 64 | 42 | CLAIMS.md claim 42 (Fixed-half completely join-irreducibles and compact bases) |
| 65 | 43 | CLAIMS.md claim 43 (Point irreducibles of `L_Q`, `L_S`, and `L_I`) |
| 66 | 44 | CLAIMS.md claim 44 (Fixed-half copoints) |
| 67 | 45 | CLAIMS.md claim 45 (Fixed-half bialgebraicity) |
| 68 | 48 | CLAIMS.md claim 48 (Kronecker effective-divisor copoints) |
| 69 | 46 | CLAIMS.md claim 46 (Module labels for global complete irreducibles) |
| 70 | 47 | CLAIMS.md claim 47 (Global pretorsion bialgebraicity) |
| 71 | 49 | CLAIMS.md claim 49 (Ordinary global irreducibles and Kronecker limits) |
| 72 | 50 | CLAIMS.md claim 50 (Interval-saturated fixed halves) |
| 73 | 51 | CLAIMS.md claim 51 (Coverage dichotomy) |
| 74 | 52 | CLAIMS.md claim 52 (All Kronecker fixed-half limit irreducibles) |
| 75 | 54 | CLAIMS.md claim 54 (Defect completion and the nondefect-shadow quotient) |
| 76 | 55 | CLAIMS.md claim 55 (Fiber endpoints and irreducible transfer) |
| 77 | 53 | CLAIMS.md claim 53 (Coverage as stable splitness) |
| 78 | 56 | CLAIMS.md claim 56 (Shadow adjunction and defect-colored covers) |
| 79 | 57 | CLAIMS.md claim 57 (Compact cofinality for infinite-defect survival) |
| 80 | 58 | CLAIMS.md claim 58 (Persistent reject kernels and prime roots) |
| 81 | 59 | CLAIMS.md claim 59 (Distributive defect deletion and middle-root posets) |
| 82 | 60 | CLAIMS.md claim 60 (Finite prime resolution) |
| 83 | 61 | CLAIMS.md claim 61 (Middle-prime theorem for fixed-half limits) |
| 84 | REMOVED | split to primaries: qh-bridge:1 (convex geometries, extreme points), qh-bridge:2 (Iyama), qh-bridge:3 (Tsukamoto), trace-top-peck:1 (copoints), op-invariance:8 (bi-closed = ind mod(A/I)), claim 72 (Armstrong SS), claim 70 (AS formula) |
| 85 | REMOVED | duplicate of qh-bridge:4 (QH-1) |
| 86 | REMOVED | duplicate of qh-bridge:9 and qh-bridge:10; local/colocal clause follows with claim 64 |
| 88 | 64 | CLAIMS.md claim 64 (Mixed-circuit roots) |
| 89 | 64 | CLAIMS.md claim 64 (Mixed-circuit roots) |
| 90 | 65 | CLAIMS.md claim 65 (Fac-primality and junctions) |
| 91 | 66 | CLAIMS.md claim 66 (Image pincer and splitting pairs) |
| 93 | REMOVED | duplicate of op-invariance:8 (primary per docs/PROJECT-FOUNDATIONS.md) |
| 94 | 67 | CLAIMS.md claim 67 (Interaction diamond) |
| 95 | 68 | CLAIMS.md claim 68 (Traces and relative co-Krein--Milman) |
| 96 | 69 | CLAIMS.md claim 69 (Join geometry) |
| 97 | 70 | CLAIMS.md claim 70 (Auslander--Smalø package) |
| 100 | 71 | CLAIMS.md claim 71 (Duality no-go) |
| 101 | 71 | CLAIMS.md claim 71 (Duality no-go) |
| 102 | 72 | CLAIMS.md claim 72 (Supersolvability criterion) |
| 103 | 73 | CLAIMS.md claim 73 (Left modularity) |
| 104 | 74 | CLAIMS.md claim 74 (Dependency dictionary) |
| 105 | 75 | CLAIMS.md claim 75 (Lollipop family) |
| 106 | 76 | CLAIMS.md claim 76 (Critical circuits and cones) |
| 107 | 77 | CLAIMS.md claim 77 (Tutte polynomial and χ-rigidity) |
| 108 | REMOVED | duplicate of qh-bridge:11 |
| 109 | 78 | CLAIMS.md claim 78 (Balance (closed axis)) |
| 110 | 78 | CLAIMS.md claim 78 (Balance (closed axis)) |
| 111 | 79 | CLAIMS.md claim 79 (Quotient theorem) |
| 112 | 80 | CLAIMS.md claim 80 (Forcing theorem) |
| 113 | 80 | CLAIMS.md claim 80 (Forcing theorem) |
| 114 | 82 | CLAIMS.md claim 82 (Boolean dichotomy) |
| 115 | 83 | CLAIMS.md claim 83 (Fringe package) |
| 116 | 84 | CLAIMS.md claim 84 (Convex invariants) |
| 117 | 84 | CLAIMS.md claim 84 (Convex invariants) |
| 118 | 85 | CLAIMS.md claim 85 (Canonical joins of convex geometries) |
| 120 | 86 | CLAIMS.md claim 86 (SD dichotomy) |
| 121 | 87 | CLAIMS.md claim 87 (Copoint bundle and exclusion covers) |
| 122 | 88 | CLAIMS.md claim 88 (Meet-irreducibles and fringe presentations of `L_Q`) |
| 124 | 89 | CLAIMS.md claim 89 (Support envelopes) |
| 125 | 81 | CLAIMS.md claim 81 (Forcing closed form) |
| 126 | REMOVED | not a mathematical claim; frozen-memo direction kept in ledger Owner direction |
| 127 | 62 | CLAIMS.md claim 62 (Middle-parity identity for the reduction class) |
| 128 | 63 | CLAIMS.md claim 63 (Middle parity outside the reduction class) |

## Removed entries, verbatim

Each entry below is copied exactly from the previous catalog.  The table above
says where its content now lives.

### 12. Partner sets nonempty

Status: proved/agent; independently verified and exact-source matched to the CFY preprint: codex 2026-07-11 (Q6 audit)

Statement: Partner sets nonempty: (T, mod A) is always pretorsion (r=0 in Theorem A).

Evidence:
- references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex, lines 1450--1456; PM; threads/result-audit/notes/2026-07-11-1502-q6-pretorsion-criterion-audit.md

### 13. Partner sets of fixed T (dually fixed F) are intersection-closed; for rep-finite A the unique minimal

Status: proved/agent (claude 2026-07-11, THEOREM B; conditional on row 1; two within-session adversarial audits, no gaps; scope: pairwise/finite intersections over any fin.dim. algebra, phi/psi existence uses finiteness of the partner set)

Statement: Partner sets of fixed T (dually fixed F) are intersection-closed; for rep-finite A the unique minimal partners phi(T), psi(F) exist.

Evidence:
- threads/pretorsion-partner/notes/2026-07-11-1700-claude-partner-intersection-theorem.md §3; RES; DATA

### 19. First extra minimal pair (linear A3, both halves nonclassical)

Status: verified-computationally — exact certificate on A3_linear_hereditary

Statement: First extra minimal pair (linear A3, both halves nonclassical): T=add(S_1,S_2,M[2,3]), F=add(S_2,S_3,M[1,2]), Z=add(S_2), partial(T)=nabla(F)=add(S_1,S_3); neither residual-fixed nor a CFY easy add(T∪F)=mod A case.

Evidence:
- RM; DATA

### 22. Implementation guard for all censuses

Status: verified-computationally (bug + fix recorded; regression targets in HM)

Statement: Implementation guard for all censuses: L_Q membership must use the Gen-criterion (T closed iff every indec with full T-trace lies in T); closing under single-indec quotients overcounts (26≠24 on peak A3: M[1,2]⊕M[2,3] ↠ M[1,3]). Caught by the ORT \|L_Q\|=24 sanity check.

Evidence:
- PM; HM

### 23. Abbreviation for rows 23-28

Status: L2, L2′ proved/agent (claude 2026-07-11, conditional on row 1); r-identity refuted with certificates (violations in all 5 small cases, e.g. 3/72 triples in A2; L2 dimension check 0 violations in 14,249 triples)

Statement: Abbreviation for rows 23-28: NOTE = threads/pretorsion-partner/notes/2026-07-11-1700-claude-partner-intersection-theorem.md. LEMMA L2 (trace-quotient): for partners F_1,F_2 of one T, t(X/(r_1+r_2)) = t(X)/(r_1+r_2) for every X. LEMMA L2′: for one pretorsion (T,F) and ANY N ≤ r(X), t(X/N) = t(X)/N. Companion identity r_{F_1∩F_2} = r_1 + r_2 is FALSE (only ⊇ holds).

Evidence:
- NOTE §2, §5(5f); experiments/pretorsion-partner/pretorsion_meet_lemmas_qpa.py; data/pretorsion-partner/pretorsion_meet_lemmas_qpa.json; results/pretorsion-partner/pretorsion_meet_lemmas_qpa.md

### 28. Realized middles

Status: verified-computationally — exact scope: 10 stored cases + 4 D4 orientations

Statement: Realized middles: every T ∈ L_Q and F ∈ L_S occurs as Z of some pretorsion theory ((T, mod A), (mod A, F)), but realized Z's escape L_Q ∪ L_S massively (linear A4: 410 of 608; A5: 8132 in neither); all are image-closed (row 24). Fibers of F ↦ T∩F over fixed T are all singletons in every stored case incl. D4 (determination check); #(Z=0) = torsion count everywhere.

Evidence:
- NOTE §6; data/pretorsion-partner/pretorsion_pair_lattice_probe.json + _d4.json
- [Middle-parity note](notes/2026-09-23-173637-middle-parity-identity.md), Outcome (single-variable counts)

### 29. Abbreviations

Status: proved/agent (claude 2026-07-11, conditional on row 1)

Statement: Abbreviations: NOTE2 = threads/pretorsion-partner/notes/2026-07-11-1730-claude-partner-lattice-structure.md, NOTE3 = threads/pretorsion-partner/notes/2026-07-11-1810-claude-linear-a-bell-theorem.md. Partner poset of fixed T (rep-finite A) is a finite LATTICE: meets = intersections (row 13), top mod A (row 12), bottom phi(T); order-iso to the family of realized middles Z(T) between Z_min(T) = T∩phi(T) and T. Z_min(T) = 0 iff T is a torsion class. NECESSITY LEMMA (any fin.dim. A): every realized middle contains Z_min(T) and is closed under submodules-lying-in-T.

Evidence:
- NOTE2 §1

### 32. Pair-poset PT(A) invariants

Status: height proved/agent; the rest verified-computationally — exact scopes in NOTE2 §5

Statement: Pair-poset PT(A) invariants: height = 2·#indec (PROVED, NOTE2 §2 — L_Q is graded by #indecs via a minimal-dimension argument, chains route through (T, mod A)); PT(A) is never graded/distributive/modular in the census; semidistributivity mixed (both laws hold in linear cases; SD∨ fails for fork, SD∧ for lollipop and one-flip A4; both fail for alternating/comm-square/D4 — full checks ≤ 163, sampled witnesses above); #JI ≥ 2·#indec with equality in linear-ish cases.

Evidence:
- NOTE2 §§2,5; experiments/pretorsion-partner/pretorsion_partner_poset_probe.py + paired data/results

### 33. Partner-lattice structure

Status: proved/agent (gradedness); verified-computationally (stated scopes); open (remaining conjectures)

Statement: Partner-lattice structure: in representation-finite type every fixed-half partner lattice is graded by ID 42, extending the 14-case census. The conjecture “every `P_T` is distributive iff every indecomposable has simple socle” remains open; failing counts track nonsimple socles (fork 4/24, D4 hub-source 96/192). For linear `A_n`, `#distinct Z_min=n!` is checked through `n<=8` but open. Also `#distinct Z_min` is not `|im phi|`: the former counts minimal middles, the latter minimal partners.

Evidence:
- `2026-07-12-1044-codex-fixed-half-convex-geometries.md`; NOTE2 §§5--6; NOTE3 §4

### 84. Foundations

Legacy ID: `two-geometries:1`

Status: proved/owner-checked for the convex-geometry/extreme-point and Iyama-rejective clauses (owner confirmed OC-01/OC-09 in `docs/OWNER-CHECKED-CLAIMS.md`, 2026-07-11); copoint/coatom clause independently verified: codex 2026-07-11 (Q11 audit); unverified for the other bundled clauses (OC-02 delegated; OC-03 split known-literature/delegate)

Statement: Foundations: L_Q, L_S convex geometries, extreme points = split projectives/injectives; bi-closed = ind mod(A/I), lattice = Ideals(A)^op (modular); AS formula Hom(X,tauY)=0 <=> Ext^1(Y,FacX)=0; Iyama rejective = quotient-closed; Tsukamoto chains <=> right-strongly QH; Armstrong SS <=> min-augmentation; June copoint theorem: copoints at x <-> coatoms of Lambda_x, count mu(x)

Evidence:
- TGI secs. 0,12; archive/2026-07-11-structural-reset/agents/quotient_convex_geometry_research_brief.html sec. 5.2; threads/result-audit/notes/2026-07-11-1638-q11-meet-irreducible-invariants-audit.md

### 85. QH-1: total order is a Fac-shelling of LQ iff its maximal suffix chain is a total right rejective chain of

Legacy ID: `two-geometries:2`

Status: proved/agent; independently verified with exact Iyama/Tsukamoto source audit: codex 2026-07-11 (Q12 audit)

Statement: QH-1: total order is a Fac-shelling of L_Q iff its maximal suffix chain is a total right rejective chain of proj(Auslander algebra) iff the order is right-strongly QH; new step: automatic cosemisimplicity at one-point deletions. General total chains may skip indecomposables but refine to maximal ones. Owner verdict: translation-level

Evidence:
- codex/2026-07-03-1700-qh-shelling-theorem; TGI sec. 0; threads/result-audit/notes/2026-07-11-1655-q12-qh-bridge-audit.md

### 86. Meet theorem

Legacy ID: `two-geometries:3`

Status: proved/agent; representation-theoretic and unconditional arc/Catalan/SYT parts independently verified; strongly-QH enumeration conditional on TG2

Statement: **Meet theorem.** `A` is Nakayama iff the bi-closed sets form a convex geometry iff a full common word exists iff there are no mixed circuits iff every indecomposable is local and colocal. In Nakayama type the bi-closed sets are arc-poset down-sets; for linear `A_n` their count is Catalan and common words are staircase SYT. The Tsukamoto reproof includes coarse rejective chains, but reading hook-length-counted meet-words as both-sided strongly-QH orders remains conditional on TG2.

Evidence:
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1900-mixed-circuit-theorem.md`; `threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md`

### 93. COMMUTATION

Legacy ID: `two-geometries:10`

Status: proved/agent; independently verified: codex 2026-07-11 (Q9 audit)

Statement: COMMUTATION: cl_Q cl_S = cl_S cl_Q = (X -> ind mod(A/ann X)), one round

Evidence:
- codex/2026-07-03-2200-interaction-theory; tex thm:commute; threads/result-audit/notes/2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md

### 108. W-1 FLIP CONNECTIVITY (Thm G)

Legacy ID: `two-geometries:25`

Status: proved/agent

Statement: W-1 FLIP CONNECTIVITY (Thm G): basic words of any antimatroid connected under adjacent transpositions (<= n(n-1)/2); corollary: right-strongly-QH mutation graph connected (also Sub/meet/join words). Folklore-flagged, unfound in print

Evidence:
- codex/2026-07-04-1400-word-connectivity; tex prop:flip

### 126. Paper main.tex (Thms A–J, 14pp, compiles, red TODO citations)

Legacy ID: `two-geometries:43`

Status: parked (owner directive 2026-07-05)

Statement: Paper main.tex (Thms A–J, 14pp, compiles, red TODO citations): FROZEN as structured memo; owner: lacks background/examples/figures, style hides math; do NOT fix now. Agent grades: A/E/H/I strong, C/J/F solid, B/D/G demote

Evidence:
- codex/2026-07-05-0500-owner-paper-feedback; codex/2026-07-05-0400-honest-assessment
