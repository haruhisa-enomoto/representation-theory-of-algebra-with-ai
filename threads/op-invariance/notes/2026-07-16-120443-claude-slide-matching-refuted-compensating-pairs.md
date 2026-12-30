Date: 2026-07-16T12:04:43+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Mesh-slide matchings are insufficient; imbalances come in compensating pairs

## Measured (scratch probes on 40 valid knitted quivers, cap 7, seed 999)

Using the boundary-mesh domination form
(`2026-07-16-120151-claude-boundary-mesh-domination-form-of-reciprocity.md`),
build at each size level the graph on Green-positive complements `C`
whose edges are mesh slides `C -> (C - {z}) + {tau z}` at out-boundary
meshes (and, in a second run, all balanced BLOCK slides
`C -> (C - Z) + tau(Z)`).  Componentwise Q/S-balance:

- single slides: 34/40 specimens componentwise balanced, 6 unbalanced;
- block slides: identical 34/40 — block moves add no connectivity where
  it matters.

In every unbalanced specimen the deficient components occur in
compensating pairs at the same level (`(Q,S) = (1,0)` against `(0,1)`),
so the LEVEL totals always balance (reciprocity itself never failed).
Minimal specimen: `n=6`, arrows `2->3, 1->3, 3->4, 4->5`,
`tau = {4:2, 5:3}` (valid, non-Hom-like: `H[2][5] = -1`).  On it the
full Q- and S-families at every level are exchanged by the explicit
vertex involution `(2 5)(3 4)`, so the matching partners exist but are
NOT connected by slides through Green-positive nodes — the numerical
shadow of the historical "single AR slides leave the hereditary locus"
phenomenon, now reproduced by exact linear algebra.

## Consequence for the proof search

The reciprocity cannot be proved by a slide-generated matching (single or
block).  Live shapes, in order of plausibility:

1. **Signed level cancellation**: an involution on a larger marked set
   (as in the claim-77-compatible signed formulations) whose fixed-point
   contributions are the two families; the compensating-pair structure is
   direct evidence that the correct object pairs ACROSS slide-components.
2. **Richer moves**: slides through non-Green-positive intermediates
   (long numerical pivots) or moves that change `C` by two meshes in
   different tau-orbits simultaneously.
3. **Generating-function identity**: prove
   `sum_E det-sign-weighted indicator` forms for both families agree via
   an LGV/walk-counting expansion of the Green matrices — no matching at
   all.

## Proposed ledger changes

- Record under the O14 gate: slide-generated matchings (single and block)
  are refuted for the valid-mesh reciprocity; imbalances are compensating
  pairs, so the target is signed cancellation, longer pivots, or a
  generating-function identity (scratch probes recorded in this note;
  scope: 40 valid knitted quivers, cap 7, exact rational arithmetic).
