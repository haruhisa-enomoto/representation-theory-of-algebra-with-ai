# General minimal-lock shape census — interrupted shard run

- Date: 2026-07-13
- Agent: claude
- Thread: wide-sperner
- Script: `experiments/wide-sperner/general_lock_shape_census.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/general_lock_shape_census.py --skip-zoo --include-h4 --suffix _shards`
- Data: `data/wide-sperner/general_lock_shape_census_v1_shards.json`
- Status: **PARTIAL** — `A3`, `B3`, `H3`, `D4`, `A4`, `B4`, and `F4` were
  recorded without errors; the run stopped before `H4`.

## Conventions

Thin windows, lock validity, and bounded `C_4`-free shapes use the conventions
stated in `results/wide-sperner/general_lock_shape_census_v1.md`.

## Partial outcome

Across the seven completed shard orders the run recorded 150 squares, 24
distinct-lower 5-cycles, 540 distinct-lower 6-cycles, 16 theta candidates, and
2 figure-eight candidates. The search also hit its theta path-list cap 5,335
times. These are bounded shape statistics, not a proof or a certified lock
obstruction.

## Scope boundary

Do not cite this as an `H4` result or a complete shard-order census. Regenerate
with the command above if the missing `H4` case is needed.
