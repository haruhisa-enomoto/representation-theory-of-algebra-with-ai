# Igusa--Todorov valued hostile sweep

Date: 2026-07-13

Agent: codex

Type: computation / counterexample hunt

## Outcome

The explicit valued-translation-quiver validator passed all nine positive and
adversarial regression cases.  The safe abstract knitter then produced
100,000 structurally valid candidates.  A--D
accepted 5,776 raw candidates.  After an exact
labeled deduplication and the minimum-size cutoff, the exhaustive comparison
covered 2,189 candidates:

- symmetric profiles: 2,189
- asymmetric profiles: 0
- ladder nonterminations: 0
- edge/translation-bearing: 1,854 /
  1,854
- genuinely non-unit-valued: 880
- connected (valued connected): 19
  (10)

No asymmetric A--D-valid valued translation quiver was found.  This is a
falsification result, not a proof of OP; the candidates are exact labeled
quivers, not claimed pairwise nonisomorphic.

## Checker audit

The battery now implements the source conventions that were missing from the
earlier sweep: `chi_0(x,y)=n_x delta_xy`, the exact A bound with the zero pair
beginning by `4n-1`, arrow valuations `(d,d')`, the symmetrizer and tau-weight
identities, and the full valued mesh identity
`d'_(y,x)=d_(tau(x),y)` including zero/missing arrows.  Loops are not rejected
merely for being loops; repeated ordered arrows are rejected because
multiplicity belongs in the valuation.

Condition C retains the battery's documented depth-zero convention for a
simple injective.  The printed OCR says “positive” depth, while its socle-depth
construction and the real controls force depth zero in that case.  Thus this
experiment is explicit about the only interpretive convention in the filter.

## Generator and reversal

The generator works directly in the valued translation-quiver category and
does not sample bound-quiver presentations.  A vertex is closed to further
successors when its inverse translate is created.  The translate receives all
forced mesh arrows with swapped valuations, and translation is permitted only
when those new arrows do not alter an already closed mesh.  Every generated
candidate is independently revalidated before A--D is tested.

For the ladder profile, an arrow `(d,d')` contributes `d'` copies.  Formal
reversal reverses the arrow, swaps `(d,d')`, and inverts tau, so the reversed
ladder input has `d` copies.  Both profiles are exhaustive over all vertex
subsets.

## Reproduction

Command: `bash tools/uv-run python experiments/op-invariance/it_abcd_valued_hostile_sweep.py --write`

Fixed seed: `20260713`

Elapsed: 17.69 seconds

Data: `data/op-invariance/it_abcd_valued_hostile_sweep.json`
