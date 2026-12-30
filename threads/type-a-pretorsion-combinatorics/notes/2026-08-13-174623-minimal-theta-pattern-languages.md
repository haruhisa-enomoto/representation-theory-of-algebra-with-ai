# Pattern-avoidance bijections for minimal theta decorations

Date: 2026-08-13T17:46:23+09:00
Agent: codex
Type: proof and bijection
Strand: QNEG
Campaign: rational genus-one terrain series

## Summary

The positive channel formulas conjectured in the minimal cases are exact.
They follow from a canonical encoding of every bridge decoration by words of
outer-edge terrain trees, followed by avoidance of seven patterns of length at
most two.

Put

```text
B=x/(1-2B),       W=1/(1-2B),       Z=B^2W.
```

For a fixed ordered core `H`, let `D_H` count its terrain bridge decorations
by off-core vertices, with the two extreme core vertices retained as the
ambient endpoints.  Then

```text
H=K_3:                              D_H=W^3(1+Z),
H=K_4-{1,3}:                        D_H=W^5(1+Z)^2,
H=K_4-{2,3}:                        D_H=W^5(1+2Z).          (1)
```

Order reversal gives the other core of each four-vertex type.  Thus the two
triangle channels are independent for the diagonal deletion, whereas the
boundary deletion permits exactly one of two channel types.

## 1. Canonical gap words

Let the core vertices, in ambient order, be `r_0<...<r_s`.  Delete the core
edges from a bridge decoration.  Every remaining component is a tree meeting
the core in a unique root; color all its vertices by that root.

In each open gap `(r_i,r_(i+1))`, split the color word into maximal constant
runs.  No bridge edge joins two separated runs of the same color.  Indeed, if
such an edge spans a run of a second color, the path from a vertex of the
second run to its root has a first edge leaving the spanned interval.  This
edge crosses the first one, and its forced outer edge would join two distinct
bridge components.  Similarly, a bridge edge cannot straddle its own root:
for each of the three cores in (1), crossing with one of the two adjacent core
edges forces either a cross-component edge or the deleted core edge.

It follows that each run together with its root is a terrain tree.  Apply the
unique maximum-neighbor decomposition `T=Seq(B)` of Claim 29 to this tree.
Replace its outer-edge pieces, in ambient order, by letters carrying the root
color.  This gives one word for every core gap, with a `B`-object decorating
each letter.

This construction is reversible.  Consecutive equal letters are glued by
`T=Seq(B)` and attached to their root on the appropriate side.  Moreover,
terrain closure may be checked after contracting every `B`-object to its
outer edge.  Internal vertices of one piece form an ambient interval free of
other colors.  Hence an edge outside the piece can cross an internal edge
only when it also crosses the piece's outer edge; all other internal
crossings are already completed inside the terrain `B`-object.  Consequently
the gap words, together with their `B` decorations, are a bijective encoding.

## 2. The finite forbidden tables

Write a tuple in gap order.  A pattern in one coordinate means a subsequence,
not necessarily consecutive.  A direct check of core-edge/attachment-edge
and attachment-edge/attachment-edge crossings gives the following complete
tables of minimal unsupported crossings.

For the triangle on colors `0<1<2`, the two gap words satisfy

```text
gap 0: avoid 12,             gap 1: avoid 01.        (2)
```

For `K_4-{1,3}` on colors `0<1<2<3`, they satisfy

```text
gap 0: avoid 12,13,23,
gap 1: omit 3 and avoid 01,
gap 2: omit 1 and avoid 02.                           (3)
```

For `K_4-{2,3}`, they satisfy

```text
gap 0: omit 2 and avoid 13,
gap 1: avoid 01,23,
gap 2: omit 1 and avoid 02,32.                        (4)
```

There is no forbidden pattern using two different gaps.  To see completeness,
contract the `B`-objects as in Section 1.  Edges between consecutive equal
letters are ambient path edges and cross nothing.  Every remaining noncore
edge is the root-attachment edge of a maximal run.  Checking two such edges,
or one such edge and a core edge, gives precisely (2)--(4).  Thus absence of
the displayed patterns is both necessary and sufficient.

This also proves that all obstructions have size at most two.  In particular,
the finite tables are an all-rank theorem rather than a bounded census.

## 3. Positive language enumeration

Temporarily let `b` mark one `B`-letter and put `W=(1-2b)^(-1)`.  A
three-letter word with one neutral letter and avoiding `a...b` has the
unambiguous first-occurrence series

```text
A=W(1+bW)=(1-b)/(1-2b)^2.                            (5)
```

The two triangle gaps both have language `A`.  The elementary bijection

```text
(1+bW)^2  <-->  W(1+b^2W)                            (6)
```

is explicit: if neither optional part is occupied, output the empty binary
word; if exactly one is occupied, its side is the first binary letter; if
both are occupied, retain the two mandatory letters and their two binary
tails.  Hence

```text
A^2=W^3(1+b^2W).                                     (7)
```

For (3), the first gap consists of a neutral letter interspersed with a
weakly decreasing word on three letters, and has series
`W(1+bW)^2`.  Each other gap has series `A`.  Applying (6) twice gives

```text
W^3(1+bW)^4=W^5(1+b^2W)^2.                           (8)
```

For (4), the exterior gap languages have series

```text
A,                  W/(1-b),
```

and their product is bijective with `W^3`: a binary word is either a unary
initial run, or has a first letter of the other color followed by an
arbitrary binary tail.  In the middle gap, avoiding `01` and `23` gives

```text
M=W+2bWA
 =W+2bW^2+2b^2W^3
 =W^2(1+2b^2W).                                     (9)
```

The first decomposition in (9) distinguishes whether neither of `0,2`
occurs, or which of them occurs first.  The second channel term records this
choice, so its coefficient `2` has an object-level meaning.  Multiplying the
three gap languages proves the third formula in (1).  Finally substitute
`b=B(x)`.

Equations (6), (8), and (9) exhibit the promised channel states positively:
the square in the diagonal case means two independent binary choices, while
the coefficient `2` in the boundary case means one occupied channel of two
possible types.

## Canonical implications

- Upgrade all three minimal-core channel formulas from open finite
  observations to `proved/agent`.
- Use the gap-word forbidden tables, rather than a vague edge-word heuristic,
  as the local states for subdivided theta paths.
- Treat the diagonal square and boundary coefficient `2` as explicit
  independent-versus-exclusive channel combinatorics.
