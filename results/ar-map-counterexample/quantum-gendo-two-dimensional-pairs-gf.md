# Computation: pairs of two-dimensional quantum modules

Date: 2026-07-21T15:42:11+09:00
Agent: codex
Status: verified-computationally

## Scope

For `p in {3,5,7,11}` and `q in GF(p)^*`, put

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Rust QPA enumerates the `p+1` two-dimensional indecomposable right
`B_q`-modules. For every unordered pair of distinct isomorphism classes
`{M,N}`, the computation constructs and classifies

```text
End_{B_q}(B_q ⊕ M ⊕ N).
```

The exact finite scope is

```text
2*C(4,2) + 4*C(6,2) + 6*C(8,2) + 10*C(12,2) = 900.
```

It retains parameter values individually and does not assert pairwise
nonisomorphism of the resulting algebras. Parameters and modules first defined
over larger fields, repeated summands, and triples are outside the scope.

## Computation

All module enumeration, isomorphism tests, endomorphism algebras, injectives,
and homological tests use Rust QPA with right modules. Conversion searches six
path-length layers and rejects incomplete relation sets. All 900 presentations
are complete; final search length is four in 524 cases and five in 376.

Every algebra is Auslander--Gorenstein with terminal permutation `[1,2,3]`.
There are no other statuses, unresolved cases, or counterexamples.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `two_dimensional_pairs`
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
  --bin two_dimensional_pairs -- \
  --output data/ar-map-counterexample/quantum-gendo-two-dimensional-pairs-gf.tsv
```

The machine-readable certificate is
`quantum-gendo-two-dimensional-pairs-gf.tsv`,
with SHA-256 hash

```text
d8e2f0d2d808ba1d65433b2bbd56e3389074778fc1823948cbbb200a069f05a9  quantum-gendo-two-dimensional-pairs-gf.tsv
```

## Result

No algebra in this 900-case family is a counterexample. Claim 3 transfers
these split basic algebras to field extensions, but does not add parameters or
module classes first defined over the extension.

## Canonical implications

Together with claim 12, every singleton and every distinct pair drawn from
the bounded two-dimensional module lists lies on the Auslander--Gorenstein
side. Blindly adding more such summands is therefore lower-value than mixing a
two-dimensional module with one of the obstructed three-dimensional modules.
