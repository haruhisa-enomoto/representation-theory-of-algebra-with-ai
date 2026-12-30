# Computation: small cyclic rank-two radical-square-zero algebras

Date: 2026-07-21T22:41:22+09:00
Agent: codex
Status: verified-computationally

## Scope

For nonnegative multiplicities `(l1,l2,a12,a21)`, let `Q` have `l1` loops at
vertex 1, `l2` loops at vertex 2, `a12` arrows from 1 to 2, and `a21` arrows
from 2 to 1. Over `GF(2)`, put

```text
A = GF(2)Q/J^2.
```

The complete primary scope consists of the 38 labeled multiplicity tuples
with total arrow count two, three, or four for which:

- `Q` is connected;
- `Q` contains an oriented cycle; and
- the separated quiver is non-Dynkin.

The last condition is a cheap certificate that every retained algebra is
representation-infinite; no representation-finiteness algorithm is run.
Every indecomposable right module of total dimension at most four is tested.
The tuple `(0,2,1,0)`, which gives two loops at vertex 2 and one arrow
`1->2`, is also searched through dimension six.

## Method

Python generates the 38 multiplicity tuples. QPA constructs each quotient,
enumerates indecomposable modules, and computes syzygies and Ext. A module is
accepted as self-orthogonal only when its indecomposable syzygy types close
within eight types and every Hom quotient computing positive self-Ext
vanishes. Every ordered cross-Ext direction is then checked between accepted
types, and the compatibility graph is searched for a clique of size three.

## Implementation and reproduction

- Program:
  `experiments/boundedness-counterexample/rank2-small-radical-square-zero-python-qpa.py`
- Reusable closure code: `lib/boundedness_qpa.py`
- Backend: `qpa-rust` Python binding version `0.1.0`
- Python: `3.12.11`
- Field and side: `GF(2)`, finitely generated right modules
- Certificate:
  `data/boundedness-counterexample/rank2-small-radical-square-zero-gf2.json`

Run from the repository root:

```bash
uv run python \
  experiments/boundedness-counterexample/rank2-small-radical-square-zero-python-qpa.py
```

Two complete runs produced byte-identical certificates with SHA-256

```text
d08dbabc28247c32549eb7e9278548d39e1089d99725c9b211267e0762e5a71e
```

## Result

Across the 38 primary rows:

```text
indecomposable occurrences       2,279
self-orthogonal occurrences        152
all-degree compatible pairs         68
oversized cliques                    0
unresolved closures                  0
```

For `(0,2,1,0)` through dimension six, QPA finds 54 indecomposables, five
self-orthogonal types, and three compatible pairs. Its maximum compatibility
clique has size two, equal to the algebra rank.

Thus there is no boundedness counterexample in either recorded finite scope.
This does not exclude modules above the stated dimension bounds or
radical-square-zero rank-two quivers with more than four arrows.

## Canonical implications

Small representation-infinite radical-square-zero rank-two algebras already
produce many self-orthogonal modules and compatible pairs, but no three-way
all-degree compatibility in the tested range. A further indiscriminate
dimension enlargement has lower expected value than a mechanism designed to
force a compatible triangle.
