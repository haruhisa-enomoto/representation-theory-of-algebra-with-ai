# Ledger seeding provenance

Date: 2026-07-11
Agent: claude
Type: handoff

LEDGER.md was seeded from the pre-reset corpus during the 2026-07 structural
reset: drafted from the sources below, then two independent adversarial
verification passes (every evidence path opened, statuses checked against the
vocabulary) and a cross-thread coverage check. Sources read:

# SOURCES — faithful-coefficient ledger draft (2026-07-10)

Every file consulted, with what it contributed. "Read" = full read; "checked" = existence/targeted grep only.

- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-2119-faithful-first-layer.md` (read) — FL1 definition, trace/reject reduction, Auslander one-vertex nonseparation, nine-case QPA table, the four refuted pointwise formulas, quotient-category/K_0 obstruction, AR-defect hypergraph proof target. Backbone of rows 5-13 and Frontier 1-2.
- `archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md` (read) — "Faithful coefficient track" section: owner framing of FL1 as the active broad target, canonical-test warning, hereditary-as-controls note; also the 2026-07-10 20:57 owner steering parking the rad2 track, and the 23:20 STOP note (pretorsion track only).
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-ringel-lift.md` (read) — Ringel-method lift attempt: defect formula, mechanism, REFUTATION of the (|C|, defect) joint statistic; "aggregate-only" doctrine. Rows 14, Frontier 3.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-hereditary-faithful-proved.md` (read) — hereditary faithful theorem (proof chain) + key Coxeter lemma with verification scope (A3-A5 exhaustive); tower status; Armstrong check flag. Rows 15-16, Frontier 4/6.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-schubert-faithful-geometry.md` (read) — Schubert dictionary, type-A smoothness classification proof, product formulas, D/E data with exact sweep scopes, OEIS A111537 bridge discovery, literature/priority notes. Rows 19-21, Frontier 5-7.
- `archive/2026-07-11-structural-reset/agents/chatgpt-briefing-addendum-2026-07-10.md` (read) — identifies the baby conjecture as Ringel's torsionless theorem (Theorem 1 + Corollary 1); poses the full-faithful-identity upgrade. Row 3.
- `archive/2026-07-11-structural-reset/agents/chatgpt-status-briefing-2026-07-10.md` (read) — context for the lattice layer (faithful normal form, localization, self-injective reduction), failure list item 4.5 (tau pointwise), open-problem ranking. Rows 1-4 corroboration.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0700-localization-theorem.md` (read) — localization theorem (bi-closure refinement <=> OP for all quotients; OP <=> faithful identity), two new rigidity failures. Row 2.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-0800-faithful-normal-form.md` (read) — faithful normal form lemma with proof, structure theorem, self-injective reduction, AR-duality e(A) reformulation, baby conjecture 6/6 verification + tau-refutation. Rows 1, 4, 23, 24.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-relative-geometries.md` (read) — relative geometries implementation, 5/6 relative isomorphism, D4 refutation (signatures {1x7,5} vs {1x7,4}), crystallized hereditary target. Row 9.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-hereditary-faithful.md` (read) — lemmas L1-L4 (incl. linear descent), final conjecture form F(r)=F(complement r), dead proof shapes D1/D2, owner's sincere-identity addendum (prop:sincere). Rows 15, 17, 18; dead ends.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-bridge-renewal-theorem.md` (read) — bridge Theorem 1 (renewal), bookkeeping reduction to Theorem 2, history theorem, cone characterization, bridge dead ends. Row 22; dead ends.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-cone-transfer-dp.md` (read) — formal gap closed (no OEIS reliance), threshold-scan DP, a(7)=199376 confirmation, insertion lemma, negatives. Row 22.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-riccati-uniformity.md` (read) — Riccati form, uniformity lemma, residual class alignment, grammar-search negative (superseded by the session-6 proof). Row 22 evidence chain; dead ends.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-12-bridge-theorem-proved.md` (read) — the bridge proof (first-failure partition, flux/W lemmas, telescoping), byproducts, owner-gated follow-ups. Row 22, Frontier 8.
- `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-minus-one-invariant.md` (read) — q=-1 invariant thread; determined OUT OF SCOPE for this ledger (separate closed thread; only tangential localization remark).
- `archive/2026-07-11-structural-reset/agents/codex/CODEX.md` (read lines ~400-462) — milestone entries for both forked numbering sequences 314-324; paper-update records (Sections 9, prop:sincere, thm:hereditaryfaithful, Schubert + bridge sections); cross-check of every memo summary used. Confirms the numbering fork; ledger cites filenames only.
- `results/faithful_second_coefficient_qpa.md` (read) — the FL1 verification table with conventions (GF(2)), per-case core sizes and coefficients, signature caveats. Row 6.
- `data/faithful_second_coefficient_qpa.json` (read: header + first ~2800 lines of 4702; A3-zigzag, D4, comm-square, lollipop, loop-two-exits, star-tail entries inspected) — machine-readable FL1 certificates (9 cases, 0 failures, GF(2), QPA oracle + Python closure); per-point outer-fringe/cone-boundary/AR flags backing rows 6, 9-13. Row 6 evidence.
- `experiments/faithful-coefficient/faithful_second_coefficient_qpa.py` (checked: existence) — the verifying hybrid QPA/Python script for row 6.
- `paper/op_invariance/op_theorem.tex` (checked: grep "faithful" hits) — contains the faithful/localization material (lem:faithful, thm:localization, prop:sincere, thm:hereditaryfaithful, Schubert + bridge sections per CODEX records); tex not audited line-by-line, and the working-tree copy has uncommitted modifications.
- `references/Ringel-Torsionless_Modules/` (checked: contains torsionless.pdf/.txt) — Ringel's torsionless note backing row 3.
- Glob sweeps: `results/faithful_*` (only the one results file exists), `data/faithful_*` (only the one JSON), `experiments/faithful-coefficient/faithful*` (only the one script); grep "faithful" across `archive/2026-07-11-structural-reset/agents/` used to locate all memos above.

