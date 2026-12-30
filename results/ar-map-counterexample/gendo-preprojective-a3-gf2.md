# Computation: generator-cogenerators over preprojective A3

Date: 2026-07-21T12:48:31+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `B` be the preprojective algebra of Dynkin type `A3` over `GF(2)`. The
calculation enumerates the nine nonprojective indecomposable right `B`-modules
of length at most five. For every nonempty subset `S` of their isomorphism
classes, it constructs

```text
E_S = End_B(B ⊕ ⊕_{X in S} X)
```

as a basic bound-quiver algebra and tests whether its right Auslander--Reiten
map is well-defined and bijective without `E_S` being
Auslander--Gorenstein. The finite scope contains all `2^9-1=511` nonempty
subsets. It does not assert that the length cutoff exhausts all indecomposable
`B`-modules, and it does not cover repeated nonprojective summands, other
symmetric base algebras, or generator-cogenerators not arising from this
`GF(2)` module list.

## Conventions and encoding

The doubled `A3` quiver has arrows

```text
0 -> 1, 1 -> 0, 1 -> 2, 2 -> 1
```

and relations `a0*a1=0`, `a1*a0+a2*a3=0`, and `a3*a2=0`. All module and
endomorphism-algebra computations use finitely generated right modules. Rust
QPA finds 12 indecomposables of length at most five: the three indecomposable
projectives and nine nonprojectives, so this length cutoff contains the full
module list used by the experiment. A mask from 1 through 511 selects the
nonprojective summands in the deterministic QPA enumeration order.

The shared classifier uses QPA projective covers, injectives, minimal
resolutions, tops, duals, decompositions, and module-isomorphism tests. For a
dimension that does not terminate by degree 12, it first searches for a
periodic whole-syzygy sequence. If that does not close, it decomposes syzygies
and explores up to 64 nonprojective isomorphism classes. A directed cycle in
this summand graph certifies infinite projective dimension because minimal
projective covers and syzygies are additive on finite direct sums.

## Implementation

- Program: `experiments/ar-map-counterexample/gendo-preprojective-rust-qpa`
- Shared classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: specialized `GF(2)` backend
- Module side: right
- Nondeterminism: none
- Compatibility gate: the Rust-QPA projective/injective-resolution fixtures
  passed before the run.
- Engine revision: not pinned; the Rust-QPA crate API is treated as stable.

Exact invocation from the repository root:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline \
  --manifest-path experiments/ar-map-counterexample/gendo-preprojective-rust-qpa/Cargo.toml -- \
  --periodicity-bound 12 --summand-class-bound 64 \
  --output data/ar-map-counterexample/gendo-preprojective-a3-gf2.tsv
```

## Output

| classification | count |
|---|---:|
| Auslander--Gorenstein | 184 |
| infinite projective dimension of an indecomposable injective | 135 |
| well-defined but nonbijective terminal map | 174 |
| terminal map not well-defined | 18 |
| unresolved | 0 |
| counterexample | 0 |
| **total** | **511** |

Of the 135 infinite-dimensional cases, 127 have an eventually periodic whole
syzygy sequence within degree 12. The remaining eight close by a finite cycle
in the graph of indecomposable syzygy summands. Thus no runtime cutoff is
treated as a classification.

The machine-readable certificate is
`gendo-preprojective-a3-gf2.tsv`.
Its SHA-256 hash is:

```text
61937426e2269cab020ed463cacb2615876a71ec9fc00a717ceb5dea36a694be  gendo-preprojective-a3-gf2.tsv
```

## Result

No algebra in this 511-member family is a counterexample. Every algebra with a
well-defined bijective right Auslander--Reiten map is among the 184
Auslander--Gorenstein cases.

Claim 3 transfers the same conclusion to every field extension of `GF(2)` for
these 511 base-changed split basic algebras. This does not enumerate all
generator-cogenerators over the algebraic closure.

## Canonical implications

The generator-cogenerator construction successfully avoids the uniform
first-gate failure seen in random truncated cyclic presentations, but the
smallest preprojective base still gives no counterexample. The reusable
syzygy-summand-cycle certificate makes broader structured searches practical
without misclassifying growing resolutions as cutoffs.
