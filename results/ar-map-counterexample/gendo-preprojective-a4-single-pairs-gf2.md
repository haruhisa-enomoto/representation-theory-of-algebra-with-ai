# Computation: small generator-cogenerators over preprojective A4

Date: 2026-07-21T13:52:14+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `B` be the preprojective algebra of Dynkin type `A4` over `GF(2)`. Rust
QPA enumerates the 30 nonprojective indecomposable right `B`-modules of length
at most five. For every singleton or pair `S` in that list, the calculation
constructs

```text
E_S = End_B(B ⊕ ⊕_{X in S} X)
```

as a basic bound-quiver algebra and tests whether its right
Auslander--Reiten map is well-defined and bijective without `E_S` being
Auslander--Gorenstein. The exact finite scope has
`30 + binomial(30,2) = 465` subset-indexed cases. It does not assert that the
length cutoff exhausts all indecomposable `B`-modules, and it does not include
subsets of size at least three, repeated nonprojective summands, or
generator-cogenerators first defined over a larger field.

## Conventions and encoding

The doubled `A4` quiver has arrows

```text
0 -> 1, 1 -> 0, 1 -> 2, 2 -> 1, 2 -> 3, 3 -> 2
```

and preprojective relations
`a0*a1=0`, `a1*a0+a2*a3=0`, `a3*a2+a4*a5=0`, and
`a5*a4=0`. All modules are right modules. The program compares the bounded
indecomposable enumeration with the four QPA-computed indecomposable
projectives and retains exactly 30 nonprojective isomorphism classes.

Case indices run from zero through 464. For each module `i`, the singleton
`{i}` is followed by the pairs `{i,j}` with `j>i`, in QPA's deterministic
module-enumeration order. Each certificate row includes both the one-based
module indices and their dimension vectors.

The endomorphism-algebra conversion searches through path-length layer eight
and rejects a row unless Rust QPA certifies that its relation set is complete.
All 465 searches completed: their final search lengths were four in 144 cases,
five in 257 cases, six in 63 cases, and seven in one case.

The shared classifier uses QPA projective covers, injectives, minimal
resolutions, tops, duals, decompositions, and module-isomorphism tests. It
computes two resolution steps, checks whole-syzygy periodicity through that
depth, and then explores up to 64 nonprojective indecomposable syzygy-summand
classes. Every infinite-projective-dimension outcome is certified by a
directed cycle in that summand graph; the largest graph actually explored had
20 classes.

## Implementation

- Program: `experiments/ar-map-counterexample/gendo-preprojective-a4-rust-qpa`
- Shared classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: specialized `GF(2)` backend
- Module side: right
- Nondeterminism: none apart from the recorded elapsed-time column
- Compatibility gate: the Rust-QPA projective/injective-resolution fixtures
  passed before this campaign run
- Engine revision: not pinned; the Rust-QPA crate API is treated as stable

Exact invocation from the repository root:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/gendo-preprojective-a4-rust-qpa/Cargo.toml -- \
  --output data/ar-map-counterexample/gendo-preprojective-a4-single-pairs-gf2.tsv
```

## Output

| classification | count |
|---|---:|
| Auslander--Gorenstein | 284 |
| infinite projective dimension of an indecomposable injective | 181 |
| all other classifications | 0 |
| unresolved | 0 |
| counterexample | 0 |
| **total** | **465** |

The machine-readable certificate is
`gendo-preprojective-a4-single-pairs-gf2.tsv`.
Its SHA-256 hash is:

```text
36d88f2ac79c2a8cc541756671f862d74e4c69c098d55d75850043496a42533a  gendo-preprojective-a4-single-pairs-gf2.tsv
```

## Result

No algebra in this 465-member family is a counterexample. Every algebra whose
right Auslander--Reiten map could be well-defined and bijective is among the
284 Auslander--Gorenstein cases; every other case has an indecomposable
injective of certified infinite projective dimension.

Claim 3 transfers the same conclusion to every field extension of `GF(2)` for
these 465 base-changed split basic algebras. This does not enumerate all
generator-cogenerators over the algebraic closure.

## Canonical implications

Preprojective `A4` reaches the relevant homological locus frequently, but the
singleton/pair stratum is completely excluded. Larger subsets over the same
base remain a structured next stratum; the syzygy-summand-cycle certificate
keeps their growing decomposable resolutions exact rather than cutoff-based.
