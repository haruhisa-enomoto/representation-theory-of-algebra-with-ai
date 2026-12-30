# Computation: complementary bounded quantum-module triples

Date: 2026-07-21T16:54:18+09:00
Agent: codex
Status: verified-computationally

## Scope

For `p in {3,5,7,11}` and `q in GF(p)^*`, put

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Rust QPA enumerates one simple, `p+1` two-dimensional, and two
three-dimensional nonprojective indecomposable right `B_q`-modules of length
at most three. This computation covers every unordered triple containing the
simple or at least one three-dimensional module, complementing the pure
two-dimensional triples in claim 17. The exact finite scope is

```text
2*(C(7,3)-C(4,3)) + 4*(C(9,3)-C(6,3))
+ 6*(C(11,3)-C(8,3)) + 10*(C(15,3)-C(12,3)) = 3,322.
```

It retains parameter values individually and does not assert pairwise
nonisomorphism of the resulting algebras. Parameters and modules first defined
over larger fields, modules of length above three, repeated summands, and
larger sums are outside the scope.

## Computation

All module enumeration, isomorphism tests, endomorphism algebras, injectives,
and homological tests use Rust QPA with right modules. Four Rust workers
orchestrate independent `(p,q)` jobs; QPA objects and computations remain local
to each worker. Conversion first searches six path-length layers. Exactly 22
simple-plus-two-three-dimensional presentations require the configured retry;
all are certified complete at bound eight with final search length seven. The
other 3,300 presentations are certified complete at bound six: 900 have final
search length five and 2,400 have final search length six.

The classification by dimension multiset is:

| Dimensions | Cases | Classification |
| --- | ---: | --- |
| `(1,2,2)` | 900 | Auslander--Gorenstein, terminal `[1,2,3,4]` |
| `(1,2,3)` | 400 | terminal assignment not well-defined |
| `(1,3,3)` | 22 | terminal assignment not well-defined |
| `(2,2,3)` | 1,800 | Auslander--Gorenstein, terminal `[1,2,3,4]` |
| `(2,3,3)` | 200 | injective 3 has certified infinite projective dimension |

For `(1,2,3)`, the degree-three multiplicity vectors are `[0,0,0,2]` and
`[0,3,0,0]`, each in 200 cases. For `(1,3,3)`, the vector is `[0,4,0,0]` in
all 22 cases. Every `(2,3,3)` infinite projective dimension is certified by a
directed cycle in a graph of five indecomposable syzygy summands. There are no
other statuses, unresolved cases, or counterexamples.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `remaining_triples`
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
  --bin remaining_triples -- \
  --output data/ar-map-counterexample/quantum-gendo-remaining-triples-gf.tsv
```

The machine-readable certificate is
`quantum-gendo-remaining-triples-gf.tsv`,
with SHA-256 hash

```text
69e4414ffd177fb219ecdd90afc895c2270832fce582ba519da0065a934f45d1  quantum-gendo-remaining-triples-gf.tsv
```

## Result

No algebra in this 3,322-case complementary family is a counterexample. Claim
3 transfers these split basic algebras to field extensions, but does not add
parameters or module classes first defined over the extension.

Together with claim 17, this completes all 5,946 unordered triples from the
length-three module lists. Of these, 5,324 are Auslander--Gorenstein, 200 have
a certified infinite-pd injective, and 422 have no well-defined terminal
assignment.

## Canonical implications

Adding a second two-dimensional module repairs the obstruction in every
`(2,2,3)` triple, although every `(2,3)` pair has infinite-pd. By contrast,
every `(2,3,3)` triple remains infinite-pd. The 900 quadruples of type
`(2,2,3,3)` are therefore a focused next test of this repair boundary.
