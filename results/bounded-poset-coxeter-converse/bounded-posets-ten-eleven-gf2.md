# Computation: bounded-poset Coxeter converse at ten and eleven points

Date: 2026-08-06T00:20:37+09:00
Agent: codex
Status: verified-computationally

## Question and exact scope

For every isomorphism class of bounded posets with exactly ten or exactly
eleven points, use the generator-selected linear extension to test over
`GF(2)` whether the Coxeter row-pivot condition `C=Pi U` holds. For every
survivor, independently use QPA to test Auslander regularity and compare the
row pivot with the terminal injective support of the corresponding
indecomposable projective. A later
[strengthened census](all-linear-extensions-through-eleven.md) searches every
linear extension and closes this original ordering gap.

The calculation covers exactly 16,999 ten-point and 183,231 eleven-point
bounded posets in the displayed representative order. Together with the
strengthened census, this excludes `GF(2)` counterexamples through eleven
points for every linear extension. It makes no claim about larger posets or
all other characteristics.

## Conventions and implementation

- Coefficient field: `GF(2)`.
- Modules: finitely generated right modules.
- Poset encoding: the full reflexive relation in a linear extension, with the
  adjoined minimum first and maximum last.
- Isomorphism-free generation: `lib/incidence_posets.py`; every bounded
  `n`-point poset is obtained by adjoining a bottom and top to one canonical
  representative of an unlabeled `(n-2)`-point poset.  Canonicalization is
  exact under all permutations within isomorphism-invariant blocks.
- Coxeter matrix and row pivots: exact integer arithmetic in
  `lib/incidence_posets.py`.
- Terminal support: the upper-link Bass formula over `GF(2)`, implemented in
  `lib/incidence_posets.py` and proved in the thread's
  [upper-link note](../../threads/bounded-poset-coxeter-converse/notes/2026-08-06-002037-upper-link-bass-formula.md).
- Algebra audit: Python QPA bindings, backed by `qpa-core`/`qpa-gbnp` 0.1.0;
  repository preflight reported port commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` and passed its smoke computation.
  The classifier uses right modules, constructs minimal resolutions, and
  checks every Auslander bound with resolution cutoff `2n+2`.  No survivor
  reached the cutoff.
- Driver: `experiments/bounded-poset-coxeter-converse/census.py`.

Exact commands:

```bash
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/bounded-poset-coxeter-converse/census.py \
  --size 10 --qpa \
  --output data/bounded-poset-coxeter-converse/bounded-posets-size-10-gf2.json

UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/bounded-poset-coxeter-converse/census.py \
  --size 11 --qpa \
  --output data/bounded-poset-coxeter-converse/bounded-posets-size-11-gf2.json
```

The two ignored JSON files record the exact relations, Coxeter pivots,
terminal supports, and QPA classification of every Coxeter-good survivor.

## Results

| points | bounded posets | Coxeter-bad | Coxeter-good | pivot terminal pointwise | terminal-covered | QPA Auslander--Gorenstein |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 16,999 | 16,883 | 116 | 116 | 116 | 116 |
| 11 | 183,231 | 182,966 | 265 | 265 | 265 | 265 |

Thus every Coxeter-good poset in these two strata is Auslander regular.  The
stronger pointwise pattern also holds: for every vertex `x`, its Coxeter row
pivot occurs in the terminal injective term of `P(x)`.  This pointwise
statement is recorded only in the finite scope above.

## Verification

The reusable generator was checked against the standard unlabeled-poset
counts through eight interior points, ending in 16,999.  Unit tests also cover
the diamond and a five-point failure case.  The completed validation commands
were:

```bash
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python -m pytest -q \
  tests/test_incidence_posets.py tests/test_ar_map_qpa.py
UV_CACHE_DIR=/tmp/homological-uv-cache uv run ruff check \
  lib/incidence_posets.py tests/test_incidence_posets.py \
  experiments/bounded-poset-coxeter-converse/census.py
```

They returned seven passing tests and no lint errors.  A separate JSON audit
checked the record counts, pointwise/coverage flags, and QPA status of every
stored survivor.

## Canonical implications

- Extend the exact `GF(2)` no-counterexample boundary from nine through eleven
  points.
- Retain the universal converse as open; this finite calculation supports but
  does not prove the required cancellation-free topological implication.
