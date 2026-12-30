# Computation: `(2,2,3,3)` quantum-module quadruples

Date: 2026-07-21T17:21:09+09:00
Agent: codex
Status: verified-computationally

## Scope

For `p in {3,5,7,11}` and `q in GF(p)^*`, put

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Rust QPA enumerates the `p+1` two-dimensional and the two three-dimensional
indecomposable right `B_q`-modules. For every unordered pair `{M,N}` of
distinct two-dimensional modules, the computation constructs and classifies

```text
End_{B_q}(B_q ⊕ M ⊕ N ⊕ U_q ⊕ V_q),
```

where `U_q,V_q` are both three-dimensional modules. The exact finite scope is

```text
2*C(4,2) + 4*C(6,2) + 6*C(8,2) + 10*C(12,2) = 900.
```

It retains parameter values individually and does not assert pairwise
nonisomorphism of the resulting algebras. Parameters and modules first defined
over larger fields, modules of length above three, repeated summands, and
other quadruple dimension types are outside the scope.

## Computation

All module enumeration, isomorphism tests, endomorphism algebras, injectives,
and homological tests use Rust QPA with right modules. Four Rust workers
orchestrate independent `(p,q)` jobs; QPA objects and computations remain local
to each worker. The six-layer conversion does not certify completeness in
this stratum, so every case uses the configured QPA retry. All 900 relation
presentations are certified complete at bound eight, with final search length
eight.

Every algebra has injective 4 of infinite projective dimension. In each case,
the certificate is a directed cycle in a graph of five indecomposable syzygy
summands. There are no other statuses, unresolved cases, or counterexamples.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `two_two_three_three_quadruples`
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
  --bin two_two_three_three_quadruples -- \
  --output data/ar-map-counterexample/quantum-gendo-two-two-three-three-quadruples-gf.tsv
```

The machine-readable certificate is
`quantum-gendo-two-two-three-three-quadruples-gf.tsv`,
with SHA-256 hash

```text
48e35ded5d93ff32b125d685e2419144e0d8e6280e28ce6e5999704e4a1fe274  quantum-gendo-two-two-three-three-quadruples-gf.tsv
```

## Result

No algebra in this 900-case family is a counterexample. Claim 3 transfers
these split basic algebras to field extensions, but does not add parameters or
module classes first defined over the extension.

## Canonical implications

Adding a second bounded two-dimensional module never repairs the infinite-pd
obstruction when both bounded three-dimensional modules are present. Since
every nonzero finite-field parameter is a root of unity, the next quantum test
should address characteristic zero and non-root-of-unity `q` rather than add
more finite primes.
