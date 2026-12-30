# Ledger seeding provenance

Date: 2026-07-11
Agent: claude
Type: handoff

LEDGER.md was seeded from the pre-reset corpus during the 2026-07 structural
reset: drafted from the sources below, then two independent adversarial
verification passes (every evidence path opened, statuses checked against the
vocabulary) and a cross-thread coverage check. Sources read:

# Sources read for bh-campaign LEDGER.md

All paths repo-relative to C:/AI/subcat-research. Every path cited in LEDGER.md was existence-checked via directory listings on 2026-07-10/11.

## Primary narrative sources
- archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html — the campaign consolidation (memos 172-179): conjectures U/BH/S/OP statements, evidence table, P1-P6, the wall, routes (i)-(iii), route (iii) death + palindromy question (July 9 update), artifacts/corrections log. Backbone of the ledger.
- archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md — UPDATE 2026-07-09 (self-injective palindromy REFUTED; new open question characterize palindromic R_A); priorities 3-6 (log-concavity known false, reversal/loop-tail warnings); completed-agenda items 30-34 (lollipop, D4 check, loop-exit C, reversal refutation, fable4 follow-up) with their evidence paths.
- archive/2026-07-11-structural-reset/agents/fable4.md — BH conjecture origin (a_k >= a_{N-k}, direction data across all asymmetric polynomials, claw non-realizability, shadow-minus-kill mechanism); component-A closed form; Fac-component multiplicativity; Fable proof pieces on d(S) = outdeg(S) (Theorems 1-4 incl. Boolean Moebius top theorem) and the two impossibility remarks; claimed level-0/1/2 symmetry consequence (flagged in ledger row 27).
- archive/2026-07-11-structural-reset/agents/codex/CODEX.md (lines 266-285 read) — milestone numbering map 170-189: memo 172 = cube-rank-attack, 173 = bh-dichotomy, 174 = owner Gottwald-attribution correction (no file), 175-178 = the BH session memos, 179 = owner check-in/park decision (no file, line 275), 183 = conjecture S census, 184-185 = fibration/LS.

## BH-campaign session memos (memos 172-179 and 184-185 by filename)
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2100-cube-rank-attack.md — 56 cube vertices unimodal, step-lemma refuted (30/92 edges), BH conjecture born, feasible-vs-closed reformulation; rank_cube_attack.py.
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-2300-bh-dichotomy.md — abstract/module dichotomy census (64/485 BH failures vs 0/3873 module), V-poset, common-top principle proof, distributive structure theorem (pre-Gottwald-attribution).
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0100-bh-violator-calculus.md — P3 mirror dominance proof, P4 free-element cancellation proof, P6 bowtie dissection, overlap obstruction (sec. 5).
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0300-unimodality-landscape.md — 6/485 non-unimodal abstract geometries, Stanton/fence literature position, Gottwald firewall; contains the WRONG width-2 string claim (corrected next memo).
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0600-width2-structure.md — width correction (top-length-<=-2 class), P2 maximal-element law proof, uncorrected deletion recursion (superseded), self-injective conjecture-let (later refuted), fence non-realizability assessment.
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-0900-recursion-corrected.md — P5 corrected two-minor recursion with exact bowtie verification, traced-filter reformulation, minor-escape obstruction, routes (i)-(iii).
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-1500-socle-fibration.md — fibration lemma proof (route (iv)), Conjecture LS proposed (42/42 fibers).
- archive/2026-07-11-structural-reset/agents/codex/2026-07-07-1700-ls-refuted.md — LS refuted by loop-exit C (4/20 fibers non-palindromic); fibration lemma survives, verified on 5 socle steps; corrected route (iv).

## Refutation / counterexample sources
- archive/2026-07-11-structural-reset/agents/codex/2026-07-09-0000-selfinjective-refuted.md — route (iii) dead: 9/14 self-injective non-palindromic (Brauer profile, fd_binomial_00017 n=21); P1 scare resolved; palindromic/non-palindromic algebra lists; 14/14 U+BH by-product.
- archive/2026-07-11-structural-reset/agents/codex/2026-06-13-0147-loop-tail-palindromy-failure.md — loop-tail counterexample memo (quiver, relations, exact stats, artifact paths).
- results/fable4_cycle_palindromy_and_bowtie_autopsy.md — fresh-scan scope (298 certified cases, 100 exact), all named palindromy failures with polynomials, bowtie component autopsy tables, singleton closures.
- results/counterexamples/README.md — index of the standalone counterexample outputs; bowtie quiver/relations.
- results/counterexamples/bowtie_cycle_rank_fail.md — certificate data: 11 indecs, 126 closed sets, full flag table (SS via NM true, Peck false).
- results/counterexamples/bowtie_cross_rank_fail.md — second bowtie, same polynomial, different relation case.
- results/counterexamples/loop_tail_rank_fail.md — certificate data: 14 indecs, 190 closed sets, NM failure at rank 6->7, Greene-Kleitman SS.
- results/loop_exit_rad3_fable.md — log-concavity failure certificate for C (exact failure indices 3^2 = 9 < 10 at ranks 2/12), 14 indecs, 80 closed sets, module table.
- archive/2026-07-11-structural-reset/agents/codex/2026-07-09-1146-middle-peak-failure.md — middle-peak refutation: 48/354 weak failures, witness general_m3_00131 (N=60, a_28 > a_30), data file list, hierarchy interpretation.

