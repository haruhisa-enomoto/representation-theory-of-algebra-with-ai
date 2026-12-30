# Frozen Rust-QPA AR-map classifier

This crate remains the reproducibility boundary for existing Rust AR-map
experiments. New work uses the maintained Python classifier in
`lib/ar_map_qpa/`, which reaches the same source-faithful engine through
`import qpa`. Do not evolve the two implementations independently.

Candidate generators construct a genuine Rust-QPA `QuiverAlgebra`; this crate
then delegates projective covers, injectivity, minimal projective resolutions,
module tops, and injective dimensions to `qpa-core` and `qpa-gbnp`.

It does not construct bound quivers and does not implement an independent
module category. One-off candidate families remain under
`experiments/ar-map-counterexample/` and call `classify` here.

Run its calibration tests from the repository root with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 test --release --offline \
  --manifest-path lib/ar-map-rust-qpa/Cargo.toml
```
