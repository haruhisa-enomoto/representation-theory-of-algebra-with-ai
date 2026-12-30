# Rank-three hereditary tensor-square capacity over GF(2)

Date: 2026-07-22T12:21:34+09:00
Agent: codex
Status: verified-computationally

## Scope

For nonnegative integers `(m12,m13,m23)`, let `H(m12,m13,m23)` be the
path algebra over `GF(2)` of the acyclic quiver on vertices `1,2,3` having
`mij` arrows `i->j`.  These algebras are hereditary, so positive Ext is
decided by `Ext^1`.

For each recorded row, the elementary letter pool contains every
indecomposable self-orthogonal module of total dimension at most the stated
bound, together with all indecomposable projectives and injectives regardless
of dimension.  Isomorphic duplicates are removed.  The computation records

```text
P(r,s): Ext^{>0}(M_r,M_s)=0,
S(r,s): P(r,s) and Hom(M_r,M_s)=0,
```

and applies the exact length-two tensor-word criterion of
`boundedness-counterexample:20`.

## Result

| `(m12,m13,m23)` | bound | bounded indecomposables | candidate types | elementary letters | positive pairs | strong pairs | words | word-graph edges | maximum clique |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| `(2,2,0)` | 4 | 60 | 61 | 8 | 43 | 18 | 64 | 708 | 9 |
| `(2,0,2)` | 4 | 60 | 62 | 9 | 54 | 20 | 81 | 964 | 9 |
| `(0,2,2)` | 4 | 60 | 61 | 8 | 43 | 18 | 64 | 708 | 9 |
| `(2,2,1)` | 4 | 153 | 155 | 10 | 62 | 24 | 100 | 1,291 | 9 |
| `(2,1,2)` | 4 | 153 | 155 | 10 | 62 | 23 | 100 | 1,209 | 9 |
| `(1,2,2)` | 4 | 153 | 155 | 10 | 62 | 24 | 100 | 1,291 | 9 |
| `(2,2,2)` | 4 | 471 | 473 | 11 | 70 | 25 | 121 | 1,425 | 9 |
| `(3,2,0)` | 4 | 308 | 309 | 8 | 43 | 18 | 64 | 708 | 9 |
| `(2,2,0)` | 5 | 204 | 204 | 12 | 81 | 30 | 144 | 2,164 | 9 |
| `(2,2,1)` | 5 | 928 | 930 | 14 | 104 | 36 | 196 | 3,111 | 9 |

The word graph is unrestricted: it does not impose a non-isomorphism filter
and therefore can only overcount possible basic summands.  In every row the
nine words `P_i tensor P_j`, `1<=i,j<=3`, form a clique, while exact search
finds no clique of size ten.  Hence the unrestricted maximum is exactly nine,
the rank of `H tensor H`.  No row has an unresolved self-orthogonality check,
and every certified residue degree is one.

## Implementation and audit

The durable program is
`experiments/boundedness-counterexample/hereditary-rank3-tensor-python-qpa.py`.
It uses the source-faithful QPA Rust port through the Python `qpa` API for
module enumeration, isomorphism, Hom, Ext, and endomorphism computations.
The QPA session preflight passed.  Conventions are `GF(2)`, right modules,
workspace API version `0.1.0`, and Rust toolchain `1.88.0`.

The exact commands are:

```text
uv run python experiments/boundedness-counterexample/hereditary-rank3-tensor-python-qpa.py --bound 4 --output data/boundedness-counterexample/hereditary-rank3-tensor-gf2-d4.json
uv run python experiments/boundedness-counterexample/hereditary-rank3-tensor-python-qpa.py --profiles '2,2,0;2,2,1' --bound 5 --output data/boundedness-counterexample/hereditary-rank3-tensor-gf2-selected-d5.json
```

As an independent combinatorial cross-check, the hardest dimension-four and
dimension-five relation tables were exported to the validated Rust solver
from claim 21.  It found no 10-clique in the 121-vertex, 1,425-edge graph or
the 196-vertex, 3,111-edge graph, visiting respectively 31 and 123 search
nodes.

The two JSON files named above preserve every elementary module dimension
vector and the complete positive and strong directed relation tables.

## Limitations

This is an exact finite-pool exclusion, not a positive theorem for hereditary
algebras, their tensor squares, or arbitrary modules over them.  The dense
`(2,2,2)` row was not enlarged to dimension five.  Longer tensor words are
also outside the recorded scope.

## Canonical implications

In these selected rank-three hereditary sources, enlarging the elementary
rigid pool from eight to fourteen letters never raises the tensor-square
capacity above the tensor-algebra rank.  A continuation of this route needs a
new structural source, a longer-word mechanism, or a reason that predicts a
break in the observed rank cap; another indiscriminate bound increase has low
expected value.
