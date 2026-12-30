# Ledger seeding provenance

Date: 2026-07-11
Agent: claude
Type: handoff

LEDGER.md was seeded from the pre-reset corpus during the 2026-07 structural
reset: drafted from the sources below, then two independent adversarial
verification passes (every evidence path opened, statuses checked against the
vocabulary) and a cross-thread coverage check. Sources read:

# SOURCES — residual-cambrian ledger draft (2026-07-10, revised same session; final independent verification pass 2026-07-11)

Final pass (2026-07-11): all 15 thread memos, the "Independent residual/Cambrian track" section of CURRENT-RESEARCH-DIRECTIONS.md, results/residual_core_and_absorption.md, and CODEX.md lines 440–462 were independently re-read in full; the milestone fork (residual branch 306–325 vs the duplicated 314–324 faithful/bridge branch) and the "RAD2 TRACK PARKED per owner steering" quote (milestone 326) were confirmed against the file; every evidence path cited in LEDGER.md was re-checked for existence on disk (memos, 11 python scripts, 10 gap scripts, 18 data files, 2 results files, 3 reference locations). Fixes applied in the final pass: status vocabulary normalized on rows 18–20 (bare `open` / `parked` per ground rules, scopes kept in claim text; row 19 set to `parked` per owner steering); frontier items 5–7 added (torsion-free-image extension beyond hereditary, non-simply-laced/species version, Cambrian-fiber Poincaré factorization follow-up).

Files read in full (repo-relative paths), one line each on what they contributed.
All evidence paths cited in LEDGER.md were existence-checked on disk (38 archive/2026-07-11-structural-reset/scripts/data/results paths + 3 reference paths + `results/rad2_core_copoints_qpa.md` + `archive/2026-07-11-structural-reset/scripts/python/nakayama_residual_dynamics.py`), and `lib/gap/residual_bridge_dynamics.g` header was inspected (it is the small-example residual-bridge computation harness; currently modified in the working tree, so it is not cited as a certificate in any row).

## Steering / index
- `archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md` — section "Independent residual/Cambrian track (2026-07-10)": memo index for the whole thread; owner steering 2026-07-10 20:57 JST parking the rad²-zero track; "do not extend sweep / do not run more sweeps / do not replace by torsion-saturation counts" directives; confirmation that core conjecture is not an OP route.
- `archive/2026-07-11-structural-reset/agents/codex/CODEX.md` (lines 415–462) — resolved the forked milestone numbering 306–325: residual-thread branch is 306=0917, 307=0931, 308=0943, 314=1001, 315=1010, 316=1036, 317=1200, 318=1213, 319=1320, 320=1545, 321=1600, 322=1615, 323=1908, 324=1918, 325=1930; the parallel branch (314=hereditary-faithful … 324=pretorsion-partner) is a different thread. Also confirmed memo one-line summaries match the memo files.

## Thread memos (all under archive/2026-07-11-structural-reset/agents/codex/)
- `2026-07-10-0917-residual-cambrian-projection.md` — definitions of partial/nabla, generator reduction, torsion overlap criterion, initial computational discovery (12,588 A2–A5 elements, D4 192), correction header pointing to absorption refutation, non-monotonicity facts.
- `2026-07-10-0931-linear-residual-cambrian-theorem.md` — independent linear-A_n proof (cutoff/Lehmer record-minimum), deflation/absorption consequences for that algebra, verification script names.
- `2026-07-10-0943-radical-square-zero-residual-pair.md` — head/tail stable residual pair theorem for all kQ/J² (no rep-finiteness), classical-iff-no-length-two-walk, rad²A3 minimal example (13 vs 12), commutative-square boundary data.
- `2026-07-10-1001-dynkin-residual-cambrian-theorem.md` — the main theorem in all simply-laced Dynkin types via two-branch BGP reflection recursion (R-)/(R+) + parabolic lemma (P); consequences list; 10,866 pairs / 21,732 branches verification.
- `2026-07-10-1010-residual-fiber-reciprocity.md` — fiber reciprocity theorem, H-polynomial transformation, rank-reversing fiber anti-isomorphism, alternating-A3 non-palindromic fiber counterexample, verification scope (12,588/2,514 + 192/50).
- `2026-07-10-1036-residual-absorption-counterexample.md` — refutation of both absorption laws: 5-object cyclic Nakayama + common-socle infinite family; surviving core-law conjecture; consolidated evidence pointers (181,104 classes etc.).
- `2026-07-10-1200-alternating-rejective-normalization.md` — rejective-subcategory + preradical (ec/ce) formulation; Iyama and Raggi et al. literature anchors; new corpus/Auslander/bowtie evidence; lollipop refutation of all residual-square OP refinements.
- `2026-07-10-1213-nakayama-residual-deflation-theorem.md` — Nakayama deflation theorem (interval model, record criterion, last-record reject); status update noting idempotence closed by 1320.
- `2026-07-10-1320-nakayama-residual-core-theorem.md` — full Nakayama core theorem: projected-reach formula, common-witness lemma, horizon-or-cap fixed criterion, torsion bracket, intersection-closure, (2,2) anti-exchange failure, abstract persistent-witness reduction (12)/(13), verification counts (181,104 + 1,827,758).
- `2026-07-10-1545-rad2-paired-separated-reduction.md` — separated-category folding theorem, one-sided simple asymmetry, rad²-zero deflation theorem, PSC reduction, transitive-triangle absorption counterexample, persistent-extreme audit counts.
- `2026-07-10-1600-rad2-residual-core-theorem.md` — projective-overlap descent lemma and completed rad²-zero core theorem; false torsion-saturation shortcut (A2, 20 torsion classes, 6 vs 5 cores).
- `2026-07-10-1615-linear-rad2-core-enumerator.md` — forbidden-word model, cubic H_n recurrence vs Pell-type T_n recurrence, exponential abundance of non-torsion cores; failed source-to-sink classification.
- `2026-07-10-1908-rad2-core-closure-system.md` — Ext-supported defect criterion (fixed-core classification) and intersection-closure theorem for all rep-finite rad²-zero; diagnostics on non-commuting torsion representatives.
- `2026-07-10-1918-linear-rad2-core-copoints.md` — n(n+1)/2 copoint theorem with interval indexing, cover-jump/anti-exchange obstruction, n≤8 verification, update noting D4 refutation.
- `2026-07-10-1930-rad2-copoint-root-counterexample.md` — D4 outfork counterexample (9 copoints vs 12 roots), exact table across 8 cases, root-cluster hypergraph proposal, cluster hypothesis (5) proved in 2 cases, hybrid QPA/Python architecture.
- `2026-07-10-cambrian-confirmed.md` — independent Fable-session computational confirmation (all A3/A4 orientations), corrected conventions (right weak order, F_v = inversion modules, prefix-truncation trap), equivalent largest-torsion-free-class form, proof targets T1–T3 (superseded by 1001).
- `2026-07-10-2223-pretorsion-residual-rigidity.md` (theorem section read in full) — residual-rigidity theorem: `partial(T)=F` or `nabla(F)=T` for a pretorsion theory forces zero overlap / ordinary torsion pair; consequence that every nonclassical stable residual pair is non-pretorsion (ledger row 21 and a dead-end entry). Memo is owned by the pretorsion thread.