Second independent pass (2026-07-11, this session): every primary source re-read in full (faithful-first-layer, CURRENT-RESEARCH-DIRECTIONS, ringel-lift, hereditary-faithful-proved, schubert-faithful-geometry, chatgpt-briefing-addendum, hereditary-faithful, 0800-faithful-normal-form, 0700-localization-theorem, relative-geometries, bridge-renewal-theorem, cone-transfer-dp, riccati-uniformity, bridge-theorem-proved, results/faithful_second_coefficient_qpa.md, JSON header); CODEX.md faithful-track milestones re-read (lines 400-462, both forks); paper labels re-grepped (prop:sincere, lem:faithful, lem:bruhatideal, thm:hereditaryfaithful, prop:schubertdict, thm:smoothclass, thm:productfaithful, thm:logident all present in op_theorem.tex); chatgpt-status-briefing open-problems section re-read (lines 100-229). All 24 rows confirmed against sources; three targeted edits made: paper path added to row 22 evidence, OEIS-submission + bipartite-max/linear-min data note added to Frontier 6, Frontier 9 housekeeping caveat added (Schubert/bridge verification scripts live only in session scratchpads, not the repo).

Final-pass verification (2026-07-11): all cited paths re-confirmed to exist (`references/Ringel-Torsionless_Modules/torsionless.pdf`, `paper/op_invariance/op_theorem.tex`, `archive/2026-07-11-structural-reset/agents/codex/2026-07-11-riccati-uniformity.md` included); `archive/2026-07-11-structural-reset/agents/chatgpt-status-briefing-2026-07-10.md` re-grepped to confirm the tau-pointwise item ("right size but wrong sets", item 4.5); `archive/2026-07-11-structural-reset/agents/codex/2026-07-10-minus-one-invariant.md` re-read (first 30 lines) and confirmed out of scope; CODEX.md lines 415-462 re-read confirming the forked 314-328 numbering (residual-track fork vs faithful/bridge fork) — the ledger cites filenames only.

## Proposed ledger changes

None — the ledger was seeded and consolidated in this same session (this note is provenance, not new mathematics).
