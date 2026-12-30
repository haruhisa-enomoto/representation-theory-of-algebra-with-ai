# trace_maximality_scan_v1 — every copoint trace is a maximal, radical-absorbing submodule (direct certification)

- Script: `experiments/bh-campaign/trace_maximality_scan.py`
- Command: `uv run python experiments/bh-campaign/trace_maximality_scan.py
  A3_fork lollipop3 D4_star comm_square` (repo root, 2026-07-13; GAP/QPA
  GF(2); Horn copoints embedded into a single GAP pass; all linear
  algebra matrix-level)
- Data: `data/bh-campaign/trace_maximality_scan_v1.json`
- Notes: `2026-07-13-0830` (λ-TRACE), `0900` (scoping + (a)/(b)),
  `0930` (local theorem)

| algebra | module-copoint pairs | maximal traces | radical-absorbed |
|---|---|---|---|
| A3_fork | 7 | 7 | 7 |
| lollipop3 | 9 | 9 | 9 |
| D4_star | 14 | 14 | 14 |
| comm_square | 12 | 12 | 12 |

Zero non-maximal traces; zero radical-absorption failures. This directly
certifies (independently of the λμ-scan's hom-counting) the mechanism
behind λ = μ: `tr_{K̂}(N)` is a maximal submodule containing `rad N` for
every copoint `K̂` of every indecomposable. Debug note for reuse: `X` is
a read-only GAP global (as `Z` was in the level-2 memo) — the scan uses
`XM`.
