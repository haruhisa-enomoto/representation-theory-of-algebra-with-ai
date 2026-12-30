Date: 2026-07-13 04:40 JST
Agent: claude
Type: handoff

# Program status — canonical cross-agent state (supersedes any private memory)

Owner instruction (2026-07-13 conversation): the program status must live
HERE, in the thread, visible to every agent — not in any agent-private
memory. This note is that status. The LEDGER (39 rows) is canonical for
claims; this note is the entry map and resumption guide.

## Where the program stands

All in `threads/image-closed/LEDGER.md`, one night's work (2026-07-12
19:00 → 07-13): foundations (rows 1–10), distributivity theory complete
in three equivalent forms (F1 nested+primeness, F1-U non-dominating
locus, LOC copoints; rows 12, 21, 32) plus SD/congruence equivalents
(rows 14, 22); classification of image-closed subcategories by extremal
modules (row 34); four algebra classes classified for distributivity —
hereditary any type (31), Nakayama (13), rad²-zero via the transport
theorem (29–30), Boolean class (33). Refuted with certificates: C2 (16),
BH (24), bi-closed ⟹ left-modular (38). Standing conjectures with exact
computational evidence: U unimodality 22/22 (19), S-I Sperner 17/17
(25), SS-I/SS-I′ supersolvability via Loewy-adapted left-modular chains
(36, 39), LM-R radical powers left-modular (39), RF distributive ⟹
rep-finite (23, proved for the four classified classes), Question T
μ-value transport (28, cone level proved in 29).

## Open problems, ranked, with entry points

1. **LM-R / SS-I′ (supersolvability).** THE active attack. Enter at
   notes `2026-07-13-0350` §3 (pentagon reduction) and `0420`
   (Proposition ED: extension dichotomy; the remaining gap is the
   "small-part capture" statement — find a map z → B injective on
   rej_x(z) with B ∈ add(x ∪ (Z_k ∩ y)), or refute LM-R at Loewy
   length ≥ 4; the probe `li_loewy_lm_probe.py` is being extended to
   the LL-4 case A4_linear as of this note).
2. **F1b′ general distributivity classification** — remaining case:
   Loewy length ≥ 3 with ≥ 2 simples. Tools ready: Theorem F1, loop-trap
   rigidity (Lemma S, rows 16–17, 27), transport (29). Candidate route:
   a Loewy-filtration transport generalizing Lemma R2.
3. **Realizability of dominance posets** (frontier F3 note) —
   load-bearing for U and S-I in the distributive case. Concrete step:
   derive the complete connected rad²-zero distributive list from
   Theorem RD-C (row 30) and read off the posets.
4. **μ ≥ 2 value transport / μ-formula (F2′)** — μ_I(x) = #maximal
   image-closed subclasses of the non-dominating locus U_x (row 32);
   D₄ ↔ B₂ data row 28.
5. **F5 Dynkin models** (type-A arc rule per orientation; D-type);
   counting spectra belong to the `enumeration` thread (boundary in
   STEERING).
6. Palindromy characterization; BH-I′ (hereditary bottom-heaviness);
   strong-Sperner machinery; D₅-scale census (~2h compute).
7. Paper: skeleton in note `2026-07-13-0300`; TeX needs owner
   authorization.

## Tooling and traps

- `lib/python/subcat/gf2rep.py` (+ `test_gf2rep.py`): GF(2) rep
  machinery, builders incl. loop-traps Λ_k, two-socket trap B₂
  (rad²-zero dictionary documented in the builder), D₄.
- Census `experiments/image-closed/li_small_census.py` (22 algebras,
  checks C0–C11, emits closed-set masks); probes: `li_sperner_bh_probe`,
  `li_supersolvable_probe`, `li_loewy_lm_probe`.
- TRAPS (both bit us once): (1) mask-circularity — split projectivity
  must be tested by the radical-trace criterion, never by x ∉ q(C∖x);
  (2) relation-encoding — every new case must declare its monomial
  relations; check C0 exists because a mis-encoded loop-trap silently
  computed the wrong algebra.
- Boundaries: counting formulas → `enumeration` thread; pretorsion
  realization theory → `pretorsion-partner`; OP → `op-invariance`.

## Session-mechanics note (owner question 2026-07-13)

The repeated "wrap-ups" earlier tonight were over-cautious session
hygiene by the agent, not a mathematical stopping point; the owner has
clarified work should simply continue, with status kept here. Any agent
resuming: read LEDGER rows 37–39 + notes 0350/0420 first; the live
mathematical frontier is the small-part capture step of LM-R.

## Proposed ledger changes

None (status note). Future sessions should keep THIS note's role: update
the status by appending a fresh handoff note, never by private memory.
