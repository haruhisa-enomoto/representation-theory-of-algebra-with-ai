# Canonical matrix-transpose first-contact battery

Date: 2026-07-12

Exact command:

```bash
bash tools/uv-run python experiments/incidence-op/canonical_matrix_transpose_battery.py
```

Field: GF(2). Conventions: right modules; quotient closure uses direct
sums and submodule closure uses the full joint-kernel test. This reruns
only the fixed incidence campaign battery and is not a poset census.

| case | indec. | states | Q/S singleton multisets | S/Q(Pop) singleton multisets | Horn rules Q/S/Q(Pop) |
|---|---:|---:|---|---|---|
| hereditary_A3_source_poset | 6 | 24 | False | True | 11/11/11 |
| diamond_commutative_square | 11 | 168 | True | True | 25/25/25 |
| poset_n5_01_02_03_04_13_23 | 18 | 1536 | False | True | 66/67/67 |
| poset_n5_01_02_03_04_13_14_23 | 19 | 1800 | False | True | 70/80/80 |
| poset_n6_01_02_03_04_05_14_15_24_34 | 38 | 172800 | False | True | 279/430/430 |

Every graded profile agrees with its S and opposite-Q profile. The diamond
is self-dual and also passes the stronger singleton test. Every non-self-dual
battery member fails the Q/S singleton-closure multiset test, while S agrees
with Q of the opposite as required by vector-space duality. Therefore the
profile equality is not induced by a relabeling which conjugates the two
closure operators, nor by a coordinatewise evaluation/coevaluation transpose.
The full sorted multisets and profiles are in the paired JSON.

## First five-element case: top/socle block migration

Delete the dumped identity tautology at every target. The connected
components of the remaining minimal rooted Horn hypergraph are the
top-support blocks on FAC and the socle-support blocks on SUB. Their
exact profiles are:

| side | block size | states | profile coefficients in increasing degree |
|---|---:|---:|---|
| FAC | 11 | 32 | `[1, 1, 3, 3, 4, 5, 4, 4, 3, 2, 1, 1]` |
| FAC | 5 | 12 | `[1, 2, 3, 3, 2, 1]` |
| FAC | 1 | 2 | `[1, 1]` |
| FAC | 1 | 2 | `[1, 1]` |
| SUB | 17 | 768 | `[1, 4, 11, 23, 39, 58, 76, 90, 97, 95, 85, 69, 51, 34, 20, 10, 4, 1]` |
| SUB | 1 | 2 | `[1, 1]` |

Thus the component size multisets are `11,5,1,1` and `17,1`; the
minimal rooted Horn hypergraphs are not isomorphic. Writing the two
nontrivial FAC profiles as `F11,F5` and the SUB profile as `G17`,
direct convolution verifies

```text
G17(q) = (1+q) F11(q) F5(q).
```

Equivalently, one Boolean FAC factor and both nontrivial FAC blocks
merge into the connected 17-vertex SUB block. The total cyclotomic
factors therefore match by migration, not as canonical component
factors. Exact integer factorizations are stored in the JSON.
