# Computation: one-summand extensions of nonbijective preprojective-A4 triples

Date: 2026-07-21T21:37:06+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `B` be preprojective `A4` over `GF(2)`, and let `X_1,...,X_30` be the
nonprojective indecomposable right `B`-modules of length at most five in the
QPA enumeration. Claim 9 found exactly ten triples `T` for which

```text
End_B(B direct-sum (direct-sum_{X in T} X))
```

has a well-defined but nonbijective right terminal map. This calculation
classifies every four-element subset `S` containing one of those triples. It
therefore tests whether adding one bounded indecomposable summand can repair
the terminal assignment and enter the conjectural locus.

There are exactly 270 such quadruples. Every one contains exactly one of the
ten nonbijective triple faces. The scope does not cover quadruples without a
nonbijective face, modules beyond the length-five cutoff, simultaneous
addition of two or more summands, or modules first defined over a larger
field.

## Selection and computation

Python reads the completed 4,060-row triple certificate and enumerates the
quadruples lexicographically. It retains a quadruple exactly when one of its
four triple faces has status `NONBIJECTIVE`; all 270 selected cases and their
face profiles are rechecked during certificate audit.

QPA performs every algebra and module operation: the bounded indecomposable
enumeration, endomorphism-algebra construction, projective resolutions,
syzygies, decompositions, and module-isomorphism tests. Python supplies only
the finite candidate filter, orchestration, and certificate handling.

Endomorphism-algebra conversion searched through path-length layer eight and
rejected a case unless QPA certified complete relations. All conversions
completed; final search lengths were four in 22 cases, five in 66, six in
132, and seven in 50. The shared classifier used resolution and periodicity
bounds two and a bound of 64 indecomposable syzygy-summand classes. Every
infinite-pd outcome has a directed-cycle certificate, and no cutoff occurred.

## Exact command

The stratum was run with the Python binding to the source-faithful Rust QPA
port:

```bash
uv run python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --subset-size 4 \
  --face-certificate \
  data/ar-map-counterexample/gendo-preprojective-a4-triples-gf2.tsv \
  --require-face-status-count NONBIJECTIVE=1 \
  --output \
  data/ar-map-counterexample/gendo-preprojective-a4-nonbijective-triple-extensions-gf2.tsv
```

The same command with `--audit-certificate` in place of `--output` rebuilds
the candidate list and checks exact coverage, encodings, conversion bounds,
aggregate classifications, and the classification-by-face-profile cross-tab.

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

## Output

| triple-face status profile | quadruple outcome | count |
|---|---|---:|
| 2 AG, 1 infinite-pd, 1 nonbijective | nonbijective | 124 |
| 1 AG, 2 infinite-pd, 1 nonbijective | infinite-pd | 20 |
| 3 infinite-pd, 1 nonbijective | infinite-pd | 126 |
| **total** |  | **270** |

Thus 146 quadruples have an indecomposable injective of certified infinite
projective dimension and 124 have a well-defined but nonbijective terminal
map. There are no Auslander--Gorenstein cases, counterexamples, or unresolved
cases.

The machine-readable certificate is
`gendo-preprojective-a4-nonbijective-triple-extensions-gf2.tsv`.
Its SHA-256 hash is:

```text
86eec856f93b5bd69782eda940b9e5b6016db97241552d9c79da0986d32bc45f  gendo-preprojective-a4-nonbijective-triple-extensions-gf2.tsv
```

## Result

No one-summand extension inside the bounded 30-module list repairs any of the
ten nonbijective triples into a well-defined bijective non-AG algebra. By
claim 3, the same exact classification holds after base change to every field
extension of `GF(2)` for these split basic algebras.
