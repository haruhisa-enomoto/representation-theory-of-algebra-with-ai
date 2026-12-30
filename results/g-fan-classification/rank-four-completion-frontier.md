# Current rank-four completion frontier

Date: 2026-09-06T10:42:54.716033+09:00
Agent: Codex
Status: verified-computationally

The [scope note](../../threads/g-fan-classification/notes/2026-09-06-104254-complete-connected-corner-determination.md) records all 1,169 necessary connected
corner collections: 307 have one possible fan and 862 have none. No
collections remain uncompleted. Realization of the possible fans is a
separate condition. All 307 candidates are now realized; see the
[complete classification](rank-four-classification.md).

Earlier inputs and commands are in the manifests
[through fifteen](rank-four-completions-through-15.md) and
[through fifty](rank-four-completions-through-50.md).
Backend: Python 3.12.11, SymPy 1.14.0, NumPy 2.5.1, Z3 5.0.0, with exact
integer and rational arithmetic. Every selected whole collection was
exhausted to UNSAT; the intervals impose no cap within a completion search.

| New interval | Collections | Geometric fans | Passing reductions | Separation checks | Ray reductions |
|---|---:|---:|---:|---:|---:|
| 51–100 | 46 | 16 | 1 | 108,672 | 1,280 |
| 101–150 | 43 | 0 | 0 | 0 | 0 |
| 151–200 | 7 | 0 | 0 | 0 | 0 |
| 201–300 | 5 | 0 | 0 | 0 | 0 |

## Regeneration and local data

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 51 --max-interior-rays 100 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --sign-coherent-wall-normals --out data/g-fan-classification/rank-four-corner-completions-51-100.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-51-100.json --out data/g-fan-classification/rank-four-corner-completions-51-100-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-51-100.json --completions data/g-fan-classification/rank-four-corner-completions-51-100.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-51-100.json
```

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 151 --max-interior-rays 200 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --sign-coherent-wall-normals --out data/g-fan-classification/rank-four-corner-completions-151-200.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-151-200.json --out data/g-fan-classification/rank-four-corner-completions-151-200-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-151-200.json --completions data/g-fan-classification/rank-four-corner-completions-151-200.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-151-200.json
```

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 201 --max-interior-rays 300 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --sign-coherent-wall-normals --out data/g-fan-classification/rank-four-corner-completions-201-300.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-201-300.json --out data/g-fan-classification/rank-four-corner-completions-201-300-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-201-300.json --completions data/g-fan-classification/rank-four-corner-completions-201-300.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-201-300.json
```

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 101 --max-interior-rays 150 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --sign-coherent-wall-normals --out data/g-fan-classification/rank-four-corner-completions-101-150.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-101-150.json --out data/g-fan-classification/rank-four-corner-completions-101-150-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-101-150.json --completions data/g-fan-classification/rank-four-corner-completions-101-150.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-101-150.json
```

Each final command writes `rank-four-reductions-INTERVAL-verification.json`.
The four intervals therefore produce sixteen local ignored JSON files.

```sh
uv run python experiments/g-fan-classification/summarize_corner_frontier.py --reductions data/g-fan-classification/rank-four-reductions-through-15.json data/g-fan-classification/rank-four-reductions-16-20.json data/g-fan-classification/rank-four-reductions-21-25.json data/g-fan-classification/rank-four-reductions-26-30.json data/g-fan-classification/rank-four-reductions-31-50.json data/g-fan-classification/rank-four-reductions-51-100.json data/g-fan-classification/rank-four-reductions-101-150.json data/g-fan-classification/rank-four-reductions-151-200.json data/g-fan-classification/rank-four-reductions-201-300.json --out data/g-fan-classification/rank-four-frontier.json
```

The seventeenth output, `data/g-fan-classification/rank-four-frontier.json`,
contains all 307 possible fans with their input completion indices, all
completed and uncompleted atlas indices, the input digests, and the exact
aggregate counts. Its aggregation checks 103,688 inverse-cone rows after
the rank-three reductions. No survivor fails that wall condition.
