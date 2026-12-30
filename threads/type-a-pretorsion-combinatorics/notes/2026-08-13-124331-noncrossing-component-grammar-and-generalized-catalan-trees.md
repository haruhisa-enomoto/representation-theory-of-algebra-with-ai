# Noncrossing component grammar and generalized-Catalan terrain trees

Date: 2026-08-13T12:43:31+09:00
Agent: codex
Type: proof, literature identification, and computation
Strand: QNEG

## Summary

Reduced terrain graphs admit a complete component grammar: their connected
components form a noncrossing partition, and conversely any noncrossing
partition decorated by connected terrain graphs gives a reduced terrain
graph.  If

```text
R(z,q)=sum_(s>=0)R_s(q)z^s,
C_j(q)=sum_(connected terrain G on [j])q^|E(G)|,
```

then

```text
R(z,q)=1+sum_(j>=2)C_j(q){zR(z,q)}^j.                (1)
```

This is the finite decorated-block grammar sought in opportunity O8.  A
connected atom with `j` vertices and `e` edges has support defect
`delta=2e-j>=j-2`; hence the complete fixed-defect-`d` diagonal uses only
connected atoms on at most `d+2` vertices.

The tree atoms themselves have a surprising classical enumeration.  Let
`t_n` be the number of terrain trees on `[n]`, with `t_1=1`.  Then

```text
sum_(n>=1)t_n x^(n-1)
 =4/{3+sqrt(1-8x)}
 =1/{1-x Cat(2x)},                                  (2)
```

so

```text
t_n=C(2,n-1)=1,1,3,13,67,381,2307,14589,... .       (3)
```

Here `C(2,m)` is the generalized Catalan sequence A064062.  By the
Cai--Yan interpretation, `t_n` also counts Dyck paths of semilength `n-1`
with an arbitrary subset of the up-steps above ground marked.

As the next consequence of (1)--(3), the third support defect is

```text
r_(2k-3,k)
 =Cat_k (k-2)(9k^3-30k^2+13k-4)/{8(2k-1)}.          (4)
```

Equations (1)--(4) are `proved/agent`; the name, generating function, and
marked-Dyck interpretation of `C(2,m)` are `proved/literature`.  Direct
enumeration checks every terrain tree through `n=8`.  Independent
noncrossing-component inversion recovers (3) through `n=16`, and the
previous support triangle checks (4) through `k=15`.

## 1. Connected components are noncrossing

Draw every edge as an arc above the ordered vertex line.  We use the
elementary separation fact that if two vertex-disjoint connected graphs have
interlacing vertex sets, then some edge of one crosses some edge of the
other.  Indeed, paths in the two graphs joining alternating endpoints must
intersect in the arc drawing, and because the paths have disjoint vertices
the intersection occurs in the interiors of a crossing edge pair.

Let `G` be terrain-like.  If two connected components had interlacing vertex
sets, choose crossing edges `{a,c}` and `{b,d}` from the two components with
`a<b<c<d`.  The terrain implication forces `{a,d}`, which joins the two
components, a contradiction.  Thus the component supports form a
noncrossing partition.

Conversely, let `pi` be a noncrossing partition of `[s]`, with no singleton
blocks, and decorate every block `B` by a connected terrain graph on the
standardization of `B`.  Edges belonging to distinct blocks cannot cross,
and all implications inside a block hold by hypothesis.  Their union is
therefore a reduced terrain graph.  Component decomposition and union are
mutually inverse.

Root a noncrossing partition at the block containing vertex `1`.  If this
block has size `j`, the `j` intervening intervals independently carry
decorated noncrossing partitions.  This proves (1).  Equivalently, if
`m_j` is the number of blocks of size `j` and `b=sum_j m_j`, then

```text
R_s(q)
 =sum_(sum j m_j=s)
   {s!/{(s+1-b)! product_j m_j!}}
   product_j C_j(q)^m_j.                            (5)
```

The scalar coefficient is the noncrossing-partition block-multiplicity
formula, also obtained directly from (1) by multivariate Lagrange inversion.

## 2. Why every fixed support defect is finite

For a connected decoration on `j>=2` vertices with `e` edges,
connectedness gives `e>=j-1`.  Its contribution to the support defect is

```text
delta=2e-j>=j-2>=0.                                 (6)
```

Defects add under the component decomposition.  Therefore an atom occurring
at total defect `d` satisfies `j<=delta+2<=d+2`.  Only finitely many connected
terrain graphs on the vertex sets `[2],...,[d+2]` can occur.  Formula (5)
then expresses the entire diagonal `r_(2k-d,k)`, in every rank `k`, using
this finite atom list and the explicit noncrossing-partition coefficient.

For `d=0`, the only atom is an edge.  For `d=1`, the new atom is one of the
three ordered three-vertex paths.  For `d=2`, the new atoms are the thirteen
terrain trees on four vertices, supplemented by two three-vertex paths.
These reproduce Claims 25--26 and the three-family decomposition of the
second defect.

## 3. A recursive decomposition of terrain trees

Let `B_j` be the terrain trees on `[j+1]` which contain the outer edge
`{1,j+1}`, and write `b_j=|B_j|`.  Put

