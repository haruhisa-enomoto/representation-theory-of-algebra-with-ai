Date: 2026-07-16T23:39:53+09:00
Agent: codex
Type: computation
Campaign: merged-op-mechanism-selection
Strand: valid-mesh-falsification
Related strands: mesh reciprocity, realizability, canonical-D4

# The fixed hostile valid-mesh cap finishes with no counterexample

## Outcome

The support computation fixed in
`2026-07-16-230543-valid-mesh-falsification-cap-freeze.md` finished without a
reciprocity failure in any of its three declared sectors.  The unvalued
six-vertex run stopped at the predeclared specimen cap rather than exhausting
all translation classes, so this is falsification evidence and not a
six-vertex theorem.

1. **Unvalued `n=6`.**  The deterministic symmetry-reduced stream processed
   exactly 2,000,000 canonical valid translation quivers.  Of these, 256,046
   had unimodular mesh matrix and were checked by the exact complementary-
   basis/Hom-matrix predicate for `K` and `K^T`; there were zero profile
   failures.  The stream completed 54 of 65 translation classes and then
   processed 30,696 specimens of class 54.  Its exact stream hash is
   `6d96e47113e0e4535063a5bdb5ef50e04cc12baf0d4c711a75362ff889807e4b`.
2. **Valued sample.**  Fixed seed `20260717` produced 2,000 distinct genuinely
   valued valid specimens in 2,442 raw trials, with vertex count at most 11.
   The deleted-ladder profiles agreed with formal valued reversal in every
   terminating case, and there were no nonterminating specimens on either
   shore.  The aggregate profile hash is
   `b6110b0853f3d0672c3e2f2e05a37d6ee03fc99684e8e951c3c1a4410b4e8372`.
3. **Periodic family.**  For `Z A_m/<tau^r>` with `m in {2,3,4}`,
   `1<=r<=6`, and `mr<=12`, nine invertible full meshes were checked by
   exact complementary-basis profiles and all were reciprocal.  Four
   singular full meshes were skipped exactly as declared.

The full run took 1054.31 seconds and stayed within every frozen resource
cap.  There was no cap increase, no seven-vertex extension, and no theory
development from intermediate output.

## Reproducibility

- script: `experiments/op-invariance/capped_valid_mesh_falsification.py`;
- reusable exact utilities: `lib/python/subcat/mesh_reciprocity.py`;
- tests: `lib/python/subcat/test_mesh_reciprocity.py` (6 passed);
- data: `data/op-invariance/capped_valid_mesh_falsification.json`;
- result: `results/op-invariance/capped_valid_mesh_falsification.md`;
- command:
  `uv run python experiments/op-invariance/capped_valid_mesh_falsification.py`.

The data file records every completed translation-class prefix, the partial
terminal class, fixed seeds and caps, the 2,000 valued specimens and their
profiles, and every periodic row.  The result file states the conventions and
the exact terminal prefix.

## Status and interpretation

- `verified-computationally`: reciprocity on the exact prefix and samples
  above;
- not verified: the remaining eleven unvalued six-vertex translation
  classes and the unprocessed suffix of class 54;
- not proved: six-vertex valid-mesh reciprocity, valid-mesh reciprocity in
  general, realizability of the synthetic specimens, and OP.

The hostile sectors did not expose a missing realizability hypothesis.  This
clean result closes only the bounded support strand, as required by the
campaign mandate.  It provides no reason to enlarge the census.

## Proposed ledger changes

1. Add the exact capped `n=6`, valued, and periodic verification scope to the
   valid-mesh evidence under Claim 93 without calling it exhaustive.
2. Mark the fixed support strand closed with no counterexample and preserve
   the terminal hashes/prefix for later comparison.
3. Do not change the status of valid-mesh reciprocity or OP.
