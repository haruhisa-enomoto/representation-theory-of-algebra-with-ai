# Computation: near-rigid preprojective-A4 quadruples

Date: 2026-07-21T23:27:18+09:00
Agent: codex
Status: verified-computationally in the exact 4,161-case scope below

## Scope

Let `B` be the preprojective algebra of Dynkin type `A4` over `GF(2)`, and
let `X_1,...,X_30` be the nonprojective indecomposable right `B`-modules of
length at most five in QPA's bounded enumeration. This calculation classifies
every four-element set `S` satisfying both conditions:

- exactly one unordered pair in `S` is `Ext^1`-incompatible;
- the four triple faces have status profile two Auslander--Gorenstein and two
  certified infinite projective dimension in the completed triple
  certificate.

There are exactly 4,161 such sets. For each one QPA classifies

```text
End_B(B direct-sum (direct-sum_{X in S} X)).
```

This is the full stratum whose earlier 64-case deterministic pilot left 4,097
cases open.

## Computation

The required engine gate was

```bash
UV_CACHE_DIR=/tmp/homological-conjectures-uv-cache \
  uv run --no-sync python tools/research_preflight.py --profile qpa
```

It passed the Python-binding import and exact `GF(5)` smoke computation. The
classification used

```bash
UV_CACHE_DIR=/tmp/homological-conjectures-uv-cache \
  uv run --no-sync python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --subset-size 4 --incompatible-pair-count 1 \
  --face-certificate \
  data/ar-map-counterexample/gendo-preprojective-a4-triples-gf2.tsv \
  --require-face-status-count INFINITE_PROJECTIVE_DIMENSION=2 \
  --output \
  data/ar-map-counterexample/gendo-preprojective-a4-near-rigid-quadruples-gf2.tsv
```

The actual run partitioned the filtered order into the four disjoint intervals
`[0,1041)`, `[1041,2081)`, `[2081,3121)`, and `[3121,4161)` and launched the
same command four times in parallel with the corresponding `--start-index`,
`--end-index`, and temporary output. The rows were merged in global-index
order. The serial sum of per-case timings was 5,826,333 ms; the slowest case
was 3,867 ms.

QPA performed the quotient-algebra, module, `Ext^1`, endomorphism-algebra,
resolution, decomposition, and isomorphism computations. Python performed
only selection, batching, and TSV handling. The run used the `qpa-rust`
Python binding 0.1.0, Python 3.12.11, right modules over `GF(2)`, conversion
bound eight, resolution and periodicity bounds two, and syzygy-summand-class
bound 64. All presentations were certified complete. Final relation-search
lengths were four in 192 cases, five in 1,741, six in 1,654, seven in 529,
and eight in 45.

The merged certificate was audited by reconstructing the QPA module list,
the directed `Ext^1` compatibility matrix, all 4,161 filtered selections, and
every row encoding:

```bash
UV_CACHE_DIR=/tmp/homological-conjectures-uv-cache \
  uv run --no-sync python \
  experiments/ar-map-counterexample/gendo-preprojective-a4-python-qpa.py \
  --subset-size 4 --incompatible-pair-count 1 \
  --face-certificate \
  data/ar-map-counterexample/gendo-preprojective-a4-triples-gf2.tsv \
  --require-face-status-count INFINITE_PROJECTIVE_DIMENSION=2 \
  --audit-certificate \
  data/ar-map-counterexample/gendo-preprojective-a4-near-rigid-quadruples-gf2.tsv
```

The audit found 4,161 consecutive rows, no cutoff, and no counterexample. A
separate comparison matched all mathematical fields of the 64 overlapping
pilot rows.

## Output

| outcome | count |
|---|---:|
| an injective has certified infinite projective dimension | 4,061 |
| terminal map well-defined but nonbijective | 38 |
| terminal map not well-defined | 62 |
| Auslander--Gorenstein | 0 |
| counterexample | 0 |
| unresolved | 0 |
| **total** | **4,161** |

Every infinite-pd case is witnessed by a directed cycle in the
QPA-computed graph of indecomposable syzygy summands.

The machine-readable certificate is
`gendo-preprojective-a4-near-rigid-quadruples-gf2.tsv`,
with SHA-256 hash

```text
8290b09d403ec3c5a73c1dbd065b2afee3c137edff4473c04bda7b8df80762d9  gendo-preprojective-a4-near-rigid-quadruples-gf2.tsv
```

## Interpretation

This exhausts the nearest nonrigid quadruple layer in the bounded 30-module
list and replaces the pilot evidence by an exact exclusion. By the
split-basic scalar-extension result in claim 3, the same classifications hold
after base change to every extension of `GF(2)` for these exact algebras.
Other quadruple face profiles, modules outside the recorded list, and modules
first defined over a larger field remain outside the scope.
