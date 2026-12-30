# Pilot: near-rigid preprojective-A4 quadruples

Date: 2026-07-21T21:55:54+09:00
Agent: codex
Status: verified-computationally in the exact 64-case sample

## Scope

Inside the bounded 30-module preprojective-`A4` list over `GF(2)`, exactly
4,161 quadruples have both of the following properties:

- exactly one unordered pair of summands is `Ext^1`-incompatible;
- their four triple faces consist of two Auslander--Gorenstein and two
  certified infinite-pd cases.

This pilot classifies 64 deterministically spaced members of that
lexicographically ordered stratum. For sample index `i=0,...,63`, the source
index is

```text
floor(i * 4160 / 63).
```

The exact 64 source indices and selected module sets are recorded in the TSV
header and are reconstructed during audit. This is a coverage pilot, not a
random sample and not an exclusion of the other 4,097 cases.

## Computation

```bash
uv run python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --subset-size 4 --incompatible-pair-count 1 \
  --face-certificate \
  data/ar-map-counterexample/gendo-preprojective-a4-triples-gf2.tsv \
  --require-face-status-count INFINITE_PROJECTIVE_DIMENSION=2 \
  --sample-count 64 \
  --output \
  data/ar-map-counterexample/gendo-preprojective-a4-near-rigid-quadruple-pilot64-gf2.tsv
```

Replacing `--output` with `--audit-certificate` rebuilds the QPA
compatibility relation, the 4,161-member filtered order, and the deterministic
sample, then checks all row encodings, bounds, and classifications.

QPA performs all algebra, module, `Ext^1`, endomorphism-algebra, resolution,
decomposition, and isomorphism computations. The run uses `qpa-rust` Python
binding 0.1.0, Python 3.12.11, right modules over `GF(2)`, conversion bound
eight, resolution and periodicity bounds two, and syzygy-summand-class bound
64. All presentations were certified complete. Final relation-search lengths
were four in six cases, five in 23, six in 24, and seven in 11.

## Output

| outcome | count |
|---|---:|
| an injective has certified infinite projective dimension | 61 |
| terminal map nonbijective | 1 |
| terminal map not well-defined | 2 |
| counterexample | 0 |
| unresolved | 0 |
| **sample total** | **64** |

Every infinite-pd case has a QPA-computed directed-cycle certificate in its
indecomposable syzygy-summand graph.

The machine-readable certificate is
`gendo-preprojective-a4-near-rigid-quadruple-pilot64-gf2.tsv`,
with SHA-256 hash:

```text
301ba5bf07d7aa14cbbf6da6f23ad24dccb17a6e9ef2190f29f7cb26e71087d3  gendo-preprojective-a4-near-rigid-quadruple-pilot64-gf2.tsv
```

## Interpretation

The pilot found no counterexample and no case in the well-defined bijective
locus. Its 61/64 infinite-pd concentration lowers the expected value of a
blind full run, but the remaining 4,097 cases stay open. A structural
reduction or a different module cutoff/construction has better immediate
campaign value than treating this sample as an exclusion.
