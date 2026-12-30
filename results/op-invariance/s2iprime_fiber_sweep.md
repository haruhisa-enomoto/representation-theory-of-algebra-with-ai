# S2(i') fiber sweep: refutation at 'LL' + generator-poset model + FS-L controls

- Scripts: `experiments/op-invariance/s2iprime_fiber_sweep.py`
  (`S2_E=2,3 S2_WRITE=1 uv run python ...`),
  `experiments/op-invariance/allL_farsource_k1_check.py` (e = 4).
- Data: `data/op-invariance/s2iprime_fiber_sweep.json`.
- Date: 2026-07-13 (claude, independent OP campaign).
- Conventions: right modules over GF(2), trace-of-direct-sums closure,
  QPA hom images; fibers of full-line closed families over overlap states.

## Scope

Far-source overlaps e = 2, 3 (all sense patterns), direct extensions of
length k = 1..3 with all internal senses (21 configurations, both closure
sides derived from the Q-side of the line and its opposite); e = 4 'LLL'
for the FS-L verification (k = 1 direct, m = 1, 2 inverse).

## Results

1. S2(i') (constancy + midpoint on far-classes, note `2026-07-11-1900`)
   HOLDS for 'L' and 'RL' overlaps for all k, and FAILS for 'LL': forced
   values {4,5,6,7,9} (k=1), scaled at k=2,3; far-free classes each
   {3,4,5}. Witness = the state-resolved 24-row table in the data file.
2. Extension-sense independence: identical fiber tables for all internal
   orientations at fixed k (every configuration).
3. Generator-poset model check ('LL', k=1): PASS on all 24 states.
4. FS-L controls at e = 4 (120 states): transfer model exact, E[h] = 5,
   inverse factorization PASS, both bilinear pairings exact, N = 720 = 6!.

Interpretation and proofs: notes
`2026-07-13-0310-claude-s2iprime-refuted-ll-model.md` (refutation, model),
`2026-07-13-0345-claude-farsource-allL-k1-bilinear-proved.md`
(Proposition FS-L).
