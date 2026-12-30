# Computation: extensions of nonrigid AG preprojective-A4 triples

Date: 2026-07-21T21:50:43+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `B` be preprojective `A4` over `GF(2)`, and let `X_1,...,X_30` be the
nonprojective indecomposable right `B`-modules of length at most five in the
QPA enumeration. Among the 928 Auslander--Gorenstein triples in claim 9, QPA
`Ext^1` computations show that 910 are rigid and 18 are nonrigid.

This calculation classifies every four-element subset containing one of those
18 exceptional nonrigid Auslander--Gorenstein triples. It tests the immediate
one-summand boundary leaving the rigid AG locus. The exact scope contains 468
quadruples. It does not cover other quadruples, modules beyond the length-five
cutoff, additions of two or more summands at once, or modules first defined
over a larger field.

## Selection and conventions

Python reads the completed 4,060-row triple certificate and enumerates the
quadruples lexicographically. QPA computes all directed `Ext^1` groups. A
triple is rigid exactly when every directed `Ext^1` between its summands
vanishes; the selector retains a quadruple when at least one of its triple
faces is both nonrigid and classified as Auslander--Gorenstein.

For a subset `S`, its incompatibility count is the number of unordered pairs
`{X_i,X_j}` for which at least one of
`Ext_B^1(X_i,X_j)` and `Ext_B^1(X_j,X_i)` is nonzero. The 468 selected
quadruples have incompatibility counts two through five.

QPA performs every algebra and module operation: bounded indecomposable
enumeration, `Ext^1`, endomorphism-algebra construction, projective
resolutions, syzygies, decompositions, and module-isomorphism tests. Python
supplies only the finite selector, orchestration, and certificate handling.

## Computation

The exact run was:

```bash
uv run python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --subset-size 4 \
  --face-certificate \
  data/ar-map-counterexample/gendo-preprojective-a4-triples-gf2.tsv \
  --require-nonrigid-face-status AUSLANDER_GORENSTEIN \
  --output \
  data/ar-map-counterexample/gendo-preprojective-a4-nonrigid-ag-triple-extensions-gf2.tsv
```

The same selector with `--audit-certificate` rebuilds the candidate list and
checks exact coverage, row encodings, relation-conversion bounds, aggregate
classifications, and cross-tabs by triple-face profile and incompatibility
count.

Implementation metadata:

- QPA API: `qpa-rust` Python binding 0.1.0
- Python: 3.12.11
- Coefficients: `GF(2)`
- Module side: right
- Shared classifier: `lib/ar_map_qpa`
- Module-length bound: five
- Conversion bound: eight
- Resolution bound: two
- Periodicity bound: two
- Syzygy-summand-class bound: 64

All endomorphism presentations were certified complete. Their final
relation-search lengths were five in 180 cases, six in 191, seven in 95, and
eight in two. Every infinite-pd classification has a QPA-computed directed
cycle in the graph of indecomposable syzygy summands. No cutoff occurred.

## Output

The aggregate classification is:

| quadruple outcome | count |
|---|---:|
| Auslander--Gorenstein | 130 |
| an injective has certified infinite projective dimension | 258 |
| terminal map nonbijective | 80 |
| counterexample | 0 |
| unresolved | 0 |
| **total** | **468** |

The incompatibility count separates the outcomes sharply inside this
selected stratum:

| incompatible pairs | AG | infinite-pd | nonbijective | total |
|---:|---:|---:|---:|---:|
| 2 | 130 | 0 | 0 | 130 |
| 3 | 0 | 162 | 80 | 242 |
| 4 | 0 | 80 | 0 | 80 |
| 5 | 0 | 16 | 0 | 16 |

The triple-face profiles give the compatible cross-check:

| triple-face profile | AG | infinite-pd | nonbijective |
|---|---:|---:|---:|
| 2 AG, 2 infinite-pd | 130 | 18 | 80 |
| 1 AG, 3 infinite-pd | 0 | 220 | 0 |
| 1 AG, 2 infinite-pd, 1 nonbijective | 0 | 20 | 0 |

The machine-readable certificate is
`gendo-preprojective-a4-nonrigid-ag-triple-extensions-gf2.tsv`.
Its SHA-256 hash is:

```text
8cc706ac9afd929342064622cbe7a5e7ecd9f473ca78187f5af7dc7023281e62  gendo-preprojective-a4-nonrigid-ag-triple-extensions-gf2.tsv
```

## Result

No one-summand extension of an exceptional nonrigid AG triple in this bounded
list is a counterexample. The extensions either remain AG, acquire an
infinite-pd injective, or lose bijectivity of the terminal map. By claim 3,
the exact classification transfers to every field extension of `GF(2)` for
these split basic algebras.
