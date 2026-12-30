# Magnitude under Serre localization and simple deletion

Date: 2026-09-12T20:27:25+09:00
Agent: Codex (GPT-6)

Status: verified-computationally in the following finite scopes over GF(2).
The engine is the qpa-rust Python binding, version 0.1.0; its session
preflight passed. Modules are right modules, arrow matrices act on rows,
and products of paths are in traversal order. SymPy inverts the exact
integer Hom matrices over the rationals.

For a faithful hereditary torsionfree class F with excluded simples S,
the local subcategory consists of M in F with Ext^1(S_j,M)=0 for all j in S.
It is equivalent to mod(e Lambda e), where e is the sum of the remaining
primitive idempotents. The comparisons are

    chi(F) >= chi(local subcategory),
    chi(F) >= number of ambient simples in F,
    chi(F)-chi({M in F : M e_j=0}) >= 1  for each remaining j.

All comparisons passed. The exact scope is:

| Input family | Algebras | Classes | Simple deletions |
| --- | ---: | ---: | ---: |
| Existing hereditary A4,D4,D5,D6,E6 census | 96 | 1,310 | 4,887 |
| All quadratic monomial quotients of all D4,D5 orientations | 104 | 610 | 2,105 |
| Proper quotients in the second row, outside the first row | 80 | 408 | 1,470 |

The first two rows overlap; together they cover 1,718 distinct specified
algebra/class pairs, not 1,920. Equality with the local magnitude occurs in
328 hereditary classes and 369 classes in the full second row. Localization
differences range from zero to seven in the hereditary census and zero to
four in the second row. Simple-deletion drops range from one to eight and
one to four, respectively.

For the fresh quotient algebras, QPA supplies projectives, socles, exact AR
knitting, Hom matrices, and the Ext^1 tests. All are quotients of hereditary
Dynkin algebras, hence representation-finite; the knitting queues exhaust
without caps. Every subset of quadratic paths is used once. In these trees
distinct subsets give distinct quadratic monomial ideals. All faithful
hereditary torsionfree classes are selected by excluding arbitrary subsets
of the simples absent from the socle of the regular module.

The hereditary reanalysis uses the existing QPA Hom matrices and the exact
hereditary Euler formula for Ext^1. Principal matrices also give the
magnitudes of every simple-deletion class. This reanalysis does not rerun
the original QPA census.

Four cyclic Nakayama algebras, constructed with QPA admissible sequences
`[2,3]`, `[3,4,4]`, `[3,3,4]`, and `[4,5,4,3]`, give ten classes. Every one
satisfies chi(F)=b. QPA knitting also matches the independent count
sum of the sequence entries. These checks support the new arrow-count
proof, which establishes equality for all Nakayama ambient algebras over
algebraically closed fields; the checks themselves have only the stated scope.

Exact commands:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/torsionfree_localization.py --output data/magnitude-module-categories/torsionfree-localization.json --hereditary-input data/magnitude-module-categories/auslander-regular-torsionfree.json
uv run python experiments/magnitude-module-categories/verify_torsionfree_nakayama.py --output data/magnitude-module-categories/torsionfree-nakayama.json
```

New output files:

- `data/magnitude-module-categories/torsionfree-localization.json`
- `data/magnitude-module-categories/torsionfree-nakayama.json`

The outputs preserve commands, software version, field and side, module
dimensions, socles, Hom matrices, selected module indices, and magnitudes.
The first also records QPA Ext^1 dimensions for the fresh quotient algebras.
Its hereditary part cites and indexes the existing input file instead of
copying its matrices.

An exploratory Nakayama constructor call first passed a wrapper object to
the knitting interface and failed before doing a computation. The verifier
uses the underlying quotient algebra. No failed run is counted as evidence.

Proofs, interpretation, and the obstruction to extending the old Ext proof:
[Torsionfree magnitude: localization and two proved cases](../../threads/magnitude-module-categories/notes/2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md).
