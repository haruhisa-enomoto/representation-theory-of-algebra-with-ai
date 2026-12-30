# Projective–injective rectangle search

This experiment searches connected radical-square-zero algebras over `GF(2)`
with three or four vertices and at most one arrow for each ordered pair of
vertices, including loops.  It retains exactly the presentations whose
separated quiver is non-Dynkin, a cheap certificate that the algebra is
representation-infinite.

For indecomposable projectives `P_s` and injectives `I_r`, all positive Ext
groups among a direct sum of such modules vanish automatically except
possibly

```text
Ext_A^d(I_r,P_s),  d>0.
```

Consequently, an all-degree zero rectangle in this matrix whose union has
more elements than the number of vertices would refute the boundedness
conjecture.  Isomorphic projective-injective modules are counted only once.

The program first applies an exact `Ext^1` gate.  For each oversized rectangle
surviving that gate, it recursively closes every source injective under
indecomposable syzygy types.  Exact QPA `Ext^1` tests against those types,
together with dimension shifting and additivity, certify every positive Ext
degree.  Radical-square-zero syzygies are semisimple, so the closure is finite.

Candidate generation and the separated-quiver filter are implemented in
Rust.  Quotient algebras, projectives, injectives, syzygies, decompositions,
isomorphism tests, and Ext groups use `qpa-core` and `qpa-gbnp` version `0.1.0`.
The computation is deterministic and uses finitely generated right modules.

From the repository root, run the compatibility gate and tests with:

```bash
UV_CACHE_DIR=/tmp/boundedness-uv-cache \
  uv run python tools/research_preflight.py --profile qpa --qpa-timeout 300

CARGO_TARGET_DIR=/tmp/boundedness-pi-rectangles-target \
  cargo +1.89.0 test --release --offline \
  --manifest-path experiments/boundedness-counterexample/projective-injective-rectangles-rust-qpa/Cargo.toml
```

Regenerate the certificates with:

```bash
CARGO_TARGET_DIR=/tmp/boundedness-pi-rectangles-target \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/projective-injective-rectangles-rust-qpa/Cargo.toml -- \
  --rank 3 \
  --output data/boundedness-counterexample/projective-injective-rectangles-rank3-gf2.json

CARGO_TARGET_DIR=/tmp/boundedness-pi-rectangles-target \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/projective-injective-rectangles-rust-qpa/Cargo.toml -- \
  --rank 4 --minimum-arrows 3 --maximum-arrows 16 \
  --output data/boundedness-counterexample/projective-injective-rectangles-rank4-gf2.json
```

Expected hashes:

```text
b7b9a0b20b42c5f646d3a9828ddff3bcb7d13420f3d824c1eebad1df039a2480  projective-injective-rectangles-rank3-gf2.json
4f4bddcfb98d056a7d048c767a62df2fab78a29569791c0f3c252affe1fdc993  projective-injective-rectangles-rank4-gf2.json
```
