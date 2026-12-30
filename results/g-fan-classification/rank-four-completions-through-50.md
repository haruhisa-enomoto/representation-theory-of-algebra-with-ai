# Rank-four completions through fifty candidate full-support rays

Date: 2026-09-06T09:47:56.822250+09:00
Agent: Codex
Status: verified-computationally

The [proof and scope note](../../threads/g-fan-classification/notes/2026-09-06-094756-corner-determination-through-fifty-candidate-rays.md) records 1,068 closed connected
corner collections: 306 have one possible fan, 762 have none, and 101 of
the 1,169 necessary collections remain outside the scope. Realization is
not asserted by these computations.

Inputs through fifteen are recorded in
[the preceding manifest](rank-four-completions-through-15.md). New generation
uses Python 3.12.11, SymPy 1.14.0, NumPy 2.5.1, and Z3 5.0.0 with exact
integer and rational arithmetic. Every run exhausts every selected whole
corner collection. The interval counts candidate full-support rays; it is
not a truncation of a completion search.

| Interval | Collections | Emitted fans | Passing reductions | Geometry separation checks | Ray reductions |
|---|---:|---:|---:|---:|---:|
| 16-20 | 142 | 12 | 12 | 14381 | 402 |
| 21-25 | 155 | 18 | 12 | 23046 | 641 |
| 26-30 | 74 | 3 | 3 | 3524 | 114 |
| 31-50 | 26 | 1 | 1 | 3568 | 54 |

## Exact commands and local outputs

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 16 --max-interior-rays 20 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --sign-coherent-wall-normals --out data/g-fan-classification/rank-four-corner-completions-16-20.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-16-20.json --out data/g-fan-classification/rank-four-corner-completions-16-20-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-16-20.json --completions data/g-fan-classification/rank-four-corner-completions-16-20.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-16-20.json
```

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 21 --max-interior-rays 25 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --sign-coherent-wall-normals --out data/g-fan-classification/rank-four-corner-completions-21-25.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-21-25.json --out data/g-fan-classification/rank-four-corner-completions-21-25-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-21-25.json --completions data/g-fan-classification/rank-four-corner-completions-21-25.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-21-25.json
```

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 26 --max-interior-rays 30 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --sign-coherent-wall-normals --out data/g-fan-classification/rank-four-corner-completions-26-30.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-26-30.json --out data/g-fan-classification/rank-four-corner-completions-26-30-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-26-30.json --completions data/g-fan-classification/rank-four-corner-completions-26-30.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-26-30.json
```

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 31 --max-interior-rays 50 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --sign-coherent-wall-normals --out data/g-fan-classification/rank-four-corner-completions-31-50.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-31-50.json --out data/g-fan-classification/rank-four-corner-completions-31-50-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-31-50.json --completions data/g-fan-classification/rank-four-corner-completions-31-50.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-31-50.json
```

Each last command writes the corresponding `rank-four-reductions-INTERVAL-verification.json`.
Thus the four intervals produce sixteen local ignored JSON files.

```sh
uv run python experiments/g-fan-classification/summarize_corner_frontier.py --reductions data/g-fan-classification/rank-four-reductions-through-15.json data/g-fan-classification/rank-four-reductions-16-20.json data/g-fan-classification/rank-four-reductions-21-25.json data/g-fan-classification/rank-four-reductions-26-30.json data/g-fan-classification/rank-four-reductions-31-50.json --out data/g-fan-classification/rank-four-frontier-through-50.json
```

The seventeenth output contains all 306 possible fans, their source completion
indices, every completed and uncompleted atlas index, and the aggregate
counts. Its computation checks the prior certificate verification records
and cross-file input digests, recomputes fan equivalence, and tests all
102,152 inverse-cone rows for coordinatewise sign coherence. It does not
rerun discovery or claim a new independent proof of solver exhaustion.
There are no wall exclusions after the rank-three reduction test.
