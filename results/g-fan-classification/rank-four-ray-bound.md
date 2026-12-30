# Exact rank-four ray bounds

Date: 2026-09-06T07:03:08+09:00
Agent: Codex
Status: verified-computationally

The [mathematical argument](../../threads/g-fan-classification/notes/2026-09-06-070438-finite-rank-four-candidate-bounds.md)
reduces vertices to integral solutions of four independent ternary facet
equations. Rank-three corner sections then sharpen the resulting bound.
The following commands generate and verify the necessary sets:

```sh
uv run python experiments/g-fan-classification/rank_four_ray_bound.py --out data/g-fan-classification/rank-four-ray-bound.json
uv run python experiments/g-fan-classification/verify_rank_four_ray_bound.py data/g-fan-classification/rank-four-ray-bound.json --out data/g-fan-classification/rank-four-ray-bound-verification.json
uv run python experiments/g-fan-classification/rank_four_corner_bound.py --out data/g-fan-classification/rank-four-corner-bound.json
```

Backend: Python 3.12.11; NumPy 2.5.1 for exact bounded int64 determinant
arithmetic; SymPy 1.14.0 for independent exact rank tests. No floating-point
linear algebra is used. The programs are deterministic. The final command
also reads the 61 rank-three fans in `rank-four-products.json`.

The first run exhausts 1,581,580 four-element subsets of the 80 nonzero
ternary normals. Of these, 1,164,480 are independent and 839,936 have an
integral solution, counted with multiplicity before the sum filter.
After imposing `|Σv_i| ≤ 1`, there are 3,322 distinct candidate vertices
and their maximal coordinate has absolute value ten. Runtime was about
2.8 seconds. The normal matrix and vertex attaining ten are saved;
attainment in this superset does not imply algebraic realization.

The independent verifier uses the elementary bound 16 and enumerates all
3,417 nondecreasing integer vectors in `[-16,16]⁴` with the sum condition.
It tests whether their supporting ternary normals span dimension four,
expands coordinate permutations, and matches all 3,322 vectors exactly.
This changes both the enumeration objects and the linear-algebra method.

The third run verifies coordinate bound two in the published rank-three
table and filters candidate vertices by
`|v_i| ≤ 2(1+|v_j|)` for every `i,j`. It leaves 1,522 vertices with
coordinate bound eight. The resulting necessary primitive-ray universe
contains 3,786 vectors, all saved in `rank-four-corner-bound.json`.

All three outputs are local ignored files under `data/g-fan-classification/`.
The statement applying these finite computations to every target fan
requires the reflexivity, corner-section, and convex-hull arguments in
the linked note. None of these lists is a realizability classification.
