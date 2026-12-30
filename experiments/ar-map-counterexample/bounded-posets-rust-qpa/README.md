# Bounded-poset AR-map search

This experiment enumerates unlabeled finite posets in ordinary Rust, adjoins a
unique minimum and maximum, and delegates every algebra and module computation
to the source-faithful `qpa-core` and `qpa-gbnp` crates. It does not implement a
separate module category.

The classifier constructs the incidence algebra over `GF(2)` using Rust QPA,
checks 1-Gorensteinness, computes minimal projective resolutions of all
indecomposable injectives, tests the terminal-projective assignment, and checks
the Auslander bounds when that assignment is bijective. The program first
calibrates itself on the four-point diamond and five-point pentagon examples.

From the repository root, run the tests with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 test --release --offline \
  --manifest-path experiments/ar-map-counterexample/bounded-posets-rust-qpa/Cargo.toml
```

Run one complete stratum and write its tab-separated certificate with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/bounded-posets-rust-qpa/Cargo.toml -- \
  --size 9 --threads 3 --batch-size 200 \
  --output data/ar-map-counterexample/bounded-posets-size-9.tsv
```

The explicit `+1.89.0` selects the port's required toolchain in repository-root
commands. The local `rust-toolchain.toml` selects the same version automatically
when the current directory is this experiment. The output records every
canonical interior-poset mask and its QPA classification. A finite-field result
has only the stated field scope unless a separate argument establishes field
independence.

The Rust-QPA crate API is treated as stable. Its preflight fixtures are the
routine compatibility gate; `--engine-revision` remains available only as
optional incidental provenance when a run depends on a particular unreleased
engine change.