```text
T(x)=sum_(n>=1)t_n x^(n-1),
B(x)=sum_(j>=1)b_j x^j.                              (7)
```

Take a terrain tree on `[n]`, `n>=2`, and let `j+1` be the largest neighbor
of vertex `1`.  No edge can join a vertex strictly between `1` and `j+1` to
a vertex strictly after `j+1`: such an edge would cross `{1,j+1}` and force
a still larger neighbor of `1`.  The tree consequently splits uniquely at
vertex `j+1` into an outer-edge tree in `B_j` and an arbitrary terrain tree
on the suffix of size `n-j`.  Conversely, gluing these two trees at their
common endpoint creates no new crossing.  Hence

```text
t_n=sum_(j=1)^(n-1)b_j t_(n-j),
T=1+BT.                                               (8)
```

It remains to count the outer-edge pieces in terms of `T`.  Delete
`{1,j+1}` from an element of `B_j`.  Color each internal vertex `L` or `R`
according to whether its component contains `1` or `j+1`.  This gives a
binary word of length `j-1`.

For each maximal monochromatic run of length `ell`, its vertices together
with the endpoint of the same color induce an arbitrary terrain tree on
`ell+1` vertices.  To justify independence, suppose a component after
deleting its colored endpoint met two separate runs.  A path in that
component and a path of the opposite color to its endpoint would join
alternating vertices.  They would contain a crossing edge pair whose forced
outer edge joins the two components somewhere other than the deleted edge,
a contradiction.

Conversely, choose a binary word and one terrain tree for every run.  Glue
all `L`-run trees at vertex `1`, all `R`-run trees at vertex `j+1`, and add
the outer edge.  Crossings internal to a run are already completed.  The
only possible crossing between opposite-color runs uses edges incident with
both outer endpoints, so the added outer edge completes it.  This reverses
the construction.

Let `U=T-1` be the generating function of a nonempty run.  An empty word has
weight one; a nonempty word has two choices of first color and a nonempty
sequence of alternating runs.  Therefore

```text
B/x=1+2(U+U^2+...)=T/{2-T}.                          (9)
```

Combining (8)--(9) yields

```text
(1+x)T^2-3T+2=0.                                    (10)
```

The branch `T(0)=1` is exactly (2).  It also gives

```text
B(x)=x Cat(2x),
b_j=2^(j-1)Cat_(j-1),                               (11)
```

so (8) is a positive generalized-Catalan convolution.

## 4. Identification with Borel's triangle

Cai and Yan define the generalized Catalan numbers `C(2,m)` and prove

```text
sum_(m>=0)C(2,m)x^m=4/{3+sqrt(1-8x)}.                (12)
```

They identify `C(2,m)` with Dyck paths of semilength `m` in which any subset
of the non-ground up-steps is marked (with the empty path at `m=0`).  Thus
(2) proves (3) and transfers all their generalized-Catalan models to terrain
trees.

Source: Yue Cai and Catherine Yan, *Counting with Borel's Triangle*,
Discrete Mathematics 342 (2019), 529--539,
doi:`10.1016/j.disc.2018.10.031`, arXiv:`1804.01597`; see equation (7) and
Theorem 2.  A targeted catalog and web search found no previous terrain-tree
interpretation of this sequence.  This is a search report, not a definitive
novelty claim.

## 5. The third support defect

At total defect three, (6) leaves the following connected atoms:

```text
defect 0:  one two-vertex edge;
defect 1:  three three-vertex trees;
defect 2:  thirteen four-vertex trees;
defect 3:  one three-vertex triangle or 67 five-vertex trees.
```

Thus a graph at support `2k-3` has one of four exceptional block patterns:
a triangle; a five-vertex tree; a three-tree together with a four-tree; or
three three-trees.  All remaining blocks are edges.  Formula (5) gives the
four contributions

```text
{(2k-3)!}/{k!(k-3)!},
67{(2k-3)!}/{(k+1)!(k-4)!},
39{(2k-3)!}/{(k+1)!(k-5)!},
27{(2k-3)!}/{6(k+1)!(k-6)!},                         (13)
```

with an absent term interpreted as zero.  Their sum simplifies to (4).

## 6. Exact certificate

The direct verifier generates every ordered labeled tree through `n=8` by
Pruefer codes.  It checks the terrain implication, the complete
maximum-neighbor distribution from (8), and the count of every binary
component word from (9).  Noncrossing-component inversion of the independent
support triangle recovers the tree-atom sequence through `n=16`; (4) is
checked against that triangle through `k=15`.

The command is

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_connected_grammar.py \
  --direct-through 8 \
  --output-json data/type-a-pretorsion-combinatorics/terrain_connected_grammar_v1.json
```

The durable artifacts are:

- `experiments/type-a-pretorsion-combinatorics/terrain_connected_grammar.py`;
- `data/type-a-pretorsion-combinatorics/terrain_connected_grammar_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_connected_grammar_v1.md`.

## Canonical implications

- Add the full noncrossing connected-component grammar and its finite
  fixed-defect consequence.
- Record connected terrain trees as a new generalized-Catalan class.
- Add the all-rank third support-defect formula.
- Replace O8 by the narrower problem of retaining the path-edge statistic
  in the connected-block grammar and studying the connected atom polynomials.
