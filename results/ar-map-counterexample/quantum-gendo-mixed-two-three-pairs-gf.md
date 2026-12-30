# Computation: mixed two- and three-dimensional quantum modules

Date: 2026-07-21T15:57:05+09:00
Agent: codex
Status: verified-computationally

## Scope

For `p in {3,5,7,11}` and `q in GF(p)^*`, put

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Rust QPA enumerates the `p+1` two-dimensional and the two three-dimensional
indecomposable right `B_q`-modules. For every pair `(M,N)` with `dim M=2` and
`dim N=3`, the computation constructs and classifies

```text
End_{B_q}(B_q ⊕ M ⊕ N).
```

The exact finite scope is

```text
2*4*2 + 4*6*2 + 6*8*2 + 10*12*2 = 400.
```

It retains parameter values individually and does not assert pairwise
nonisomorphism of the resulting algebras. Parameters and modules first defined
over larger fields, modules of length above three, and larger sums are outside
the scope.

## Computation

All module enumeration, isomorphism tests, endomorphism algebras, injectives,
and homological tests use Rust QPA with right modules. Conversion searches six
path-length layers and rejects incomplete relation sets. All 400 presentations
are complete; final search length is five in 312 cases and six in 88.

Every algebra has injective 3 of infinite projective dimension. In each case,
the certificate is a directed cycle in a graph of four indecomposable syzygy
summands. There are no other statuses, unresolved cases, or counterexamples.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `mixed_two_three_pairs`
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
  --bin mixed_two_three_pairs -- \
  --output data/ar-map-counterexample/quantum-gendo-mixed-two-three-pairs-gf.tsv
```

The machine-readable certificate is
`quantum-gendo-mixed-two-three-pairs-gf.tsv`,
with SHA-256 hash

```text
01b0ff25ab47b6fab7c4ec8aad1d87bc5e710a3327b0d3048c4a24f7805b50e2  quantum-gendo-mixed-two-three-pairs-gf.tsv
```

## Result

No algebra in this 400-case family is a counterexample. Claim 3 transfers
these split basic algebras to field extensions, but does not add parameters or
module classes first defined over the extension.

## Canonical implications

Adding any bounded two-dimensional module does not repair the infinite-pd
obstruction attached to either bounded three-dimensional module in this
scope. The remaining two-three summand combination is the pair of the two
three-dimensional modules themselves.