## Results / data (existence verified; residual_core_and_absorption.md read in full)
- `results/residual_core_and_absorption.md` — consolidated absorption/core-law status table; confirms the 5-object counterexample values as QPA-exact; exact scopes for the generated-small (18 algebras / 888 classes per side, 12 fail absorption), cyclic-Nakayama sweep (278 algebras / 181,104 per side, 256 fail absorption, 0 core failures), corpus, Auslander-kx3, bowtie, and large-seed-case evidence rows; also names `archive/2026-07-11-structural-reset/scripts/python/nakayama_residual_dynamics.py` as the sweep driver.
- `results/rad2_core_copoints_qpa.md` — existence verified (cited by CODEX 325 as the copoint results page).
- `data/residual_bridge_d4_map.txt`, `data/residual_bridge_comm_square_torsion.txt`, `data/residual_bridge_generated_small.txt`, `data/residual_bridge_fiber_excess_test.txt`, `data/residual_bridge_auslander_kx3.txt`, `data/residual_bridge_bowtie_full.txt`, `data/residual_bridge_core_large_cases.txt`, `data/residual_core_corpus_seed1.txt`, `data/residual_core_corpus_seed2_pilot.txt`, `data/residual_persistent_mechanism_audit.txt`, `data/residual_rad2_separated_core_check.txt`, `data/nakayama_residual_record_theorem.txt`, `data/nakayama_residual_idempotence.txt`, `data/nakayama_residual_idempotence_linear.txt`, `data/rad2_linear_core_polynomial.txt`, `data/rad2_linear_core_copoints.txt`, `data/rad2_core_copoint_qpa.json`, `data/rad2_core_copoint_qpa_cache.json` — machine certificates cited in the ledger rows; existence verified on disk (contents not independently re-run).

## Scripts (existence verified, not executed)
- `archive/2026-07-11-structural-reset/scripts/python/residual_cambrian_fibers.py`, `residual_cambrian_d4.py`, `residual_reflection_recursion.py`, `residual_cambrian_reciprocity.py` — hereditary/Cambrian verifications.
- `archive/2026-07-11-structural-reset/scripts/python/nakayama_residual_records.py`, `nakayama_residual_idempotence.py`, `nakayama_residual_idempotence_linear.py` — Nakayama theorems.
- `archive/2026-07-11-structural-reset/scripts/python/rad2_linear_core_polynomial.py`, `rad2_linear_core_copoints.py`, `rad2_core_copoint_qpa.py`, `build_residual_core_corpus.py` — rad²-zero enumerator/copoint/corpus.
- `archive/2026-07-11-structural-reset/scripts/gap/residual_bridge_absorption_counterexample.g`, `residual_bridge_generated_small.g`, `residual_bridge_d4_map.g`, `residual_bridge_auslander_kx3.g`, `residual_bridge_bowtie_full.g`, `residual_bridge_fiber_excess_test.g`, `residual_bridge_mechanism_audit.g`, `residual_rad2_separated_core_check.g`, `residual_bridge_comm_square_torsion.g`, `residual_bridge_core_large_cases.g` — QPA-exact certifiers.

## References (existence verified; not read)
- `references/Oppermann_Reiten_Thomas-Quotient_Closed_Subcategories_of_Quiver_Representations/arxiv_2014-01-10.tex` — ORT source (dictionary, §11 torsion pairs).
- `references/Reading-Sortable_Elements_and_Cambrian_Lattices/` — Reading projection/anti-duality identities.
- `references/Iyama-Rejective_Subcategories/CHAIN.tex` — rejective-subcategory Prop 1.5.2.

## Proposed ledger changes

None — the ledger was seeded and consolidated in this same session (this note is provenance, not new mathematics).
