# Rank-four product fan census

Date: 2026-09-06T06:45:11+09:00
Agent: Codex
Status: verified-computationally

This census constructs every decomposable rank-four convex fan from the
published ranks two and three, and deduplicates under coordinate
permutation and simultaneous global sign reversal. The
[proof](../../threads/g-fan-classification/notes/2026-09-06-070438-decomposable-rank-four-classification.md)
establishes the arbitrary-field algebraic scope and exhaustion.

```sh
uv run python experiments/g-fan-classification/rank_four_products.py --out data/g-fan-classification/rank-four-products.json
```

Backend: Python 3.12.11 and SymPy 1.14.0, exact integer/rational geometry.
The geometry operations subsequently moved without algorithmic change to
`lib/g_fan_geometry.py`; six targeted geometry/QPA interface tests passed
with `uv run python -m pytest -q tests/test_g_fan_geometry.py tests/test_finite_type_g_fan_qpa.py`.

Input: the first TikZ fan picture in each file under
`references/items/arxiv/2508.18678v1/source/Tables/Figures_61alg_poly/`,
and the 16 rank-two quadrant pairs described in the proof.
Output: `data/g-fan-classification/rank-four-products.json` (local, ignored).
The output stores all 61 rank-three fans and all 88 product classes by
primitive rays and maximal cones. Ray indices are zero-based. Factor
records specify a rank-three source-table number or rank-two quadrant data;
the recorded fan is the canonical representative of the product's orbit.

All 61 source fans pass exact unimodularity, orthant, support-hyperplane,
two-cones-per-wall, and convex mutation checks. Three-clique counts match
the source's silting counts and satisfy Euler's formula. Their block types
are 54 connected, six of type 2+1, and one fully decomposable.

The rank-four output has exactly 88 classes: `3+1:54`, `2+2:27`,
`2+1+1:6`, `1+1+1+1:1`. The analytical Burnside count independently
explains the 27 in type 2+2. Reversing separate factors independently
would impose an incorrect equivalence and is tested against explicitly.

Completeness of source fans comes from the source classification, and
completeness of products from the product theorem. The geometry checker
alone is not a completeness verifier for arbitrary input fans.
