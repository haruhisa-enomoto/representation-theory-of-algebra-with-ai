# op-invariance experiments

Live census/sweep tooling for the OP thread (`threads/op-invariance/LEDGER.md`).
Run everything from **repo root**. Windows sessions prefix
`UV_PROJECT_ENVIRONMENT=.venv-win`; GAP/QPA runs are WSL-side
(`docs/ENVIRONMENT.md`). Heed the `Owner direction` in
`threads/op-invariance/LEDGER.md`: closed sweep scopes (rad²-zero, Nakayama,
the length-≤6 minimality endpoints) are not to be extended for more evidence.

## Runnable commands

Gentle OP census, one vertex rank at a time (resumable; needs the Rust
profiler — build once with `cargo build --release` in `lib/rust/op_profile/`):

```
bash experiments/op-invariance/run_gentle_rank_census.sh --start 1 --end 4
```

Loewy-bounded string census wrapper:

```
bash experiments/op-invariance/run_string_loewy_rank_census.sh --max-loewy 3
```

Single census invocations (the wrappers' underlying commands; `--help` lists
all flags — caps, caches, workers, resume):

```
uv run python experiments/op-invariance/systematic_gentle_op_census.py \
  --min-vertices 4 --max-vertices 4 --allow-loops --resume \
  --out data/op-invariance/<name>.json --result-out results/op-invariance/<name>.md
uv run python experiments/op-invariance/systematic_string_op_census.py --help
uv run python experiments/op-invariance/systematic_long_string_op_census.py --help
uv run python experiments/op-invariance/systematic_loewy_string_op_census.py --help
```

Targeted sweeps (non-special-biserial, non-Dynkin, non-rad², cyclic Nakayama,
D-family): `nonsb_op_sweep.py`, `nondynkin_op_sweep.py`, `nonrad2_op_sweep.py`,
`cyclic_nakayama_op_sweep.py`, `nonsb_d_family_quotient_sweep.py` — plain
`uv run python experiments/op-invariance/<script>.py`.

Profile invariants / hunts: `op_invariance_sweep.py`, `op_counterexample_hunt.py`,
`op_finer_invariants.py`.

Ladder deletability law (uniform all-corank characterization via Iyama's
factor τ-category, note `2026-07-12-1725-claude-ladder-reading-answers.md`):
verify against the full closure families of the 16-algebra battery, both
sides, every subset size (~8 min; pass algebra tags to restrict):
`uv run python experiments/op-invariance/ladder_deletability_law.py`.

Shared engine lives in `lib/python/subcat` (`nonsb_op_test` drives QPA + the
Rust profiler; the census scripts import it). Pre-reset outputs referenced by
the ledger sit flat in `data/`/`results/`; new runs write to
`data/op-invariance/` + `results/op-invariance/`.
