# Edge-subdivision diagnostic for rank-three g-fans

Date: 2026-09-09T20:45:46+09:00
Agent: Codex
Status: verified-computationally at the stated finite scope.

## Scope and method

For each of the 61 source representatives from AHIKM III,
arXiv:2508.18678v1, subdivide every two-dimensional cone that is not a
face of either distinguished projective cone. Insert the sum of its
primitive generators. This exhausts 1,710 operations on those
representatives, without quotienting operations by source automorphisms.
It is not an exhaustive search of nonconvex fans.

The source input is
`data/g-fan-classification/rank-four-products.json`, field
`rank_three_fans`, previously reconstructed from the versioned TeX table.
See [the input manifest](../g-fan-classification/rank-four-products.md).
All 61 input fans are also embedded in the output for local witness
verification. The source reconstruction is independent of this diagnostic.

Backend: Python 3.12.11, integer determinants, exact incidence, and finite
poset calculations. The small witness verifier additionally uses the
existing SymPy 1.14.0 supporting-plane and mutation-relation implementation
in `lib/g_fan_geometry.py`. No QPA, algebra, module, or field-specific
computation is involved. The arbitrary-field exclusions depend on the
published arbitrary-field convex classification and the argument in the
[proof note](../../threads/g-fan-rank-three-realization/notes/2026-09-09-204546-subdivision-obstructions.md).

Conventions: primitive integral rays; maximal cones are triples of zero-based
ray indices; equivalence is coordinate permutation and simultaneous sign
reversal, a group of order 12. Convexity concerns the union of primitive
g-simplices, not just completeness of the fan.

## Commands and local output

From the repository root:

```sh
uv run python experiments/g-fan-rank-three-realization/subdivision_probe.py --out data/g-fan-rank-three-realization/subdivision-probe.json
uv run python experiments/g-fan-rank-three-realization/subdivision_probe.py --verify data/g-fan-rank-three-realization/subdivision-probe.json
```

The output `data/g-fan-rank-three-realization/subdivision-probe.json`
contains provenance, all input fans, all 1,710 resulting fans and checks,
the ten-ray excluded subdivision, and both inverse candidates of source
entry 10. It is local and ignored by Git. Exact coordinates of the two
witnesses are also preserved in the tracked proof note.

If the source input is missing, regenerate it with the existing source helper:

```sh
uv run python tools/fetch_arxiv.py 2508.18678v1
uv run python experiments/g-fan-classification/rank_four_products.py --out data/g-fan-classification/rank-four-products.json
```

## Results

Every generated fan is complete and nonsingular by stellar subdivision
of a complete nonsingular source fan. Every generated simplicial complex
passes the direct flag test. At every tested edge, positivity of the
subdivision agrees exactly with equality of the two original wall
coefficients, as proved in the note.

| Positivity and wall-normal tests | Convexity | Operations | Interpretation |
|---|---|---:|---|
| Pass | Convex | 76 | Matches a published realizable fan |
| Pass | Convex | 36 | 19 inequivalent fans excluded by the full convex catalog |
| Pass | Nonconvex | 351 | Realization undetermined |
| At least one fails | Either | 1,247 | Fails a necessary condition for a g-fan |

All 463 operations passing both tests have oriented adjacency equal to the
Hasse graph of a semidistributive lattice with the required extrema. This
is checked by transitive closure, absence of redundant directed edges,
unique joins and meets, and both semidistributive identities on every
triple. These order conditions do not eliminate the 36 convex exclusions.

The directed graph of source-to-source convex subdivisions reaches exactly
source entries `1,2,3,4,5,6,7,8,9,11,12,13,15,19,27` from entry 1.
This is a statement about convex intermediate fans only.

The small verifier returned:

```json
{
  "excluded_subdivision_rays": 10,
  "excluded_subdivision_cones": 16,
  "irreducible_source_table_number": 10,
  "inverse_candidates": 2,
  "status": "verified"
}
```

The ten-ray certificate is source entry 8 subdivided at
`cone((0,0,−1),(1,−1,0))`. It passes all stated tests and fails exact
comparison with every convex source class. The nine-ray certificate is
source entry 10; each of its two possible inverse edge subdivisions has
a wall coefficient −1. The latter exclusion does not depend on keeping
intermediate fans convex.
