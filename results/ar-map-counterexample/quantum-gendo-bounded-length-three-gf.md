# Computation: bounded small modules over quantum complete intersections

Date: 2026-07-21T15:30:51+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For `p in {3,5,7,11}` and every `q in GF(p)^*`, let

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

Rust QPA enumerates every nonprojective indecomposable right `B_q`-module `M`
of length at most three and constructs the basic algebra

```text
E_{p,q,M} = End_{B_q}(B_q ⊕ M).
```

For each fixed `p,q`, the enumeration contains one one-dimensional module,
`p+1` two-dimensional modules, and two three-dimensional modules. Across all
22 nonzero parameter values, the exact scope therefore has 266 cases. It does
not cover longer modules, parameters outside the prime fields, repeated
summands, or sums of several nonprojective modules.

## Computation and certificate

All algebra, module-enumeration, isomorphism, endomorphism-algebra, resolution,
decomposition, and injective computations use Rust QPA with right modules.
The endomorphism conversion searches six path-length layers and rejects an
incomplete relation set. All 266 conversions are complete. Their final search
length is three, four, or five according as `dim M` is one, two, or three.

The classifier takes one preliminary resolution step and then explores up to
32 indecomposable syzygy-summand classes. Every one- and three-dimensional
case has an injective of infinite projective dimension, certified by a cycle
in a graph of exactly four classes. Every two-dimensional case is
Auslander--Gorenstein with terminal permutation `[1,2]`.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`, binary
  `bounded_length_three`
- Shared classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: exact prime-field backend
- Module side: right
- Nondeterminism: none apart from the recorded elapsed-time column
- Engine revision: not pinned; the Rust-QPA crate API is treated as stable

Exact invocation from the repository root:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml \
  --bin bounded_length_three -- \
  --output data/ar-map-counterexample/quantum-gendo-bounded-length-three-gf.tsv
```

## Output

| module dimension | count | classification |
|---:|---:|---|
| 1 | 22 | infinite pd by four-class cycle |
| 2 | 200 | Auslander--Gorenstein |
| 3 | 44 | infinite pd by four-class cycle |
| **total** | **266** | no counterexample |

The machine-readable certificate is
`quantum-gendo-bounded-length-three-gf.tsv`,
with SHA-256 hash

```text
b75dd17bfc003729ac84f565f4868f904beb702b180f9c0db107886762f93681  quantum-gendo-bounded-length-three-gf.tsv
```

## Result

No algebra in the 266-case stratum is a counterexample. Each is either
Auslander--Gorenstein or has an indecomposable injective of certified infinite
projective dimension. Claim 3 transfers these split basic algebras to field
extensions, but does not add modules or parameters first defined over the
larger field.

## Canonical implications

All single nonprojective summands of length at most three are exhausted for
these small-prime quantum bases. The sharp dimension pattern suggests that
sums of two distinct two-dimensional modules are the next controlled stratum:
they start from modules whose individual extensions are already AG.
