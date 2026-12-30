# General minimal-lock shape census — interrupted zoo run

- Date: 2026-07-13
- Agent: claude
- Thread: wide-sperner
- Script: `experiments/wide-sperner/general_lock_shape_census.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/general_lock_shape_census.py`
- Data: `data/wide-sperner/general_lock_shape_census_v1.json`
- Status: **PARTIAL** — 775 zoo posets were recorded without errors; the run
  stopped before the shard-order phase and did not write its normal summary.

## Conventions

As in `k23_thin_window_lock_census_v1`: owner applet only; a thin window is a
rank-two interval with exactly two middles. Lock validity requires pairwise
distinct window lowers and at least `r-1` distinct uppers. The searched
`C_4`-free shapes have theta paths of length at most 5, cycles of length 5 or
6, and dumbbell connectors of length at most 2.

## Partial outcome

The completed zoo portion contains many candidate `C_4`-free configurations,
including theta, figure-eight, and dumbbell shapes. In aggregate it recorded
2,359 theta candidates, 17,380 figure-eight candidates, and 7,773 dumbbell
candidates, subject to the script's path-list and cycle-list caps. These are
shape-level lock candidates, not counterexamples to strong Sperner.

The paired follow-up
`results/wide-sperner/cfree_lock_exchange_test_v1.md` tested 1,005 recorded
theta witnesses and found a feasible Lemma-X exchange in every case. This
partial census therefore refutes the naive “every candidate contains a square”
expectation but does not produce an exchange obstruction.

## Scope boundary

This file preserves an interrupted computation. Do not cite it as a complete
zoo-plus-shard census or as proof for unseen shapes or occupancies. Regenerate
the intended complete output with the command above.
