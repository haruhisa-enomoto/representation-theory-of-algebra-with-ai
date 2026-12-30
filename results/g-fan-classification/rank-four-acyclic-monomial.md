# Acyclic monomial rank-four classification

Date: 2026-09-06T09:17:46+09:00
Agent: Codex
Status: verified-computationally over GF(5); arbitrary-field conclusion uses the linked proofs

The [classification proof](../../threads/g-fan-classification/notes/2026-09-06-091746-acyclic-monomial-rank-four-classification.md)
reduces all acyclic monomial presentations to 53 orbits and proves that the
21 convex fan classes below are the complete list over every field.
The field-transfer argument is a proof, not an inference from agreement
of calculations in several characteristics.

```sh
uv run python experiments/g-fan-classification/acyclic_monomial_rank_four.py generate data/g-fan-classification/rank-four-acyclic-monomial-gf5.json
uv run python experiments/g-fan-classification/acyclic_monomial_rank_four.py verify data/g-fan-classification/rank-four-acyclic-monomial-gf5.json
uv run python experiments/g-fan-classification/acyclic_monomial_rank_four.py field-transfer data/g-fan-classification/rank-four-acyclic-monomial-gf5.json
uv run python experiments/g-fan-classification/acyclic_monomial_rank_four.py verify-transfer data/g-fan-classification/rank-four-acyclic-monomial-gf5-field-transfer.json
```

Backend: Python 3.12.11, QPA Rust Python package `qpa-rust` 0.1.0,
SymPy 1.14.0. Algebra and module computations are over `GF(5)`, using
right modules and path multiplication from left to right. The QPA
preflight passed in this session. Fan equivalence is `S₄ × {±1}`.

Generation finished at 08:55:19+09:00 on 2026-09-06, taking 1.68 seconds.
Verification finished at 08:57:04, taking 2.24 seconds. The field-transfer
premises and their verification completed at 09:12:38. The finite counts are
22 non-Schurian exclusions, one τ-infinite bipartite square, and 30
exhausted finite AR catalogs, of which 21 give convex fans and nine do not.

All vertices 0,1,2,3 are present, including unlisted isolated vertices.
An entry `ij` denotes the arrow `i→j`; `ijk` denotes the zero path
`i→j→k`. The algebra is the path algebra modulo the listed zero paths.
These same presentations work over every field.

| Class | Arrows | Zero paths | Rays | Maximal cones |
|---|---|---|---:|---:|
| 1 | none | none | 8 | 16 |
| 2 | 01 | none | 9 | 20 |
| 3 | 01,02 | none | 11 | 28 |
| 4 | 01,02,12 | 012 | 13 | 36 |
| 5 | 01,02,12,13 | 012 | 19 | 65 |
| 6 | 01,02,12,23 | 012,023 | 15 | 46 |
| 7 | 01,02,12,23 | 012,123 | 16 | 51 |
| 8 | 01,02,13 | none | 14 | 42 |
| 9 | 01,02,13 | 013 | 12 | 33 |
| 10 | 01,02,13,23 | 013 | 17 | 56 |
| 11 | 01,02,13,23 | 013,023 | 14 | 42 |
| 12 | 01,02,13,32 | 013 | 17 | 56 |
| 13 | 01,02,13,32 | 013,132 | 15 | 47 |
| 14 | 01,02,30 | 301 | 13 | 37 |
| 15 | 01,02,31 | none | 14 | 42 |
| 16 | 01,12 | none | 11 | 28 |
| 17 | 01,12 | 012 | 10 | 24 |
| 18 | 01,12,23 | none | 14 | 42 |
| 19 | 01,12,23 | 012 | 12 | 33 |
| 20 | 01,12,23 | 012,123 | 11 | 29 |
| 21 | 01,23 | none | 10 | 25 |

Fourteen classes are connected. The other seven comprise four of block
type 3+1 and one each of types 2+2, 2+1+1, and 1+1+1+1.

The primary certificate records every presentation, projective dimension
vectors, and all modules and g-fan data for the 30 finite cases. Modules
are stored by dimension vectors and integer arrow matrices. It also stores
all `Hom(M,τN)` dimensions, g-vectors, τ-rigid indices, complete fans,
convexity checks, and explicit non-supporting-simplex witnesses. The
verification JSON certifies all 30 AR catalogs and all 21 fan classes.

The field-transfer certificate records 28 representation-finite string
cases, 22 monomial path-basis exclusions, the arbitrary-field affine-square
exclusion, and the two characteristic-free corner obstructions at atlases
11963 and 12370. It reads the existing rank-three source fans, corner atlas,
and closed 6–10 completion certificate. The verifier rechecks all these
finite premises.

The four local ignored outputs under `data/g-fan-classification/` are
`rank-four-acyclic-monomial-gf5.json`, its `-verification.json`, its
`-field-transfer.json`, and its `-field-transfer-verification.json`.
