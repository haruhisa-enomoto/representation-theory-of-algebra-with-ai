# Computation: triples of two-dimensional quantum modules

Date: 2026-07-21T16:32:13+09:00
Agent: codex
Status: verified-computationally

## Scope

For `p in {3,5,7,11}` and `q in GF(p)^*`, put

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Rust QPA enumerates the `p+1` two-dimensional indecomposable right
`B_q`-modules. For every unordered triple of distinct isomorphism classes
`{M,N,L}`, the computation constructs and classifies

```text
End_{B_q}(B_q ⊕ M ⊕ N ⊕ L).
```

The exact finite scope is

```text
2*C(4,3) + 4*C(6,3) + 6*C(8,3) + 10*C(12,3) = 2,624.
```

It retains parameter values individually and does not assert pairwise
nonisomorphism of the resulting algebras. Parameters and modules first defined
over larger fields, repeated summands, and triples involving modules of other
dimensions are outside the scope.

## Computation

All module enumeration, isomorphism tests, endomorphism algebras, injectives,
and homological tests use Rust QPA with right modules. Four Rust workers
orchestrate independent `(p,q)` jobs; QPA objects and computations remain local
to each worker. Conversion searches six path-length layers and rejects
incomplete relation sets. All 2,624 presentations are complete; final search
length is four in 2,132 cases and five in 492.

Every algebra is Auslander--Gorenstein with terminal permutation `[1,2,3,4]`.
There are no other statuses, unresolved cases, or counterexamples.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `two_dimensional_triples`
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
  --bin two_dimensional_triples -- \
  --output data/ar-map-counterexample/quantum-gendo-two-dimensional-triples-gf.tsv
```

The machine-readable certificate is
`quantum-gendo-two-dimensional-triples-gf.tsv`,
with SHA-256 hash

```text
6ea32a861e80fb1416c7833c036f8da6c39f4c1e71362c92d287df69eaf38420  quantum-gendo-two-dimensional-triples-gf.tsv
```

## Result

No algebra in this 2,624-case family is a counterexample. Claim 3 transfers
these split basic algebras to field extensions, but does not add parameters or
module classes first defined over the extension.

## Canonical implications

Every singleton, pair, and triple made only from the bounded two-dimensional
modules stays on the Auslander--Gorenstein side. The remaining 3,322 unordered
triples inside the length-three module lists contain the simple or at least one
three-dimensional module.
