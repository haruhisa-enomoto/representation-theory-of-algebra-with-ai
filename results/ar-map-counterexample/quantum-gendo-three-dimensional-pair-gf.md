# Computation: pair of three-dimensional quantum modules

Date: 2026-07-21T16:06:14+09:00
Agent: codex
Status: verified-computationally

## Scope

For `p in {3,5,7,11}` and `q in GF(p)^*`, put

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Rust QPA enumerates exactly two three-dimensional indecomposable right
`B_q`-modules, denoted `M_q` and `N_q`. For every one of the 22 base
parameters, the computation constructs and classifies

```text
End_{B_q}(B_q ⊕ M_q ⊕ N_q).
```

It retains parameter values individually and does not assert pairwise
nonisomorphism of the resulting algebras. Parameters and modules first defined
over larger fields, modules of length above three, and larger sums are outside
the scope.

## Computation

All module enumeration, isomorphism tests, endomorphism algebras, injectives,
and homological tests use Rust QPA with right modules. Conversion searches six
path-length layers and rejects incomplete relation sets. All 22 presentations
are complete, with final search length six.

Every algebra has injective 2 of infinite projective dimension. In each case,
the certificate is a directed cycle in a graph of five indecomposable syzygy
summands. There are no other statuses, unresolved cases, or counterexamples.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `three_dimensional_pair`
- Shared classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: exact prime-field backend
- Engine revision: not pinned; the Rust-QPA crate API is treated as stable

Exact invocation:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin three_dimensional_pair -- \
  --output data/ar-map-counterexample/quantum-gendo-three-dimensional-pair-gf.tsv
```

The machine-readable certificate is
`quantum-gendo-three-dimensional-pair-gf.tsv`,
with SHA-256 hash

```text
037ecf52f0c2861d48da7b46ff3a13f1db4a342e93b0414a9804aedd85d4262a  quantum-gendo-three-dimensional-pair-gf.tsv
```

## Result

No algebra in this 22-case family is a counterexample. Claim 3 transfers these
split basic algebras to field extensions, but does not add parameters or
module classes first defined over the extension.

## Canonical implications

Combining the two bounded three-dimensional modules does not repair their
infinite-pd obstruction. Pairs involving the one-dimensional simple remain
to complete the two-summand stratum inside the length-three enumeration.
