# Computation: one-binomial field comparison

Date: 2026-07-21T11:22:11+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Test whether changing the exact coefficient field from `GF(2)` to `GF(3)` or
the rationals changes the AR-map classification in the field-independent part
of the small acyclic relation-family search.

For each field the finite scope contains 290,369 presentation orbits:

- one binomial relation on connected simple acyclic quivers with four, five,
  or six vertices; and
- one binomial plus one monomial relation on four or five vertices, and on six
  vertices with six through nine arrows.

Thus 580,738 new field/presentation pairs were computed over `GF(3)` and `Q`,
in addition to the 290,369 previously computed over `GF(2)`. Multi-binomial
families are excluded because their existing relation-space canonicalizer is
specifically linear algebra over `GF(2)`.

## Conventions and encoding

The quiver, relation, path, and right-module conventions are those in
[`small-acyclic-relation-families.md`](small-acyclic-relation-families.md).
Every binomial relation is the coefficient-one relation `p+q`; the mixed
family also has one zero-path relation. Relation paths have length at least
two.

The generator is identical in all three fields. Rust QPA performs the actual
quotient and module computations. Certificates retain every case passing the
necessary 1-Gorenstein gate. For each stratum, the SHA-256 digest of the
non-comment certificate lines includes the column header and all retained
rows, so equality of the digest asserts equality of candidate identifiers,
presentations, statuses, and witness details, not merely equality of aggregate
counts.

## Implementation

- Program: `experiments/ar-map-counterexample/one-binomial-acyclic-rust-qpa`
- Shared module classifier: `lib/ar-map-rust-qpa`
- Backend/API: source-faithful Rust QPA port, `qpa-core` and `qpa-gbnp` 0.1.0
- Rust toolchain: `rustc 1.89.0`, `cargo 1.89.0`
- Fields: specialized `GF(2)`, prime-field `GF(3)`, and exact rationals
- Resolution cutoff: `2n+2`; no run reached it
- Nondeterminism: none; parallel scheduling does not change ordered output
- Compatibility gate: the Rust-QPA projective/injective-resolution fixtures
  passed before the runs.
- Calibrations over both new fields: diamond Auslander--Gorenstein with
  terminal `[4,3,2,1]`, pentagon nonbijective with terminal `[5,5,4,2,1]`, and
  `M3` not well-defined with terminal multiplicity two.

The new `GF(3)` and rational runs used:

```bash
CARGO_TARGET_DIR=/tmp/homological-conjectures-qpa-rust \
  cargo +1.89.0 run --release --offline --quiet \
  --manifest-path experiments/ar-map-counterexample/one-binomial-acyclic-rust-qpa/Cargo.toml -- \
  --field FIELD --family FAMILY --vertices N \
  [--min-arrows 6 --max-arrows 9] \
  --threads T --batch-size B --record-survivors-only --output OUTPUT
```

Here `FIELD` was separately `gf3` and `q`. For both fields, `(FAMILY,N,T,B)`
was `(one-binomial,4,2,100)`, `(one-binomial,5,4,500)`,
`(one-binomial,6,8,5000)`, `(binomial-plus-monomial,4,2,100)`,
`(binomial-plus-monomial,5,4,1000)`, and
`(binomial-plus-monomial,6,8,5000)`. Only the final run used the displayed
arrow restriction. The output paths were disposable full certificates under
`.research-scratch/ar-map-counterexample/field-probe/`; their aggregate counts
and normalized survivor-row hashes are preserved in the comparison
certificate.

## Output

Every field has the same aggregate:

| family | presentations | not 1-Gorenstein | not well-defined | nonbijective | Auslander--Gorenstein |
|---|---:|---:|---:|---:|---:|
| one binomial | 80,364 | 80,353 | 0 | 5 | 6 |
| binomial + monomial | 210,005 | 209,990 | 1 | 6 | 8 |
| **Total per field** | **290,369** | **290,343** | **1** | **11** | **14** |

No candidate has status `COUNTEREXAMPLE` or `RESOLUTION_BOUND`. More strongly,
the normalized survivor certificate hash agrees across `GF(2)`, `GF(3)`, and
`Q` in each of the six strata. The machine-readable comparison certificate is
`one-binomial-field-comparison.tsv`.

Its SHA-256 hash is:

```text
ffa1725ad4a8fa3d943d3e2fee8d980e37fe913af5fa23c4476cccf5fca21c75  one-binomial-field-comparison.tsv
```

## Result

No classification changes between characteristic two, characteristic three,
and characteristic zero in this 290,369-presentation scope. In particular,
there is no counterexample.

By scalar-extension invariance for split basic algebras (claim 3), the `GF(2)`
and `GF(3)` calculations transfer to their algebraic closures, while the
rational calculation transfers to every characteristic-zero field extension.
Therefore the same coefficient-one presentations give no counterexample over
algebraically closed fields of characteristics zero, two, or three.

## Canonical implications

The observed rigidity across three exact fields reduces the expected value of
repeating these coefficient-one strata in further prime characteristics.
Higher-value next searches should introduce genuine relation parameters or a
controlled cyclic family.
