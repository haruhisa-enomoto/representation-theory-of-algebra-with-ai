# Computation: pairs containing the simple quantum module

Date: 2026-07-21T16:13:43+09:00
Agent: codex
Status: verified-computationally

## Scope

For `p in {3,5,7,11}` and `q in GF(p)^*`, put

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Let `S_q` be the simple right module. Rust QPA enumerates `p+1`
two-dimensional and two three-dimensional indecomposable right
`B_q`-modules. For each such module `M`, the computation constructs and
classifies

```text
End_{B_q}(B_q ⊕ S_q ⊕ M).
```

The exact finite scope is

```text
2*(4+2) + 4*(6+2) + 6*(8+2) + 10*(12+2) = 244.
```

It retains parameter values individually and does not assert pairwise
nonisomorphism of the resulting algebras. Parameters and modules first defined
over larger fields, modules of length above three, and larger sums are outside
the scope.

## Computation

All module enumeration, isomorphism tests, endomorphism algebras, injectives,
and homological tests use Rust QPA with right modules. Conversion searches six
path-length layers and rejects incomplete relation sets. All 244 presentations
are complete.

The classification is:

- In all 200 cases with `dim M=2`, injective 2 has infinite projective
  dimension, certified by a directed cycle in a graph of four indecomposable
  syzygy summands. The final relation-search length is four.
- In all 44 cases with `dim M=3`, the terminal assignment is not well-defined
  at injective 2 in degree three. The two multiplicity vectors are `[0,0,3]`
  and `[0,4,0]`, each occurring 22 times. The final relation-search length is
  five.

There are no other statuses, unresolved cases, or counterexamples.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `simple_pairs`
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
  --bin simple_pairs -- \
  --output data/ar-map-counterexample/quantum-gendo-simple-pairs-gf.tsv
```

The machine-readable certificate is
`quantum-gendo-simple-pairs-gf.tsv`,
with SHA-256 hash

```text
d1c61dcf4a4b8e1f179a4e88e8c8bb0e66c0db6dcbc48c60e7856710454b287b  quantum-gendo-simple-pairs-gf.tsv
```

## Result

No algebra in this 244-case family is a counterexample. Claim 3 transfers
these split basic algebras to field extensions, but does not add parameters or
module classes first defined over the extension.

Together with claims 13--15, this completes all unordered pairs from the
length-three module lists. Across the 1,566 pair-indexed algebras, 900 are
Auslander--Gorenstein, 622 have a certified infinite-pd injective, and 44 have
no well-defined terminal assignment.

## Canonical implications

The two-summand stratum is exhausted inside these bounded module lists. The
next clean stratum is triples of the two-dimensional modules, whose singleton
and pair extensions are uniformly Auslander--Gorenstein.
