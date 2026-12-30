# The terrain path-edge statistic on marked Dyck paths

Date: 2026-08-13T13:13:57+09:00
Agent: codex
Type: proof and statistic-preserving bijection
Strand: QNEG

## Summary

Under the terrain-tree/marked-Dyck bijection, the number of terrain path
edges has an explicit statistic on the intermediate `L/R`-edge-coloured
plane forest, and hence on the marked Dyck path.  It is the number of leaves,
corrected at colour descents between adjacent siblings.

For a node `u` of the coloured forest, define two boundary flags recursively:

```text
ell(u)=1  iff u is a leaf, or the first child edge is L and
              ell(first child)=1;
r(u)=1    iff u is a leaf, or the last child edge is R and
              r(last child)=1.
```

If `(a,b)` is an adjacent sibling pair, call it an `RL` descent when the
edges from the parent to `a,b` have colours `R,L`, respectively.  Then

```text
number of terrain path edges
 = number of leaves
   - sum_(adjacent RL siblings (a,b)) {r(a)+ell(b)}.       (1)
```

This is `proved/agent`.  In the contour Dyck path, leaves are peaks, `L/R`
are unmarked/marked non-ground up-steps, and the two flags follow the
first-child unmarked spine and last-child marked spine.  Thus (1) is an
intrinsic marked-Dyck statistic.

## 1. Boundary flags

Recall the two decompositions from the terrain-tree bijection:

```text
T = Seq(B),
B = X times Seq({L,R} times B),
```

where `B` is an outer-edge terrain tree.  A node `u` of the coloured plane
forest represents one such outer piece.

Let `lambda(u)` be the indicator that the first edge of the ordered support
of this outer piece is a terrain path edge.  If `u` is a leaf, its outer edge
is the only edge, so `lambda(u)=1`.  Otherwise the first internal vertex must
belong to the first `L` component run; inside that run the same question is
the first-edge question for the first child.  Therefore

```text
lambda(u)=1 iff u is a leaf, or the first child has colour L
                         and lambda(first child)=1.
```

Thus `lambda=ell`.  Dually, the indicator that the last edge of the ordered
support is a path edge is `r`: one follows last children through `R` edges.

## 2. The recursive path count

Let `chi(u)` denote the number of ambient path edges in the outer piece
represented by `u`.  For a leaf, `chi(u)=1`.

Suppose that `u` has ordered coloured children.  Group them into maximal
constant-colour runs.  Each run reconstructs a terrain tree, and before the
runs are attached to the two endpoints its path-edge count is the sum of the
`chi` values of its children.

There are only two boundary overcounts.  A non-first `L` run begins with a
path edge internal to its reconstructed run, but after attachment that edge
is not an ambient path edge; it occurs exactly when `ell` of the first child
of the run is one.  Dually, a non-last `R` run ends with a path edge which is
not ambient, exactly when `r` of the last child of that run is one.  Both
boundaries occur at an adjacent colour descent `R,L`.  Hence

```text
chi(u)=sum_(children c) chi(c)
       -sum_(adjacent RL siblings (a,b)) {r(a)+ell(b)}.   (2)
```

The outer edge of a nonleaf piece is not a path edge, so (2) has no further
term.  Finally, the outer-piece sequence decomposition glues consecutive
pieces at a vertex and creates no new edge, so path-edge number is additive
over the roots of the forest.

Expanding (2) over all nodes leaves one contribution for each leaf and one
subtraction for every adjacent `RL` sibling pair.  This proves (1).

## 3. Dyck-path interpretation

Add the uncoloured super-root and apply the contour encoding.  A forest leaf
is a Dyck peak.  For non-ground up-steps, colour `L` means unmarked and colour
`R` means marked.  Consecutive children are consecutive primitive factors of
the elevated subpath belonging to their parent.  Thus an `RL` sibling descent
is a marked-to-unmarked transition between two such factors.  The flag `r(a)`
follows the last-child marked spine of the left factor, while `ell(b)` follows
the first-child unmarked spine of the right factor.  Formula (1) therefore
uses only the rooted plane structure and marks recovered canonically from the
Dyck path.

## Canonical implications

- Strengthen the terrain-tree/marked-Dyck bijection to preserve the complete
  terrain path-edge distribution.
- Remove identification of the marked-Dyck path-edge statistic from the open
  opportunity list.
