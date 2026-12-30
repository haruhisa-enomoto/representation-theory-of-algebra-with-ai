Date: 2026-08-24T23:29:07+09:00
Agent: codex
Type: theory

# Exact contraction of the outer transport matrix

## Setup

Retain the notation and conventions of the filtered base-form note.  Fix one
first nonzero radical depth and one output ray `omega`.  The rows are the
composable nonidentity pairs `(u,v)` whose defect can have an `omega`
coefficient.  The columns are elementary lowering coefficients `h(s)=s'`.
Separate the columns into:

* **outer columns**, occurring through `h(u)v` or `u h(v)`; and
* **output columns** `h(s)=omega`, occurring through `-h(uv)` whenever
  `uv=s` is nonzero in the ray category.

Let `D` be the submatrix consisting only of the outer columns.  All assertions
below are over `Z[1/2]`, and therefore over every field of characteristic
different from two.

## Degree-two transport

Every row and every column of `D` has at most two nonzero incidences.

For a fixed row `(u,v)`, an outer correction to `u` is a ray `u'` with
`u'v=omega`; ray cancellation makes `u'` unique.  Dually there is at most one
correction `v'` with `uv'=omega`.  Thus the row degree is at most two.

For a fixed column `h(s)=s'`, a right incidence requires `s'v=omega`, which
determines `v`; a left incidence requires `us'=omega`, which determines `u`.
Thus the column degree is at most two.  All ordinary incidences have
coefficient `+1` up to harmless row and column signs.

There is one folded possibility: the same column supplies both outer terms in
the same row.  Its coefficient is `+2`.  The two cancellation statements show
that this column has no other outer incidence.  Since `2` is invertible, it is
a pivot and removes its row without affecting the other rows.  This is the
linear penny fold.  Likewise, an outer column with only one incidence is a
unit pivot and removes its row.

After these pivots, regard each remaining row as a vertex and each remaining
outer column as an edge joining its two incident rows, with the two endpoint
signs retained.  The vertex degree is at most two.  Hence every connected
component is a path or a cycle.

## Contraction lemma

Unit contractions along a path with vertex set `C` remove all its outer
columns and all but one row.  There is a uniquely determined sign
`epsilon_r in {+1,-1}` at every `r in C`, up to simultaneous reversal, such
that the surviving row functional is

```text
pi_C((a_r)) = sum_(r in C) epsilon_r a_r.                 (1)
```

For a cycle, transporting the endpoint signs around the cycle has one of two
outcomes.  If the sign returns reversed, the cycle matrix has determinant
`+2` or `-2` and is eliminated over `Z[1/2]`.  If the sign returns unchanged,
the cycle is balanced; it contracts to one residual row with the same formula
(1).  This is the usual spanning-tree proof for a signed incidence matrix.

Let `mathcal C` be the collection of surviving path and balanced-cycle
components.  For `C in mathcal C` and for a nonzero ray `s`, set

```text
n_(C,s) = - sum epsilon_r,
```

where the sum is over vertices `r=(u,v)` of `C` with `uv=s`.  The sign `-` is
the coefficient of the output term.  Let `N=(n_(C,s))`, with rows indexed by
`mathcal C` and columns by the output corrections `h(s)=omega`.

### Exact statement

For a defect vector `c=(c_r)`, put

```text
bar(c)_C = sum_(r in C) epsilon_r c_r.
```

Then the projection of the first-layer equation to this fixed output,

```text
c = d h
```

is solvable, with no conditions imposed on the other output projections, if
and only if

```text
bar(c) lies in the image of N.                            (2)
```

Indeed, all eliminated path, half-edge and unbalanced-cycle coordinates are
solved by the displayed pivots.  Formula (1) is exactly the cokernel projection
of each remaining outer component, and an output column projects to the
signed occurrence count defining `N`.  This proves (2), including necessity.

This is not a direct-sum decomposition of the global gate system.  One scalar
coefficient `h(s)=s'` also contributes to other output rays `s'v` and `us'`.
The later fixed-output coupling correction records this limitation.

Evidence status: **proved/agent**.

## Meaning of the reduced matrix

The entry `n_(C,s)` is the signed number of times that the factorization label
`s` occurs while outer correction transport traverses `C`.  Thus:

* a single occurrence is a unit incidence;
* occurrences in different transport components give links between residual
  equations;
* a repeated return to the same label in one component produces an integer
  winding coefficient; and
* a sign-reversing return is already the determinant-two penny fold removed
  above.

This derivation does not assume a contour classification.  It also shows
precisely where a generalized order-`q` bicycle can arise: it is a transport
component for which the signed occurrence number of one returned output label
has absolute value `q` after all unit contractions.

The remaining theorem is geometric rather than linear-algebraic.  One must
show that, for a representation-finite ray category, the occurrence matrix
`N` reduces by unit pivots to signed links and order-two folds.  A minimally
branching or repeated component must otherwise give a factorization chord, a
cleaving representation-infinite fork, or an order-`q` bicycle with `q>=3`.
The higher-bicycle note already excludes the last alternative.  Balanced
unanchored components still require the first-depth associativity equation
and the scalar cohomology normalization; they are not declared zero here.

## Canonical implications

Each fixed-output projection has an exact contraction to its signed occurrence
matrix `N`.  The only data retained in that projection are
transport-component signs and repeated output-factorization labels.  Global
assembly must retain the columns shared by different projections; eliminating
the output columns instead recovers the preferred-factorization Fox matrix.
