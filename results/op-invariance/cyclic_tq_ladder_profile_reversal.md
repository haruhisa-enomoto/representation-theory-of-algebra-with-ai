# Cyclic translation-quiver ladder-profile reversal test

- Date: 2026-07-28 08:23:40
- Script: `experiments/op-invariance/cyclic_tq_ladder_profile_reversal.py`
- Data: `data/op-invariance/cyclic_tq_ladder_profile_reversal.json`

Convention: a deleted set whose factor ladder exceeds the cap without
meeting a deleted projective counts as NOT deletable (nonterm = bad).

## Six-vertex cyclic control (note 2026-07-13-0255 Section 5)
- LP = [0, 1, 2, 3, 3, 2, 1], LP_rev = [0, 1, 2, 3, 3, 2, 1], symmetric: True

## Exhaustive n = 4 (tau-fixed vertices included)
- generated 18487 labeled mult-free loop-free incidence TQs;
- 13745 connected with a directed cycle (3690 containing a tau-fixed vertex);
- capped quivers: 391 (cap 5000);
- asymmetric (nonterm=bad): 0; asymmetric (nonterm=good): 32.

## Random n = 5 (seed 20260728, tau-fixed included)
- 4000 connected cyclic TQs tested (5307 trials, 1557 with tau-fixed);
- capped: 1205 (cap 2000);
- asymmetric (nonterm=bad): 0; asymmetric (nonterm=good): 169.

Elapsed: 58.8 s.
