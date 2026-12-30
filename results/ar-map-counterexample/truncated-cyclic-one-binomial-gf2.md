# Computation: truncated cyclic one-binomial algebras

Date: 2026-07-21T11:47:41+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Over `GF(2)`, test a controlled nonmonomial cyclic family for a well-defined
bijective right Auslander--Reiten map without the Auslander--Gorenstein
property.

Let `Q` range over connected simple directed quivers containing an oriented
cycle, let `J` be the arrow ideal, and choose `L` equal to three or four. For
each pair of distinct parallel paths `p,q` with
`2 <= length(p),length(q) < L`, the tested algebra is

```text
A = GF(2)Q / (J^L, p+q).
```

The search is complete for three and four vertices and contains exactly 4,448
presentation orbits. It does not cover loops, parallel arrows, five or more
vertices, truncation at `J^5` or deeper, more than one nonmonomial relation, or
other coefficient fields.

## Conventions and encoding

The quiver generator enumerates every subset of ordered arrows between
distinct vertices, keeps weakly connected quivers with a directed cycle, and
canonicalizes under every vertex permutation. For each quiver, the binomial
pair is canonicalized under the quiver automorphism group. Different retained
presentations may still define isomorphic quotient algebras, so the count is
of presentation orbits rather than asserted algebra-isomorphism classes.

The relations generating `J^L` are every path of length exactly `L`. This makes
the quotient finite-dimensional even though `Q` contains a cycle. Certificate
vertices and arrow indices are zero-based. The algebras and finitely generated
right modules are constructed by Rust QPA. The shared classifier first checks
the necessary 1-Gorenstein condition by computing each indecomposable
injective and testing whether its projective cover is injective.

## Implementation

- Program: `experiments/ar-map-counterexample/truncated-cyclic-rust-qpa`
- Shared module classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Coefficients: specialized `GF(2)` backend
- Nondeterminism: none; candidates and retained results have deterministic
  ordering.
- Compatibility gate: the Rust-QPA projective/injective-resolution fixtures
  passed before the runs.
- Calibration: the diamond is Auslander--Gorenstein with terminal
  `[4,3,2,1]`, while the pentagon is nonbijective with terminal
  `[5,5,4,2,1]`.

Every run used this form:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline --quiet \
  --manifest-path experiments/ar-map-counterexample/truncated-cyclic-rust-qpa/Cargo.toml -- \
  --vertices N --truncation L --field gf2 [--min-arrows A --max-arrows A] \
  --threads T --batch-size B --record-survivors-only --output OUTPUT
```

The exact runs were:

| vertices | `L` | arrows | threads | batch |
|---:|---:|---:|---:|---:|
| 3 | 3 | all | 4 | 500 |
| 4 | 3 | all | 12 | 1,000 |
| 3 | 4 | all | 8 | 1,000 |
| 4 | 4 | 5 | 12 | 10 |
| 4 | 4 | 6 | 12 | 50 |
| 4 | 4 | 7 | 12 | 100 |
| 4 | 4 | 8 | 12 | 100 |
| 4 | 4 | 9 | 12 | 50 |
| 4 | 4 | 10 | 6 | 25 |
| 4 | 4 | 11 | 4 | 10 |
| 4 | 4 | 12 | 2 | 2 |

The `J^4` four-vertex stratum was split by arrow count because dense
truncation ideals make quotient Gröbner calculations much slower. The split
changes scheduling only and partitions the complete 4,130-presentation
stratum.

## Output

| vertices | truncation | presentations | not 1-Gorenstein |
|---:|---:|---:|---:|
| 3 | `J^3` | 3 | 3 |
| 4 | `J^3` | 281 | 281 |
| 3 | `J^4` | 34 | 34 |
| 4 | `J^4` | 4,130 | 4,130 |
| **Total** |  | **4,448** | **4,448** |

Every candidate fails the first necessary gate. Consequently there are no
well-defined/bijective survivors, counterexamples, or resolution cutoffs.

The compact machine-readable certificate is
`truncated-cyclic-one-binomial-gf2.tsv`.
Its SHA-256 hash is:

```text
ab3e52263cb9d45374fe1274cc74ada12fbf0ca8db46b28563458c202c74db85  truncated-cyclic-one-binomial-gf2.tsv
```

## Result

There is no `GF(2)` counterexample in this finite cyclic family. More sharply,
none of the 4,448 presentations reaches the terminal-map calculation because
all fail the necessary 1-Gorenstein cover test.

By claim 3, the same failure holds after extending each presentation to the
algebraic closure of `GF(2)`. This does not control other characteristics or
relation coefficients not defined over `GF(2)`.

## Canonical implications

Uniform failure at the first gate indicates that radical-power truncation plus
an arbitrary single binomial is a poor source of candidates. Further search
should impose 1-Gorenstein structure at generation time rather than enlarging
this brute-force cyclic family.
