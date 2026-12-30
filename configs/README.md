# QPA Pipeline Configs

These JSON configs are inputs for the reusable trace-top / Peck pipeline:

```bash
bash tools/uv-run python experiments/trace-top-peck/qpa_peck_pipeline.py \
  --config configs/examples/loop_x2.json \
  --exact-peck auto
```

The default outputs are:

- `data/pipeline_examples/<case>.json`
- `results/pipeline_examples/<case>.md`

Explicit counterexample configs live in `configs/counterexamples/`.

## Schema

- `case`: short stable identifier. Keep it short because GAP may line-wrap long printed strings.
- `field`: `GF(p)` for prime fields supported by GAP/QPA; the trace-top mask encoding has been checked with `GF(2)` and `GF(3)`.
- `vertices`: number of quiver vertices.
- `arrows`: list of `{ "source": i, "target": j, "name": "alpha" }`.
- `relations`: list of zero relations. Use either `{ "name": "...", "path": ["alpha", "beta"] }` or `{ "name": "...", "code": "KQ.alpha * KQ.beta" }`.

`--exact-peck auto` first tries normalized matching. If rank symmetry and unimodality hold but normalized matching fails, it runs the exact Sage Greene-Kleitman strong-Sperner check.
