# Computation: local dimension-six two-loop relation lines over GF(2)

Date: 2026-07-21T19:58:58+09:00
Agent: codex
Status: verified-computationally

## Scope

Let `V` be the `GF(2)`-space with ordered basis

```text
x^2, xy, yx, y^2.
```

For each nonzero `r in V`, put

```text
A_r = GF(2)<x,y> / (r, every word of length three).
```

Over `GF(2)`, the 15 nonzero vectors are exactly the 15 one-dimensional
relation subspaces. Thus this is the complete labeled family of split local
radical-cube-zero algebras with radical-layer dimensions `(1,2,3)`, hence
total dimension six.

Every `A_r` is representation-infinite without a representation-type
calculation: its radical-square-zero quotient is the local algebra on two
loops, which is representation-infinite.

## Computation

For every presentation, Rust QPA exhaustively enumerated all indecomposable
right modules of total dimension at most five. It first tested `Ext^1(M,M)`.
For every survivor it would have decomposed `Omega(M)`, closed the resulting
indecomposable syzygy types under first syzygy, and tested `Ext^1(X,M)` on the
entire finite closure. Dimension shifting would then certify every positive
self-extension degree. The same closure test in both directions certifies a
compatible pair.

The complete run contains 1,068 indecomposable-module occurrences. None is
self-orthogonal, and no syzygy closure is unresolved at the recorded bounds:

```text
processed_algebras=15
self_orthogonal_modules=0
unresolved_modules=0
candidate_pairs=0
```

Consequently no basic self-orthogonal module with two indecomposable summands
occurs in this family when both summands have total dimension at most five.

## Implementation and verification

- Program:
  `experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa`
- Backend: source-faithful Rust QPA port, `qpa-core=0.1.0` and
  `qpa-gbnp=0.1.0`
- Toolchain: `cargo 1.89.0` and `rustc 1.89.0`
- Field and side: `GF(2)`, finitely generated right modules
- Bounds: module dimension 5, 128 syzygy types, syzygy dimension 256

The repository `qpa` preflight passed before the durable run. Four release
tests pass, including a test that constructs all 15 quotients and checks that
each has dimension six.

Exact invocation:

```bash
CARGO_TARGET_DIR=/tmp/boundedness-local5-target \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/boundedness-counterexample/local-dimension5-radical-cube-zero-rust-qpa/Cargo.toml -- \
  --family two-loop-relation-lines \
  --max-module-dimension 5 \
  --syzygy-type-bound 128 \
  --syzygy-dimension-bound 256 \
  --output data/boundedness-counterexample/local-dimension6-two-loop-relation-lines-gf2.tsv
```

Two complete runs were byte-identical. The machine-readable certificate is
`local-dimension6-two-loop-relation-lines-gf2.tsv`,
with SHA-256 hash

```text
9fa65ff0d91ca4099c5312a052e7494e54f70821676675661e450725fc18aa6d
```

## Result

This is a finite exclusion, not evidence that boundedness holds for these
algebras without the module-dimension bound. It does show that enlarging the
two-loop radical-cube-zero local algebra from radical layer `(2,2)` to
`(2,3)` does not create even one small self-orthogonal indecomposable.