## Census / supporting result files
- results/conjecture_s_census.md — Conjecture S statement + census scope (1416 deduped + 58 GK exact incl. 56 cube vertices), NM-failure population (171 + 7), the two stored NM-verdict conflicts (general_m4_00230/00250), scripts used.
- results/bowtie_structural_analysis.md (existence-checked; content summarized via fable4 autopsy and CODEX milestone 8) — component decomposition evidence for P6.
- results/lollipop_supersolvable_family.md (existence-checked; content per CURRENT-RESEARCH-DIRECTIONS item 30) — lollipop NM-failure/Peck family, r = 2..12.
- results/reversal_conjecture_check_fable.md (existence-checked; content per CURRENT-RESEARCH-DIRECTIONS item 33) — reversal-formula refutation runs.
- results/d4_fable_rank_check.md (existence-checked; content per CURRENT-RESEARCH-DIRECTIONS item 31) — D4 248-count polynomial not reproduced.
- results/length5_monomial_string_minimality_theorem.md (existence-checked; content per CURRENT-RESEARCH-DIRECTIONS items 13/19/22/25) — bowtie minimality closure cited in ledger row 18.

## Scoping / cross-thread checks
- archive/2026-07-11-structural-reset/agents/codex/2026-07-09-1600-op-invariance.md (first 30 lines) — confirmed Conjecture OP is a separate campaign (32/32 evidence, ORT known case); cited only as frontier pointer.
- archive/2026-07-11-structural-reset/agents/op-conjecture-briefing.md (first 15 lines) — confirmed OP has its own self-contained briefing/thread.
- archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0910-split-projective-down-degree.md (first 40 lines) — checked that Conjecture SP (down-degree) is the T_D-thread's object, distinct from fable4's d(S) = outdeg(S); not merged into this ledger.

## Existence checks (listings only, no content)
- Directory listings: archive/2026-07-11-structural-reset/agents/, archive/2026-07-11-structural-reset/agents/codex/, results/, results/counterexamples/, data/, data/counterexamples/, configs/counterexamples/, archive/2026-07-11-structural-reset/scripts/python/, references/.
- data/counterexamples/{bowtie_cycle,bowtie_cross,loop_tail}_rank_fail.json; configs/counterexamples/ same three; data/bowtie_structural_analysis.json; data/fable4_cycle_palindromy_and_bowtie_autopsy.json; data/systematic_gentle_rank_v1..v4_connected_gentle_rank_le4_connected_2026-07-09.json.
- archive/2026-07-11-structural-reset/scripts/python/{rank_cube_attack,conjecture_s_census,sperner_check_sage,selfinjective_palindromy_sweep,qpa_pipeline_lib,qpa_peck_pipeline}.py (also grepped selfinjective_palindromy_sweep.py and rank_cube_attack.py for output paths: no dedicated data/ result file for the self-injective sweep or the cube attack; memos are the record).
- archive/2026-07-11-structural-reset/scripts/python/{broad_monomial_peck_census,bowtie_structural_analysis,reversal_conjecture_check,loop_exit_rad3_fable,lollipop_supersolvable_family,fable4_cycle_palindromy_and_bowtie_autopsy,minimal_monomial_counterexample_search*}.py — identified by grep as the verifying scripts for the refuted rows (fable4_cycle_palindromy_and_bowtie_autopsy.py regenerates the named loop-tail standalone case).
- references/Oppermann_Reiten_Thomas-Quotient_Closed_Subcategories_of_Quiver_Representations/; references/Gottwald-The_Lattice_of_Subobject_Closed_Subcategories_and_Colocal_Type/.

## Proposed ledger changes

None — the ledger was seeded and consolidated in this same session (this note is provenance, not new mathematics).
