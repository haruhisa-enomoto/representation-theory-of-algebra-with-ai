# Thread: qh-bridge

Status: closed
Active mode: none
Last updated: 2026-07-20T11:23:59+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Closed by the owner on 2026-07-04 as “TRANSLATE (QH bridge): done as
context.” The bridge is reference material for the two-geometries,
op-invariance, and residual tracks; do not reopen it on agent initiative.
The Auslander--Solberg relative bridge and polishing of the frozen
two-geometries paper are explicitly declined routes.

## Conventions

Fixed by the T1 audit in
`archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md`:
- A = representation-finite artin algebra; ind A a fixed set of representatives; N = #ind A. Subcategories
  are identified with subsets of ind A.
- G = direct sum of ind A; Gamma = End_A(G) = the Auslander algebra, acting so that add G = proj Gamma via
  Hom_A(G,-). Note add G = mod A by rep-finiteness. (The rescued handoff writes Gamma = End_A(G)^op with the
  other module side; equivalent after the audit.)
- L_Q(A) = closed-set lattice of the convex geometry of quotient-closed subcategories, cl_Q = ind Fac(add -);
  L_S(A) dually (submodule-closed). Extreme points ex(C) = split projectives (minimal Fac-cover); coex = split
  injectives. That these are convex geometries is the OWNER'S background theorem — the project's starting
  point, never to be claimed as new.
- Fac-shelling: a total order omega = (M_1, ..., M_N) on ind A with every suffix C_i = {M_i, ..., M_N}
  quotient-closed; = maximal chain of L_Q(A) read top-down = basic word of the deletion antimatroid.
- Standard modules: Delta_i = P_{M_i}/Hom_A(G, Tr_{add C_{i+1}}(M_i)); proj dim <= 1 by construction.
- "Right rejective (chain)", "cosemisimple", "right-strongly quasi-hereditary" in the Tsukamoto–Iyama sense
  (references/items/papers/tsukamoto-strongly-qh-algebras-and-rejective-subcategories/source/,
  references/items/papers/iyama-rejective-subcategories/source/).
- "memo 99" (as cited in CODEX.md / CURRENT-RESEARCH-DIRECTIONS.md) = archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1600-qh-bridge-thread.md;
  "memo 100" = archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md (resolved via archive/2026-07-11-structural-reset/agents/codex/CODEX.md entries 99–100).

## Current theory map

QH-1 identifies Fac-shellings of `L_Q(A)` with maximal total right-rejective
chains and right-strongly quasi-hereditary total orders on the Auslander
algebra. This transports antimatroid counting, branching, exchange, and word
connectivity to the QH setting, with the submodule side as the left dual.
The Nakayama meet-word package supplies the both-sided model, but its
strongly-QH enumeration still carries the unperformed TG2 fine-chain audit.
The only unresolved internal lemma is projective-injective visibility (row
14); relative exact-structure variation cannot be encoded by the fixed
Auslander algebra (row 15).

## Durable claims

Exact statements, statuses, and evidence for 15 stable claim IDs are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

None.  The thread is closed.  Mixed-side QH structures, relative
stuck-freeness, and further enumeration belong to successor threads and
require owner direction there.  Claim 14's projective-injective visibility
lemma and the TG2/literature checks remain unresolved reference boundaries,
not an active certification queue.

## Corrections and durable obstructions

- T7 / Auslander–Solberg relative bridge to T_E ("E-decorated heredity chains"): parked by
  archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1700-qh-shelling-theorem.md, then OWNER-DECLINED 2026-07-04 ("not expected to work
  beautifully"; listed under DECLINED in the consolidated map). Do not pursue.
  (archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md 2026-07-04 updates; archive/2026-07-11-structural-reset/agents/two_geometry_interaction.html Sec. 11.)
- Naive relative bridge for general exact structures: refuted by the constant-endomorphism-algebra argument
  across the E_D cube — see row 15. Only torsion/torsion-free (quasi-abelian) cases carry the sQH reading.
  (archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0700-owner-corrections-w.md.)
- Claiming the Dynkin sorting-antimatroid identification as new ("Theorem AR-1"): it is ORT's own Section 13;
  the novelty claim was corrected in the same session it was made. Only the QH-1 composite reading is new.
  (archive/2026-07-11-structural-reset/agents/codex/2026-07-04-0600-sorting-antimatroid-bridge.md; archive/2026-07-11-structural-reset/agents/codex/CODEX.md entry 114.)
- Presenting general convex-geometry facts (shelling reconstruction by intersections, extreme-point/free-set
  bijections, rooted circuits as minimal nonfaces, Mobius sparsity) as new representation theory: explicitly
  fenced off as background in the rescued handoff's DO-NOT-OVERCLAIM table. (archive/2026-07-11-structural-reset/agents/html.html Sec. 3.)
- Targeting ordinary (non-strong) QH structures for the converse: too broad — Fac-shellings force pd(Delta) <= 1,
  so the correct and now-proved converse target is right-strongly QH / total right rejective chains only.
  (archive/2026-07-11-structural-reset/agents/html.html Sec. 6; resolved by row 4.)
- Polishing archive/2026-07-11-structural-reset/paper/two-geometries/main.tex (which contains the QH-1 write-up): owner verdict 2026-07-05 —
  "a daily math memo gathered in LaTeX", reclassified as STRUCTURED MEMO; directive: do NOT spend tokens
  fixing it; priority is new mathematics. (archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0500-owner-paper-feedback.md.)
- Claiming swap-connectivity from Chalopin–Chepoi–Knauer: CCK contains zero word content; the direct union-
  closedness proof (row 11) is the route. (archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1400-word-connectivity.md.)
