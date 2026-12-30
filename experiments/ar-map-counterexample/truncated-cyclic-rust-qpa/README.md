# Truncated cyclic one-binomial AR-map search

This experiment enumerates connected simple directed quivers containing an
oriented cycle, imposes the radical-power relation `J^L=0`, and adds one
binomial relation `p+q` between distinct parallel paths of lengths between two
and `L-1`. Quivers and relations are canonicalized under every vertex
isomorphism. This gives a controlled finite-dimensional nonmonomial family
outside the earlier acyclic search.

Ordinary Rust performs only enumeration, canonicalization, batching, and
certificate output. The quotient algebra and all module computations are
delegated to Rust QPA through `lib/ar-map-rust-qpa`.

Run tests from the repository root with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 test --release --offline \
  --manifest-path experiments/ar-map-counterexample/truncated-cyclic-rust-qpa/Cargo.toml
```

Run the four-vertex radical-cube-zero stratum with:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/truncated-cyclic-rust-qpa/Cargo.toml -- \
  --vertices 4 --truncation 3 --field gf2 --threads 8 --batch-size 1000 \
  --record-survivors-only \
  --output data/ar-map-counterexample/truncated-cyclic-n4-j3-gf2.tsv
```

Supported fields are `gf2`, `gf3`, `gf5`, and `q`. Vertices and arrow indices
in the output are zero-based. The relation is always coefficient-one `p+q`;
scalar extension controls the same presentation over larger fields.
