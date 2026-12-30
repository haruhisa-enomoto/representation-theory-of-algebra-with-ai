# Computation: quantum generator-cogenerators over small prime fields

Date: 2026-07-21T15:20:09+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For `p` in `{3,5,7,11}` and `q in GF(p)^*`, let

```text
B_q = GF(p)<x,y> / (x^2, y^2, xy-q*yx).
```

This four-dimensional quantum complete intersection is selfinjective. Let `S`
be its simple right module. For every `0<=n<=3`, Rust QPA computes
`Omega^n S` and the basic endomorphism algebra

```text
E_{p,q,n} = End_{B_q}(B_q ⊕ Omega^n S).
```

The exact finite scope contains
`(2+4+6+10)*4=88` parameter-and-syzygy cases. Parameter values are retained
individually; no claim is made that the resulting algebras are pairwise
nonisomorphic. Parameters outside these prime fields and syzygy degrees above
three are not covered.

## Conventions and certificate

The base quiver has one vertex and loops `x,y`, with displayed relations in
the path-multiplication convention. All modules are right modules. QPA returns
dimension `1,3,5,7` for `S,Omega S,Omega^2 S,Omega^3 S`, respectively.

For each direct sum, Rust QPA constructs the endomorphism algebra as a basic
two-vertex bound-quiver algebra. The conversion searches through path-length
layer six and rejects an incomplete result. All 88 conversions are complete:
the final relation-search length is three for `n=0` and five for `1<=n<=3`.

The shared classifier takes one preliminary resolution step and then explores
up to 32 QPA-computed indecomposable syzygy-summand classes. In every case the
second indecomposable injective has infinite projective dimension, certified
by a directed cycle in a graph of exactly four classes. No cutoff is treated
as a classification.

## Implementation

- Program: `experiments/ar-map-counterexample/quantum-gendo-rust-qpa`
- Shared classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: exact prime-field backend
- Module side: right
- Nondeterminism: none apart from the recorded elapsed-time column
- Compatibility gate: the Rust-QPA projective/injective-resolution fixtures
  passed before this campaign run
- Engine revision: not pinned; the Rust-QPA crate API is treated as stable

Exact invocation from the repository root:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/quantum-gendo-rust-qpa/Cargo.toml -- \
  --output data/ar-map-counterexample/quantum-gendo-small-primes-gf.tsv
```

## Output

| field | nonzero parameters | syzygy degrees | infinite-pd | other |
|---|---:|---:|---:|---:|
| `GF(3)` | 2 | 4 | 8 | 0 |
| `GF(5)` | 4 | 4 | 16 | 0 |
| `GF(7)` | 6 | 4 | 24 | 0 |
| `GF(11)` | 10 | 4 | 40 | 0 |
| **total** | **22** |  | **88** | **0** |

The machine-readable certificate is
`quantum-gendo-small-primes-gf.tsv`.
Its SHA-256 hash is:

```text
fabfe35d001706e02235532f36b4335786fceaf05e9b2520ccbf765e20e70ec1  quantum-gendo-small-primes-gf.tsv
```

## Result

No algebra in the 88-case stratum is a counterexample. Every one has an
indecomposable injective of certified infinite projective dimension, so its
right Auslander--Reiten map is not well-defined.

Claim 3 transfers each exclusion to the corresponding base-changed algebra
over every extension of its prime field. This does not cover quantum
parameters that are not in the prime subfield.

## Canonical implications

The selfinjective parameterized base avoids the uniform 1-Gorenstein failure
of claim 10, but simple-module syzygy extensions uniformly acquire an
infinite-pd injective. A more promising gendo-symmetric parameter route would
need a different nonprojective summand rather than deeper syzygies of `S`.
