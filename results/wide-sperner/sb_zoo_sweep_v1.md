# sb_zoo_sweep_v1 — strong-Sperner counterexample hunt over monomial special biserial (string) algebras

Date: 2026-07-11  
Agent: claude-subagent  
Script: `experiments/wide-sperner/sb_zoo_sweep.py`  
Status: complete

Commands:
```
uv run python experiments/wide-sperner/sb_zoo_sweep.py --validate
uv run python experiments/wide-sperner/sb_zoo_sweep.py --run
```

## Conventions

```
wide(Λ) ordered by inclusion; rank |semibrick|; strongly Sperner iff d_k <= sum of k largest Whitney numbers for all k, d_k = Greene-Kleitman max k-family via subcat.sperner; algebras: monomial special biserial (string), applet-certified Representation-finite; field = applet default
```

## Validation gate (required before the sweep)

- **out-fork witness k(1->2->{3,4})/rad^2 minus nothing (mono ab, ac)** -> pass=True
  - #wides = 32, whitney = [1, 8, 14, 8, 1], graded = True, strongly Sperner = True
  - d_k = [14, 22, 30, 31, 32]
  - className = Representation-finite String Algebra with gl.dim 2
- **linear A4 hereditary 1->2->3->4 (no relations)** -> pass=True
  - #wides = 42, whitney = [1, 10, 20, 10, 1], graded = True, strongly Sperner = True
  - d_k = [20, 30, 40, 41, 42]
  - className = Representation-finite Hereditary Algebra

## Generator

- arrow_range: v-1 <= a <= v+2
- connectivity: underlying undirected graph connected
- dedup: canonical form = lexicographic min over vertex permutations x parallel-arrow swaps of (sorted arrows, sorted allowed pairs)
- in_out_degree_cap: 2
- local_infdim_prefilter: exact: with only length-2 monomial relations, fd iff the allowed-composition digraph on arrows is acyclic; cyclic cases counted as local-infdim and never sent to the applet
- loop_cap: 1
- parallel_cap: 2
- relations: monomial length-2 only; per-vertex partial matching incoming x outgoing = allowed compositions; every unmatched composable pair (x: i->j, y: j->k) becomes the relation [x, y]
- seed: 20260711
- selection: {'v3': 'all 588 finite-dimensional cases', 'v4': 'fd pool 8248 > 3000 -> deterministic subsample to 1500 (seed 20260711)', 'v5': 'random sample of 400 from fd pool 103424 (seed 20260711)'}
- vertices: [3, 4, 5]

## Summary per (v, a)

| v | a | quivers | generated | local-infdim | selected | applet-rejected | rep-infinite-skipped | errors | checked | strongly-Sperner | FAILURES | anomalies |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 2 | 3 | 4 | 0 | 4 | 0 | 0 | 0 | 4 | 4 | 0 | 0 |
| 3 | 3 | 11 | 47 | 11 | 36 | 0 | 5 | 0 | 31 | 31 | 0 | 0 |
| 3 | 4 | 21 | 279 | 101 | 178 | 0 | 76 | 0 | 102 | 102 | 0 | 0 |
| 3 | 5 | 12 | 680 | 310 | 370 | 0 | 276 | 0 | 94 | 94 | 0 | 0 |
| 4 | 3 | 6 | 13 | 0 | 4 | 0 | 0 | 0 | 4 | 4 | 0 | 0 |
| 4 | 4 | 41 | 276 | 54 | 43 | 0 | 4 | 0 | 39 | 39 | 0 | 0 |
| 4 | 5 | 100 | 2406 | 774 | 334 | 0 | 120 | 0 | 214 | 214 | 0 | 0 |
| 4 | 6 | 130 | 10850 | 4469 | 1119 | 0 | 722 | 0 | 397 | 397 | 0 | 0 |
| 5 | 4 | 19 | 63 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 5 | 145 | 1678 | 291 | 7 | 0 | 3 | 0 | 4 | 4 | 0 | 0 |
| 5 | 6 | 536 | 20939 | 6113 | 56 | 0 | 17 | 0 | 39 | 39 | 0 | 0 |
| 5 | 7 | 968 | 140312 | 53164 | 337 | 0 | 197 | 0 | 140 | 140 | 0 | 0 |
| **all** | | 1992 | 177547 | 65287 | 2488 | 0 | 1420 | 0 | 1068 | 1068 | 0 | 0 |

`generated` = deduped (canonical-form) cases; `local-infdim` = provably infinite-dimensional by the exact acyclicity pre-filter (never sent to the applet); `selected` = cases sent to the applet after the sampling policy; `rep-infinite-skipped` = applet says "Not representation-finite" at /rf-algebra, or className without "Representation-finite"; `applet-rejected` = any other 4xx/5xx at POST /algebra or GET /rf-algebra.

## Failures (counterexample candidates)

None. Every checked case is strongly Sperner.

## Anomalies

None (every checked poset graded; no duplicate wides).

## Errors

None.

## Timing

- avg_s_per_selected_case: 0.02
- elapsed_s: 63.3
- selected_processed: 2488
- sweep_wall_s: 49.2
- total_wall_s: 63.3
