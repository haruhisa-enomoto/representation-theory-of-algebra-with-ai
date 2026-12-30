# Ledger seeding provenance

Date: 2026-07-11
Agent: claude
Type: handoff

LEDGER.md was seeded from the pre-reset corpus during the 2026-07 structural
reset: drafted from the sources below, then two independent adversarial
verification passes (every evidence path opened, statuses checked against the
vocabulary) and a cross-thread coverage check. Sources read:

# Sources read for the pretorsion-partner ledger

All paths repo-relative to C:/AI/subcat-research; existence of every cited path verified 2026-07-10 and independently re-verified 2026-07-11 (second pass: all census counts re-read directly from the JSON certificates; JSON schema keys confirmed as schema/generated_at/criterion/cases with per-case pretorsion_pairs, stable_pairs, partner_relation, statistics, canonical_head_tail_pair; 9 case names and PT/stable counts match the memos exactly; CFY tex appendix line 202 confirms the kA2 census + three A3 orientation lattices; FFG bibitems confirmed).

- archive/2026-07-11-structural-reset/agents/codex/2026-07-12-pretorsion-partner-theorem.md — primary source: Theorem A (exact criterion) with proof skeleton, first censuses (A2-A4), phi(T) definition, Galois identities, open list; carries the authoritative QPA-audit correction banner (Catalan claim withdrawn, principal-up-set claim withdrawn, scratchpad script missing). Chronologically FIRST despite the 07-12 prefix.
- archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2223-pretorsion-residual-rigidity.md — independent re-derivation of the criterion (relative kernel/cokernel form), three-layer flag, residual-rigidity theorem + consequences (rows 3-8), corrections to the partner memo, five-case QPA audit table, extra-minimal-pair certificate.
- archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2320-pretorsion-refactor-handoff.md — stop/handoff memo: owner stop status, consolidated proved-vs-conjectural inventory, exact ten-case census table, Bell projection conjecture and its succession-rule evidence, refactor notes and reproduction commands. Basis for thread Status and Frontier item 0.
- archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md — "STOP FOR REFACTOR" owner note, thread framing, owner constraint "no more rad2 family enumeration", declared next broad target (intersection-closure).
- archive/2026-07-11-structural-reset/agents/codex/OPEN-RESEARCH-DIRECTIONS.md — Core Problem 0 "Pretorsion partner problem (paused for refactor)" wording; confirms Frontier priority 1 and 3.
- archive/2026-07-11-structural-reset/agents/codex/CODEX.md (lines 435-461 read) — milestone entries: forked numbering resolved ("324" second-fork = partner memo; 327 = rigidity memo; 328 = handoff memo; first-fork 324 = unrelated rad2-copoints memo); one-paragraph summaries cross-checked against the memos.
- archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1200-cfy-correction.md — CFY background (L_t(A)=L_Q(A), arXiv:2511.19223, Thm 4.4/4.7) and the standing owner instruction "do not pursue the quiver-free CFY dichotomy" (memo 79 provenance).
- results/pretorsion_residual_qpa.md — nine-case exact census table (counts, stable/pretorsion overlap 0, partner intersection-closure yes/yes, |im phi|, principal-partner-sets no, rad2 head-tail flags); generated 2026-07-10T22:57 JST.
- results/pretorsion_residual_qpa_a5_linear.md — the separate A5 linear row (38227 pretorsion theories, 720 Q/S classes, |im phi|=203).
- results/pretorsion_phi_type_a.md — Bell table (2,5,15,52,203 = B_2..B_6), succession-rule evidence statement, negative diagnostics (vincular, cycle-partition).
- data/pretorsion_residual_qpa.json — machine-readable certificates (structure inspected: schema/criterion/cases with full pair masks, partner_relation, canonical_head_tail_pair per case; 9 cases confirmed by name).
- data/pretorsion_residual_qpa_a5_linear.json — same schema, A5_linear_hereditary only (existence + structure checked).
- experiments/pretorsion-partner/pretorsion_residual_qpa.py — header + CASES read: QPA computes indecs/closures/traces/rejects/residual supports, Python tests pairs by the criterion; confirms the 10 case definitions (incl. A3_linear_rad2, lollipop_rad3, commutative square).
- experiments/pretorsion-partner/pretorsion_phi_type_a.py — header read: converts QPA masks to ORT permutation coordinates (via residual_cambrian_fibers) and compares im(phi) with Bell permutation classes.
- references/Campanini_Fedele_Yildirim-Lattices_of_Pretorsion_Classes/CampaniniFedeleYildirim.tex — grepped: confirms FFG citation, pretorsion-theory definition, appendix building pretorsion theories from L_t × L_tf and the kA2 census claim (literature anchor for A2 = 17).
- archive/2026-07-11-structural-reset/agents/chatgpt-briefing-addendum-2026-07-10.md — grepped for pretorsion/partner: no matches (thread not covered there).
- archive/2026-07-11-structural-reset/agents/codex/2026-07-12-* siblings (fibsum/boundary-coupling/ort-dictionary/lock1/lock3/network-calculus/bridge-theorem) — grepped: zero pretorsion/partner/CFY/Bell mentions; they belong to the separate bridge/locks campaign and were excluded.
- Negative existence check: scratchpad/pretorsion2.py (cited by the partner memo) confirmed ABSENT from the repo (no scratchpad/ directory exists; re-confirmed 2026-07-11).
- .gitignore — checked: its "pretorsion" match is only the ignore rule for references/Campanini-Fedele-Building_Pretorsion/; that reference folder exists on disk but is untracked, so the ledger cites only the tracked Campanini_Fedele_Yildirim tex as the literature anchor.
- data/MANIFEST.md — grepped: no pretorsion entries (the pretorsion data files are not yet manifest-listed; flagged for the refactor crew, not a ledger claim).

## Proposed ledger changes

None — the ledger was seeded and consolidated in this same session (this note is provenance, not new mathematics).
