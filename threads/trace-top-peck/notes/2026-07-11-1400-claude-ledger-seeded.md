# Ledger seeding provenance

Date: 2026-07-11
Agent: claude
Type: handoff

LEDGER.md was seeded from the pre-reset corpus during the 2026-07 structural
reset: drafted from the sources below, then two independent adversarial
verification passes (every evidence path opened, statuses checked against the
vocabulary) and a cross-thread coverage check. Sources read:

# Sources read for trace-top-peck ledger

All paths repo-relative to C:/AI/subcat-research. "Read" = full or targeted read this session; existence of every cited path verified by Glob/Grep.

## Read in full or substantially

- archive/2026-07-11-structural-reset/agents/codex/CODEX.md (lines 1-233: Read These First index + Current Milestones 1-78) - milestone summaries 1-46 are the thread's spine; confirmed memo filename list; milestones 47+ are the wide-Sperner track (out of thread).
- archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md - "Active Thesis" (L_N, mu=|Coat|), "Current Priorities" 1-7 (owner's declared targets), "Completed Under This Agenda" 1-34 (thread claim inventory), "Working Policy" (pipeline canon, closed-scope do-not-rerun bullets), later-track owner steering (confirms thread is not the active agenda).
- archive/2026-07-11-structural-reset/agents/codex/OPEN-RESEARCH-DIRECTIONS.md - Core Problems 1-8, Verification Queue, Completed Verification Targets; source for Frontier rows and several dead ends; confirms lollipop theorem "not proved", length<=5 closures listed as the recorded closure boundary.
- results/lollipop_supersolvable_family.md - r=2..12 table, formulas, closed-set parametrization, mutual-dependency pattern (row 15).
- results/small_exact_peck_census.md - 11-case census table, NM-failure resolutions (rows 6, 7).
- results/broad_monomial_peck_census.md - 109-case census, interest counts, the two bowtie failure rows (rows 8, 9).
- results/counterexamples/README.md - bowtie quiver conventions.
- results/counterexamples/bowtie_cycle_rank_fail.md - certificate numbers incl. NM=True, dependency-acyclic (rows 8, 22).
- results/counterexamples/bowtie_cross_rank_fail.md - same for the cross bowtie.
- results/counterexamples/loop_tail_rank_fail.md - loop-tail certificate incl. NM failure 6->7 (row 20).
- results/bowtie_structural_analysis.md - Component A/B implication model, exact verification statement (row 10).
- results/length2_monomial_string_minimality_theorem.md - lower-bound lemma + endpoint reduction (rows 11, 12).
- results/length5_monomial_string_minimality_theorem.md - endpoint table v4a7/v5a6/v6a5, reduction restated, limitation section (row 12).
- results/loop_x2_trace_top.md - loop example semilattice masks, mu=1, Fac-prime (row 2).
- results/string_7_6_relation_variant_summary.md - 3-encoding mismatch table (row 3).
- results/gentle_6_4_verify.md - 14/400, rank polynomial match, mutual pair 13<->14 (row 4).
- results/exact_strong_sperner_normality_failures.md - GK k-family tables for both variants (row 7).
- results/loop_exit_rad3_fable.md - algebra C: 14/80, non-log-concave, CFY junction, GF(3) agreement (row 18).
- results/reversal_conjecture_check_fable.md - reversal test table, self-opposite bowtie argument (row 19).
- results/d4_fable_rank_check.md (first 60 lines) - 192/248 discrepancy, missing Y-generators (row 17).
- results/fable4_cycle_palindromy_and_bowtie_autopsy.md - pipeline NM/strong-Sperner correction, fresh scan scope, loop-tail naming, bowtie autopsy (rows 20, 21).
- results/minimal_monomial_counterexample_search_long_l6_v5a6_m11.md (header/summary of 512KB file) - l6 v5a6 scope + "no smaller counterexample" (row 13).
- results/component_a_realization_scan.md - 72 files/239 cases/0 matches (row 14).
- archive/2026-07-11-structural-reset/agents/codex/2026-05-26-1943-length6-v4-endpoint.md - l6 v4a7 closure, names remaining v5a6/v6a5 layers (row 13 caveat).
- archive/2026-07-11-structural-reset/agents/codex/2026-06-09-0820-lollipop-nonsupersolvable-peck.md - lollipop milestone, dimension-vector pattern, parametrization as proof skeleton (rows 15, 16).
- archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1600-balance-corrections-lollipop.md - checked whether "lollipops proved" closes row 16: it does NOT; BAL-3 proves balance (1/3-2/3) of the lollipop antimatroid, a different property in the (owner-closed) balance program.

## Targeted grep/skim only

- archive/2026-07-11-structural-reset/agents/quotient_convex_geometry_research_brief.html - grepped for Coat/mu/supersolv/Peck anchors; confirmed mu(N)=|Coat(L_N)| formula (sec 5), dependency criterion (sec 6), secs 6.4/7.6/7.7 content (rows 1, 3, 4).
- results/README.md, data/README.md, data/MANIFEST.md, archive/2026-07-11-structural-reset/scripts/README.md, .gitignore - index descriptions; confirmed l6_v5a6 JSON is 247M and gitignored; reproduction commands.
- archive/2026-07-11-structural-reset/agents/codex/2026-06-13-1304-chatgpt-takeover-report.md - grepped; confirms "initial length-6" wording (length-6 closure never written up as a theorem memo).
- Glob existence checks: all archive/2026-07-11-structural-reset/agents/codex/2026-05-25-*, 2026-05-26-*, 2026-06-* memos cited in CODEX.md milestones 1-46; archive/2026-07-11-structural-reset/scripts/python/{qpa_peck_pipeline, small_exact_peck_census, broad_monomial_peck_census, minimal_monomial_counterexample_search(_general,_long_relations), bowtie_structural_analysis, lollipop_supersolvable_family, loop_exit_rad3_fable, reversal_conjecture_check, d4_fable_rank_check, fable4_cycle_palindromy_and_bowtie_autopsy, component_a_realization_scan, loop_x2_trace_top, string_7_6_rank, gentle_6_4_verify}.py; data/{counterexamples/*.json, bowtie_structural_analysis, lollipop_supersolvable_family, loop_exit_rad3_fable, d4_fable_rank_check, reversal_conjecture_check, string_7_6_rank_*, loop_x2_trace_top, gentle_6_4_verify, small_exact_peck_census, broad_monomial_peck_census, component_a_*}.json; configs/counterexamples/*.json; results/minimal_monomial_counterexample_search_long_l6_{v3a4,v4a7,v5a6}_m11.md and ..._long_l5_v6a5_m11.md; references/Oppermann_Reiten_Thomas-Quotient_Closed_Subcategories_of_Quiver_Representations/arxiv_2014-01-10.tex (existence verified by Glob).

## Not read (out of thread, noted for scope boundaries)

- archive/2026-07-11-structural-reset/agents/bh_campaign_summary.html, archive/2026-07-11-structural-reset/agents/wide-sperner-status.md - successor campaigns; pointed to from Frontier 9 only.
- archive/2026-05-25-trace-top-reset/** - explicitly non-evidence per Working Policy.

## Proposed ledger changes

None — the ledger was seeded and consolidated in this same session (this note is provenance, not new mathematics).
