# Representation-finite quadratic string g-fans in rank four

Date: 2026-09-06T10:59:59.924884+09:00
Agent: Codex
Status: verified-computationally, with the accompanying any-field proof

The full representation-finite quadratic string family has 333 convex
rank-four g-fan classes: 268 connected and 65 decomposable. The enumeration
contains 2,971 presentations up to vertex permutation and passage to the
opposite, of which 1,403 are convex and 1,568 are nonconvex. The family
includes loops. No representation-infinite or higher-relation presentation
is included in this family classification.

| Indecomposables per presentation | Presentations | Convex | Nonconvex | Fan classes within stratum |
|---|---:|---:|---:|---:|
| 0–20 | 713 | 499 | 214 | 148 |
| 21–40 | 1115 | 536 | 579 | 240 |
| 41–80 | 860 | 272 | 588 | 162 |
| 81–300 | 283 | 96 | 187 | 64 |

The strata select whole presentations by their exact string counts; they
are not caps on AR enumeration. Class numbers in the last column are
local to each stratum and cannot be added. The matching program checks
the union against the entire combinatorially enumerated family and
records 333 pairwise inequivalent full fans. Every connected example
matches one of the 307 necessary connected candidates; every decomposable
one matches one of the 88 product classes.

## Algebraic verification

Generation uses QPA's uncapped Auslander–Reiten closure, cross-checked
against the exact signed-arrow automaton count. All 713 presentations
in the first stratum have their full AR catalogs, τ-Hom matrices, and
fans verified. For each of the other 2,258 presentations, the smaller
verification proves either a complete convex fan from its ray-module
witnesses and exact orthant coverage, or nonconvexity from one actual
maximal g-simplex and a violating actual g-ray. It does not audit the
remaining saved AR modules or all cones in nonconvex cases. This smaller
certificate is sufficient for every convexity decision and listed fan.

Backend: Python 3.12.11, QPA Rust through Python (`qpa-rust` 0.1.0),
SymPy 1.14.0; GF(5), right modules, paths multiplied left to right.
Relations are zero-based vertex sequences. The proof for fixed string
presentations extends each fan and each convexity decision to every field.

## Regeneration and local files

The reused gentle certificates and their generation are recorded in
[the gentle-family manifest](rank-four-finite-gentle.md).

```sh
uv run python experiments/g-fan-classification/finite_gentle_rank_four.py generate data/g-fan-classification/rank-four-quadratic-string-0-20-gf5.json --family quadratic-string --min-modules 0 --max-modules 20 --reuse data/g-fan-classification/rank-four-finite-gentle-gf5.json
uv run python experiments/g-fan-classification/finite_gentle_rank_four.py verify data/g-fan-classification/rank-four-quadratic-string-0-20-gf5.json --family quadratic-string --min-modules 0 --max-modules 20
uv run python experiments/g-fan-classification/finite_gentle_rank_four.py generate data/g-fan-classification/rank-four-quadratic-string-21-40-gf5.json --family quadratic-string --min-modules 21 --max-modules 40 --reuse data/g-fan-classification/rank-four-finite-gentle-gf5.json
uv run python experiments/g-fan-classification/finite_gentle_rank_four.py verify-fans data/g-fan-classification/rank-four-quadratic-string-21-40-gf5.json --family quadratic-string --min-modules 21 --max-modules 40
uv run python experiments/g-fan-classification/finite_gentle_rank_four.py generate data/g-fan-classification/rank-four-quadratic-string-41-80-gf5.json --family quadratic-string --min-modules 41 --max-modules 80 --reuse data/g-fan-classification/rank-four-finite-gentle-gf5.json
uv run python experiments/g-fan-classification/finite_gentle_rank_four.py verify-fans data/g-fan-classification/rank-four-quadratic-string-41-80-gf5.json --family quadratic-string --min-modules 41 --max-modules 80
uv run python experiments/g-fan-classification/finite_gentle_rank_four.py generate data/g-fan-classification/rank-four-quadratic-string-81-300-gf5.json --family quadratic-string --min-modules 81 --max-modules 300 --reuse data/g-fan-classification/rank-four-finite-gentle-gf5.json
uv run python experiments/g-fan-classification/finite_gentle_rank_four.py verify-fans data/g-fan-classification/rank-four-quadratic-string-81-300-gf5.json --family quadratic-string --min-modules 81 --max-modules 300
uv run python experiments/g-fan-classification/match_realized_fans.py --certificates data/g-fan-classification/rank-four-quadratic-string-0-20-gf5.json data/g-fan-classification/rank-four-quadratic-string-21-40-gf5.json data/g-fan-classification/rank-four-quadratic-string-41-80-gf5.json data/g-fan-classification/rank-four-quadratic-string-81-300-gf5.json --require-quadratic-family --out data/g-fan-classification/rank-four-finite-quadratic-string-matches.json
```

Each of the four generation commands writes the named `.json`; each
verification writes the corresponding `-verification.json`. These eight
local ignored files contain the exact presentations and certificates.
The ninth output,
`data/g-fan-classification/rank-four-finite-quadratic-string-matches.json`,
contains full representative fans, realizing presentations, exact
coordinate permutations and signs, and input digests. Its 268 connected
classes together with all 88 products realize 356 classes over every field.
