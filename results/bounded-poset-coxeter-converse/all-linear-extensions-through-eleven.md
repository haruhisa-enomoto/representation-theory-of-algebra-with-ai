# Computation: bounded-poset Coxeter converse for all linear extensions through eleven points

Date: 2026-08-06T20:38:48+09:00
Agent: codex
Status: verified-computationally

## Question and scope

For every isomorphism class of bounded posets with ten or eleven points, and
for every linear extension of each poset, test over `GF(2)`:

1. whether a poset that fails terminal injective coverage can nevertheless
   have pairwise distinct leftmost nonzero Coxeter-row columns;
2. whether the largest terminal-uncovered label can occur as the leftmost
   nonzero column of any Coxeter row.

The calculation covers exactly 16,999 ten-point and 183,231 eleven-point
bounded posets. It handles all linear extensions without listing them: the
support of the Coxeter matrix is computed once for each unlabeled poset, and
an exact dynamic program constructs topological orders from left to right.
When a vertex is selected, it becomes the leftmost support point of every
row not hit earlier. This both detects an ordering with distinct row minima
and tracks whether the last selected terminal-uncovered vertex becomes any
row minimum.

As a separate characteristic check, QPA reclassified the 116 ten-point and
265 eleven-point Coxeter-good representatives over `GF(3)`.

## Conventions and implementation

- Posets are encoded by their reflexive relation, initially in one linear
  extension with minimum first and maximum last.
- Modules are finitely generated right modules.
- Terminal support is computed over `GF(2)` from the upper-link Bass formula
  in `lib/incidence_posets.py`.
- Coxeter matrices use exact integer arithmetic. Simultaneously relabeling
  rows and columns changes the column order but not the underlying row-support
  set system used by the all-extension search.
- The combinatorial driver is
  `experiments/bounded-poset-coxeter-converse/strengthened-census.py`.
- The characteristic check is
  `experiments/bounded-poset-coxeter-converse/qpa-survivor-characteristic.py`.
- QPA backend: source-faithful Rust QPA port through the Python binding,
  crate/API version `0.1.0`, port commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` (incidental provenance).
- The computations are deterministic and use no random seed.

Exact commands from the repository root:

```bash
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/bounded-poset-coxeter-converse/strengthened-census.py \
  --size 10 \
  --output data/bounded-poset-coxeter-converse/strengthened-census-size-10-gf2.json

UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/bounded-poset-coxeter-converse/strengthened-census.py \
  --size 11 \
  --output data/bounded-poset-coxeter-converse/strengthened-census-size-11-gf2.json

UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/bounded-poset-coxeter-converse/qpa-survivor-characteristic.py \
  --prime 3 --sizes 10 11
```

## Result

| points | bounded posets | terminal-covered | terminal-uncovered | uncovered with a Coxeter-good extension | maximal-missing failure in some extension |
|---:|---:|---:|---:|---:|---:|
| 10 | 16,999 | 116 | 16,883 | 0 | 0 |
| 11 | 183,231 | 265 | 182,966 | 0 | 0 |

Thus, through eleven points over `GF(2)`, no non-Auslander-regular bounded
poset becomes Coxeter-good after changing the linear extension. More strongly,
for every tested poset and every linear extension, if terminal coverage fails
and `q` is the largest uncovered label, then `q` is absent from the entire
row-pivot image. This is the active maximal-missing-label lemma in the exact
finite scope above, not a universal proof.

QPA returned `AUSLANDER_GORENSTEIN` over `GF(3)` for all 116 and 265 stored
survivors, respectively. This checks one additional characteristic; it does
not establish characteristic independence.

The local ignored outputs are:

- `data/bounded-poset-coxeter-converse/strengthened-census-size-10-gf2.json`;
- `data/bounded-poset-coxeter-converse/strengthened-census-size-11-gf2.json`.

Both JSON files contain the exact counts above and an empty witness list; the
program exits nonzero if either target property fails.

## Canonical implications

- The earlier ten/eleven-point census used one generator-selected linear
  extension per isomorphism class. The all-extension dynamic program closes
  that ordering gap through eleven points.
- The maximal-missing-label lemma is now verified for every linear extension
  in the same finite scope.
- The universal Coxeter converse remains open.
