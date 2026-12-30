# Thread: two-geometries

Status: closed
Active mode: none
Last updated: 2026-07-21T07:09:40+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none
Lifecycle: deprecated compatibility archive

## Owner direction

Closed on 2026-07-05 after consolidation.  On 2026-07-21 the owner migrated
every statement and claim into `pretorsion-partner` and deprecated this thread
as an active routing target.  No new claims or mathematical work belong here.
The full statements and old `two-geometries:*` IDs remain as permanent
compatibility aliases; each compatibility entry names its primary
successor (renumbered 2026-10-07; see
`../pretorsion-partner/notes/2026-10-07-080256-claim-catalog-curation.md`).
Migration record:
`../pretorsion-partner/notes/2026-07-21-070940-two-geometries-consolidation.md`.

The paper draft remains frozen and owner-reclassified as a structured memo;
do not polish it.  The surviving Q2/Q4/Q5/Q6 questions are reference
coordinates only.  Auslander--Solberg, antimatroid representability, and
further balance/probability work remain owner-declined after migration.

## Conventions

`A` is representation-finite artin; subcategories are subsets of `ind A`.
`cl_Q = ind Fac(add -)` and `cl_S = ind Sub(add -)` define `L_Q(A)` and
`L_S(A)`; `ex(C)` and `coex(C)` are split projectives/injectives. A basic
word/Fac-shelling has every suffix closed. A rooted circuit `(S,r)` is minimal
with `r in cl(S)`; a junction has at least two stems; `Gamma` has `s -> r`
when `s` stems a circuit rooted at `r`. `Lambda_x` is the trace-top semilattice
and `mu(x)` its coatom count. The paper uses left modules while lollipop
results use right modules. Memo numbers are forked: cite filenames. The
“485 scan” was inline and has no persisted standalone script.

## Current theory map

This catalog is now historical state.  Its complete mathematical content is
primary in `pretorsion-partner:64`--`pretorsion-partner:89` or in the
cited `qh-bridge`, `op-invariance`, and `trace-top-peck` claims, where it forms
the boundary/foundational strand of pretorsion-pair geometry.  The account
below is retained to interpret the frozen memo and old citations, not as a
separate active theory map.

The Fac and Sub convex geometries meet in the ideal lattice precisely in the
Nakayama/mixed-circuit regime, while their join is always a convex geometry
whose words and splitting partitions are controlled by the Hom digraph. Their
closure operators generate a five-element interaction diamond. On the abstract
axis, dependency acyclicity characterizes supersolvability, circuit
straddling characterizes left modularity, congruences are deletion kernels,
canonical joins are extreme-point cones, and the meet side is a trace-top
copoint bundle. These packages are consolidated as Theorems A--J of the frozen
structured memo; open questions belong to successor threads unless the owner
explicitly reopens this one.

The former universal join-word shuffle question is now refuted in the
successor three-geometry program: `image-closed:45` gives certified
non-shuffle words already for `Lambda_2`, cyclic Nakayama, and hereditary
`A_4`, while the property holds through `A_3`.  This is successor-thread
state, not a new claim in this closed catalog.

## Durable claims

Exact statements, statuses, and evidence for 37 stable compatibility IDs are
retained in [`CLAIMS.md`](CLAIMS.md).  Every entry names its primary
`pretorsion-partner` successor.  Historical references to a ledger row remain
valid and mean the old ID in that catalog.

## Current opportunities

None.  The thread is closed and deprecated as an active routing target.  All
future mathematics formerly in scope here belongs to `pretorsion-partner` or
an already designated specialist successor.  This handoff reopens none of the
frozen or owner-declined directions.

## Corrections and durable obstructions

- Auslander–Solberg bridge to T_E (ex-"Q3") — OWNER-DECLINED ("not expected to work beautifully"): archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md 2026-07-04 update; TGI sec. 11.
- Antimatroid representability / forbidden antimatroids — OWNER-DECLINED (no simple criterion expected); also covers "which preorders arise as forcing preorders" (deprioritized, codex/2026-07-05-1000-forcing-closed-form).
- Balance/probability beyond filed results — OWNER-RETIRED (codex/2026-07-04-1700-balance-closeout); filed residue: 1/3–2/3 for cylindrical staircase posets; balanced-pair-among-simples/projectives conjectures.
- Fine antitone L_Q<->L_S dualities — proved no-go (row 17); tors/torf is the unique sharp pairing.
- Canonical meet representations via meet-irreducibles — impossible outside distributive (rows 37–38); the canonical meet-side object is FP (row 39).
- Polishing the frozen paper — owner directive: new math only (codex/2026-07-05-0500-owner-paper-feedback).
- Refuted routes: rows 6, 7(converse), 18, 27, 30, 34; plus the general peak-cover theorem for string algebras of codex/2026-07-04-2000-peak-cover-theorem (owner caught the error; corrected form + surviving computations in codex/2026-07-04-2100-peak-cover-corrected).
- Process warning: agent hand computations (defect supports, Boolean-Con hand checks) were repeatedly wrong — machine-check before recording (codex/2026-07-05-1800-audit-and-reconstruction sec. 1; codex/2026-07-04-2300-congruence-discovery sec. 2).
