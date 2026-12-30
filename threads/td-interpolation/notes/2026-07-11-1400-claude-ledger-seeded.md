# Ledger seeding provenance

Date: 2026-07-11
Agent: claude
Type: handoff

LEDGER.md was seeded from the pre-reset corpus during the 2026-07 structural
reset: drafted from the sources below, then two independent adversarial
verification passes (every evidence path opened, statuses checked against the
vocabulary) and a cross-thread coverage check. Sources read:

# Sources read for td-interpolation ledger

All paths repo-relative to C:/AI/subcat-research. Every path cited in LEDGER.md was existence-checked via Glob/PowerShell on 2026-07-10/11.

## Read in full
- `archive/2026-07-11-structural-reset/agents/exact_structure_interpolation_summary.html` — primary consolidated brief (memos 79–84): setting/conventions, L1–L6/P5, evidence base (286 lattices), faithfulness/fragility/copoint-splitting verifications with counts, no-normal-form theorem, R1–R3/E1–E2 escape calculus (176/176), D-brick/J-A/J-S/J-P/Lemma G + J-C/J-B/J-C′ refutations, Theorem S1 + 53,605-cover census, corrections log (§8), open problems (§9), artifact map (§10). Backbone of ledger rows 1–30, 43 and several Dead ends.
- `archive/2026-07-11-structural-reset/agents/sp_theorem_skeleton.html` — Theorem SP statement, Lemmas 1–6 (proved), Open Lemma A (543,858 verified configs; principal case proved) and Open Lemma B (53,689 verified; 6,001 counterexamples without the containment condition), assembly, endpoint attributions. Rows 31–41.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md` — founding memo ("memo 79"): framework, L1–L6/P5 proofs, findings F1–F6, A4 orientation sweep refutation of per-junction laws, copoint splitting discovery, owner's no-CFY instruction. Rows 1–6, 8–16, 43; Dead ends 1, 3, 4.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1510-final-reductions-and-assessment.md` — exact statements of the (T2)/(S1) residual configurations, R-A/R-B/R-C reductions, "the wall, named", 543,858-config verification count. Rows 39–40; Frontier 1.

## Read as CODEX.md index entries (full one-line summaries; memo files existence-verified by Glob)
- `archive/2026-07-11-structural-reset/agents/codex/CODEX.md` — chronology/index; resolved "memos 79–84, 86–98, 130, 161" to filenames (numbering is forked: two parallel sequences share numbers 78–98; all citations resolved by filename). Entries read in full for: 79/80/81/82/83/84/85 (T_D arc), 86/87/88/89/90/91 (SP setup + lemma-key + firing lemmas + AE-ex reduction + skeleton), 92–98 (Lemma A sessions), 130 (`2026-07-04-1800-lemma-a-fresh-assault.md`), 161 (`2026-07-06-0500-three-shadows.md`), plus 127–129, 136, 151, 156, 158, 179–180 (checked and excluded as other-thread content).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2240-relative-copoint-theorem.md` — R1–R3, tower depths (via index entry; cited for rows 17, 19).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0605-escape-calculus-verified.md` — E1/E2, 176/176 pipeline (row 20).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0640-dbrick-cji-classification.md` — D-bricks, J-A, J-S, J-P (rows 21–22).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0716-gap-lemma-and-cji-refutations.md` — Lemma G, J-C/J-B/J-C′ refutations, J-B″ (rows 23–26).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0740-sd-assembly-s1.md` — Theorem S1 + cover census (rows 29–30).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0910-split-projective-down-degree.md` — SP conjecture adoption, 21,544-pair verification, no-single-removal subtlety (row 31; Dead end).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0935-sp-proof-campaign.md` — SP decomposition L-a/L-0/L-b*, refuted intermediate lemmas with counts (rows 35, 41; Dead ends).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1000-lemma-key-l0-proved.md` — Lemma KEY, L-0′, 75,221/75,221 (rows 33–34).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1010-extreme-firing-lemmas.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1035-ae-ex-reduction.md` — A1/A2′, column avoidance, NF gap→NF′ (row 36; Dead end).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1105-collision-principal-case.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1130-lemma-a-cover-reduction.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1200-stable-normal-form.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1240-trace-pumping.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1330-squeeze-and-cbar.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1420-sandwich-dichotomy.md` — Lemma A proved cases + Q2 + tors-end independent reproof (rows 32, 37, 39).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1800-lemma-a-fresh-assault.md` — S-a/S-b, engine diagnosis, imported-tools verdict, pivot recommendation (rows 39, 42 context; Dead ends).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0500-three-shadows.md` — tool ports, T2 (k,d)→(k−1,d−1) reduction, Lemma-A-true prediction (row 42; Frontier 1).

## Steering / status sources
- `archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md` (lines ~345–460) — T_D thread charter and standing constraints (no CFY, defect calculus required); owner steering 2026-07-03 (frozen evidence base, general theory only); 2026-07-03 note "SP/Lemma-A residue parked, not abandoned"; CONSOLIDATED MAP 2026-07-04: "Theorem SP proved except two 5-line configurations + Lemma B ... PARKED HARD NUT"; owner-declined directions list; 2026-07-05 pivot to the relative program. Thread Status line, Frontier constraints, Dead ends 1–2.
- `archive/2026-07-11-structural-reset/agents/chatgpt-briefing-addendum-2026-07-10.md` — grepped for T_D/SP content: none (confirms no post-07-06 developments in this thread).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-hereditary-faithful-proved.md`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-hereditary-faithful.md` — headers checked: "faithful identity" is Coxeter/OP-thread material, NOT T_D faithfulness; excluded.

## Data / scripts (existence-verified; contents not re-run)
- `results/exact_structure_interpolation_small.md` — per-algebra tables (size/graded/SD/JI/MI per wall-subset), conventions line (right modules, GF(2)); read first ~80 lines.
- `data/exact_structure_interpolation_small.json`, `data/loop_rad2_interpolation.json`, `data/relative_copoint_analysis.json`, `data/relative_copoint_local.json` — certificate data for rows 8–9, 11, 13–17, 19–20, 24–25, 27, 43.
- `archive/2026-07-11-structural-reset/scripts/python/exact_structure_interpolation_small.py`, `archive/2026-07-11-structural-reset/scripts/python/relative_copoint_analysis.py`, `archive/2026-07-11-structural-reset/scripts/python/relative_copoint_local.py`, `archive/2026-07-11-structural-reset/scripts/python/loop_rad2_interpolation.py` — verifying scripts for the above.

## Notes for verifiers
- The SP-campaign verification counts (21,544 / 75,221 / 543,858 / 53,689 / 6,001 / 7,559-of-7,572 / 40 witnesses) come from the skeleton + memos; the skeleton says these live in `archive/2026-07-11-structural-reset/scripts/python/relative_copoint_local.py`, "inline verifications in the 3 July transcript", and "data files under data/" — no single dedicated certificate file was identified for them.
- "Memo 130" in the thread scope resolves to `archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1800-lemma-a-fresh-assault.md` (CODEX.md entry 130); no ≥314 duplicated-milestone references were needed for this thread.

## Proposed ledger changes

None — the ledger was seeded and consolidated in this same session (this note is provenance, not new mathematics).
