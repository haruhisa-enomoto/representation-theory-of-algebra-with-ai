Date: 2026-07-13 03:30 JST
Agent: claude
Type: computation

# Falsification probe on split skew-gentle algebras; first odd-characteristic OP verifications; GF(2) engine boundary

Independent OP campaign (session `claude-op-independent-20260713`),
counterexample track. Full summary and artifacts:
`results/op-invariance/skewgentle_split_op_probe.md` + paired data files;
scripts `experiments/op-invariance/skewgentle_split_op_probe.py`,
`experiments/op-invariance/gfp_exact_op_probe.py`; new shared library
`lib/python/subcat/qpa_closure.py` (+ `test_qpa_closure.py`, 4 tests).

## 1. A genuinely uncovered rep-finite class, probed

Skew-gentle (clannish) algebras had zero prior coverage in the repo (grep
audit 2026-07-13). Literature intake (exact sources, downloaded to
`references/items/papers/`): definition HZZ arXiv:2004.11136 Def. 1.3
(special loops, s² = s); the basic SPLIT presentation kQhat/Ihat with
signs from Labardini-Fragoso–Schroll–Valdivieso arXiv:2006.05836 §2.1
(binomial lifts at special middles, monomial lifts at ordinary middles;
sum/difference presentations isomorphic over any field by rescaling
minus-source arrows); rep-finiteness criterion: no bands and no
(p,p)-strings (Crawley-Boevey Functorial Filtrations II §3.8 + Geiß
arXiv:2307.10306 Thm 5.3, Garcia–Lavoué arXiv:2601.01744 Lemma 3.2).

Structural design facts derived and used (self-audited): an interior
special vertex forces its through-relation to be in I (gentle-pair axiom);
two specials whose connecting word is unblocked give a symmetric band
(rep-infinite); pure-commutativity cases collapse to poset incidence
algebras; mirror-symmetric data have A ≅ A^op (OP vacuous). The probe
family therefore mixes binomial + monomial lifts, blocks bands, keeps
Loewy length ≥ 3, and breaks mirror symmetry — landing outside monomial,
special biserial, gentle, incidence, rad²-zero, Nakayama, hereditary, and
Dynkin-quiver (DQ/DQ-F) classes and outside all recorded census scopes.

RESULT (round 1, GF(2), triple check `R_Q(A) = R_S(A) = R_Q(A^op)`):
five configs, n = 23, 27, 28, 36, 41 — ALL MATCH. No counterexample.

## 2. First odd-characteristic OP verifications; the engine boundary

Incident with a lesson: patching the census engine's GAP field to GF(3)
produces silent garbage — its downstream linear algebra (bit-packed rows,
rust profiler) is GF(2)-only; the tell was a violation of the D-duality
IDENTITY `R_S(A) = R_Q(A^op)`. Consequence: every OP verification recorded
in this thread to date is a GF(2) verification. For monomial algebras this
is harmless; for sign-bearing algebras odd characteristic was a fully
unprobed axis.

New capability: `subcat.qpa_closure` computes exact GF(p) triple profiles
(Horn rule masks from exact linear algebra; the S side via the dual-pairing
reformulation: joint kernel zero iff hom column spaces jointly span).
Anchors passed: hereditary D4 over GF(3) = reverse W(D4) Poincaré exactly;
comm_square over GF(2) = engine output exactly (independent implementation
agreement); internal duality identity checked in every run.

RESULT: `sg_line5_sp13` (n = 23) and `comm_square` satisfy OP over GF(3),
with profiles equal to their GF(2) profiles. These are, to my knowledge,
the first odd-characteristic OP verifications in the repo.

## 3. Round 2: ladder family

Commutative ladders CL_n (2×n grid incidence algebras; Escolar–Hiraoka
finite type iff n ≤ 4): CL_4's grid poset has 8 elements — outside the
|P| ≤ 6 incidence habitat of `2026-07-12-0848` — plus NON-TRANSITIVE
variants (one square commutative, another zero/half-zero: not incidence
algebras, not monomial, not SB). Results in
`data/op-invariance/skewgentle_split_op_probe_round2_ladders.json`
(CL_4 needed CAP raised beyond the engine default 60).

## Adversarial checklist pass

1. Direct-sum closure ✓ (engine + qpa_closure trace criterion). 2. Sides:
triple check includes `R_Q(A^op)`; `op_cfg` reverses relation words
(verified). 4. No refinement claimed. 5. Census-artifact rule: this is a
NEW-class falsification probe, not an extension of a closed census scope;
evidence labelled with exact configs and fields. 7. Scopes stated exactly.
8. Cited by filename.

## Proposed ledger changes

If the owner records this:
1. Annotate row 19 (umbrella evidence): "split skew-gentle probe: 5
   configs (n ≤ 41), mixed binomial/monomial, non-SB/non-incidence,
   OP-match over GF(2); sg_line5_sp13 and comm_square also over GF(3) via
   the exact GF(p) pipeline — first odd-characteristic verifications;
   ladder round 2 per its data file."
2. Record the tooling boundary: "the census engine is GF(2)-only; odd
   characteristic requires subcat.qpa_closure (exact GF(p))" — this is a
   standing trap for any future field-scope claim.
