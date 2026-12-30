# Preprojective-A4 AR-neighbor closure extension over GF(2)

The QPA AR-neighbor closure of the four indecomposable projectives and the 30
previously enumerated nonprojective modules contains 40 isomorphism classes and
is closed under QPA-computed irreducible predecessors and successors.  The six
new nonprojective classes have total dimensions `6,6,6,6,7,7`; their dimension
vectors are four copies of `[1,2,2,1]`, followed by `[2,2,2,1]` and
`[1,2,2,2]`.

Every singleton or unordered pair containing at least one of the six new
classes was classified.  The exact 201-case stratum splits as follows:

| status | count |
|---|---:|
| Auslander--Gorenstein | 82 |
| certified infinite projective dimension | 119 |
| counterexample | 0 |
| unresolved | 0 |

The corresponding triple stratum has 3,080 cases.  The exact contiguous prefix
`[0,2980)` was completed and audited:

| status | count |
|---|---:|
| Auslander--Gorenstein | 344 |
| certified infinite projective dimension | 2,628 |
| nonbijective terminal map | 8 |
| counterexample | 0 |
| unresolved within the completed prefix | 0 |

The computation stopped before classifying index 2980, the selection
`(27,30,35)`, because the relation search had not certified completeness at
bound 8.  Indices `[2980,3080)` are therefore uncomputed.  No conclusion is
claimed for those 100 triples.

## Reproduction and audit

The engine was `qpa-rust` Python binding 0.1.0 over `GF(2)`, using right
modules, relation-conversion bound 8, resolution and periodicity bounds 2, and
syzygy-summand class bound 64.  The reusable verification program is
[`gendo-preprojective-a4-python-qpa.py`](../../experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py).

Closure summary:
`gendo-preprojective-a4-ar-closure-summary-gf2.json`.

Complete singleton/pair certificate:
`gendo-preprojective-a4-ar-closure-new-single-pairs-gf2.tsv`,
SHA-256 `acba1d404cca4fdf264a371c597b61dc0ec9378dcbb2c869a280556078ed3607`.

Triple selection summary:
`gendo-preprojective-a4-ar-closure-new-triples-selection-gf2.json`.

Completed triple-prefix certificate:
`gendo-preprojective-a4-ar-closure-new-triples-prefix-2980-gf2.tsv`,
SHA-256 `f9dde5d5e04e91b73e247ee7b427431d81d62f0f7cc4f02f86f8a1dc348f4471`.

Audit commands:

```text
uv run python experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py --ar-closure-pool --require-new-module --with-compatibility-summary --audit-certificate data/ar-map-counterexample/gendo-preprojective-a4-ar-closure-new-single-pairs-gf2.tsv

uv run python experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py --subset-size 3 --ar-closure-pool --require-new-module --with-compatibility-summary --audit-certificate data/ar-map-counterexample/gendo-preprojective-a4-ar-closure-new-triples-prefix-2980-gf2.tsv --end-index 2980
```
