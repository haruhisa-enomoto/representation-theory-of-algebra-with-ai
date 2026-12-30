# The second Catalan support defect

Date: 2026-08-13T12:26:31+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

Let `r_(s,k)` be the number of reduced terrain graphs with `s` support
vertices and `k` edges, as in Claim 26.  The second support defect has the
closed form

```text
r_(2k-2,k)
 =Cat_k (k-1)(k-2)(9k-1)/{4(2k-1)}                 (1)
 =13,105,616,3180,15345,71071,... .
```

More precisely, put

```text
K_k=binom(2k-2,k-3)
   =Cat_k (k-1)(k-2)/{2(2k-1)}.
```

Every graph counted by (1) belongs to exactly one of three geometric
families, whose cardinalities are

```text
noncrossing K_(1,3) plus matching        4K_k,
noncrossing paths plus matching          (9k-11)K_k/2,
one completed crossing plus matching     K_k.       (2)
```

Thus the first place where terrain graphs may cross is governed by the same
noncrossing-partition count as the four-vertex star family.  The crossing is
not arbitrary: it is the unique three-edge completion forced by the terrain
axiom.

Equations (1)--(2) are `proved/agent`.  Complete direct enumeration of the
closed strata `3<=k<=6` independently verifies the classification and every
family count.  The total formula also agrees with the independently computed
support triangle for `3<=k<=15`.

## 1. Degree excess leaves only three families

Let `H` be reduced with `k` edges on `2k-2` vertices.  Since every vertex has
positive degree,

```text
sum_v(deg(v)-1)=2k-(2k-2)=2.                       (3)
```

Consequently its degree profile is exactly one of

```text
(3,1,...,1),        (2,2,1,...,1).                 (4)
```

In the first case the component containing the degree-three vertex is a
four-vertex star and every other component is a single edge.  In the second
case every component is a path: either the two degree-two vertices lie in
one four-vertex path, or they lie in two three-vertex paths.  These are the
only possibilities because a connected simple graph of maximum degree two
is a path or a cycle, and a cycle would require at least three degree-two
vertices.

Suppose two edges cross, say `{a,c}` and `{b,d}` for `a<b<c<d`.  The terrain
condition forces the outer edge `{a,d}`.  Those three edges already use the
entire excess in (3): `a,d` have degree two and `b,c` degree one.  Hence they
form a complete connected component, every other component is a single
edge, and no further crossing is possible.  The component is the ordered
path

```text
c--a--d--b,
```

which will be called a completed crossing.

The supports of the connected components form a noncrossing partition.  To
see this, if two component blocks interlaced, vertex-disjoint paths inside
the two components joining alternating endpoints would contain a crossing
pair of edges.  The forced outer edge would then join the two components, a
contradiction.  This applies both in the crossing-free cases and between the
completed-crossing component and the remaining edge components.

Thus (4) gives precisely the three families listed in (2): a noncrossing
star; noncrossing paths, comprising either one four-vertex path or two
three-vertex paths; and a single completed crossing.

## 2. The required noncrossing partitions

For completeness, let `N(n;m_1,m_2,...)` denote the number of noncrossing
partitions of `[n]` having `m_i` blocks of size `i`, where
`b=sum_i m_i` and `n=sum_i i m_i`.  The standard root-block decomposition
gives the multivariate generating function

```text
C=1+sum_(i>=1)x_i z^i C^i.
```

Putting `Y=zC` and applying Lagrange inversion to
`Y=z(1+sum_i x_iY^i)` gives the self-contained coefficient formula

```text
N(n;m_1,m_2,...)=n!/{(n+1-b)! product_i m_i!}.      (5)
```

Here `n=2k-2`.  A partition with one block of size four and all other blocks
of size two is therefore counted by

```text
K_k={(2k-2)!}/{(k+1)!(k-3)!}=binom(2k-2,k-3).      (6)
```

A partition with two blocks of size three and all other blocks of size two
is counted by

```text
L_k={(2k-2)!}/{2(k+1)!(k-4)!}={(k-3)/2}K_k,        (7)
```

with `L_3=0`.

## 3. Internal shapes and the closed formula

On an ordered four-element block there are four stars, according to the
choice of center.  This gives `4K_k` graphs of the first family.

There are `4!/2=12` unoriented paths on an ordered four-element block.
Exactly four contain the crossing pair formed by the two diagonals: after
choosing those two disjoint path edges, any of four connecting edges
completes the path.  Hence eight four-vertex paths are noncrossing.  A
three-element block has three path shapes, according to its center.  The
noncrossing path family therefore has size

```text
8K_k+3^2L_k={(9k-11)/2}K_k.                         (8)
```

Finally, an ordered four-element block supports exactly one completed
crossing: its two diagonals and the outer edge.  This gives `K_k` graphs.
Adding the three lines yields

```text
r_(2k-2,k)
 ={4+(9k-11)/2+1}K_k
 ={(9k-1)/2}binom(2k-2,k-3),                        (9)
```

which is equivalent to (1).

## 4. Exact certificate

The direct checker enumerates every `k`-edge subset on support `2k-2`, tests
the terrain implication, tests full support, and classifies the survivors by
degree profile and crossing count.  It gives

```text
k   star   noncrossing paths   completed crossing   total
3     4             8                    1             13
4    24            75                    6            105
5   112           476                   28            616
6   480          2580                  120           3180.
```

It also checks (9) against the independent binomial-inversion support
triangle through `k=15`.  The command is

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_second_support_defect.py \
  --direct-through 6 \
  --triangle-json data/type-a-pretorsion-combinatorics/terrain_reduced_support_triangle_v1.json \
  --output-json data/type-a-pretorsion-combinatorics/terrain_second_support_defect_v1.json
```

The durable artifacts are:

- `experiments/type-a-pretorsion-combinatorics/terrain_second_support_defect.py`;
- `data/type-a-pretorsion-combinatorics/terrain_second_support_defect_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_second_support_defect_v1.md`.

## Canonical implications

- Extend Claim 26 by the exact second Catalan support-defect formula and its
  three-family decomposition.
- Refine the reduced-species opportunity: the next target is a general
  defect grammar, not another unexplained coefficient table.
