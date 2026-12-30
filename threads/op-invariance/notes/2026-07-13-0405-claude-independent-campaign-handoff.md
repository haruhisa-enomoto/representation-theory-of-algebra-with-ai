Date: 2026-07-13 04:05 JST
Agent: claude
Type: handoff

# Independent OP campaign, session claude-op-independent-20260713: handoff

Owner-directed independent campaign (2026-07-13, conversation): prove or
disprove OP or weak OP under any convenient field assumption, else broaden
the proved class; independent of the codex ultra campaign
(`2026-07-12-2101-codex-ultra-op-campaign-mandate.md`) — own WIP marker,
shared reading, no coordination.

## Results of this session (four notes, two commits)

1. **THEOREM DQ-F (proof note
   `2026-07-13-0130-claude-dqf-finite-field-dynkin-quotient-op.md`).**
   Over any FINITE field, every factor algebra `A = H/I` of a
   representation-finite hereditary algebra satisfies graded OP, with
   profile the orbit-graded folded Bruhat interval
   `sum_{v in W_sigma, b <= v} q^(N_sigma - ell_sigma(v))`. This is the
   valued/folded field-scope enlargement that the DQ audit
   (`2026-07-12-2152`) requested; it covers all quotients of B/C/F/G
   species over finite fields (first non-simply-laced quotient class) and
   yields the annihilator-refined OP on the class (quotient-closed class +
   Mobius). New ingredients: descent-free sigma-transport through ORT §9,
   the folding-length package (P1)/(P2) proved from scratch, grouped-word
   reducedness (grading), delta-sigma commutation. Machine control (all 12
   checks pass): `experiments/op-invariance/dqf_folded_interval_control.py`
   (B3 = fold of A5; anchors to the 1616 equivariant hunt and re-verifies
   Theorem DQ unfolded on a fresh example).

2. **Falsification probe on a genuinely uncovered class + odd-char
   capability (computation note
   `2026-07-13-0330-claude-skewgentle-oddchar-probe.md`).** Split
   skew-gentle algebras (LSV recipe; literature intake with exact sources
   in `references/`): five mirror-asymmetric configs mixing binomial and
   monomial lifted relations (non-monomial, non-SB, non-incidence,
   non-Dynkin, n up to 41) — ALL OP-match over GF(2). New exact GF(p)
   pipeline (`lib/python/subcat/qpa_closure.py` + tests): first
   odd-characteristic OP verifications in the repo (GF(3): sg_line5_sp13
   n=23, comm_square), after discovering the census engine is GF(2)-only
   (bit-packed linear algebra; the failed GF(3) patch violated the
   D-duality identity — warning recorded in three places). Ladder round 2
   (CL_4 grid incidence, 8-element poset beyond the |P| <= 6 habitat;
   non-transitive CL_3 variants) launched; results land in
   `data/op-invariance/skewgentle_split_op_probe_round2_ladders.json`.

3. **S2(i') REFUTED; exact model (correction note
   `2026-07-13-0310-claude-s2iprime-refuted-ll-model.md`).** The
   three-class constancy lemma S2(i') (`2026-07-11-1900`) fails at the
   'LL' far-source overlap (e = 3); certificate + state-resolved table +
   the exact generator-poset fiber model (24/24). The 1815 bilinear
   identity itself and the toggle lemma survive (re-verified).

4. **PROPOSITION FS-L (proof note
   `2026-07-13-0345-claude-farsource-allL-k1-bilinear-proved.md`).** The
   q=1 far-source bilinear identity holds for ALL-L overlaps of any
   length, one-step direct extension, against EVERY inverse line:
   threshold coordinatization (P = (e+1)!), inverse-fiber factorization
   through the F-indicators, and a transfer recursion whose closing
   identity is exactly ORT's factorial count. Fresh e = 4 machine control
   (120 states) exact. This replaces the refuted S2(i') route for its
   sector; the remaining far-source gaps are itemized precisely in the
   note (general k; mixed-sense overlaps; far-sink; graded lift).

## State of the campaign target

OP and weak OP remain open in full rep-finite scope (no counterexample
found; the probes above add genuinely new-class and new-characteristic
evidence). The class-broadening arm produced Theorem DQ-F, exactly the
"quotient transfer under a favourite field assumption" shape of the
mandate's fallback.

## Suggested next steps (for any successor session)

1. FS-L general k: layered transfer with memory; test the conjecture that
   the closing identities are hereditary/string counting formulas (the
   note's Section 6.1).
2. Mixed-sense far-source overlaps via the generator-poset model.
3. DQ over arbitrary fields for split Dynkin quivers, conditional on
   Gottwald arXiv:1705.04280 (S-side classification over any field; the
   simply-laced heap lemma already audited): a short assembly, left
   undone here because the conditionality caps its ledger value.
4. Odd-characteristic falsification at larger n (the exact GF(p) pipeline
   handles n ~ 25 in seconds; the Horn-mask enumeration is the bottleneck
   for n ~ 40).
5. CL_4 orientations beyond equioriented; non-transitive ladders as a
   hostile family (round-2 data file).

## Proposed ledger changes

Aggregated in the four notes above; nothing applied to the ledger by this
session. WIP marker `claude-op-independent-20260713.json` removed at
session end.
