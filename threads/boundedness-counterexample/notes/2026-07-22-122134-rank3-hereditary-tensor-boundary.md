# Rank-three hereditary tensor-square boundary

Date: 2026-07-22T12:21:34+09:00
Agent: codex

## Construction tested

Let `H(m12,m13,m23)` be the `GF(2)` path algebra of the acyclic three-vertex
quiver with `mij` arrows `i->j`.  Its rank is three and its global dimension
is at most one.  Thus every positive Ext assertion has an exact finite
certificate, with no periodicity or syzygy-tail issue.

For each selected algebra, take all indecomposable modules through a fixed
total-dimension bound and adjoin every indecomposable projective and injective
without a dimension bound.  After removing isomorphic duplicates, retain the
elementary self-orthogonal modules and build the exact claim-20 tensor-square
word graph from the positive and strong directed relations.

The unrestricted graph deliberately ignores possible isomorphisms between
different word vertices.  It is therefore an upper bound for the number of
basic self-orthogonal tensor summands.  A negative 10-clique decision excludes
an oversized family because `rank(H tensor H)=9`.

## Exact finite result

Eight arrow-multiplicity profiles were closed through total dimension four:

```text
(2,2,0), (2,0,2), (0,2,2), (2,2,1),
(2,1,2), (1,2,2), (2,2,2), (3,2,0).
```

The profiles `(2,2,0)` and `(2,2,1)` were additionally closed through total
dimension five.  Across the ten recorded rows, the elementary pools range
from 8 to 14 types and the word graphs from 64 to 196 vertices.  Every
unrestricted graph has maximum clique exactly nine: the nine tensor products
of indecomposable projectives give the lower bound, and exact search gives no
10-clique.  There are no unresolved checks and no exotic End-residues.

The hardest graphs have `(vertices,edges)=(121,1425)` and `(196,3111)`.
Their negative 10-clique decisions were independently reproduced by the
validated Rust solver from claim 21.

Detailed row counts, commands, conventions, machine outputs, and limitations
are in
[`hereditary-rank3-tensor-gf2.md`](../../../results/boundedness-counterexample/hereditary-rank3-tensor-gf2.md).

## Interpretation

This route was chosen because hereditary algebras make the all-degree Ext
condition exact while offering substantially richer exceptional-module pools
than the rank-two Kronecker chain.  The computation shows that raw abundance
of rigid letters is not enough: even fourteen letters leave the exact
tensor-square capacity pinned at rank nine.

This is not a theorem for all hereditary sources and does not cover arbitrary
modules beyond the stated bounds or longer tensor words.

## Canonical implications

- The selected rank-three hereditary tensor-square pools are exact negative
  at the recorded bounds.
- Do not enlarge the same pools indiscriminately.  Reopen this route only with
  a new quiver mechanism, a predicted graph motif, or longer words.
