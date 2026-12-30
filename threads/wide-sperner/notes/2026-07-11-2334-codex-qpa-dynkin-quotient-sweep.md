Date: 2026-07-11 23:34 JST
Agent: codex
Type: computation

# QPA Dynkin-quotient sweep: 122/122 exact strong-Sperner passes over GF(2)

This is a targeted non-special-biserial arm of the field-flexible
representation-finite campaign.  It tests a closed family of quotients of
hereditary Dynkin algebras rather than extending the existing random/string
zoo.  It is bounded evidence and does not complete the campaign.

## Family and exact scope

Fix the labelled trees `D4`, `D5`, or `E6`.  For each selected type, the
experiment orients every edge and imposes an arbitrary subset of the resulting
oriented length-two paths as monomial zero relations.  Every resulting algebra
is a quotient of a hereditary Dynkin algebra, hence representation-finite.
The QPA AR-knitting pipeline also terminated below cap 500 in every case,
independently certifying the full indecomposable list used in the calculation.

The two recorded runs over `GF(2)` are:

| run | labelled presentations | non-special-biserial by in/out degree | QPA-complete | exact passes | failures |
|---|---:|---:|---:|---:|---:|
| all `D4,D5` orientation/relation choices | 104 | 8 | 104 | 104 | 0 |
| `E6`, restricted to degree-obstructed non-SB choices | 18 | 18 | 18 | 18 | 0 |
| total | 122 | 26 | 122 | 122 | 0 |

Diagram-isomorphic labelled duplicates were deliberately retained as pipeline
regression checks.  Thus the first row is exhaustive as labelled
orientation/length-two-relation presentations for `D4,D5`; the second is
exhaustive after the stated non-SB degree filter, not all `E6` quotients.

## Pipeline and verdict

For each presentation, QPA enumerated indecomposables, computed all ordered Hom
spaces, detected bricks by radical-zero endomorphism algebra, and supplied the
data from which the experiment enumerated semibricks.  For a semibrick `S`, its
wide was computed as `T(S) cap F(S)` through the brick-perpendicular formulas
already gated in `qpa_wide_poset.py`; the inclusion poset used exact inclusion
of the indecomposable-member bitsets.  Every poset was graded with rank equal to
semibrick cardinality and had the expected symmetric Whitney vector.

Every Greene--Kleitman `d_k` saturated the sum of the `k` largest Whitney
numbers.  Each value was computed by min-cost flow and independently
cross-checked as `width(P x C_k)`; even the largest `E6` control has 833 wides,
so all products stay under the checker's 6000-vertex cross-check cutoff.  No
counterexample was found.

The largest controls and relation quotients include:

- hereditary `E6`: 36 bricks, 833 wides,
  Whitney `[1,36,204,351,204,36,1]`;
- a one-relation non-SB `E6` quotient: 22 bricks, 406 wides,
  Whitney `[1,22,100,160,100,22,1]`;
- a two-relation non-SB `E6` quotient: 16 bricks, 261 wides,
  Whitney `[1,16,64,99,64,16,1]`.

## Artifacts and reproduction

- Experiment: `experiments/wide-sperner/qpa_wide_poset.py`
- `D4,D5` data/result:
  `data/wide-sperner/qpa_dynkin_quotient_sweep_v1.json`,
  `results/wide-sperner/qpa_dynkin_quotient_sweep_v1.md`
- non-SB `E6` data/result:
  `data/wide-sperner/qpa_dynkin_e6_nonsb_sweep_v1.json`,
  `results/wide-sperner/qpa_dynkin_e6_nonsb_sweep_v1.md`
- Commands:

      bash tools/uv-run python experiments/wide-sperner/qpa_wide_poset.py \
        dynkin-quotients --dynkin-types D4,D5 \
        --out data/wide-sperner/qpa_dynkin_quotient_sweep_v1.json

      bash tools/uv-run python experiments/wide-sperner/qpa_wide_poset.py \
        dynkin-quotients --dynkin-types E6 --non-sb-only \
        --out data/wide-sperner/qpa_dynkin_e6_nonsb_sweep_v1.json

Recorded wall times were 188.3 s and 114.7 s respectively.  The shared
Sperner checker regression script also passes after the driver extension:

      bash tools/uv-run python lib/python/subcat/test_sperner.py

## Interpretation

This closes a clean non-SB counterexample pocket that was absent from the old
special-biserial census.  It does not suggest a general proof: the checked
algebras remain quotients of Dynkin path algebras, and bounded verification is
excluded from campaign completion.

## Proposed ledger changes

- Add a verified-computationally evidence row: 122/122 exact QPA passes over
  `GF(2)` in the stated Dynkin-quotient scope, including 26 presentations
  non-special-biserial by degree; every `d_k` independently cross-checked.
- Do not change the MAIN CONJECTURE's `open` status.
