# A directed-path counterexample to independence-poset echelonmotion

Date: 2026-08-06T22:22:01+09:00
Agent: codex

## Status

`proved/agent`, with an exact rational verifier and local machine-readable
certificate.

## The paper question and the definition used

Defant, Jiang, Marczinzik, Segovia, Speyer, Thomas, and Williams ask whether
echelonmotion agrees with rowmotion for a vertebral linear extension of an
independence poset (*Rowmotion and Echelonmotion*, arXiv:2507.18230v1, TeX
lines 743--748).  They say immediately before the question that the definition
of vertebral directly mimics their trim-lattice definition.

The latter definition is explicit at lines 534--559 and 591--592: choose a
maximum-length chain, number its edge labels `1,...,k`, attach to an element
the increasing word of the labels of its upward covers followed by `k+1`, and
take lexicographic order.  Independence-poset covers are naturally labeled by
the graph vertex being flipped (Thomas--Williams, *Rowmotion in Slow Motion and
Independence Posets*, arXiv:1805.00815v2, lines 274--278 and 1025--1050).
Thus the literal direct mimic is:

1. choose a graph linear extension `g1,...,gk`, which supplies a maximum chain;
2. number a cover labeled `gi` by `i`;
3. list the labels of an element's upward covers, append `k+1`, and order the
   resulting words lexicographically.

This is the definition used below.  Since the 2025 paper does not print a
second formula for the independence-poset case, the scope of the refutation is
this advertised direct-mimic construction; it does not purport to address a
different unstated refinement.

The current-literature check found no later resolution.  The current arXiv
source remained v1 when fetched on 2026-08-05, and the authors' 2026
presentation page still lists “Play this game for independence posets” among
the open problems:
`https://personal.utdallas.edu/~nxw170830/docs/FPSAC2026/rowmotion.html`.

## The witness

Let `G` be the directed path

```text
4 -> 3 -> 2 -> 1.
```

The order `1,2,3,4` is a linear extension of `G`-order in the convention of
Thomas--Williams (an arrow's target precedes its source).  The eight tight
orthogonal pairs `x=(D,U)` are:

| name | `D` | `U` | vertebral word |
|---|---|---|---|
| `x0` | `empty` | `{1,3}` | `135` |
| `x1` | `{1}` | `{2,4}` | `245` |
| `x2` | `{2}` | `{3}` | `35` |
| `x3` | `{3}` | `{1,4}` | `145` |
| `x4` | `{1,3}` | `{4}` | `45` |
| `x5` | `{4}` | `{1}` | `15` |
| `x6` | `{1,4}` | `{2}` | `25` |
| `x7` | `{2,4}` | `empty` | `5` |

Their labeled upward covers are

```text
x0 -1-> x1    x0 -3-> x3
x1 -2-> x2    x1 -4-> x6
x2 -3-> x4
x3 -1-> x4    x3 -4-> x5
x4 -4-> x7
x5 -1-> x6
x6 -2-> x7.
```

In particular,

```text
C: x0 < x1 < x2 < x4 < x7
```

is the maximum chain obtained by flipping `1,2,3,4`, and its labels occur in
that order.  Sorting the displayed words lexicographically gives the
vertebral linear extension

```text
sigma: x0, x3, x5, x1, x6, x2, x4, x7.
```

The cover list directly checks that this is a linear extension of the
independence poset.

## Exact echelonmotion calculation

In the order `sigma`, the paper's Cartan convention (arXiv:2507.18230v1,
lines 162--172) gives

```text
W = [1 0 0 0 0 0 0 0]
    [1 1 0 0 0 0 0 0]
    [1 1 1 0 0 0 0 0]
    [1 0 0 1 0 0 0 0]
    [1 1 1 1 1 0 0 0]
    [1 0 0 1 0 1 0 0]
    [1 1 0 1 0 1 1 0]
    [1 1 1 1 1 1 1 1].
```

Applying the paper's exact lower-left-submatrix rank criterion (lines
330--334) gives the following 1-based pivot row in each successive column:

```text
[8, 6, 7, 3, 2, 5, 4, 1].
```

Thus, in the `sigma` order, echelonmotion has target positions

```text
[8, 6, 7, 3, 2, 5, 4, 1].
```

Equivalently,

```text
Ech: x0->x7, x3->x2, x5->x4, x1->x5,
     x6->x3, x2->x6, x4->x1, x7->x0.
```

All ranks are computed over the rationals, hence agree with the complex ranks
in the paper.  The verifier recomputes all lower-left ranks using exact
fractions.  As a convention and implementation check, it independently
recovers the same permutation by allowed upper-triangular row and column
operations and makes both algorithms reproduce the paper's displayed
five-element example (lines 183--217).

## Rowmotion calculation and mismatch

Thomas--Williams define rowmotion by sending the unique tight orthogonal pair
`(I,U)` to the unique one `(D,I)` (arXiv:1805.00815v2, lines 2244--2259).
Therefore `U(Row(D,U))=D`.  Reading this directly from the table yields

```text
Row: x0->x7, x3->x2, x5->x4, x1->x5,
     x6->x3, x2->x6, x4->x0, x7->x1.
```

The maps disagree twice:

```text
Ech(x4)=x1,  but Row(x4)=x0;
Ech(x7)=x0,  but Row(x7)=x1.
```

This is a substantive four-vertex witness, not an empty or semisimple boundary
case.  It answers the paper's question negatively under the natural definition
specified immediately above it.

## Reproduction

Run, from the repository root,

```text
UV_CACHE_DIR=.research-scratch/paper-conjecture-resolutions/uv-cache uv run --no-sync python experiments/paper-conjecture-resolutions/verify-independence-echelon-counterexample.py
```

The local certificate is
`data/paper-conjecture-resolutions/independence-echelon-counterexample.json`;
the tracked manifest and implementation details are in
[`independence-echelon-counterexample.md`](../../../results/paper-conjecture-resolutions/independence-echelon-counterexample.md).

## Canonical implications

- Add `paper-conjecture-resolutions:1` with status `proved/agent`.
- Add this paper question to the umbrella exclusion registry; do not target it
  again in the stated direct-mimic form.
